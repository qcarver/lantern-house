#!/usr/bin/env python3
"""Lantern House visual hotspot editor. Uses Pillow + Tkinter, no FFmpeg.

Example:
  python3 lantern_hotspot_editor.py --assets ~/Dev/lantern-house/assets --scale 0.67
  python3 lantern_hotspot_editor.py --assets assets --output assets/room-hotspots.json \\
      --scale 0.67 --board-width 1120 --board-height 616

For pixel-accurate comparison, measure Chrome's #board element with:
  const r=document.querySelector('#board').getBoundingClientRect();
  console.log(Math.round(r.width), Math.round(r.height));
Pass those values as --board-width and --board-height. Browser CSS pixels can
differ from Tk physical pixels on HiDPI systems; screen scaling still matters.

Select a named object on the left. Drag its rectangle on the picture to move it;
drag the yellow lower-right handle to resize it. For a rectangle that has not
been placed, drag from its desired upper-left to its lower-right.
Writes room-hotspots.json in a portable 700x700 image-coordinate system.
"""
from __future__ import annotations

import argparse
import json
import math
import tkinter as tk
from pathlib import Path
from tkinter import messagebox
from PIL import Image, ImageOps, ImageTk

SIZE = 700
DEFAULTS = {
    "kitchen": {
        "water-bottle": [313, 359, 61, 88],
        "pepper-sack": [379, 354, 83, 94],
        "kitchen-window": [276, 72, 162, 155],
        "living-door": [19, 207, 146, 195],
        "attic-stairs": [546, 200, 106, 244],
        "table-no-fly": [300, 400, 170, 105],
    },
    "living": {
        "living-door": [18, 213, 159, 188],
        "trophy-case": [231, 36, 245, 174],
        "oriental-rug": [212, 337, 286, 210],
        "trapdoor": [212, 337, 286, 210],
    },
    "attic": {
        "attic-stairs": [276, 340, 184, 232],
        "attic-grue": [390, 233, 98, 43],
    },
}
ROOM_IMAGES = {
    "kitchen": "kitchen.png",
    "living": "livingroom.png",
    "attic": "attic.png",
}


def clamp(v, a, b):
    return max(a, min(b, v))


class Editor:
    def __init__(self, assets: Path, output: Path, scale: float = 0.67, board_width: int | None = None, board_height: int | None = None):
        self.assets = assets
        self.output = output
        self.kitchen_scale = scale
        self.board_width = board_width
        self.board_height = board_height
        self.rooms = {room: {key: list(rect) for key, rect in items.items()}
                      for room, items in DEFAULTS.items()}
        if output.is_file():
            with output.open(encoding="utf-8") as f:
                saved = json.load(f)
            if saved.get("coordinateSpace") != SIZE:
                raise ValueError("Existing file must use coordinateSpace=700")
            for room, items in saved.get("rooms", {}).items():
                if room in self.rooms:
                    for key, rect in items.items():
                        if key in self.rooms[room] and all(n in rect for n in ("x", "y", "w", "h")):
                            self.rooms[room][key] = [float(rect[n]) for n in ("x", "y", "w", "h")]
        self.room = "kitchen"
        self.selected = None
        self.drag_mode = None
        self.start = (0, 0)
        self.original = None
        self.dirty = False
        self.root = tk.Tk()
        self.root.title("Lantern House · Room Hotspots" +
                        (f" · {board_width}x{board_height}px" if board_width else " · automatic square preview"))
        self.root.configure(bg="#20272b")
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        bar = tk.Frame(self.root, bg="#20272b")
        bar.pack(side="top", fill="x")
        self.room_var = tk.StringVar(value=self.room)
        for room in ROOM_IMAGES:
            tk.Radiobutton(bar, text=room.title(), value=room, variable=self.room_var,
                           command=self.switch_room, bg="#20272b", fg="#e2d4a6",
                           selectcolor="#2a4445", activebackground="#20272b").pack(side="left", padx=7)
        tk.Button(bar, text="Save JSON", command=self.save).pack(side="right", padx=8, pady=8)
        tk.Button(bar, text="Reset selected", command=self.reset_selected).pack(side="right", padx=8)
        self.main = tk.Frame(self.root, bg="#20272b")
        self.main.pack(fill="both", expand=True)
        sidebar = tk.Frame(self.main, bg="#20272b")
        sidebar.pack(side="left", fill="y", padx=8)
        tk.Label(sidebar, text="SELECT OBJECT", bg="#20272b", fg="#e2d4a6").pack(anchor="w")
        self.items = tk.Listbox(sidebar, width=22, height=19, exportselection=False,
                                bg="#293237", fg="#f4e8cb", selectbackground="#537774")
        self.items.pack(fill="y", expand=True)
        self.items.bind("<<ListboxSelect>>", self.select_object)
        self.shown = tk.Label(self.main, bg="#20272b")
        self.shown.pack(side="top", fill="none", padx=10, pady=10)
        self.canvas = tk.Canvas(self.main, highlightthickness=0, bg="#101517", cursor="crosshair")
        self.canvas.pack(side="top", padx=8, pady=6)
        self.canvas.bind("<ButtonPress-1>", self.press)
        self.canvas.bind("<B1-Motion>", self.motion)
        self.canvas.bind("<ButtonRelease-1>", self.release)
        self.canvas.bind("<Button-3>", self.rightclick)
        self.root.bind("<Control-s>", lambda e: self.save())
        self.root.bind("<Escape>", lambda e: self.cancel_drag())
        self.status = tk.Label(self.root, bg="#20272b", fg="#e2d4a6", anchor="w",
                               text="Choose an object, then drag its box; drag the yellow corner to resize. Ctrl+S saves.")
        self.status.pack(fill="x", padx=12, pady=5)
        self.draw_room()

    def art_scale(self):
        # Match the game's CSS: the kitchen alone occupies 67% by default.
        return self.kitchen_scale if self.room == "kitchen" else 1.0

    def art_offset(self):
        return (1.0 - self.art_scale()) * SIZE / 2.0

    def image_to_board(self, x, y):
        scale, offset = self.art_scale(), self.art_offset()
        return ((offset + x * scale) * self.factor_x,
                (offset + y * scale) * self.factor_y)

    def canvas_point(self, event):
        # Invert the same transform used to draw the image and rectangles.
        scale, offset = self.art_scale(), self.art_offset()
        return (clamp((event.x / self.factor_x - offset) / scale, 0, SIZE),
                clamp((event.y / self.factor_y - offset) / scale, 0, SIZE))

    def draw_room(self):
        path = self.assets / ROOM_IMAGES[self.room]
        if not path.is_file():
            messagebox.showerror("Missing art", f"Cannot find {path}")
            return
        with Image.open(path) as img:
            orig = ImageOps.exif_transpose(img).convert("RGB")
        screen = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
        # Browser board uses 7 independent tile widths and heights and is
        # typically rectangular. Preview its actual dimensions when supplied.
        if self.board_width is not None:
            width, height = self.board_width, self.board_height
        else:
            dim = min(int(screen[0] * .67), int(screen[1] * .74), 850)
            width = height = dim
        self.factor_x = width / SIZE
        self.factor_y = height / SIZE
        scale = self.art_scale()
        inset_w = max(1, round(width * scale))
        inset_h = max(1, round(height * scale))
        pic = orig.resize((inset_w, inset_h), Image.Resampling.LANCZOS)
        backdrop = Image.new("RGB", (width, height), "#687c63" if self.room == "kitchen" else "#101517")
        margin_x = round((width - inset_w) / 2)
        margin_y = round((height - inset_h) / 2)
        backdrop.paste(pic, (margin_x, margin_y))
        self.photo = ImageTk.PhotoImage(backdrop)
        self.canvas.configure(width=width, height=height)
        self.items.delete(0, "end")
        for key in self.rooms[self.room]:
            self.items.insert("end", key)
        self.selected = next(iter(self.rooms[self.room]))
        self.items.selection_set(0)
        self.redraw()

    def switch_room(self):
        self.room = self.room_var.get()
        self.draw_room()

    def select_object(self, _event):
        selection = self.items.curselection()
        if selection:
            self.selected = self.items.get(selection[0])
            self.redraw()

    def redraw(self):
        self.canvas.delete("all")
        self.canvas.create_image(0, 0, image=self.photo, anchor="nw")
        for name, rect in self.rooms[self.room].items():
            x, y, w, h = rect
            if w <= 0 or h <= 0:
                continue
            x0, y0 = self.image_to_board(x, y)
            x1, y1 = self.image_to_board(x+w, y+h)
            chosen = name == self.selected
            color = "#ffdc6a" if chosen else "#70e0df"
            self.canvas.create_rectangle(x0, y0, x1, y1, outline=color,
                                          width=3 if chosen else 1, dash=() if chosen else (5, 4))
            self.canvas.create_text(x0+5, y0+5, text=name, fill=color,
                                    font=("TkDefaultFont", 10, "bold" if chosen else "normal"), anchor="nw")
            if chosen:
                d=7
                self.canvas.create_rectangle(x1-d, y1-d, x1+d, y1+d, fill="#ffdc6a", outline="black")
                self.status.configure(text=f"{self.room} / {name}: x={x:.1f} y={y:.1f} w={w:.1f} h={h:.1f} (image-space) | preview scale={self.art_scale():.2f} | Ctrl+S Save")

    def press(self, event):
        if not self.selected:
            return
        x, y = self.canvas_point(event)
        self.start = (x, y)
        self.original = self.rooms[self.room][self.selected][:]
        rx, ry, rw, rh = self.original
        tolerance_x = 12 / (self.factor_x * self.art_scale())
        tolerance_y = 12 / (self.factor_y * self.art_scale())
        if abs(x-(rx+rw)) <= tolerance_x and abs(y-(ry+rh)) <= tolerance_y:
            self.drag_mode = "resize"
        elif rx <= x <= rx+rw and ry <= y <= ry+rh:
            self.drag_mode = "move"
        else:
            self.drag_mode = "draw"
        self.motion(event)

    def motion(self, event):
        if not self.drag_mode or not self.selected:
            return
        x, y = self.canvas_point(event)
        x0, y0 = self.start
        rx, ry, rw, rh = self.original
        if self.drag_mode == "move":
            self.rooms[self.room][self.selected] = [clamp(rx+x-x0, 0, SIZE-rw),
                                                   clamp(ry+y-y0, 0, SIZE-rh), rw, rh]
        elif self.drag_mode == "resize":
            self.rooms[self.room][self.selected] = [rx, ry, max(5, min(SIZE-rx, x-rx)),
                                                   max(5, min(SIZE-ry, y-ry))]
        else:
            lx, ly = min(x,x0), min(y,y0)
            self.rooms[self.room][self.selected] = [lx, ly, max(5, abs(x-x0)), max(5, abs(y-y0))]
        self.dirty=True
        self.redraw()

    def release(self, _event):
        self.drag_mode = None

    def rightclick(self, event):
        if self.selected:
            x,y = self.canvas_point(event)
            rect = self.rooms[self.room][self.selected]
            rect[0] = clamp(x - rect[2]/2, 0, SIZE-rect[2])
            rect[1] = clamp(y - rect[3]/2, 0, SIZE-rect[3])
            self.dirty=True
            self.redraw()

    def cancel_drag(self):
        if self.drag_mode and self.original and self.selected:
            self.rooms[self.room][self.selected] = self.original
            self.drag_mode=None
            self.redraw()

    def reset_selected(self):
        if self.selected:
            self.rooms[self.room][self.selected] = DEFAULTS[self.room][self.selected][:]
            self.dirty=True
            self.redraw()

    def save(self):
        result = {"schema":"lantern-house.hotspots.v1", "coordinateSpace":SIZE,
                  "rooms": {room: {name: dict(zip(("x","y","w","h"),
                                      [round(val,2) for val in rect]))
                                  for name, rect in items.items()}
                            for room, items in self.rooms.items()}}
        self.output.parent.mkdir(parents=True, exist_ok=True)
        self.output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
        self.dirty=False
        self.status.configure(text=f"Saved {self.output}")

    def close(self):
        if self.dirty and not messagebox.askyesno("Unsaved changes", "Quit without saving changes?"):
            return
        self.root.destroy()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assets", type=Path, default=Path("assets"), help="Directory with kitchen.png, livingroom.png, attic.png")
    parser.add_argument("--output", type=Path, default=Path("room-hotspots.json"), help="JSON output (loads existing values too)")
    parser.add_argument("--scale", type=float, default=0.67,
                        help="Kitchen artwork fraction within the board (default: 0.67); other rooms use 1.0")
    parser.add_argument("--board-width", type=int, default=None,
                        help="Browser board width in CSS pixels (supply with --board-height)")
    parser.add_argument("--board-height", type=int, default=None,
                        help="Browser board height in CSS pixels (supply with --board-width)")
    args = parser.parse_args()
    if not math.isfinite(args.scale) or not (0.1 <= args.scale <= 1.0):
        parser.error("--scale must be between 0.1 and 1.0")
    if (args.board_width is None) != (args.board_height is None):
        parser.error("--board-width and --board-height must be supplied together")
    if args.board_width is not None and not (100 <= args.board_width <= 3000 and 100 <= args.board_height <= 3000):
        parser.error("board dimensions must be between 100 and 3000 pixels")
    Editor(args.assets.expanduser(), args.output.expanduser(), args.scale,
           args.board_width, args.board_height).root.mainloop()

if __name__ == "__main__":
    main()
/* Lantern House soundboard. Purely generated, original sound effects.
 * Replace one cue with a cleared/owned audio file by setting sources[name]
 * to its relative URL. Every caller gets a real HTMLAudioElement, preserving
 * .play(), .pause(), .volume, .loop and 'ended' events.
 * A deterministic built-in WAV is used when a source isn't configured.
 */
(() => {
  "use strict";
  const sources = Object.create(null); // e.g. sources.gold = "audio/gold.ogg";
  const presets = {
    test: [700, 0.75, "chime"], step: [140, 0.14, "thud"],
    percept: [970, 0.12, "chime"],
    "passage-revealed": [135, 1.2, "creak"],
    gold: [784, 0.24, "chime"], dead: [165, 0.9, "fall"],
    fall: [260, 0.45, "fall"], bump: [110, 0.13, "thud"],
    start: [392, 0.64, "chime"], willhelm: [520, 0.72, "fall"],
    "warble-C": [880, 0.45, "chime"], fart: [93, 0.24, "thud"],
    taunt1: [230, 0.58, "wobble"], taunt2: [180, 0.48, "wobble"],
    miss: [260, 0.24, "fall"], miss1: [330, 0.24, "fall"],
    roar: [90, 0.75, "wobble"], map: [659, 0.78, "chime"],
    exit: [523, 1.1, "chime"], flies: [115, 1, "buzz"],
    bow: [250, 0.36, "rise"], arrow: [520, 0.14, "fall"]
  };
  const cache = new Map();
  const rate = 11025;
  function generatedWav(name) {
    if (cache.has(name)) return cache.get(name);
    const [freq, length, shape] = presets[name] || [440, 0.18, "chime"];
    const count = Math.round(rate * length);
    const data = new ArrayBuffer(44 + count * 2);
    const view = new DataView(data);
    function letters(at, value) {
      for (let i = 0; i < value.length; i++) view.setUint8(at + i, value.charCodeAt(i));
    }
    letters(0, "RIFF"); view.setUint32(4, 36 + count * 2, true);
    letters(8, "WAVE"); letters(12, "fmt ");
    view.setUint32(16, 16, true); view.setUint16(20, 1, true);
    view.setUint16(22, 1, true); view.setUint32(24, rate, true);
    view.setUint32(28, rate * 2, true); view.setUint16(32, 2, true);
    view.setUint16(34, 16, true); letters(36, "data");
    view.setUint32(40, count * 2, true);
    let noiseSeed = 7;
    for (let i = 0; i < count; i++) {
      const t = i / rate, progress = i / count;
      noiseSeed = (Math.imul(noiseSeed, 1664525) + 1013904223) >>> 0;
      const noise = (noiseSeed / 2147483648) - 1;
      const hz = shape === "fall" ? freq * (1.4 - progress * .9)
        : shape === "rise" ? freq * (.5 + progress * 1.2)
        : shape === "wobble" ? freq * (1 + .12 * Math.sin(26 * t)) : freq;
      // A slow wooden hinge groan: stick-slip friction, wavering harmonics,
      // and a short woody thunk as the passage finally gives way.
      const creep = shape === "creak"
        ? (freq * (0.68 + 0.31 * progress
          + 0.16 * Math.sin(2 * Math.PI * (2.1 * t + 0.9 * t * t))
          + 0.045 * Math.sin(2 * Math.PI * 13 * t))) : hz;
      const sine = Math.sin(2 * Math.PI * creep * t);
      const envelope = shape === "creak"
        ? Math.pow(Math.sin(Math.PI * progress), .55) * (0.75 + 0.25 * Math.sin(24 * t) ** 2)
        : shape === "buzz" ? .55 : shape === "thud"
        ? Math.pow(1 - progress, 5) : Math.pow(1 - progress, 2);
      const attack = Math.min(1, t * 110);
      const sample = (shape === "creak"
        ? (sine * .28 + Math.sin(2 * Math.PI * 2.4 * creep * t) * .14
          + noise * (.09 + .15 * Math.sin(31 * t) ** 2)
          + (progress > .89 ? noise * .2 * (1 - progress) / .11 : 0))
        : shape === "thud" ? sine * .45 + noise * .32
        : shape === "buzz" ? sine * .16 + noise * .12
        : shape === "wobble" ? sine * .58 + noise * .16
        : sine * .55 + .12 * Math.sin(2 * Math.PI * hz * 1.5 * t));
      view.setInt16(44 + 2 * i, Math.round(Math.max(-1, Math.min(1, sample * envelope * attack)) * 32767), true);
    }
    const bytes = new Uint8Array(data);
    let binary = "";
    for (let i = 0; i < bytes.length; i += 8192) {
      binary += String.fromCharCode(...bytes.subarray(i, i + 8192));
    }
    const url = "data:audio/wav;base64," + btoa(binary);
    cache.set(name, url);
    return url;
  }
  window.LanternSoundboard = Object.freeze({
    sources,
    cue(name) { return new Audio(sources[name] || generatedWav(name)); },
    names: Object.freeze(Object.keys(presets))
  });
})();

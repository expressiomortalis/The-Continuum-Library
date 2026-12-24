// ============ SOUND FOR THE WHOLE WEB ============
// All of it is made by the browser while it plays (Web Audio): no music files, no licences.
// Soft chords underneath, and a small bell for events as they appear.
//
// makeWebSound() gives back { play, pause, stop, bell, mute, muted }.

function makeWebSound() {
  let ctx = null;                        // starts with the first click on play (browsers want that)
  let out, echo, pads, filter;
  let muted = false;
  let playing = false;
  let chordTimer = 0, chordIndex = 0, chords = [];
  let bellTimes = [];

  // Note numbers as on a piano: 62 is the D in the middle, 12 is one octave
  const pitch = (note) => 440 * Math.pow(2, (note - 69) / 12);
  // The bells use only these five notes, which fit with every chord below
  const SCALE = [62, 65, 67, 69, 72];                      // D F G A C
  // The timelapse: from dark and low to open and bright
  const FILM = [[38, 50, 57, 65], [34, 53, 58, 65], [41, 53, 60, 69], [36, 55, 60, 64], [38, 57, 62, 65],
                [34, 58, 62, 65], [41, 57, 60, 69], [36, 60, 64, 67], [41, 60, 65, 72]];
  const PATH = [[41, 53, 60, 69], [38, 57, 60, 65], [34, 58, 62, 65], [36, 60, 64, 67]];

  function setUp() {
    ctx = new (window.AudioContext || window.webkitAudioContext)();
    out = ctx.createGain();
    out.gain.value = 0;
    const even = ctx.createDynamicsCompressor();           // keeps many bells at once from getting too loud
    even.threshold.value = -18;
    even.ratio.value = 4;
    out.connect(even).connect(ctx.destination);

    // the echo of a large hall: noise that dies away in four seconds
    const length = ctx.sampleRate * 4, room = ctx.createBuffer(2, length, ctx.sampleRate);
    for (let side = 0; side < 2; side++) {
      const data = room.getChannelData(side);
      let last = 0;
      for (let i = 0; i < length; i++) {
        last += ((Math.random() * 2 - 1) - last) * 0.35;   // softer than plain noise
        data[i] = last * Math.pow(1 - i / length, 3.2);
      }
    }
    echo = ctx.createConvolver();
    echo.buffer = room;
    const wet = ctx.createGain();
    wet.gain.value = 0.9;
    echo.connect(wet).connect(out);

    filter = ctx.createBiquadFilter();                     // opens slowly: dark at first, brighter later
    filter.type = "lowpass";
    filter.frequency.value = 350;
    filter.Q.value = 0.3;
    pads = ctx.createGain();
    pads.gain.value = 0.5;
    filter.connect(pads);
    pads.connect(out);
    pads.connect(echo);
  }

  // One chord: fades in, stays, fades out under the next one
  function chord(notes, seconds) {
    const now = ctx.currentTime, end = now + seconds + 3.5;
    notes.forEach((note, i) => {
      for (const [shape, detune, loud] of [["triangle", -4, 0.1], ["sawtooth", 5, 0.035]]) {
        const tone = ctx.createOscillator(), level = ctx.createGain();
        tone.type = shape;
        tone.frequency.value = pitch(note);
        tone.detune.value = detune + i;
        level.gain.setValueAtTime(0, now);
        level.gain.linearRampToValueAtTime(loud * (i === 0 ? 1.5 : 1), now + 2.6);
        level.gain.setValueAtTime(loud * (i === 0 ? 1.5 : 1), now + seconds);
        level.gain.linearRampToValueAtTime(0, end);
        tone.connect(level).connect(filter);
        tone.start(now);
        tone.stop(end + 0.1);
      }
    });
  }
  function nextChord(seconds) {
    if (!playing) return;
    chord(chords[Math.min(chordIndex, chords.length - 1)], seconds);
    filter.frequency.linearRampToValueAtTime(350 + (1500 * chordIndex) / chords.length, ctx.currentTime + seconds);
    chordIndex = chords === PATH ? (chordIndex + 1) % PATH.length : chordIndex + 1;
    chordTimer = setTimeout(() => nextChord(seconds), seconds * 1000);
  }

  return {
    // kind: "film" or "path". from: how far along we start (0 = the beginning, 1 = the end)
    play(kind, from = 0, filmSeconds = 50) {
      if (!ctx) setUp();
      ctx.resume();
      playing = true;
      chords = kind === "film" ? FILM : PATH;
      chordIndex = kind === "film" ? Math.min(FILM.length - 1, Math.floor(from * FILM.length)) : 0;
      clearTimeout(chordTimer);
      filter.frequency.cancelScheduledValues(ctx.currentTime);
      filter.frequency.setValueAtTime(kind === "film" ? 350 + 1500 * from : 900, ctx.currentTime);
      nextChord(kind === "film" ? filmSeconds / FILM.length : 5);
      out.gain.cancelScheduledValues(ctx.currentTime);
      out.gain.setTargetAtTime(muted ? 0 : 0.8, ctx.currentTime, 0.25);
    },
    // quickly quiet (pause), or slowly, letting the last chord ring (the end)
    pause(slowly = false) {
      if (!ctx || !playing) return;
      playing = false;
      clearTimeout(chordTimer);
      out.gain.cancelScheduledValues(ctx.currentTime);
      out.gain.setTargetAtTime(0, ctx.currentTime + (slowly ? 2 : 0), slowly ? 1.6 : 0.12);
      setTimeout(() => { if (!playing) ctx.suspend(); }, slowly ? 9000 : 900);
    },
    // place: -1 (left) to 1 (right). high: which note. strong: 0 to 1.
    bell(place, high, strong) {
      if (!ctx || !playing || muted) return;
      const now = ctx.currentTime;
      bellTimes = bellTimes.filter((t) => t > now - 1);
      if (bellTimes.length >= 7 || (bellTimes.length && now - bellTimes.at(-1) < 0.07)) return;   // never a clatter
      bellTimes.push(now);
      const note = SCALE[((high % 5) + 5) % 5] + 12 * Math.floor(high / 5);
      const side = ctx.createStereoPanner ? ctx.createStereoPanner() : ctx.createGain();
      if (side.pan) side.pan.value = Math.max(-0.8, Math.min(0.8, place));
      side.connect(out);
      side.connect(echo);
      const loud = 0.05 + 0.09 * strong, long = 1.4 + strong * 1.6;
      for (const [times, part, fade] of [[1, 1, 1], [2.004, 0.35, 0.6], [3.01, 0.12, 0.35]]) {
        const tone = ctx.createOscillator(), level = ctx.createGain();
        tone.frequency.value = pitch(note) * times;
        level.gain.setValueAtTime(0, now);
        level.gain.linearRampToValueAtTime(loud * part, now + 0.008);
        level.gain.exponentialRampToValueAtTime(0.0001, now + long * fade);
        tone.connect(level).connect(side);
        tone.start(now);
        tone.stop(now + long * fade + 0.05);
      }
    },
    mute(on) {
      muted = on;
      if (!ctx) return;
      out.gain.cancelScheduledValues(ctx.currentTime);
      out.gain.setTargetAtTime(muted || !playing ? 0 : 0.8, ctx.currentTime, 0.08);
    },
    get muted() { return muted; },
    get context() { return ctx; },
    get output() { return out; },
  };
}

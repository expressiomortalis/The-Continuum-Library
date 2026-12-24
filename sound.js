// ============ SOUND FOR THE WHOLE WEB ============
// All of it is made by the browser while it plays (Web Audio): no music files, no licences.
// A slow, soft tune underneath, and a small bell for events as they appear.
//
// makeWebSound() gives back { play, pause, bell, mute, muted, onKey, release }.

function makeWebSound() {
  let ctx = null;                        // starts with the first click on play (browsers want that)
  let out, echo, pads, filter;
  let muted = false;
  let playing = false;
  let chordTimer = 0, chordIndex = 0;
  const CHORD_SECONDS = 7;
  const LOUD = 0.75;
  let bellTimes = [];

  // The play/pause key of the keyboard (or of headphones) reaches a page only if the browser sees a sound file
  // playing, and our tune is not a file. So a silent one, also made here, plays along with it.
  let silence = null, onKey = null, keyAt = -Infinity;
  function showPlaying(on) {
    if (!navigator.mediaSession) return;
    if (!silence) {
      if (!on) return;
      const rate = 8000, bytes = new Uint8Array(44 + rate * 10).fill(128), head = new DataView(bytes.buffer);   // ten seconds
      const word = (at, text) => [...text].forEach((c, i) => { bytes[at + i] = c.charCodeAt(0); });
      word(0, "RIFF"); head.setUint32(4, bytes.length - 8, true); word(8, "WAVEfmt "); head.setUint32(16, 16, true);
      head.setUint16(20, 1, true); head.setUint16(22, 1, true); head.setUint32(24, rate, true); head.setUint32(28, rate, true);
      head.setUint16(32, 1, true); head.setUint16(34, 8, true); word(36, "data"); head.setUint32(40, bytes.length - 44, true);
      silence = new Audio(URL.createObjectURL(new Blob([bytes], { type: "audio/wav" })));
      silence.loop = true;
      navigator.mediaSession.metadata = new MediaMetadata({ title: "The Continuum Library", artist: "Team SYNAPSE" });
      for (const want of ["play", "pause"])
        navigator.mediaSession.setActionHandler(want, () => { keyAt = performance.now(); onKey?.(want); });
    }
    if (on) silence.play().catch(() => {}); else silence.pause();
    navigator.mediaSession.playbackState = on ? "playing" : "paused";
  }

  // Note numbers as on a piano: 60 is the C in the middle, 12 is one octave
  const pitch = (note) => 440 * Math.pow(2, (note - 69) / 12);
  // The bells use only these five notes, which fit with every chord below
  const SCALE = [62, 65, 67, 69, 72];                      // D F G A C
  // Slow, warm chords in F, close together and never low or shrill. They go round and round.
  const CHORDS = [[53, 60, 64, 69], [52, 60, 64, 67], [50, 60, 65, 69], [53, 58, 62, 69],
                  [53, 60, 65, 69], [55, 58, 62, 65], [53, 57, 62, 65], [55, 60, 64, 67]];
  // A few quiet notes over each chord: together they make a slow tune
  const TUNE = [[72, 69], [67, 72], [69, 65], [74, 69], [72, 77], [74, 70], [69, 72], [67, 64]];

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

    filter = ctx.createBiquadFilter();                     // takes away everything sharp
    filter.type = "lowpass";
    filter.frequency.value = 750;
    filter.Q.value = 0;
    pads = ctx.createGain();
    pads.gain.value = 0.55;
    filter.connect(pads);
    pads.connect(out);
    pads.connect(echo);
  }

  // One soft tone. Two pure waves, very slightly apart, so it is warm and not flat.
  function softTone(note, start, rise, stay, fall, loud, to) {
    for (const detune of [-3, 3]) {
      const tone = ctx.createOscillator(), level = ctx.createGain(), end = start + rise + stay + fall;
      tone.type = "sine";
      tone.frequency.value = pitch(note);
      tone.detune.value = detune;
      level.gain.setValueAtTime(0, start);
      level.gain.linearRampToValueAtTime(loud, start + rise);
      level.gain.setValueAtTime(loud, start + rise + stay);
      level.gain.setTargetAtTime(0, start + rise + stay, fall / 4);
      tone.connect(level).connect(to);
      tone.start(start);
      tone.stop(end + 0.5);
    }
  }
  function nextChord() {
    if (!playing) return;
    const now = ctx.currentTime + 0.05, i = chordIndex++ % CHORDS.length;
    CHORDS[i].forEach((note, k) => softTone(note, now + k * 0.12, 2.4, CHORD_SECONDS - 3, 5, k === 0 ? 0.05 : 0.04, filter));
    TUNE[i].forEach((note, k) => softTone(note, now + 1.2 + k * (CHORD_SECONDS / 2), 0.06, 0.05, 3.2, 0.028, pads));
    chordTimer = setTimeout(nextChord, CHORD_SECONDS * 1000);
  }

  return {
    // Starts the tune, or takes it up again where it was. It is the same for the timelapse and for a path,
    // and it plays on when the visitor goes to another tab.
    play() {
      if (!ctx) setUp();
      ctx.resume();
      playing = true;
      showPlaying(true);
      clearTimeout(chordTimer);
      nextChord();
      out.gain.cancelScheduledValues(ctx.currentTime);
      out.gain.setTargetAtTime(muted ? 0 : LOUD, ctx.currentTime, 0.6);
    },
    // quickly quiet (pause), or slowly, letting the last chord ring (the end)
    pause(slowly = false) {
      if (!ctx || !playing) return;
      playing = false;
      showPlaying(false);
      clearTimeout(chordTimer);
      out.gain.cancelScheduledValues(ctx.currentTime);
      out.gain.setTargetAtTime(0, ctx.currentTime + (slowly ? 2 : 0), slowly ? 1.6 : 0.2);
      setTimeout(() => { if (!playing) ctx.suspend(); }, slowly ? 9000 : 900);
    },
    // place: -1 (left) to 1 (right). high: which note. strong: 0 to 1.
    bell(place, high, strong) {
      if (!ctx || !playing || muted || document.hidden) return;
      const now = ctx.currentTime;
      bellTimes = bellTimes.filter((t) => t > now - 1);
      if (bellTimes.length >= 4 || (bellTimes.length && now - bellTimes.at(-1) < 0.14)) return;   // never a clatter
      bellTimes.push(now);
      const step = Math.max(0, Math.min(9, high));                         // two octaves, nothing higher
      const note = SCALE[step % 5] + 12 * Math.floor(step / 5);
      const side = ctx.createStereoPanner ? ctx.createStereoPanner() : ctx.createGain();
      if (side.pan) side.pan.value = Math.max(-0.6, Math.min(0.6, place));
      side.connect(out);
      side.connect(echo);
      const loud = 0.02 + 0.03 * strong, long = 1.8 + strong * 1.2;
      for (const [times, part, fade] of [[1, 1, 1], [2, 0.16, 0.5]]) {
        const tone = ctx.createOscillator(), level = ctx.createGain();
        tone.frequency.value = pitch(note) * times;
        level.gain.setValueAtTime(0, now);
        level.gain.linearRampToValueAtTime(loud * part, now + 0.03);       // a soft touch, not a strike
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
      out.gain.setTargetAtTime(muted || !playing ? 0 : LOUD, ctx.currentTime, 0.08);
    },
    get muted() { return muted; },
    // onKey: what to do when the play/pause key is pressed (it is called with "play" or "pause")
    set onKey(action) { onKey = action; },
    get keyAt() { return keyAt; },                         // when the key last came in this way
    // the whole web is closed: the key belongs to the video again
    release() {
      if (!silence) return;
      URL.revokeObjectURL(silence.src);
      silence.removeAttribute("src");
      silence.load();
      silence = null;
      for (const want of ["play", "pause"]) navigator.mediaSession.setActionHandler(want, null);
      navigator.mediaSession.metadata = null;
      navigator.mediaSession.playbackState = "none";
    },
    get context() { return ctx; },
    get output() { return out; },
  };
}

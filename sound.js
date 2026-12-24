// ============ SOUND FOR THE WHOLE WEB ============
// All of it is made by the browser while it plays (Web Audio): no music files, no licences.
// A slow, soft tune underneath, and a small bell for events as they appear.
//
// makeWebSound() gives back { prepare, play, pause, bell, mute, muted, onKey, release }.

function makeWebSound() {
  let ctx = null;                        // starts with the first click on play (browsers want that)
  let out;
  let muted = false;
  let playing = false;
  const LOUD = 0.8;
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
  const RATE = 24000;                                      // plenty for a tune with nothing shrill in it
  const TURN = 8;                                          // seconds
  // Two notes that lie close together beat against each other, and that is heard as a buzz. So the notes that
  // sound at the same time are always far apart, and there are no half steps anywhere (only F G A C D).
  // A new low note comes every 8 seconds, and a new pair above it halfway: so there is never a gap.
  const LOW = [53, 50, 48, 53, 50, 55, 48, 50];
  const PAIRS = [[65, 69], [62, 67], [67, 72], [65, 72], [62, 69], [62, 67], [65, 69], [69, 74]];
  // A quiet note or two high over each pair: together they make a slow tune
  const TUNE = [[81, 77], [79], [84, 79], [77], [81], [79], [84, 81], [77]];
  const BELLS = [72, 77, 81, 84, 89];                      // C F A C F: they fit over every chord

  // The echo of a large hall: soft noise that dies away
  function hall(ctx) {
    const length = ctx.sampleRate * 3, room = ctx.createBuffer(2, length, ctx.sampleRate);
    let seed = 7;                                          // chance, but the same for everybody
    const chance = () => { seed = (seed * 16807) % 2147483647; return (seed / 2147483647) * 2 - 1; };
    for (let side = 0; side < 2; side++) {
      const data = room.getChannelData(side);
      let a = 0, b = 0;
      for (let i = 0; i < length; i++) {
        a += (chance() - a) * 0.2;          // twice softened: no hiss in it
        b += (a - b) * 0.2;
        data[i] = b * Math.pow(1 - i / length, 3) * Math.min(1, i / (ctx.sampleRate * 0.02));
      }
    }
    const echo = ctx.createConvolver();
    echo.buffer = room;
    return echo;
  }

  // One soft tone: a pure wave that swells and dies away
  function tone(ctx, to, hertz, start, rise, stay, fall, loud) {
    const wave = ctx.createOscillator(), level = ctx.createGain();
    wave.frequency.value = hertz;
    level.gain.setValueAtTime(0, start);
    const swell = new Float32Array(32).map((_, i) => loud * (0.5 - 0.5 * Math.cos((Math.PI * i) / 31)));   // no corners
    level.gain.setValueCurveAtTime(swell, start, rise);
    level.gain.setValueCurveAtTime(swell.slice().reverse(), start + rise + stay, fall);
    wave.connect(level).connect(to);
    wave.start(start);
    wave.stop(start + rise + stay + fall + 0.02);
  }

  // Makes a piece of sound once, in advance. Playing it later costs almost nothing, so a busy screen can't make it crackle.
  async function make(seconds, wet, write) {
    const ctx = new OfflineAudioContext(2, Math.ceil(seconds * RATE), RATE);
    const sum = ctx.createGain(), room = ctx.createGain();
    room.gain.value = wet;
    sum.connect(ctx.destination);
    sum.connect(hall(ctx)).connect(room).connect(ctx.destination);
    write(ctx, sum);
    return ctx.startRendering();
  }

  // The whole tune goes round and round: what still rings at its end is laid over its beginning.
  async function makeTune() {
    const round = LOW.length * TURN, ring = 10;
    const long = await make(round + ring, 0.15, (ctx, to) => LOW.forEach((low, i) => {
      const at = i * TURN;
      tone(ctx, to, pitch(low), at, 2.4, 3, 2.6, 0.075);
      PAIRS[i].forEach((note, k) => tone(ctx, to, pitch(note), at + TURN / 2 + k * 0.3, 2.4, 2.6, 2.6, k ? 0.034 : 0.042));
      TUNE[i].forEach((note, k) => tone(ctx, to, pitch(note), at + TURN / 2 + 1.8 + k * 2.6, 0.5, 0, 3.2, 0.013));
    }));
    const tune = new AudioBuffer({ numberOfChannels: 2, length: round * RATE, sampleRate: RATE });
    for (let side = 0; side < 2; side++) {
      const from = long.getChannelData(side), data = tune.getChannelData(side);
      data.set(from.subarray(0, data.length));
      for (let i = 0; i < from.length - data.length; i++) data[i] += from[data.length + i];
    }
    return tune;
  }

  let tune = null, bells = [], making = null;
  const prepare = () => making ??= Promise.all([
    makeTune(),
    ...BELLS.map((note) => make(4.5, 0.35, (ctx, to) => {
      tone(ctx, to, pitch(note), 0, 0.04, 0, 1.9, 0.05);                  // a soft touch, not a strike
      tone(ctx, to, pitch(note) * 2, 0, 0.03, 0, 0.7, 0.005);
    })),
  ]).then((all) => { [tune, ...bells] = all; });

  function setUp() {
    // "playback": the browser may take its time, so nothing is ever cut off
    ctx = new (window.AudioContext || window.webkitAudioContext)({ latencyHint: "playback" });
    out = ctx.createGain();
    out.gain.value = 0;
    out.connect(ctx.destination);
    prepare().then(() => {
      const player = ctx.createBufferSource();
      player.buffer = tune;
      player.loop = true;
      player.connect(out);
      player.start();
    });
  }

  return {
    prepare,                                               // makes the tune ahead of time, so that play starts at once
    // Starts the tune, or takes it up again where it was. It is the same for the timelapse and for a path,
    // and it plays on when the visitor goes to another tab.
    play() {
      if (!ctx) setUp();
      ctx.resume();
      playing = true;
      showPlaying(true);
      out.gain.cancelScheduledValues(ctx.currentTime);
      out.gain.setTargetAtTime(muted ? 0 : LOUD, ctx.currentTime, 0.6);
    },
    // quickly quiet (pause), or slowly, letting the last chord ring (the end)
    pause(slowly = false) {
      if (!ctx || !playing) return;
      playing = false;
      showPlaying(false);
      out.gain.cancelScheduledValues(ctx.currentTime);
      out.gain.setTargetAtTime(0, ctx.currentTime + (slowly ? 2 : 0), slowly ? 1.6 : 0.2);
      setTimeout(() => { if (!playing) ctx.suspend(); }, slowly ? 9000 : 900);
    },
    // place: -1 (left) to 1 (right). high: which note, 0 to 9. strong: 0 to 1.
    bell(place, high, strong) {
      if (!ctx || !playing || muted || !bells.length || document.hidden) return;
      const now = ctx.currentTime;
      bellTimes = bellTimes.filter((t) => t > now - 1);
      if (bellTimes.length >= 3 || (bellTimes.length && now - bellTimes.at(-1) < 0.18)) return;   // never a clatter
      bellTimes.push(now);
      const player = ctx.createBufferSource(), level = ctx.createGain();
      player.buffer = bells[Math.max(0, Math.min(4, Math.floor(high / 2)))];
      level.gain.value = 0.3 + 0.5 * strong;
      player.connect(level);
      if (ctx.createStereoPanner) {
        const side = ctx.createStereoPanner();
        side.pan.value = Math.max(-0.6, Math.min(0.6, place));
        level.connect(side).connect(out);
      } else level.connect(out);
      player.start();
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

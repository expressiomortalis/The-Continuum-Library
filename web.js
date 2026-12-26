// ============ THE WHOLE WEB ============
// Every event as a dot, every link as a line, all on one drawing.
// Time runs upwards: the oldest events are at the bottom, today is at the top.
// The trunk is in the middle, and each branch has its own column. From left to right
// the branches stand in the same order as they leave the trunk, from bottom to top.
//
// index.html calls makeWholeWeb(...) once and gets back { open, close, show, playPause, keyAt }.

function makeWholeWeb({ events, links, branches, trunkColor, openCard, findEvents }) {
  const web = document.getElementById("web");
  const canvas = web.querySelector("canvas");
  const pen = canvas.getContext("2d");
  const $ = (id) => document.getElementById(id);

  const GOLD = "#ffd9a0";
  const FILM_SECONDS = 50;               // how long the timelapse takes
  const calm = window.matchMedia("(prefers-reduced-motion: reduce)");

  // ---------- 1. THE DATA ----------
  // A year as a plain number, so events can be put in order (100 BCE = -100)
  function yearNumber(e) {
    const n = parseFloat(String(e.year).replace(/,/g, ""));
    if (e.scale.startsWith("Million")) return 2000 - n * 1e6;
    if (e.scale.startsWith("Thousand")) return 2000 - n * 1e3;
    return e.scale === "BCE" ? -n : n;
  }
  const dots = events.map((e) => ({ id: e.id, title: e.title, branch: e.branch, when: e.when,
                                    year: yearNumber(e), back: [], ahead: [] }));
  const dotById = new Map(dots.map((d) => [d.id, d]));
  const lines = links.map((l) => ({ from: dotById.get(l.from), to: dotById.get(l.to), why: l.why, broad: !!l.broad }))
                     .filter((l) => l.from && l.to);
  for (const line of lines) { line.from.ahead.push(line); line.to.back.push(line); }

  // ---------- 2. WHERE EVERYTHING GOES ----------
  // "up" is an event's height: events are spaced by their order, not by their year,
  // because most of them happened in the last 300 years.
  dots.sort((a, b) => a.year - b.year);
  let top = 0;
  for (const dot of dots) {
    top += dot.branch === "Trunk" ? 6 : 1;       // the trunk's early events get more room
    dot.step = top;
  }
  const columns = [];                            // one for each branch
  let W = 0, H = 0;                              // size of the whole drawing

  function layOut() {
    // the same shape as the free part of the screen, always the same area
    const e = edge();
    const shape = Math.max(0.45, Math.min(2.6, (wide - e.left - e.right) / (high - e.top - e.bottom)));
    H = Math.sqrt(4.6e6 / shape);
    W = H * shape;
    const apart = W / 25;                        // 12 branches, the trunk, 12 branches
    columns.length = 0;
    const half = Math.ceil(branches.length / 2);
    branches.forEach((b, i) => {
      const place = i < half ? i - half : i - half + 1;                    // -12 ... -1, trunk, 1 ... 12
      columns.push({ name: b.name, color: b.color, x: place * apart, joins: dotById.get(b.id) });
    });
    const home = new Map(columns.map((c) => [c.name, c.x]));
    home.set("Trunk", 0);

    let seed = 7;                                // the same "random" numbers every time
    const random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    for (const dot of dots) {
      dot.up = (dot.step / top) * H;
      dot.home = home.get(dot.branch);
      dot.x = dot.home + (random() - 0.5) * apart * (dot.branch === "Trunk" ? 0.6 : 1.1);
      dot.size = 2.6 + Math.sqrt(dot.back.length + dot.ahead.length) * 1.5 + (dot.branch === "Trunk" ? 0.8 : 0);
    }
    // Let the web settle: links pull, columns hold, and dots that are too close push apart
    const CLOSE = 27;
    for (let round = 0; round < 70; round++) {
      const cells = new Map();
      for (const dot of dots) {
        const key = Math.floor(dot.x / CLOSE) + "," + Math.floor(dot.up / CLOSE);
        if (!cells.has(key)) cells.set(key, []);
        cells.get(key).push(dot);
      }
      for (const dot of dots) {
        let pull = (dot.home - dot.x) * 0.035;
        const near = dot.back.length + dot.ahead.length;
        if (near) {
          let sum = 0;
          for (const l of dot.back) sum += l.from.x;
          for (const l of dot.ahead) sum += l.to.x;
          pull += (sum / near - dot.x) * 0.025;
        }
        const cx = Math.floor(dot.x / CLOSE), cy = Math.floor(dot.up / CLOSE);
        for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++)
          for (const other of cells.get(cx + i + "," + (cy + j)) || []) {
            if (other === dot) continue;
            const dx = dot.x - other.x, gap = Math.hypot(dx, dot.up - other.up);
            if (gap < CLOSE) pull += (dx >= 0 ? 1 : -1) * (CLOSE - gap) * 0.12;
          }
        dot.move = Math.max(-12, Math.min(12, pull));
      }
      for (const dot of dots) dot.x += dot.move;
    }
    for (const dot of dots) {                    // but nobody strays far from home, least of all on the trunk
      const far = apart * (dot.branch === "Trunk" ? 0.35 : 1.5);
      dot.x = dot.home + far * Math.tanh((dot.x - dot.home) / far);
    }
    dots[0].x /= 3;                              // the very first event stands right beside the trunk
    for (const c of columns) {
      const own = dots.filter((d) => d.branch === c.name);
      c.low = Math.min(own[0].up, c.joins.up);
      c.high = own.at(-1).up;
    }
  }

  // ---------- 3. THE CAMERA ----------
  const cam = { x: 0, up: 0, zoom: 1 };          // the point in the middle of the screen
  let wide = 0, high = 0, fitZoom = 1;
  const edge = () => (wide < 700 ? { left: 46, right: 62, top: 156, bottom: 104 } : { left: 84, right: 96, top: 150, bottom: 104 });
  const toX = (x) => (x - cam.x) * cam.zoom + wide / 2;
  const toY = (up) => (cam.up - up) * cam.zoom + high / 2;

  function fitView() {                           // where the camera shows everything
    const e = edge();
    const zoom = Math.min((wide - e.left - e.right) / W, (high - e.top - e.bottom) / H);
    return { zoom, x: -((e.left - e.right) / 2) / zoom, up: H / 2 - ((e.bottom - e.top) / 2) / zoom };
  }
  const CLOSEST = 14;                            // the most it zooms in: 14 times as big as "See all"
  // How far the camera may go: until an edge of the web reaches the edge of the free part of the screen
  function limits() {
    const e = edge(), z = cam.zoom, half = wide / 2;
    const l = { left: -W / 2 + (half - e.left) / z, right: W / 2 - (half - e.right - beside()) / z,
                low: (high / 2 - e.bottom) / z, high: H - (high / 2 - Math.max(e.top, under())) / z };
    if (l.left > l.right) l.left = l.right = (l.left + l.right) / 2;       // all of it fits: keep it in the middle
    if (l.low > l.high) l.low = l.high = (l.low + l.high) / 2;
    return l;
  }
  function keepInside() {
    const least = wide < 700 && !panel.hidden ? 0.4 : 1;                   // on phones the panel leaves little room
    cam.zoom = Math.max(fitZoom * least, Math.min(fitZoom * CLOSEST, cam.zoom));
    const l = limits();
    cam.x = Math.max(l.left, Math.min(l.right, cam.x));
    cam.up = Math.max(l.low, Math.min(l.high, cam.up));
  }
  // Move the camera by this many pixels. "Find a path" may have gone past the limits:
  // then it can come back, but not go further out.
  function moveBy(dx, dy) {
    flight = null;
    const l = limits();
    cam.x = Math.max(Math.min(l.left, cam.x), Math.min(Math.max(l.right, cam.x), cam.x + dx / cam.zoom));
    cam.up = Math.max(Math.min(l.low, cam.up), Math.min(Math.max(l.high, cam.up), cam.up - dy / cam.zoom));
    draw();
  }
  let flight = null;                             // a camera move that is under way
  function flyTo(goal, time = 800) {
    if (calm.matches || time === 0) { Object.assign(cam, goal); flight = null; draw(); return; }
    flight = { from: { ...cam }, goal, start: performance.now(), time };
    draw();
  }
  function zoomAt(px, py, factor) {              // the point under the mouse stays where it is
    flight = null;
    const x = (px - wide / 2) / cam.zoom + cam.x, up = cam.up - (py - high / 2) / cam.zoom;
    cam.zoom *= factor;
    keepInside();
    cam.x = x - (px - wide / 2) / cam.zoom;
    cam.up = up + (py - high / 2) / cam.zoom;
    keepInside();
    draw();
  }

  // ---------- 4. DRAWING ----------
  let now = Infinity;                            // the timelapse has come this far up
  let allShown = false;                          // "See all" during the timelapse: everything shows, and now waits for play
  const shownTo = () => (allShown ? Infinity : now);
  let playing = false, lastFrame = 0;
  let hovered = null;                            // the dot under the mouse
  let path = null;                               // { dots: Set, lines: Set } found by "Find a path"
  let waiting = false;
  function draw() { if (!waiting && web.open) { waiting = true; requestAnimationFrame(frame); } }

  function frame(time) {
    waiting = false;
    if (!web.open) return;
    if (document.hidden) { lastFrame = 0; return; }        // in another tab the picture waits (the tune plays on)
    if (flight) {
      const t = Math.min(1, (time - flight.start) / flight.time), ease = 1 - Math.pow(1 - t, 3);
      cam.zoom = flight.from.zoom * Math.pow(flight.goal.zoom / flight.from.zoom, ease);
      cam.x = flight.from.x + (flight.goal.x - flight.from.x) * ease;
      cam.up = flight.from.up + (flight.goal.up - flight.from.up) * ease;
      if (t >= 1) flight = null;
    }
    const seconds = lastFrame ? Math.min(100, time - lastFrame) / 1000 : 0;
    if (playing) {
      const before = now;
      now += seconds * (H / FILM_SECONDS);
      ringFor(before, now);
      if (now >= H) { now = Infinity; stopFilm(true); }
      showTime();
    }
    if (path?.playing) walkOn(seconds);
    lastFrame = time;
    paint();
    if (flight || playing || path?.playing) draw();
  }

  // Lines get thicker as you zoom in, but slowly: at the closest they are about twice as thick
  const thick = () => Math.pow(Math.max(1, cam.zoom / fitZoom), 0.32);

  function paint() {
    const ratio = canvas.width / wide;
    pen.setTransform(ratio, 0, 0, ratio, 0, 0);
    pen.clearRect(0, 0, wide, high);
    pen.lineCap = "round";
    const film = shownTo() !== Infinity;
    const limit = film ? now : H;
    const bright = path || (hovered && around(hovered));
    const more = thick();
    paintYears();

    // the trunk and its branches, as faint lines
    pen.strokeStyle = "#5d4a42";
    pen.globalAlpha = bright ? 0.35 : 0.8;
    pen.lineWidth = 2 * more;
    pen.beginPath();
    pen.moveTo(toX(0), high);                    // from the bottom of the screen to the top (or to now)
    pen.lineTo(toX(0), film ? toY(limit) : 0);
    pen.stroke();
    pen.lineWidth = more;
    pen.globalAlpha = bright ? 0.18 : 0.42;
    pen.save();
    if (film) { pen.beginPath(); pen.rect(0, toY(limit), wide, high * 20); pen.clip(); }   // in the timelapse they grow
    for (const c of columns) {
      if (c.joins.up > limit) continue;
      const turn = c.joins.up + Math.min(H * 0.16, (c.high - c.joins.up) * 0.6);    // where it has become a column
      pen.beginPath();
      pen.moveTo(toX(0), toY(c.joins.up));
      pen.bezierCurveTo(toX(c.x * 0.35), toY(c.joins.up + (turn - c.joins.up) * 0.25), toX(c.x), toY(c.joins.up + (turn - c.joins.up) * 0.3), toX(c.x), toY(turn));
      if (limit > turn) pen.lineTo(toX(c.x), toY(Math.min(limit, c.high)));
      pen.stroke();
    }
    pen.restore();

    // the links
    for (const line of lines) {
      if (line.to.up > limit) continue;
      const on = !path?.way && bright?.lines.has(line);
      const fresh = film ? Math.max(0, 1 - (limit - line.to.up) / (H * 0.03)) : 0;   // new links glow for a moment
      const calm = line.broad ? 0.09 : 0.22;      // broad links are fainter than direct ones
      pen.globalAlpha = on ? (line.broad ? 0.55 : 0.95) : bright ? 0.05 : calm + fresh * 0.6;
      pen.strokeStyle = on || fresh > 0.02 ? GOLD : "#8f8fa8";
      pen.lineWidth = on ? Math.min(3, (line.broad ? 1.1 : 1.8) * more) : (line.broad ? 0.6 : 0.8) * more + fresh;
      trace(line);
    }

    if (path?.way) paintWay();

    // the dots
    const least = wide < 700 ? 1.1 : 1.5;
    for (const dot of dots) {
      if (dot.up > limit) break;                 // the dots are in time order
      const x = toX(dot.x), y = toY(dot.up);
      if (x < -20 || x > wide + 20 || y < -20 || y > high + 20) continue;
      const on = path?.way ? path.way.findIndex((s) => s.dot === dot) <= path.at + 0.02 && path.dots.has(dot) : bright?.dots.has(dot);
      const fresh = film ? Math.max(0, 1 - (limit - dot.up) / (H * 0.02)) : 0;
      let size = Math.max(least, dot.size * Math.pow(cam.zoom, 0.7));
      if (on) size = Math.max(size, 4);
      pen.globalAlpha = bright && !on ? 0.16 : 1;
      pen.fillStyle = colorOf.get(dot.branch);
      if (fresh > 0.02) { pen.globalAlpha = fresh * 0.25; pen.beginPath(); pen.arc(x, y, size + 7 * fresh, 0, 7); pen.fill(); pen.globalAlpha = 1; }
      pen.beginPath();
      pen.arc(x, y, size * (1 + fresh * 0.5), 0, 7);
      pen.fill();
      if (dot === hovered || dot === path?.main) { pen.strokeStyle = GOLD; pen.lineWidth = 1.5; pen.beginPath(); pen.arc(x, y, size + 4, 0, 7); pen.stroke(); }
    }
    pen.globalAlpha = 1;
    writeYears();
    paintNames(bright, film, limit);
    paintColumns(limit);
    showZoom();
  }

  // Points along a curve with four control points, like the ones the browser draws
  function curve(a, b, c, d, points = []) {
    for (let i = 0; i <= 40; i++) {
      const t = i / 40, u = 1 - t;
      points.push([0, 1].map((k) => u * u * u * a[k] + 3 * u * u * t * b[k] + 3 * u * t * t * c[k] + t * t * t * d[k]));
    }
    return points;
  }
  // The line from one stop of a path to the next one: along a link, or along the trunk and the branches
  function pointsOf(stop) {
    if (stop.line) {
      const { from, to } = stop.line, rise = to.up - from.up;
      const points = curve([from.x, from.up], [from.x, from.up + rise * 0.45], [to.x, to.up - rise * 0.45], [to.x, to.up]);
      return from === stop.dot ? points : points.reverse();
    }
    const { from, to, column: c, stays } = stop.route;
    if (!c || stays) {
      const x = c ? c.x : 0;
      return [[from.x, from.up], [x, from.up], [x, to.up], [to.x, to.up]];
    }
    const dot = from === c.joins ? to : from, start = c.joins.up, turn = start + Math.min(H * 0.16, (c.high - start) * 0.6);
    const points = [[c.joins.x, start]];
    if (dot.up > turn) {
      curve([0, start], [c.x * 0.35, start + (turn - start) * 0.25], [c.x, start + (turn - start) * 0.3], [c.x, turn], points);
      points.push([c.x, dot.up], [dot.x, dot.up]);
    } else curve([0, start], [dot.x * 0.35, start], [dot.x, start], [dot.x, dot.up], points);
    return from === c.joins ? points : points.reverse();
  }
  function paintWay() {
    pen.strokeStyle = pen.fillStyle = GOLD;
    pen.lineWidth = Math.min(3.5, 2 * thick());
    pen.lineJoin = "round";
    pen.globalAlpha = 0.95;
    path.way.forEach((stop, i) => {
      if (i >= path.at || (!stop.line && !stop.route)) return;
      const points = pointsOf(stop);
      const lengths = points.map((p, k) => (k ? Math.hypot(p[0] - points[k - 1][0], p[1] - points[k - 1][1]) : 0));
      let left = lengths.reduce((a, b) => a + b, 0) * Math.min(1, path.at - i), end = points[0];
      pen.beginPath();
      pen.moveTo(toX(points[0][0]), toY(points[0][1]));
      for (let k = 1; k < points.length && left > 0; k++) {
        const part = Math.min(1, left / (lengths[k] || 1)), [ax, ay] = points[k - 1], [bx, by] = points[k];
        end = [ax + (bx - ax) * part, ay + (by - ay) * part];
        pen.lineTo(toX(end[0]), toY(end[1]));
        left -= lengths[k];
      }
      pen.stroke();
      if (path.at < i + 1) {                     // the light at the front, while it plays
        for (const [size, alpha] of [[14, 0.15], [8, 0.3], [4, 1]]) {
          pen.globalAlpha = alpha;
          pen.beginPath(); pen.arc(toX(end[0]), toY(end[1]), size, 0, 7); pen.fill();
        }
        pen.globalAlpha = 0.95;
      }
    });
  }

  function trace(line) {                         // a soft curve between two dots
    const x1 = toX(line.from.x), y1 = toY(line.from.up), x2 = toX(line.to.x), y2 = toY(line.to.up);
    if (Math.max(x1, x2) < 0 || Math.min(x1, x2) > wide || Math.max(y1, y2) < 0 || Math.min(y1, y2) > high) return;
    pen.beginPath();
    pen.moveTo(x1, y1);
    pen.bezierCurveTo(x1, y1 + (y2 - y1) * 0.45, x2, y2 - (y2 - y1) * 0.45, x2, y2);
    pen.stroke();
  }

  // Year marks on the left side. Rounder years come first; the closer you are, the more years fit between them,
  // down to every 10, 5, 2 or 1 years. Each mark stands at the first event from that year on.
  const YEAR_FONT = "11px system-ui, sans-serif";
  const MARKS = [];
  function mark(year, text, rank, within = Infinity) {      // within: only if something happened in so many years from then
    const dot = dots.find((d) => d.year >= year);
    if (dot && dot.year < year + within) MARKS.push({ dot, text, rank });
  }
  for (const ago of [2e6, 1e5, 1e4]) mark(2000 - ago, (ago === 2e6 ? "2 million" : ago.toLocaleString("en")) + " years ago", 6);
  for (const ago of [1e6, 5e5, 3e5, 2e5, 7e4, 5e4, 4e4, 3e4, 2e4, 15e3, 12e3])
    mark(2000 - ago, (ago === 1e6 ? "1 million" : ago.toLocaleString("en")) + " years ago", 3, ago * 0.25);
  for (let y = -7000; y <= dots.at(-1).year; y++) {
    if (y === 0) continue;                       // there was no year 0
    if (y < 0 ? y % 50 : y < 1000 && y % 10) continue;      // that long ago, single years say little
    const text = y < 0 ? -y + " BCE" : String(y);
    if (y % 500 === 0) mark(y, text, y >= -3000 ? 6 : 4, y >= -3000 ? Infinity : 500);
    else if (y % 100 === 0) mark(y, text, 5, 100);
    else if (y % 50 === 0) mark(y, text, 4, 50);
    else if (y % 10 === 0) mark(y, text, 3, 10);
    else if (y % 5 === 0) mark(y, text, 2, 5);
    else mark(y, text, y % 2 ? 0 : 1, 1);
  }
  mark(1, "1 CE", 6);
  MARKS.sort((a, b) => b.rank - a.rank || a.dot.step - b.dot.step);
  let years = [];                                // the marks on the screen now: [height, text]
  function paintYears() {                        // their lines, behind everything else
    years = [];
    pen.font = YEAR_FONT;
    for (const { dot, text, rank } of MARKS) {
      if (cam.zoom < fitZoom * (rank > 2 ? 1 : rank === 2 ? 1.7 : 3) * 0.999) break;     // from far away, round years only
      const y = toY(dot.up), room = rank > 2 ? 24 : 27;
      if (y < edge().top - 20 || y > high - edge().bottom + 24 || years.some((t) => Math.abs(t[0] - y) < room)) continue;
      years.push([y, text]);
      pen.globalAlpha = rank > 2 ? 0.5 : 0.3;
      pen.strokeStyle = "#22222e";
      pen.lineWidth = 1;
      pen.beginPath(); pen.moveTo(pen.measureText(text).width + 18, y); pen.lineTo(wide, y); pen.stroke();
    }
  }
  function writeYears() {                        // and the years themselves, on top of the lines and dots
    pen.font = YEAR_FONT;
    pen.textAlign = "left";
    pen.textBaseline = "middle";
    pen.lineJoin = "round";
    pen.lineWidth = 5;
    pen.strokeStyle = "#0b0b12";
    pen.fillStyle = "#8a8a9e";
    for (const [y, text] of years) { pen.strokeText(text, 10, y); pen.fillText(text, 10, y); }
  }

  // Names of events: the best-connected ones first, as many as there is room for
  const byLinks = [...dots].sort((a, b) => b.back.length + b.ahead.length - a.back.length - a.ahead.length || a.step - b.step);
  function paintNames(bright, film, limit) {
    if (!panel.hidden) return;                   // finding a path: a name shows only under the mouse
    pen.font = YEAR_FONT;
    const boxes = years.map(([y, text]) => [0, y - 7, pen.measureText(text).width + 14, y + 7]);   // names keep off the years
    pen.font = "12.5px system-ui, sans-serif";
    pen.textBaseline = "middle";
    const write = (dot, strong) => {
      const x = toX(dot.x), y = toY(dot.up);
      if (x < 0 || x > wide || y < edge().top - 34 || y > high - edge().bottom + 28) return;
      const text = dot.title, w = pen.measureText(text).width, size = Math.max(3, dot.size * Math.pow(cam.zoom, 0.7));
      const onLeft = x + size + 6 + w > wide - Math.max(beside() + 60, 60) && x - size - 6 - w > 0;
      const left = onLeft ? x - size - 6 - w : x + size + 6;
      const box = [left - 4, y - 9, left + w + 4, y + 9];
      if (boxes.some((b) => b[0] < box[2] && b[2] > box[0] && b[1] < box[3] && b[3] > box[1])) return;
      boxes.push(box);
      pen.textAlign = "left";
      pen.strokeStyle = strong ? "#0b0b12" : "rgba(11, 11, 18, 0.85)";  // a dark edge, so the name can be read over the lines
      pen.lineWidth = strong ? 8 : 4;
      pen.lineJoin = "round";
      pen.strokeText(text, left, y);
      pen.fillStyle = strong ? "#fff" : "#b9b9c6";
      pen.fillText(text, left, y);
    };
    if (bright) {                                // an event under the mouse: its box says its name, and
      nameLinked(hovered, [...bright.dots].filter((dot) => dot !== hovered && dot.up <= limit));   // these are linked to it
      return;
    }
    if (film && playing) {                       // the big moments, as they happen
      for (const dot of byLinks) {
        if (boxes.length >= years.length + 5 || dot.back.length + dot.ahead.length < 3) break;
        if (dot.up <= limit && dot.up > limit - H * 0.045) write(dot, true);
      }
      return;
    }
    const closeness = cam.zoom / fitZoom;
    if (closeness < 1.7) return;                 // too far away to read names
    const most = Math.min(90, 14 * closeness);
    for (const dot of byLinks) {
      if (boxes.length >= years.length + most) break;
      if (dot.up <= limit) write(dot, false);
    }
  }

  // The names of all the events linked to the one under the mouse. Each name tries the places around its dot
  // until it covers nothing: right, left, above, below, and then further up and down.
  function nameLinked(main, others) {
    const taken = [[label.offsetLeft - 6, label.offsetTop - 6, label.offsetLeft + label.offsetWidth + 6, label.offsetTop + label.offsetHeight + 6]];
    for (const dot of [main, ...others]) { const x = toX(dot.x), y = toY(dot.up), r = 9; taken.push([x - r, y - r, x + r, y + r]); }
    const free = (b) => b[0] > 4 && b[2] < wide - 64 && b[1] > edge().top - 40 && b[3] < high - edge().bottom + 40
                        && !taken.some((t) => t[0] < b[2] && t[2] > b[0] && t[1] < b[3] && t[3] > b[1]);
    for (const dot of others) {
      const x = toX(dot.x), y = toY(dot.up);
      if (x < -10 || x > wide + 10 || y < edge().top - 34 || y > high - edge().bottom + 34) continue;
      const w = pen.measureText(dot.title).width, gap = Math.max(3, dot.size * Math.pow(cam.zoom, 0.7)) + 8;
      const places = [[x + gap, y], [x - gap - w, y], [x - w / 2, y - gap - 6], [x - w / 2, y + gap + 6]];
      for (let k = 1; k <= 4; k++) for (const up of [-1, 1]) places.push([x + gap, y + up * k * 19], [x - gap - w, y + up * k * 19]);
      const boxOf = ([left, middle]) => [left - 4, middle - 9, left + w + 4, middle + 9];
      const [left, middle] = places.find((place) => free(boxOf(place))) || places[0];
      taken.push(boxOf([left, middle]));
      pen.textAlign = "left";
      pen.lineJoin = "round";
      pen.lineWidth = 4;
      pen.strokeStyle = "#0b0b12";
      pen.strokeText(dot.title, left, middle);
      pen.fillStyle = "#fff";
      pen.fillText(dot.title, left, middle);
    }
  }

  // Names of the branches, leaning, at the top of each column (they stay on screen)
  function paintColumns(limit) {
    const e = edge();
    pen.font = `${wide < 700 ? 10 : 12}px system-ui, sans-serif`;
    pen.textAlign = "left";
    pen.textBaseline = "middle";
    pen.fillStyle = "#0b0b12";
    pen.fillRect(0, 0, wide, e.top - 38);
    if (shownTo() === Infinity) {                // the trunk goes on to the top of the screen
      pen.globalAlpha = path || hovered ? 0.35 : 0.8;
      pen.fillStyle = "#5d4a42";
      pen.fillRect(toX(0) - thick(), 0, 2 * thick(), e.top - 38);
      pen.globalAlpha = 1;
    }
    for (const c of [...columns, { name: "Trunk", x: 0, color: trunkColor, joins: dots[0] }]) {
      const x = toX(c.x);
      if (x < 4 || x > wide - 4 || c.joins.up > limit) continue;
      pen.save();
      pen.translate(c.name === "Trunk" ? x + (wide < 700 ? 3 : 9) : x, e.top - 34);
      pen.rotate(-Math.PI / 3.4);
      pen.fillStyle = c.color;
      pen.fillText(c.name, 0, 0);
      pen.restore();
    }
  }
  const colorOf = new Map([["Trunk", trunkColor], ...branches.map((b) => [b.name, b.color])]);

  // ---------- 5. TIMELAPSE ----------
  // It works like a video player: a line along the bottom, and everything else fades out while it plays.
  const playBtn = $("web-play"), slider = $("web-time"), yearBox = $("web-year"), stage = $("web-stage");
  const sound = makeWebSound();                  // sound.js

  // The newest event at this height
  function eventAt(up) {
    let last = dots[0], a = 0, b = dots.length - 1;
    while (a <= b) { const mid = (a + b) >> 1; if (dots[mid].up <= up) { last = dots[mid]; a = mid + 1; } else b = mid - 1; }
    return last;
  }
  function fillLine(range) { range.style.setProperty("--played", (range.value / range.max) * 100 + "%"); }
  function showTime() {
    const at = Math.min(now, H);
    slider.value = Math.round((at / H) * 1000);
    fillLine(slider);
    yearBox.textContent = now === Infinity ? "Today" : eventAt(at).when;
    slider.setAttribute("aria-valuetext", yearBox.textContent);
  }
  function stopFilm(atEnd = false) {
    if (playing) sound.pause(atEnd);
    playing = false;
    playBtn.setAttribute("aria-label", "Play the timelapse");
    playBtn.classList.remove("on");
    wake();
  }
  function playFilm() {
    if (playing) { stopFilm(); draw(); return; }
    if (now === Infinity) { now = 0; flyTo(fitView()); }   // from the start, with everything in view
    hover(null);
    allShown = false;
    playing = true;
    lastFrame = performance.now();
    sound.play();
    playBtn.setAttribute("aria-label", "Pause the timelapse");
    playBtn.classList.add("on");
    wake();
    draw();
  }
  // A bell for each well-connected event that appears. Left and right are where it is on the screen,
  // and each branch has its own note.
  function ringFor(from, to) {
    for (const dot of dots) {
      if (dot.up > to) break;
      const count = dot.back.length + dot.ahead.length;
      if (dot.up <= from || count < (dot.branch === "Trunk" ? 1 : 3)) continue;
      sound.bell(dot.x / (W / 2), Math.round((dot.home / W + 0.5) * 9), Math.min(1, count / 8));
    }
  }
  playBtn.addEventListener("click", playFilm);
  slider.addEventListener("input", () => {
    stopFilm();
    allShown = false;
    now = slider.value >= 1000 ? Infinity : (slider.value / 1000) * H;
    showTime();
    draw();
  });
  // Resting the mouse on the line shows the year there
  const hint = $("web-hint");
  slider.addEventListener("pointermove", (event) => {
    if (event.pointerType !== "mouse") return;
    const box = slider.getBoundingClientRect(), part = Math.max(0, Math.min(1, (event.clientX - box.left) / box.width));
    hint.hidden = false;
    hint.textContent = part > 0.998 ? "Today" : eventAt(part * H).when;
    hint.style.left = Math.max(60, Math.min(wide - 60, event.clientX)) + "px";
  });
  slider.addEventListener("pointerleave", () => { hint.hidden = true; });

  // Coming back from another tab: go on from the same moment
  document.addEventListener("visibilitychange", () => {
    lastFrame = 0;
    if (!document.hidden && (playing || path?.playing)) { waiting = false; draw(); }
  });

  // The controls fade out after a moment without the mouse, only while the timelapse plays
  let restTimer = 0;
  function wake() {
    web.classList.remove("watching");
    clearTimeout(restTimer);
    if (playing) restTimer = setTimeout(() => web.classList.add("watching"), 2500);
  }
  for (const type of ["pointermove", "pointerdown", "keydown"]) web.addEventListener(type, wake, true);

  // A big play or pause sign in the middle for a moment, when it was not the button that was clicked
  const sign = $("web-sign");
  function flash() {
    sign.classList.toggle("on", playing || !!path?.playing);
    sign.animate([{ opacity: 0.9, transform: "translate(-50%, -50%) scale(1)" }, { opacity: 0, transform: "translate(-50%, -50%) scale(1.5)" }], 650);
  }
  // The space bar and the play/pause key: the path if one is being found, otherwise the timelapse.
  // want: "play", "pause", or nothing for the other of the two.
  function playPause(want = "") {
    const on = panel.hidden ? playing : !!path?.playing;
    if (want && (want === "play") === on) return;
    if (panel.hidden) playFilm(); else playWalk();
    flash();
  }
  sound.onKey = playPause;
  // Sound on or off (there is a button on each play line)
  const soundBtns = web.querySelectorAll(".web-sound");
  for (const button of soundBtns) button.addEventListener("click", () => {
    sound.mute(!sound.muted);
    for (const b of soundBtns) { b.classList.toggle("off", sound.muted); b.setAttribute("aria-label", sound.muted ? "Sound on" : "Sound off"); }
  });
  // Full screen
  const fullBtn = $("web-full");
  fullBtn.hidden = !document.fullscreenEnabled;
  function toggleFull() {
    if (document.fullscreenElement) document.exitFullscreen();
    else stage.requestFullscreen?.().catch(() => {});
  }
  fullBtn.addEventListener("click", toggleFull);
  document.addEventListener("fullscreenchange", () => {
    const on = document.fullscreenElement === stage;
    fullBtn.classList.toggle("on", on);
    fullBtn.setAttribute("aria-label", on ? "Leave full screen" : "Full screen");
  });

  // ---------- 6. PATH FINDER ----------
  // The shortest way from one event to another along the links, in any direction.
  // A broad link counts as one and a half steps, so a way along direct links wins when both are about as long.
  // When several are equally good, one that only goes forwards (or only back) in time wins.
  function shortest(from, to, ways) {
    const cost = new Map([[from, 0]]), cameBy = new Map([[from, null]]), done = new Set();
    const waiting = new Map([[0, [from]]]);      // events by their cost, which goes up in halves
    for (let c = 0; waiting.size; c += 0.5) {
      const here = waiting.get(c) || [];
      waiting.delete(c);
      for (const dot of here) {
        if (done.has(dot) || cost.get(dot) !== c) continue;
        done.add(dot);
        if (dot === to) {
          const way = [{ dot: to, line: null }]; // each step holds the link to the next one
          for (let step = cameBy.get(to); step; step = cameBy.get(step.dot)) way.unshift({ dot: step.dot, line: step.line });
          way.cost = c;
          return way;
        }
        const steps = [];
        if (ways !== "back") for (const l of dot.ahead) steps.push([l.to, l]);
        if (ways !== "ahead") for (const l of dot.back) steps.push([l.from, l]);
        for (const [other, line] of steps) {
          const sum = c + (line.broad ? 1.5 : 1);
          if (sum >= (cost.get(other) ?? Infinity)) continue;
          cost.set(other, sum);
          cameBy.set(other, { dot, line });
          if (!waiting.has(sum)) waiting.set(sum, []);
          waiting.get(sum).push(other);
        }
      }
    }
    return null;
  }
  function findWay(from, to) {
    const any = shortest(from, to, "both");
    if (!any) return throughTrunk(from, to);
    for (const ways of ["ahead", "back"]) {
      const straight = shortest(from, to, ways);
      if (straight && straight.cost === any.cost) return straight;
    }
    return any;
  }
  // No chain of links: go down one branch to the trunk, along the trunk, and up the other branch
  function throughTrunk(from, to) {
    const columnOf = (dot) => columns.find((c) => c.name === dot.branch);  // none for the trunk itself
    const stops = [{ dot: from }];
    const go = (next, column) => {
      const last = stops.at(-1);
      if (last.dot === next) return;
      last.route = { from: last.dot, to: next, column };
      stops.push({ dot: next });
    };
    const a = columnOf(from), b = columnOf(to);
    if (a && a === b) { go(to, a); stops[0].route.stays = true; return stops; }   // both on one branch: just follow it
    if (a) go(a.joins, a);
    go(b ? b.joins : to);
    if (b) go(to, b);
    return stops;
  }

  const panel = $("web-path"), pathBtn = $("web-path-open"), answer = $("web-answer");
  const chosen = { from: null, to: null };
  function make(tag, className, text) {
    const el = document.createElement(tag);
    if (className) el.className = className;
    if (text) el.textContent = text;
    return el;
  }
  for (const end of ["from", "to"]) {
    const box = $("web-" + end), list = $("web-" + end + "-list");
    const hide = () => { list.hidden = true; list.replaceChildren(); };
    const choose = (e) => { chosen[end] = dotById.get(e.id); box.value = e.title; hide(); findPath(end); };
    box.addEventListener("input", () => {
      if (chosen[end]) {                         // changed after it was chosen: back to the other event alone
        chosen[end] = null;
        const other = chosen.from || chosen.to;
        stopWalk();
        path = other ? around(other) : null;
        answer.replaceChildren();
        pathPlayer.hidden = true;
        nameButton();
        draw();
      }
      list.replaceChildren();
      const found = findEvents(box.value).slice(0, 7);
      for (const e of found) {
        const li = make("li"), button = make("button", "", e.title);
        button.type = "button";
        button.append(make("small", "", e.branch + " · " + e.year));
        button.addEventListener("click", () => choose(e));
        li.append(button);
        list.append(li);
      }
      if (!found.length && box.value.trim()) list.append(make("li", "none", "No relevant matches found."));
      list.hidden = !box.value.trim();
    });
    box.addEventListener("keydown", (event) => {
      if (event.key === "Enter") { event.preventDefault(); list.querySelector("button")?.click(); }
      if (event.key === "Escape" && !list.hidden) { event.preventDefault(); event.stopPropagation(); hide(); }
    });
    box.addEventListener("focus", () => box.select());
  }

  function findPath(end) {
    answer.replaceChildren();
    stopWalk();
    path = null;
    pathPlayer.hidden = true;
    stopFilm();
    now = Infinity;                              // show all of time
    allShown = false;
    showTime();
    const { from, to } = chosen;
    if (!from || !to || from === to) {           // one event so far: go and look at it
      const dot = chosen[end];
      if (!dot) { draw(); return; }
      if (from === to) answer.append(make("p", "say", "That is the same event twice. Choose two different ones."));
      path = around(dot);
      nameButton();
      lookAt([dot], 6);
      if (from !== to) $(from ? "web-to" : "web-from").focus();
      return;
    }
    const way = findWay(from, to);
    const steps = way.length - 1, count = steps + (steps === 1 ? " step" : " steps");
    const byTrunk = way.some((s) => s.route);
    const forwards = way.every((s, i) => !s.line || s.line.to === way[i + 1].dot);
    const backwards = way.every((s, i) => !s.line || s.line.from === way[i + 1].dot);
    answer.append(make("p", "say", way[0].route?.stays ? "No chain of links joins these two yet, but they are on the same branch."
                                   : byTrunk ? `No chain of links joins these two yet, so this is the way through the trunk, in ${count}.`
                                   : forwards ? `The first led to the second in ${count}.` : backwards ? `The first grew out of the second in ${count}.`
                                   : `Not one straight line of ideas, but connected in ${count}.`));
    const ol = make("ol");
    way.forEach((s, i) => {
      const li = make("li"), button = make("button", "", s.dot.title);
      button.type = "button";
      li.style.setProperty("--dot", colorOf.get(s.dot.branch));
      button.append(make("small", "", s.dot.branch + " · " + s.dot.when));
      button.addEventListener("click", () => openCard(s.dot.id));
      li.append(button);
      if (s.line) {
        const ahead = s.line.to === way[i + 1].dot;
        const why = make("p", "why");
        why.append(make("b", "", ahead ? "led to" : "built on"), " " + s.line.why);
        if (s.line.broad) why.append(" ", make("i", "", "(broad link)"));
        li.append(why);
      }
      if (s.route) {
        const c = s.route.column;
        li.append(make("p", "why", !c ? "Along the trunk" : s.route.stays ? `Along the ${c.name} branch` : s.route.to === c.joins ? `Down the ${c.name} branch, which leaves the trunk here:` : `Up the ${c.name} branch`));
      }
      ol.append(li);
    });
    answer.append(ol);
    answer.scrollTop = 0;
    path = { way, at: steps, playing: false, dots: new Set(way.map((s) => s.dot)), lines: new Set() };
    pathPlayer.hidden = false;
    showWalk();
    nameButton();
    canvas.focus({ preventScroll: true });       // so the space bar plays it
    lookAt([...path.dots]);                      // zoom out until the whole connection is on the screen
  }
  // An event with everything it is directly linked to
  const around = (dot) => ({ dots: new Set([dot, ...dot.back.map((l) => l.from), ...dot.ahead.map((l) => l.to)]), lines: new Set([...dot.back, ...dot.ahead]), main: dot });
  // How much of the screen the open panel takes: at the side on wide screens, at the top on phones
  const beside = () => (!panel.hidden && wide >= 700 ? panel.offsetWidth + 20 : 0);
  const under = () => (!panel.hidden && wide < 700 ? panel.offsetTop + panel.offsetHeight : 0);
  // Move the camera so that all these dots are on the free part of the screen
  function lookAt(some, closest = 5) {
    const xs = some.map((d) => d.x), ups = some.map((d) => d.up), e = edge();
    const left = e.left + 20, right = wide - e.right - beside() - 90, above = Math.max(e.top, under()) + 20, below = high - e.bottom;
    const midX = (Math.max(...xs) + Math.min(...xs)) / 2, midUp = (Math.max(...ups) + Math.min(...ups)) / 2;
    const zoom = Math.max(fitZoom * (wide < 700 ? 0.4 : 0.8), Math.min(fitZoom * closest, (right - left) / (Math.max(...xs) - Math.min(...xs) + 1),
                                                  Math.max(60, below - above) / (Math.max(...ups) - Math.min(...ups) + 1)));
    flyTo({ zoom, x: midX - ((left + right) / 2 - wide / 2) / zoom, up: midUp + ((above + below) / 2 - high / 2) / zoom }, 1000);
  }
  // The path's own play line: the way is drawn step by step, with a bell at every event
  const STEP_SECONDS = 1.5;
  const pathPlayer = $("path-player"), pathPlay = $("path-play"), pathTime = $("path-time");
  function showWalk() {
    const steps = path.way.length - 1;
    pathTime.value = Math.round((path.at / steps) * 1000);
    fillLine(pathTime);
    const here = Math.floor(path.at + 0.02);
    [...answer.querySelectorAll("li")].forEach((li, i) => {
      const on = path.at < steps && i === here;
      if (on && !li.classList.contains("here")) li.scrollIntoView({ block: "nearest", behavior: calm.matches ? "auto" : "smooth" });
      li.classList.toggle("here", on);
      li.classList.toggle("later", i > here);
    });
  }
  function stopWalk(atEnd = false) {
    if (path?.playing) { path.playing = false; sound.pause(atEnd); }
    pathPlay.classList.remove("on");
    pathPlay.setAttribute("aria-label", "Play the path");
  }
  function ringStop(i) {
    const dot = path.way[i].dot, last = i === path.way.length - 1;
    sound.bell(dot.x / (W / 2), 3 + i, 0.8);
    if (last) { const p = path; setTimeout(() => p === path && sound.bell(0.2, 5 + i, 0.8), 180); setTimeout(() => p === path && sound.bell(-0.2, 8 + i, 1), 380); }
  }
  function playWalk() {
    if (!path?.way) return;
    if (path.playing) { stopWalk(); draw(); return; }
    const steps = path.way.length - 1;
    if (path.at >= steps) { path.at = 0; lookAt([...path.dots]); }
    path.playing = true;
    lastFrame = performance.now();
    sound.play();
    if (path.at === 0) ringStop(0);
    pathPlay.classList.add("on");
    pathPlay.setAttribute("aria-label", "Pause the path");
    draw();
  }
  function walkOn(seconds) {
    const before = Math.floor(path.at), steps = path.way.length - 1;
    path.at = Math.min(steps, path.at + seconds / STEP_SECONDS);
    if (Math.floor(path.at) > before) ringStop(Math.floor(path.at));
    if (path.at >= steps) stopWalk(true);
    showWalk();
  }
  pathPlay.addEventListener("click", playWalk);
  pathTime.addEventListener("input", () => {
    stopWalk();
    path.at = (pathTime.value / 1000) * (path.way.length - 1);
    showWalk();
    draw();
  });

  // The button at the top opens the card, and then clears and closes it again
  function nameButton() { pathBtn.textContent = panel.hidden ? "Find a path" : chosen.from || chosen.to ? "Clear path" : "Close"; }
  function openPanel(on) {
    stopFilm();
    stopWalk();
    now = Infinity;
    allShown = false;
    showTime();
    panel.hidden = !on;
    web.classList.toggle("pathing", on);         // hides the timelapse's play line
    pathBtn.setAttribute("aria-expanded", on);
    chosen.from = chosen.to = path = null;
    for (const end of ["from", "to"]) { $("web-" + end).value = ""; $("web-" + end + "-list").hidden = true; }
    answer.replaceChildren();
    pathPlayer.hidden = true;
    nameButton();
    if (on) { $("web-from").focus(); draw(); }
    else { canvas.focus({ preventScroll: true }); flyTo(fitView()); }
  }
  pathBtn.addEventListener("click", () => openPanel(panel.hidden));

  // ---------- 7. MOUSE, FINGERS, KEYS ----------
  function dotAt(px, py, reach) {
    let best = null, least = reach;
    for (const dot of dots) {
      if (dot.up > shownTo()) break;
      const gap = Math.hypot(toX(dot.x) - px, toY(dot.up) - py) - (path?.dots.has(dot) ? 6 : 0);
      if (gap < least) { best = dot; least = gap; }
    }
    return best;
  }
  const label = $("web-label");
  function hover(dot) {
    if (dot === hovered) return;
    hovered = dot;
    canvas.style.cursor = dot ? "pointer" : "";
    label.hidden = !dot;
    if (dot) {
      label.replaceChildren(make("strong", "", dot.title), make("small", "", dot.branch + " · " + dot.when));
      // the box goes where it covers the fewest linked events: above, below, or to a side
      const x = toX(dot.x), y = toY(dot.up), w = label.offsetWidth, h = label.offsetHeight, gap = 20;
      const linked = [...around(dot).dots].filter((d) => d !== dot).map((d) => [toX(d.x), toY(d.up)]);
      const spots = [[x - w / 2, y - h - gap], [x - w / 2, y + gap], [x + gap, y - h - gap], [x - w - gap, y - h - gap], [x + gap, y + gap], [x - w - gap, y + gap],
                     [x + gap + 6, y - h / 2], [x - w - gap - 6, y - h / 2], [x + 3 * gap, y - h - 3 * gap], [x - w - 3 * gap, y - h - 3 * gap]];
      const cost = ([left, top], i) => i + (left < 8 || left + w > wide - 62 || top < edge().top - 40 || top + h > high - 74 ? 1000 : 0)
        + 100 * linked.filter(([a, b]) => a > left - 12 && a < left + w + 12 && b > top - 12 && b < top + h + 12).length
        + 20 * linked.filter(([a, b]) => { for (let t = 0.05; t < 1; t += 0.05) { const px = x + (a - x) * t, py = y + (b - y) * t; if (px > left && px < left + w && py > top && py < top + h) return true; } return false; }).length;
      const [left, top] = spots.map((spot, i) => [cost(spot, i), spot]).sort((a, b) => a[0] - b[0])[0][1];
      label.style.left = Math.max(8, Math.min(wide - w - 8, left)) + "px";
      label.style.top = Math.max(8, Math.min(high - h - 8, top)) + "px";
    }
    draw();
  }
  const fingers = new Map();
  let moved = 0, pinch = 0;
  canvas.addEventListener("pointerdown", (event) => {
    if (event.button !== 0) return;
    canvas.setPointerCapture(event.pointerId);
    fingers.set(event.pointerId, { x: event.clientX, y: event.clientY });
    flight = null;
    if (fingers.size === 1) moved = 0;
    pinch = 0;
  });
  canvas.addEventListener("pointermove", (event) => {
    const finger = fingers.get(event.pointerId);
    if (!finger) {
      if (event.pointerType === "mouse") hover(playing && web.classList.contains("watching") ? null : dotAt(event.clientX, event.clientY, 14));
      return;
    }
    const dx = event.clientX - finger.x, dy = event.clientY - finger.y;
    finger.x = event.clientX;
    finger.y = event.clientY;
    moved += Math.abs(dx) + Math.abs(dy);
    if (moved > 6) hover(null);
    if (fingers.size === 1) {
      if (moved <= 6) return;
      moveBy(-dx, -dy);
    } else {
      const [a, b] = [...fingers.values()], gap = Math.hypot(a.x - b.x, a.y - b.y);
      moveBy(-dx / 2, -dy / 2);
      if (pinch) zoomAt((a.x + b.x) / 2, (a.y + b.y) / 2, gap / pinch);
      pinch = gap;
    }
  });
  const lift = (event) => {
    if (!fingers.delete(event.pointerId)) return;
    pinch = 0;
    if (event.type === "pointerup" && moved <= 6 && fingers.size === 0) {
      const dot = dotAt(event.clientX, event.clientY, event.pointerType === "mouse" ? 14 : 24);
      if (dot) { stopFilm(); stopWalk(); openCard(dot.id); }
      else if (playing) { playFilm(); flash(); }                             // a click beside the dots pauses, as in a video
    }
  };
  canvas.addEventListener("pointerup", lift);
  canvas.addEventListener("pointercancel", lift);
  canvas.addEventListener("pointerleave", () => { if (!fingers.size) hover(null); });
  // Scrolling moves the web, in every direction. Zooming is pinching (or Ctrl + the mouse wheel).
  web.addEventListener("wheel", (event) => {
    if (event.target !== canvas) return;
    event.preventDefault();
    const unit = event.deltaMode === 1 ? 30 : 1;
    hover(null);
    if (event.ctrlKey) zoomAt(event.clientX, event.clientY, Math.exp(-Math.max(-60, Math.min(60, event.deltaY * unit)) * 0.012));
    else if (event.shiftKey && !event.deltaX) moveBy(event.deltaY * unit, 0);
    else moveBy(event.deltaX * unit, event.deltaY * unit);
  }, { passive: false });

  // Zoom: + and - with a slider between them (at the top = as close as it goes)
  const zoomBar = $("web-zoom"), sideBar = $("web-side"), sideThumb = sideBar.firstElementChild;
  function showZoom() {
    zoomBar.value = Math.round((Math.log(Math.max(1, cam.zoom / fitZoom)) / Math.log(CLOSEST)) * 100);
    // the bar at the bottom: how much of the web's width is on the screen, and which part
    const e = edge(), l = limits(), part = Math.min(1, (wide - e.left - e.right - beside()) / (W * cam.zoom));
    sideBar.hidden = l.right - l.left < 1;
    sideThumb.style.width = part * 100 + "%";
    sideThumb.style.left = Math.max(0, Math.min(1, (cam.x - l.left) / (l.right - l.left || 1))) * (1 - part) * 100 + "%";
  }
  zoomBar.addEventListener("input", () => zoomAt(wide / 2, high / 2, (fitZoom * Math.pow(CLOSEST, zoomBar.value / 100)) / cam.zoom));
  $("web-in").addEventListener("click", () => zoomAt(wide / 2, high / 2, 1.5));
  $("web-out").addEventListener("click", () => zoomAt(wide / 2, high / 2, 1 / 1.5));
  // "See all" also stops the timelapse and shows every event. Play goes on from where it stopped.
  function seeAll() {
    stopFilm();
    allShown = now !== Infinity;
    flyTo(fitView());
  }
  $("web-all").addEventListener("click", seeAll);
  let grabbed = null;
  sideBar.addEventListener("pointerdown", (event) => {
    sideBar.setPointerCapture(event.pointerId);
    const box = sideBar.getBoundingClientRect(), thumb = sideThumb.getBoundingClientRect(), free = box.width - thumb.width;
    if (event.clientX < thumb.left || event.clientX > thumb.right) {       // beside the thumb: jump there
      const l = limits();
      moveBy((l.left + ((event.clientX - box.left - thumb.width / 2) / free) * (l.right - l.left) - cam.x) * cam.zoom, 0);
    }
    grabbed = { x: event.clientX, camera: cam.x, free };
  });
  sideBar.addEventListener("pointermove", (event) => {
    if (!grabbed) return;
    const l = limits();
    moveBy((grabbed.camera + ((event.clientX - grabbed.x) / grabbed.free) * (l.right - l.left) - cam.x) * cam.zoom, 0);
  });
  for (const type of ["pointerup", "pointercancel"]) sideBar.addEventListener(type, () => { grabbed = null; });

  let usingTab = false;                          // moving between the buttons with the Tab key?
  web.addEventListener("pointerdown", () => { usingTab = false; }, true);
  web.addEventListener("keydown", (event) => {
    if (event.key === "Tab") usingTab = true;
    if (event.ctrlKey || event.metaKey || event.altKey) return;
    if (event.key === " ") {                     // space: play and pause
      if (event.target.closest("input:not([type=range])") || (usingTab && event.target.closest("button"))) return;
      event.preventDefault();
      document.activeElement.blur();             // or the last button clicked would be pressed again
      canvas.focus({ preventScroll: true });
      if (!event.repeat) playPause();
      return;
    }
    if (event.target.closest("input")) return;
    const keys = {
      ArrowLeft: () => moveBy(-90, 0), ArrowRight: () => moveBy(90, 0), ArrowUp: () => moveBy(0, -90), ArrowDown: () => moveBy(0, 90),
      "+": () => zoomAt(wide / 2, high / 2, 1.3), "=": () => zoomAt(wide / 2, high / 2, 1.3),
      "-": () => zoomAt(wide / 2, high / 2, 1 / 1.3), 0: seeAll, f: toggleFull,
    };
    const action = keys[event.key];
    if (!action) return;
    action();
    event.preventDefault();
  });

  // ---------- 8. OPENING AND CLOSING ----------
  function measure() {
    if (!web.open) return;
    const wasFitting = Math.abs(cam.zoom - fitZoom) < 1e-6 || !W;
    const changed = canvas.clientWidth !== wide || canvas.clientHeight !== high;
    if (!changed) return;
    wide = canvas.clientWidth;
    high = canvas.clientHeight;
    const ratio = Math.min(2, window.devicePixelRatio || 1);
    canvas.width = wide * ratio;
    canvas.height = high * ratio;
    const oldH = H;
    layOut();
    fitZoom = fitView().zoom;
    if (wasFitting) Object.assign(cam, fitView());
    keepInside();
    if (now !== Infinity) now = (now / oldH) * H;
    if (path) lookAt([...path.dots]);
    paint();
  }
  new ResizeObserver(measure).observe(canvas);
  $("web-close").addEventListener("click", () => web.close());
  web.addEventListener("close", () => {
    if (document.fullscreenElement) document.exitFullscreen();
    if (!panel.hidden) openPanel(false);
    stopFilm();
    sound.release();
    hover(null);
  });

  return {
    open() {
      if (web.open) return;
      web.showModal();
      setTimeout(sound.prepare, 700);            // make the tune while the visitor looks around
      canvas.focus({ preventScroll: true });
      measure();
      showTime();
      draw();
    },
    close() { if (web.open) web.close(); },
    playPause,
    get keyAt() { return sound.keyAt; },
    // a link was followed on a card: bring that event to the middle
    show(id) {
      const dot = dotById.get(id);
      if (!web.open || !dot || path) return;
      flyTo({ zoom: Math.max(cam.zoom, fitZoom * 2.5), x: dot.x, up: dot.up });
    },
  };
}

// ============ THE WHOLE WEB ============
// Every event as a dot, every link as a line, all on one drawing.
// Time runs upwards: the oldest events are at the bottom, today is at the top.
// The trunk is in the middle, and each branch has its own column. From left to right
// the branches stand in the same order as they leave the trunk, from bottom to top.
//
// index.html calls makeWholeWeb(...) once and gets back { open, close, show }.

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
  const lines = links.map((l) => ({ from: dotById.get(l.from), to: dotById.get(l.to), why: l.why }))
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
    for (const c of columns) {
      const own = dots.filter((d) => d.branch === c.name);
      c.low = Math.min(own[0].up, c.joins.up);
      c.high = own.at(-1).up;
    }
  }

  // ---------- 3. THE CAMERA ----------
  const cam = { x: 0, up: 0, zoom: 1 };          // the point in the middle of the screen
  let wide = 0, high = 0, fitZoom = 1;
  const edge = () => (wide < 700 ? { left: 46, right: 62, top: 156, bottom: 168 } : { left: 84, right: 96, top: 150, bottom: 110 });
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
  let playing = false, lastFrame = 0;
  let hovered = null;                            // the dot under the mouse
  let path = null;                               // { dots: Set, lines: Set } found by "Find a path"
  let waiting = false;
  function draw() { if (!waiting && web.open) { waiting = true; requestAnimationFrame(frame); } }

  function frame(time) {
    waiting = false;
    if (!web.open) return;
    if (flight) {
      const t = Math.min(1, (time - flight.start) / flight.time), ease = 1 - Math.pow(1 - t, 3);
      cam.zoom = flight.from.zoom * Math.pow(flight.goal.zoom / flight.from.zoom, ease);
      cam.x = flight.from.x + (flight.goal.x - flight.from.x) * ease;
      cam.up = flight.from.up + (flight.goal.up - flight.from.up) * ease;
      if (t >= 1) flight = null;
    }
    if (playing) {
      now += (Math.min(100, time - lastFrame) / 1000) * (H / FILM_SECONDS);
      if (now >= H) { now = Infinity; stopFilm(); }
      showTime();
    }
    lastFrame = time;
    paint();
    if (flight || playing) draw();
  }

  function paint() {
    const ratio = canvas.width / wide;
    pen.setTransform(ratio, 0, 0, ratio, 0, 0);
    pen.clearRect(0, 0, wide, high);
    pen.lineCap = "round";
    const film = now !== Infinity;
    const limit = film ? now : H;
    const bright = path || (hovered && around(hovered));
    paintYears();

    // the trunk and its branches, as faint lines
    pen.strokeStyle = "#5d4a42";
    pen.globalAlpha = bright ? 0.35 : 0.8;
    pen.lineWidth = 2;
    pen.beginPath();
    pen.moveTo(toX(0), toY(0));
    pen.lineTo(toX(0), toY(Math.min(limit, H)));
    pen.stroke();
    pen.lineWidth = 1;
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
      if (c.low < c.joins.up) { pen.beginPath(); pen.moveTo(toX(c.x), toY(turn)); pen.lineTo(toX(c.x), toY(c.low)); pen.stroke(); }
    }
    pen.restore();

    // a path that goes through the trunk follows the trunk's and the branches' own lines
    if (bright?.routes) for (const r of bright.routes) {
      pen.globalAlpha = 0.95;
      pen.strokeStyle = GOLD;
      pen.lineWidth = 1.8;
      pen.beginPath();
      if (!r.column) {                           // along the trunk
        pen.moveTo(toX(r.from.x), toY(r.from.up));
        pen.lineTo(toX(0), toY(r.from.up));
        pen.lineTo(toX(0), toY(r.to.up));
        pen.lineTo(toX(r.to.x), toY(r.to.up));
      } else if (r.stays) {                      // from one event on a branch to another one on it
        pen.moveTo(toX(r.from.x), toY(r.from.up));
        pen.lineTo(toX(r.column.x), toY(r.from.up));
        pen.lineTo(toX(r.column.x), toY(r.to.up));
        pen.lineTo(toX(r.to.x), toY(r.to.up));
      } else {                                   // between a branch and the trunk
        const c = r.column, dot = r.from === c.joins ? r.to : r.from, start = c.joins.up;
        const turn = start + Math.min(H * 0.16, (c.high - start) * 0.6);
        pen.moveTo(toX(c.joins.x), toY(start));
        pen.lineTo(toX(0), toY(start));
        if (dot.up > turn) {
          pen.bezierCurveTo(toX(c.x * 0.35), toY(start + (turn - start) * 0.25), toX(c.x), toY(start + (turn - start) * 0.3), toX(c.x), toY(turn));
          pen.lineTo(toX(c.x), toY(dot.up));
          pen.lineTo(toX(dot.x), toY(dot.up));
        } else pen.bezierCurveTo(toX(dot.x * 0.35), toY(start), toX(dot.x), toY(start), toX(dot.x), toY(dot.up));
      }
      pen.stroke();
    }

    // the links
    for (const line of lines) {
      if (line.to.up > limit) continue;
      const on = bright?.lines.has(line);
      const fresh = film ? Math.max(0, 1 - (limit - line.to.up) / (H * 0.03)) : 0;   // new links glow for a moment
      pen.globalAlpha = on ? 0.95 : bright ? 0.05 : 0.2 + fresh * 0.6;
      pen.strokeStyle = on || fresh > 0.02 ? GOLD : "#8f8fa8";
      pen.lineWidth = on ? 1.8 : 0.8 + fresh;
      trace(line);
    }

    // the dots
    const least = wide < 700 ? 1.1 : 1.5;
    for (const dot of dots) {
      if (dot.up > limit) break;                 // the dots are in time order
      const x = toX(dot.x), y = toY(dot.up);
      if (x < -20 || x > wide + 20 || y < -20 || y > high + 20) continue;
      const on = bright?.dots.has(dot);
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
    paintNames(bright, film, limit);
    paintColumns(limit);
    showZoom();
  }

  function trace(line) {                         // a soft curve between two dots
    const x1 = toX(line.from.x), y1 = toY(line.from.up), x2 = toX(line.to.x), y2 = toY(line.to.up);
    if (Math.max(x1, x2) < 0 || Math.min(x1, x2) > wide || Math.max(y1, y2) < 0 || Math.min(y1, y2) > high) return;
    pen.beginPath();
    pen.moveTo(x1, y1);
    pen.bezierCurveTo(x1, y1 + (y2 - y1) * 0.45, x2, y2 - (y2 - y1) * 0.45, x2, y2);
    pen.stroke();
  }

  // Year marks on the left side
  const MARKS = [[-1998000, "2 million years ago"], [-98000, "100,000 years ago"], [-8000, "10,000 years ago"], [-3000, "3000 BCE"],
    [-2000, "2000 BCE"], [-1000, "1000 BCE"], [-500, "500 BCE"], [1, "1 CE"], [500, "500"], [1000, "1000"], [1200, "1200"], [1400, "1400"], [1500, "1500"], [1600, "1600"],
    [1650, "1650"], [1700, "1700"], [1750, "1750"], [1800, "1800"], [1825, "1825"], [1850, "1850"], [1875, "1875"], [1900, "1900"], [1910, "1910"], [1920, "1920"],
    [1930, "1930"], [1940, "1940"], [1950, "1950"], [1960, "1960"], [1970, "1970"], [1980, "1980"], [1990, "1990"], [2000, "2000"], [2010, "2010"], [2020, "2020"]]
    .sort((a, b) => a[0] - b[0]);
  const ROUND = (y) => (y % 500 === 0 || y < -3000 ? 3 : y % 100 === 0 ? 2 : y % 50 === 0 ? 1 : 0);   // rounder years win
  function paintYears() {
    const taken = [];
    pen.font = "11px system-ui, sans-serif";
    pen.textAlign = "left";
    pen.textBaseline = "middle";
    for (const [year, text] of [...MARKS].sort((a, b) => ROUND(b[0]) - ROUND(a[0]))) {
      const first = dots.find((d) => d.year >= year);
      if (!first) continue;
      const y = toY(first.up);
      if (y < edge().top - 20 || y > high - edge().bottom + 24 || taken.some((t) => Math.abs(t - y) < 24)) continue;
      taken.push(y);
      pen.globalAlpha = 0.5;
      pen.strokeStyle = "#22222e";
      pen.lineWidth = 1;
      pen.beginPath(); pen.moveTo(0, y); pen.lineTo(wide, y); pen.stroke();
      pen.globalAlpha = 1;
      pen.fillStyle = "#0b0b12";
      pen.fillRect(0, y - 8, pen.measureText(text).width + 18, 16);
      pen.fillStyle = "#77778a";
      pen.fillText(text, 10, y);
    }
  }

  // Names of events: the best-connected ones first, as many as there is room for
  const byLinks = [...dots].sort((a, b) => b.back.length + b.ahead.length - a.back.length - a.ahead.length || a.step - b.step);
  function paintNames(bright, film, limit) {
    const boxes = [];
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
    if (bright) {
      if (path?.main) write(path.main, true);
      if (hovered && bright.dots.has(hovered)) write(hovered, true);
      for (const dot of bright.dots) if (dot !== hovered && dot.up <= limit) write(dot, true);
      return;
    }
    if (film && playing) {                       // the big moments, as they happen
      for (const dot of byLinks) {
        if (boxes.length >= 5 || dot.back.length + dot.ahead.length < 3) break;
        if (dot.up <= limit && dot.up > limit - H * 0.045) write(dot, true);
      }
      return;
    }
    const closeness = cam.zoom / fitZoom;
    if (closeness < 1.7) return;                 // too far away to read names
    const most = Math.min(90, 14 * closeness);
    for (const dot of byLinks) {
      if (boxes.length >= most) break;
      if (dot.up <= limit) write(dot, false);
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
    for (const c of [...columns, { name: "Trunk", x: 0, color: trunkColor, joins: dots[0] }]) {
      const x = toX(c.x);
      if (x < 4 || x > wide - 4 || c.joins.up > limit) continue;
      pen.save();
      pen.translate(x, e.top - 34);
      pen.rotate(-Math.PI / 3.4);
      pen.fillStyle = c.color;
      pen.fillText(c.name, 0, 0);
      pen.restore();
    }
  }
  const colorOf = new Map([["Trunk", trunkColor], ...branches.map((b) => [b.name, b.color])]);

  // ---------- 5. TIMELAPSE ----------
  const playBtn = $("web-play"), slider = $("web-time"), yearBox = $("web-year");
  function showTime() {
    const at = Math.min(now, H);
    slider.value = Math.round((at / H) * 1000);
    let last = dots[0];                          // the newest event so far
    let low = 0, up = dots.length - 1;
    while (low <= up) { const mid = (low + up) >> 1; if (dots[mid].up <= at) { last = dots[mid]; low = mid + 1; } else up = mid - 1; }
    yearBox.textContent = now === Infinity ? "Today" : last.when;
    slider.setAttribute("aria-valuetext", yearBox.textContent);
  }
  function stopFilm() {
    playing = false;
    playBtn.setAttribute("aria-label", "Play the timelapse");
    playBtn.classList.remove("on");
  }
  function playFilm() {
    if (playing) { stopFilm(); draw(); return; }
    if (now === Infinity) now = 0;               // from the start
    hovered = null;
    playing = true;
    lastFrame = performance.now();
    playBtn.setAttribute("aria-label", "Pause the timelapse");
    playBtn.classList.add("on");
    draw();
  }
  playBtn.addEventListener("click", playFilm);
  slider.addEventListener("input", () => {
    stopFilm();
    now = slider.value >= 1000 ? Infinity : (slider.value / 1000) * H;
    showTime();
    draw();
  });

  // ---------- 6. PATH FINDER ----------
  // The shortest way from one event to another along the links, in any direction.
  // When several are equally short, one that only goes forwards (or only back) in time wins.
  function shortest(from, to, ways) {
    const cameBy = new Map([[from, null]]);
    let edgeOf = [from];
    while (edgeOf.length && !cameBy.has(to)) {
      const next = [];
      for (const dot of edgeOf) {
        const steps = [];
        if (ways !== "back") for (const l of dot.ahead) steps.push([l.to, l]);
        if (ways !== "ahead") for (const l of dot.back) steps.push([l.from, l]);
        for (const [other, line] of steps) if (!cameBy.has(other)) { cameBy.set(other, { dot, line }); next.push(other); }
      }
      edgeOf = next;
    }
    if (!cameBy.has(to)) return null;
    const way = [{ dot: to, line: null }];
    for (let step = cameBy.get(to); step; step = cameBy.get(step.dot)) way.unshift({ dot: step.dot, line: step.line });
    return way;                                  // each step holds the link to the next one
  }
  function findWay(from, to) {
    const any = shortest(from, to, "both");
    if (!any) return throughTrunk(from, to);
    for (const ways of ["ahead", "back"]) {
      const straight = shortest(from, to, ways);
      if (straight && straight.length === any.length) return straight;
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
      chosen[end] = null;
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
      if (event.key === "Enter") { event.preventDefault(); list.querySelector("button")?.click(); if (end === "from" && !chosen.to) $("web-to").focus(); }
      if (event.key === "Escape" && !list.hidden) { event.preventDefault(); event.stopPropagation(); hide(); }
    });
    box.addEventListener("focus", () => box.select());
  }

  function findPath(end) {
    answer.replaceChildren();
    path = null;
    stopFilm();
    now = Infinity;                              // show all of time
    showTime();
    const { from, to } = chosen;
    if (!from || !to || from === to) {           // one event so far: go and look at it
      const dot = chosen[end];
      if (!dot) { draw(); return; }
      if (from === to) answer.append(make("p", "say", "That is the same event twice. Choose two different ones."));
      path = around(dot);
      lookAt([dot], 6);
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
    path = { dots: new Set(way.map((s) => s.dot)), lines: new Set(way.map((s) => s.line).filter(Boolean)), routes: way.map((s) => s.route).filter(Boolean) };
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
  function openPanel(on) {
    panel.hidden = !on;
    pathBtn.setAttribute("aria-expanded", on);
    if (on) $("web-from").focus();
    else { path = null; draw(); }
  }
  pathBtn.addEventListener("click", () => openPanel(panel.hidden));
  $("web-clear").addEventListener("click", () => {
    chosen.from = chosen.to = path = null;
    for (const end of ["from", "to"]) { $("web-" + end).value = ""; $("web-" + end + "-list").hidden = true; }
    answer.replaceChildren();
    flyTo(fitView());
    $("web-from").focus();
  });

  // ---------- 7. MOUSE, FINGERS, KEYS ----------
  function dotAt(px, py, reach) {
    let best = null, least = reach;
    for (const dot of dots) {
      if (dot.up > now) break;
      const gap = Math.hypot(toX(dot.x) - px, toY(dot.up) - py) - (path?.dots.has(dot) ? 6 : 0);
      if (gap < least) { best = dot; least = gap; }
    }
    return best;
  }
  const label = $("web-label");
  function hover(dot, px, py) {
    if (dot !== hovered) {
      hovered = dot;
      canvas.style.cursor = dot ? "pointer" : "";
      label.hidden = !dot;
      if (dot) label.replaceChildren(make("strong", "", dot.title), make("small", "", dot.branch + " · " + dot.when));
      draw();
    }
    if (dot) {
      label.style.left = Math.max(8, Math.min(wide - label.offsetWidth - 8, px + 16)) + "px";
      label.style.top = (py + 20 + label.offsetHeight > high - 70 ? py - label.offsetHeight - 14 : py + 20) + "px";
    }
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
      if (event.pointerType === "mouse") hover(playing ? null : dotAt(event.clientX, event.clientY, 14), event.clientX, event.clientY);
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
      if (dot) { stopFilm(); openCard(dot.id); }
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
  $("web-all").addEventListener("click", () => flyTo(fitView()));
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
      if (!event.repeat) playFilm();
      return;
    }
    if (event.target.closest("input")) return;
    const keys = {
      ArrowLeft: () => moveBy(-90, 0), ArrowRight: () => moveBy(90, 0), ArrowUp: () => moveBy(0, -90), ArrowDown: () => moveBy(0, 90),
      "+": () => zoomAt(wide / 2, high / 2, 1.3), "=": () => zoomAt(wide / 2, high / 2, 1.3),
      "-": () => zoomAt(wide / 2, high / 2, 1 / 1.3), 0: () => flyTo(fitView()),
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
    layOut();
    fitZoom = fitView().zoom;
    if (wasFitting) Object.assign(cam, fitView());
    keepInside();
    if (now !== Infinity) now = (slider.value / 1000) * H;
    if (path) lookAt([...path.dots]);
    paint();
  }
  new ResizeObserver(measure).observe(canvas);
  $("web-close").addEventListener("click", () => web.close());
  web.addEventListener("close", () => { stopFilm(); hover(null); });

  return {
    open() {
      if (web.open) return;
      web.showModal();
      canvas.focus({ preventScroll: true });
      measure();
      showTime();
      draw();
    },
    close() { if (web.open) web.close(); },
    // a link was followed on a card: bring that event to the middle
    show(id) {
      const dot = dotById.get(id);
      if (!web.open || !dot || path) return;
      flyTo({ zoom: Math.max(cam.zoom, fitZoom * 2.5), x: dot.x, up: dot.up });
    },
  };
}

/* Procon Infra LLP: scroll-built concept building (homepage).
   An illustrative industrial facility that assembles in five stages as the visitor
   scrolls past the stage list. Small dependency-free renderer: boxes, beams and panels
   are projected in perspective onto a 2D canvas and painted back to front.
   - The stage text, progress bar links and a static picture work without JavaScript.
   - Blueprint switches to a line drawing; Rotate (button, arrow keys, drag) turns the view.
   - Reduced motion: no drop-in or turning animation, the model simply updates. */
(function () {
  "use strict";
  var root = document.querySelector("[data-build3d]");
  if (!root) return;
  var canvas = root.querySelector(".build3d__canvas");
  if (!canvas || !canvas.getContext) return;
  var ctx = canvas.getContext("2d");
  if (!ctx) return;

  var motionOn = false;
  try { motionOn = sessionStorage.getItem("procon-motion") === "on"; } catch (e) {}
  var reduceMotion = !motionOn && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  var stagesEls = Array.prototype.slice.call(root.querySelectorAll("[data-stage]"));
  var barLinks = Array.prototype.slice.call(root.querySelectorAll(".build3d__bar a"));
  var fills = barLinks.map(function (a) { return a.querySelector(".build3d__fill"); });
  var card = root.querySelector(".build3d__card");
  var cardNum = card && card.querySelector(".build3d__card-num");
  var cardTitle = card && card.querySelector(".build3d__card-title");
  var cardText = card && card.querySelector(".build3d__card-text");
  var btnBlue = root.querySelector("[data-blueprint]");
  var btnRot = root.querySelector("[data-rotate]");
  var N = stagesEls.length || 5;
  var STAGE_INFO = stagesEls.map(function (el) {
    return { title: el.querySelector("h3").textContent, text: el.querySelector("p").textContent };
  });

  /* ------------------------------------------------------------------ model */
  // Units are roughly metres. x: building length, z: span, y: up.
  var L = 60, S = 30, EAVE = 9, RIDGE = 11.2, BAY = 7.5;
  var C = {
    ground: "#e9e6df", slab: "#d9d5cc", conc: "#c9c3b8", concDk: "#b9b2a5",
    steel: "#1f2c45", steel2: "#55627a", girder: "#c2571b", purlin: "#7d889c",
    roof: "#d6dee9", clad: "#cbd4e0", deck: "#cfc9be", annex: "#d8d3c9",
    duct: "#8e9bb0", tray: "#b7a06a", pipe: "#b8342c", plant: "#6f7f99", plant2: "#58678a",
    crane: "#f37021", paving: "#b9b4aa", green: "#a9c3a0"
  };
  var parts = [];
  // stage index s (0..4), order o (0..1) within the stage
  function box(s, o, x0, y0, z0, x1, y1, z1, col, opt) {
    parts.push({ k: "box", s: s, o: o, a: [x0, y0, z0], b: [x1, y1, z1], c: col, f: opt || {} });
  }
  function beam(s, o, p0, p1, w, h, col, opt) { parts.push({ k: "beam", s: s, o: o, p0: p0, p1: p1, w: w, h: h || w, c: col, f: opt || {} }); }
  function panel(s, o, pts, col, opt) { parts.push({ k: "poly", s: s, o: o, pts: pts, c: col, f: opt || {} }); }

  var frames = []; for (var x = 0; x <= L + 0.01; x += BAY) frames.push(x);
  var nf = frames.length;

  // 1. Civil works
  box(0, 0.0, -16, -0.35, -10, L + 4, 0, S + 4, C.ground, { flat: true });
  frames.forEach(function (fx, i) {
    [0, S].forEach(function (fz) { box(0, 0.08 + 0.32 * i / nf, fx - 0.9, 0, fz - 0.9, fx + 0.9, 0.7, fz + 0.9, C.conc); });
  });
  for (var i = 0; i < nf - 1; i++) {
    [0, S].forEach(function (fz) { box(0, 0.42 + 0.25 * i / nf, frames[i] + 0.9, 0.15, fz - 0.25, frames[i + 1] - 0.9, 0.6, fz + 0.25, C.concDk); });
  }
  var annexX = [-13, -6.5, 0], annexZ = [0, 7, 14];
  annexX.forEach(function (ax) { annexZ.forEach(function (az) { if (ax === 0 && az === 0) return; box(0, 0.5, ax - 0.8, 0, az - 0.8, ax + 0.8, 0.6, az + 0.8, C.conc); }); });
  box(0, 0.8, 0.2, 0, 0.2, L - 0.2, 0.18, S - 0.2, C.slab, { flat: true });
  box(0, 0.9, -13.4, 0, -0.4, -0.2, 0.2, 14.4, C.slab, { flat: true });

  // 2. Steel erection
  frames.forEach(function (fx, i) {
    var o = 0.05 + 0.45 * i / nf;
    beam(1, o, [fx, 0.7, 0], [fx, EAVE, 0], 0.55, 0.55, C.steel);
    beam(1, o, [fx, 0.7, S], [fx, EAVE, S], 0.55, 0.55, C.steel);
    beam(1, o + 0.04, [fx, EAVE, 0], [fx, RIDGE, S / 2], 0.5, 0.65, C.steel);
    beam(1, o + 0.04, [fx, RIDGE, S / 2], [fx, EAVE, S], 0.5, 0.65, C.steel);
  });
  beam(1, 0.62, [0, 6.6, 1.3], [L, 6.6, 1.3], 0.55, 0.8, C.girder);
  beam(1, 0.64, [0, 6.6, S - 1.3], [L, 6.6, S - 1.3], 0.55, 0.8, C.girder);
  // wall and roof bracing in the end bays
  [[0, BAY], [L - BAY, L]].forEach(function (b, j) {
    [0, S].forEach(function (fz) {
      beam(1, 0.72 + j * 0.04, [b[0], 0.8, fz], [b[1], EAVE - 0.2, fz], 0.12, 0.12, C.steel2);
      beam(1, 0.72 + j * 0.04, [b[1], 0.8, fz], [b[0], EAVE - 0.2, fz], 0.12, 0.12, C.steel2);
    });
    beam(1, 0.8, [b[0], EAVE + 0.3, 0.3], [b[1], RIDGE + 0.2, S / 2], 0.1, 0.1, C.steel2);
    beam(1, 0.8, [b[1], EAVE + 0.3, 0.3], [b[0], RIDGE + 0.2, S / 2], 0.1, 0.1, C.steel2);
    beam(1, 0.8, [b[0], RIDGE + 0.2, S / 2], [b[1], EAVE + 0.3, S - 0.3], 0.1, 0.1, C.steel2);
    beam(1, 0.8, [b[1], RIDGE + 0.2, S / 2], [b[0], EAVE + 0.3, S - 0.3], 0.1, 0.1, C.steel2);
  });
  // G+2 annex frame
  var lv = [3.6, 7.2, 10.8];
  annexX.forEach(function (ax) { annexZ.forEach(function (az) { if (ax === 0 && az === 0) return; beam(1, 0.84, [ax, 0.6, az], [ax, 10.8, az], 0.45, 0.45, C.steel); }); });
  lv.forEach(function (ly, k) {
    var o = 0.88 + k * 0.03;
    annexZ.forEach(function (az) { beam(1, o, [-13, ly, az], [0, ly, az], 0.35, 0.5, C.steel); });
    annexX.forEach(function (ax) { beam(1, o, [ax, ly, 0], [ax, ly, 14], 0.35, 0.5, C.steel); });
  });

  // 3. Envelope and floors
  function roofPt(xx, t, side) { // t 0 at eave, 1 at ridge
    var z = side ? S - t * S / 2 : t * S / 2;
    return [xx, EAVE + 0.45 + t * (RIDGE - EAVE), z];
  }
  [0, 1].forEach(function (side) {
    [0.08, 0.3, 0.52, 0.74, 0.95].forEach(function (t, k) {
      var a = roofPt(-0.3, t, side), b = roofPt(L + 0.3, t, side);
      beam(2, 0.04 + k * 0.04 + side * 0.02, a, b, 0.16, 0.22, C.purlin);
    });
  });
  for (var bi = 0; bi < nf - 1; bi++) {
    [0, 1].forEach(function (side) {
      var x0 = frames[bi] - 0.05, x1 = frames[bi + 1] + 0.05, lift = 0.32;
      var e0 = roofPt(x0, 0, side), e1 = roofPt(x1, 0, side), r1 = roofPt(x1, 1, side), r0 = roofPt(x0, 1, side);
      [e0, e1, r1, r0].forEach(function (p) { p[1] += lift; });
      e0[2] += side ? 0.4 : -0.4; e1[2] += side ? 0.4 : -0.4;
      panel(2, 0.3 + 0.3 * bi / nf + side * 0.04, [e0, e1, r1, r0], C.roof, { alpha: 0.72, skylight: bi % 3 === 1 });
    });
  }
  // back long wall and far gable fully clad, front wall clad to dado height
  for (var bj = 0; bj < nf - 1; bj++) {
    panel(2, 0.55 + 0.15 * bj / nf, [[frames[bj], 0.7, S + 0.35], [frames[bj + 1], 0.7, S + 0.35], [frames[bj + 1], EAVE + 0.3, S + 0.35], [frames[bj], EAVE + 0.3, S + 0.35]], C.clad, { alpha: 0.9 });
    panel(2, 0.6 + 0.15 * bj / nf, [[frames[bj], 0.7, -0.35], [frames[bj + 1], 0.7, -0.35], [frames[bj + 1], 2.6, -0.35], [frames[bj], 2.6, -0.35]], C.clad, { alpha: 0.95 });
  }
  panel(2, 0.74, [[L + 0.35, 0.7, 0], [L + 0.35, 0.7, S], [L + 0.35, EAVE + 0.3, S], [L + 0.35, RIDGE + 0.5, S / 2], [L + 0.35, EAVE + 0.3, 0]], C.clad, { alpha: 0.85 });
  // annex deck slabs, roof and walls
  lv.forEach(function (ly, k) { box(2, 0.8 + k * 0.04, -13.6, ly + 0.25, -0.6, 0.4, ly + 0.55, 14.6, k === 2 ? C.annex : C.deck); });
  panel(2, 0.93, [[-13.6, 0.6, 14.65], [0.4, 0.6, 14.65], [0.4, 10.8, 14.65], [-13.6, 10.8, 14.65]], C.annex, { alpha: 0.95 });
  panel(2, 0.95, [[-13.65, 0.6, -0.6], [-13.65, 0.6, 14.6], [-13.65, 10.8, 14.6], [-13.65, 10.8, -0.6]], C.annex, { alpha: 0.95 });

  // 4. MEP and utilities
  beam(3, 0.08, [1, 7.9, 9], [L - 1, 7.9, 9], 1.4, 0.9, C.duct);
  for (var d = 1; d < nf - 1; d += 2) beam(3, 0.15 + d * 0.02, [frames[d], 7.5, 9], [frames[d], 5.6, 9], 0.6, 0.6, C.duct);
  beam(3, 0.32, [1, 7.4, 21], [L - 1, 7.4, 21], 0.7, 0.14, C.tray);
  beam(3, 0.36, [1, 7.1, 23], [L - 1, 7.1, 23], 0.7, 0.14, C.tray);
  beam(3, 0.44, [1, 8.6, 15], [L - 1, 8.6, 15], 0.22, 0.22, C.pipe);
  beam(3, 0.48, [1, 8.4, 5], [L - 1, 8.4, 5], 0.18, 0.18, C.pipe);
  beam(3, 0.5, [1, 8.4, 25], [L - 1, 8.4, 25], 0.18, 0.18, C.pipe);
  box(3, 0.6, 36, 0, -9.5, 52, 0.35, -2.5, C.conc);
  box(3, 0.7, 37, 0.35, -8.6, 42, 3.4, -4.4, C.plant);
  box(3, 0.76, 43.5, 0.35, -8.6, 47.5, 2.6, -5.2, C.plant2);
  box(3, 0.82, 48.5, 0.35, -8.2, 51.2, 4.0, -3.6, C.plant);
  beam(3, 0.9, [44, 1.2, -4.2], [44, 1.2, -0.4], 0.35, 0.35, C.pipe);
  beam(3, 0.92, [39, 1.6, -4.4], [39, 1.6, -0.4], 0.4, 0.4, C.tray);

  // 5. Commissioning: EOT crane, external works, landscaping
  beam(4, 0.1, [31, 7.25, 1.3], [31, 7.25, S - 1.3], 0.6, 0.9, C.crane);
  beam(4, 0.14, [33, 7.25, 1.3], [33, 7.25, S - 1.3], 0.6, 0.9, C.crane);
  box(4, 0.2, 30.6, 7.7, 13.2, 33.4, 8.8, 16.2, C.crane);
  beam(4, 0.24, [32, 7.6, 14.7], [32, 4.0, 14.7], 0.1, 0.1, C.steel2);
  box(4, 0.45, -16, 0, -9.5, 34, 0.08, -3.5, C.paving, { flat: true });
  box(4, 0.6, 10, 0, -3.5, 22, 0.08, -0.6, C.paving, { flat: true });
  box(4, 0.75, -16, 0, 22, -4, 0.1, 33, C.green, { flat: true });
  box(4, 0.82, 54, 0, -9.5, 63, 0.1, -3.5, C.green, { flat: true });
  box(4, 0.9, L + 1.4, 0, 2, L + 3.6, 0.1, S - 2, C.green, { flat: true });

  // model centre for rotation
  var CX = (L - 16) / 2 + 0, CZ = S / 2 - 3, CY = 3.5;

  /* --------------------------------------------------------------- geometry */
  function sub(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function norm(a) { var l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }
  function boxCorners(a, b) {
    return [[a[0], a[1], a[2]], [b[0], a[1], a[2]], [b[0], a[1], b[2]], [a[0], a[1], b[2]],
            [a[0], b[1], a[2]], [b[0], b[1], a[2]], [b[0], b[1], b[2]], [a[0], b[1], b[2]]];
  }
  var BOX_FACES = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6], [1, 2, 6, 5], [3, 0, 4, 7]];
  function beamCorners(p0, p1, w, h) {
    var dir = norm(sub(p1, p0));
    var up = Math.abs(dir[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0];
    var side = norm(cross(dir, up)), top = norm(cross(side, dir));
    var c = [];
    [p0, p1].forEach(function (p) {
      [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(function (q) {
        c.push([p[0] + side[0] * q[0] * w / 2 + top[0] * q[1] * h / 2,
                p[1] + side[1] * q[0] * w / 2 + top[1] * q[1] * h / 2,
                p[2] + side[2] * q[0] * w / 2 + top[2] * q[1] * h / 2]);
      });
    });
    return c;
  }
  var BEAM_FACES = [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]];
  // precompute world-space faces for every part
  parts.forEach(function (pt, idx) {
    var faces = [], pts;
    if (pt.k === "poly") {
      faces.push({ v: pt.pts, two: true });
    } else {
      pts = pt.k === "box" ? boxCorners(pt.a, pt.b) : beamCorners(pt.p0, pt.p1, pt.w, pt.h);
      (pt.k === "box" ? BOX_FACES : BEAM_FACES).forEach(function (f) { faces.push({ v: f.map(function (i) { return pts[i]; }) }); });
    }
    faces.forEach(function (f) {
      var n = norm(cross(sub(f.v[1], f.v[0]), sub(f.v[2], f.v[0])));
      if (pt.k === "box" || pt.k === "beam") {
        // make sure normals point outwards (away from the part's centre)
        var cen = [0, 0, 0]; (pt.k === "box" ? boxCorners(pt.a, pt.b) : beamCorners(pt.p0, pt.p1, pt.w, pt.h)).forEach(function (q) { cen[0] += q[0] / 8; cen[1] += q[1] / 8; cen[2] += q[2] / 8; });
        var fc = [0, 0, 0]; f.v.forEach(function (q) { fc[0] += q[0] / 4; fc[1] += q[1] / 4; fc[2] += q[2] / 4; });
        var out = sub(fc, cen);
        if (n[0] * out[0] + n[1] * out[1] + n[2] * out[2] < 0) n = [-n[0], -n[1], -n[2]];
      }
      f.n = n;
    });
    pt.faces = faces;
    pt.start = pt.s + pt.o * 0.78;
    pt.idx = idx;
  });

  /* ----------------------------------------------------------------- camera */
  var yaw = -0.62, yawTarget = yaw, pitch = 0.5;
  var W = 0, H = 0, dpr = 1, scale = 1;
  var LIGHT = norm([0.45, 0.85, -0.35]);
  function shade(hex, n, alpha) {
    var r = parseInt(hex.slice(1, 3), 16), g = parseInt(hex.slice(3, 5), 16), b = parseInt(hex.slice(5, 7), 16);
    var d = n[0] * LIGHT[0] + n[1] * LIGHT[1] + n[2] * LIGHT[2];
    var k = 0.62 + 0.38 * Math.max(0, d) + (d < 0 ? 0.08 * d : 0);
    return "rgba(" + Math.round(r * k) + "," + Math.round(g * k) + "," + Math.round(b * k) + "," + (alpha == null ? 1 : alpha) + ")";
  }
  var camDist = 125, focal = 1;
  function project(p, dy) {
    var x = p[0] - CX, y = p[1] + (dy || 0) - CY, z = p[2] - CZ;
    var cy = Math.cos(yaw), sy = Math.sin(yaw);
    var x1 = x * cy - z * sy, z1 = x * sy + z * cy;
    var cp = Math.cos(pitch), sp = Math.sin(pitch);
    var y2 = y * cp + z1 * sp, z2 = -y * sp + z1 * cp;
    var depth = camDist + z2;
    var f = focal / depth;
    return [W * 0.47 + x1 * f * scale, H * 0.56 - y2 * f * scale, depth];
  }
  // camera world position (computed once per frame)
  var camPos = [0, 0, 0];
  function updateCam() {
    var cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
    // invert: view space camera at (0,0,-camDist)
    var y2 = 0, z2 = -camDist;
    var y = y2 * cp - z2 * sp, z1 = y2 * sp + z2 * cp;
    var x1 = 0;
    var x = x1 * cy + z1 * sy, z = -x1 * sy + z1 * cy;
    camPos = [x + CX, y + CY, z + CZ];
  }

  /* -------------------------------------------------------------- rendering */
  var progress = 0, shownProgress = 0, blueprint = false, raf = 0;
  function ease(t) { return t < 0 ? 0 : t > 1 ? 1 : 1 - Math.pow(1 - t, 3); }
  function resize() {
    var r = canvas.getBoundingClientRect();
    W = Math.max(1, r.width); H = Math.max(1, r.height);
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    focal = camDist; // so f ~ 1 at the model centre
    scale = Math.min(W / 102, H / 66);
    draw();
  }
  function grid() {
    ctx.lineWidth = 1;
    ctx.strokeStyle = blueprint ? "rgba(160,190,240,.16)" : "rgba(19,41,92,.07)";
    ctx.beginPath();
    for (var g = -40; g <= 100; g += 5) {
      var a = project([g, -0.36, -40]), b = project([g, -0.36, 70]);
      ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]);
    }
    for (var h = -40; h <= 70; h += 5) {
      var c = project([-40, -0.36, h]), d2 = project([100, -0.36, h]);
      ctx.moveTo(c[0], c[1]); ctx.lineTo(d2[0], d2[1]);
    }
    ctx.stroke();
  }
  function draw() {
    if (!W) return;
    updateCam();
    ctx.clearRect(0, 0, W, H);
    grid();
    var list = [];
    var p = shownProgress;
    for (var i = 0; i < parts.length; i++) {
      var pt = parts[i];
      var t = reduceMotion ? (p >= pt.start + 0.001 ? 1 : 0) : ease((p - pt.start) / 0.22);
      if (t <= 0) continue;
      var dy = (1 - t) * (pt.f.flat ? 0 : 5);
      var alpha = (pt.f.alpha || 1) * Math.min(1, t * 1.4);
      for (var j = 0; j < pt.faces.length; j++) {
        var f = pt.faces[j];
        var v0 = f.v[0];
        var toCam = [camPos[0] - v0[0], camPos[1] - v0[1] - dy, camPos[2] - v0[2]];
        var facing = f.n[0] * toCam[0] + f.n[1] * toCam[1] + f.n[2] * toCam[2];
        if (!f.two && facing < 0 && !blueprint) continue;
        var scr = [], dsum = 0;
        for (var k = 0; k < f.v.length; k++) { var q = project(f.v[k], dy); scr.push(q); dsum += q[2]; }
        var nn = f.n; if (f.two && facing < 0) nn = [-nn[0], -nn[1], -nn[2]];
        list.push({ s: scr, d: dsum / f.v.length + (pt.f.flat ? 1000 : 0), part: pt, n: nn, a: alpha });
      }
    }
    list.sort(function (a, b) { return b.d - a.d; });
    ctx.lineJoin = "round";
    for (var m = 0; m < list.length; m++) {
      var it = list[m], s = it.s;
      ctx.beginPath(); ctx.moveTo(s[0][0], s[0][1]);
      for (var u = 1; u < s.length; u++) ctx.lineTo(s[u][0], s[u][1]);
      ctx.closePath();
      if (blueprint) {
        ctx.strokeStyle = it.part.c === C.girder || it.part.c === C.crane ? "rgba(255,170,120," + (0.9 * it.a) + ")" : "rgba(214,228,255," + (0.62 * it.a) + ")";
        ctx.lineWidth = it.part.f.flat ? 0.6 : 0.9;
        ctx.stroke();
      } else {
        ctx.fillStyle = shade(it.part.c, it.n, it.a);
        ctx.fill();
        if (it.part.k === "poly") { ctx.strokeStyle = "rgba(31,44,69," + (0.35 * it.a) + ")"; ctx.lineWidth = 0.8; ctx.stroke(); }
        else if (!it.part.f.flat) { ctx.strokeStyle = "rgba(14,31,69," + (0.12 * it.a) + ")"; ctx.lineWidth = 0.5; ctx.stroke(); }
        if (it.part.f.skylight) { // a light strip on some roof bays
          ctx.save(); ctx.clip();
          ctx.strokeStyle = "rgba(255,255,255," + (0.55 * it.a) + ")"; ctx.lineWidth = 3;
          var mA = [(s[0][0] + s[3][0]) / 2, (s[0][1] + s[3][1]) / 2], mB = [(s[1][0] + s[2][0]) / 2, (s[1][1] + s[2][1]) / 2];
          ctx.beginPath(); ctx.moveTo(mA[0], mA[1]); ctx.lineTo(mB[0], mB[1]); ctx.stroke(); ctx.restore();
        }
      }
    }
  }
  function loop() {
    raf = 0;
    var dp = progress - shownProgress, dyaw = yawTarget - yaw;
    if (reduceMotion) { shownProgress = progress; yaw = yawTarget; }
    else {
      shownProgress += Math.abs(dp) < 0.002 ? dp : dp * 0.18;
      yaw += Math.abs(dyaw) < 0.002 ? dyaw : dyaw * 0.14;
    }
    draw();
    if (shownProgress !== progress || yaw !== yawTarget) raf = requestAnimationFrame(loop);
  }
  function kick() { if (!raf) raf = requestAnimationFrame(loop); }

  /* --------------------------------------------------------- scroll + stage */
  var current = -1;
  function readScroll() {
    var vh = window.innerHeight, mark = vh * (window.innerWidth < 900 ? 0.8 : 0.55), total = 0;
    stagesEls.forEach(function (el) {
      var r = el.getBoundingClientRect();
      total += Math.max(0, Math.min(1, (mark - r.top) / Math.max(1, r.height)));
    });
    progress = Math.max(0, Math.min(N, total));
    var stage = Math.min(N - 1, Math.floor(progress));
    fills.forEach(function (f, i) { if (f) f.style.transform = "scaleX(" + Math.max(0, Math.min(1, progress - i)).toFixed(3) + ")"; });
    if (stage !== current) setStage(stage);
    kick();
  }
  function setStage(i) {
    current = i;
    barLinks.forEach(function (a, k) {
      a.classList.toggle("is-active", k === i);
      a.classList.toggle("is-done", k < i);
      if (k === i) a.setAttribute("aria-current", "step"); else a.removeAttribute("aria-current");
    });
    stagesEls.forEach(function (el, k) { el.classList.toggle("is-active", k === i); });
    if (card && STAGE_INFO[i]) {
      cardNum.textContent = "Stage " + String(i + 1).padStart(2, "0") + " of " + String(N).padStart(2, "0");
      cardTitle.textContent = STAGE_INFO[i].title;
      cardText.textContent = STAGE_INFO[i].text;
    }
    canvas.setAttribute("aria-label", "Illustrative concept model of an industrial building, stage " + (i + 1) + " of " + N + ": " + (STAGE_INFO[i] ? STAGE_INFO[i].title : "") + (blueprint ? ", blueprint view" : ""));
  }
  var ticking = false;
  window.addEventListener("scroll", function () {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () { ticking = false; readScroll(); });
  }, { passive: true });

  // progress bar: jump to a stage (to the point where that stage's text is in view)
  barLinks.forEach(function (a, i) {
    a.addEventListener("click", function (e) {
      var target = stagesEls[i]; if (!target) return;
      e.preventDefault();
      var r = target.getBoundingClientRect();
      var y = window.scrollY + r.top - window.innerHeight * (window.innerWidth < 900 ? 0.8 : 0.55) + Math.min(r.height * 0.85, r.height - 4);
      window.scrollTo({ top: Math.max(0, y), behavior: reduceMotion ? "auto" : "smooth" });
      if (history.replaceState) history.replaceState(null, "", "#" + target.id);
    });
  });

  /* --------------------------------------------------------------- controls */
  if (btnBlue) btnBlue.addEventListener("click", function () {
    blueprint = !blueprint;
    btnBlue.setAttribute("aria-pressed", String(blueprint));
    root.classList.toggle("is-blueprint", blueprint);
    setStage(current < 0 ? 0 : current);
    draw();
  });
  var STEP = Math.PI / 4;
  function turn(dir) { yawTarget += dir * STEP; kick(); }
  if (btnRot) {
    btnRot.addEventListener("click", function () { turn(1); });
    btnRot.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { e.preventDefault(); turn(-1); }
      else if (e.key === "ArrowRight") { e.preventDefault(); turn(1); }
    });
  }
  // drag to rotate (mouse, pen and touch; vertical touch movement still scrolls the page)
  var drag = null;
  canvas.addEventListener("pointerdown", function (e) {
    drag = { x: e.clientX, y: e.clientY, yaw: yawTarget, id: e.pointerId, moved: false };
  });
  canvas.addEventListener("pointermove", function (e) {
    if (!drag || e.pointerId !== drag.id) return;
    var dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (!drag.moved && Math.abs(dx) > 6 && Math.abs(dx) > Math.abs(dy)) { drag.moved = true; try { canvas.setPointerCapture(e.pointerId); } catch (er) {} }
    if (drag.moved) { yawTarget = drag.yaw + dx * 0.008; if (reduceMotion) yaw = yawTarget; kick(); }
  });
  function endDrag() { drag = null; }
  canvas.addEventListener("pointerup", endDrag);
  canvas.addEventListener("pointercancel", endDrag);

  /* ------------------------------------------------------------------ start */
  root.classList.add("build3d--js");
  var rt; window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(function () { resize(); readScroll(); }, 120); });
  resize();
  readScroll();
  shownProgress = progress;
  draw();
  // debugging and static-picture rendering hook
  window.__procon3d = { set: function (p, opts) { progress = shownProgress = p; if (opts && "yaw" in opts) yaw = yawTarget = opts.yaw; if (opts && "blueprint" in opts) { blueprint = opts.blueprint; } draw(); }, parts: parts.length };
})();

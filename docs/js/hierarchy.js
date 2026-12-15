/*
 * The Methexis armillary: nine rings in three triads, after the nine orders of
 * the celestial hierarchy, turning about a still centre. Pure 2D canvas with
 * the projection done by hand, so lines stay hairline-crisp at any pixel
 * density and there is nothing to download.
 *
 *   const rig = Hierarchy.mount(canvas, { line: '#ffffff', bead: '#f2c14e' });
 *   rig.pause(); rig.play(); rig.setYaw(a); rig.destroy();
 */
(function (global) {
  'use strict';

  var TAU = Math.PI * 2;

  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }

  function mount(canvas, options) {
    var o = options || {};
    var line = o.line || '#ffffff';
    var bead = o.bead || '#f2c14e';
    var glow = o.glow || '#f6d76b';
    var autoRotate = o.autoRotate !== false;
    var idle = o.idle !== false;                 /* precession and beads */
    var speed = o.speed || 0.05;                 /* rad/s of the slow global turn */
    var maxDpr = o.maxPixelRatio || 2;
    var ctx = canvas.getContext('2d');
    if (!ctx) return null;

    /* --- the rings ----------------------------------------------------------
       Three triads of three. Each triad shares an inclination and precesses
       about the vertical at its own rate and sense; within a triad the rings
       are set 120 degrees apart, so the assembly never quite repeats. */
    var rings = [];
    /* incl is measured from the vertical (picture) plane: 0 is a meridian,
       1.57 a flat equatorial ring. Outer rings stand up, inner ones lie down. */
    var triads = [
      { incl: 1.15, rate: 0.16, radii: [0.40, 0.46, 0.52] },
      { incl: 0.70, rate: -0.11, radii: [0.62, 0.68, 0.74] },
      { incl: 0.25, rate: 0.075, radii: [0.86, 0.92, 0.98] }
    ];
    triads.forEach(function (t, ti) {
      t.radii.forEach(function (r, k) {
        rings.push({
          r: r, incl: t.incl, rate: t.rate,
          az0: ti * 0.35 + k * (TAU / 3),
          bead0: Math.random() * TAU,
          beadRate: (0.10 + 0.05 * k) * (ti % 2 ? -1 : 1),
          weight: 0.85 + 0.25 * k
        });
      });
    });
    var SEG = 120;

    /* --- state --------------------------------------------------------------- */
    var S = { yaw: o.startYaw || 0, pitch: o.startPitch || 0.28, vyaw: 0, vpitch: 0, t: 0 };
    var paused = false, visible = true, raf = 0, last = 0, sizeDirty = true, W = 0, H = 0, dpr = 1;
    var dragging = false, dragId = null, lastX = 0, lastY = 0, lastMove = 0, moved = 0;

    function resize() {
      var rect = canvas.getBoundingClientRect();
      dpr = Math.min(global.devicePixelRatio || 1, maxDpr);
      W = Math.max(1, Math.round(rect.width * dpr));
      H = Math.max(1, Math.round(rect.height * dpr));
      if (canvas.width !== W) canvas.width = W;
      if (canvas.height !== H) canvas.height = H;
      sizeDirty = false;
    }

    /* Rotation helpers on plain arrays [x, y, z]. */
    function rotX(p, a) { var c = Math.cos(a), s = Math.sin(a), y = p[1], z = p[2]; p[1] = c * y - s * z; p[2] = s * y + c * z; }
    function rotY(p, a) { var c = Math.cos(a), s = Math.sin(a), x = p[0], z = p[2]; p[0] = c * x + s * z; p[2] = -s * x + c * z; }

    var pt = [0, 0, 0];
    var xs = new Float32Array(SEG + 1), ys = new Float32Array(SEG + 1), zs = new Float32Array(SEG + 1);

    function draw() {
      if (sizeDirty) resize();
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.clearRect(0, 0, W, H);
      var cx = W / 2, cy = H / 2;
      var R = Math.min(W, H) * 0.44;          /* pixels per world unit at z = 0 */
      var D = 3.6;                            /* camera distance in world units */
      var t = S.t;

      /* the still centre: a soft light rather than a body */
      var g = ctx.createRadialGradient(cx, cy, 0, cx, cy, R * 0.22);
      g.addColorStop(0, hexA(glow, 0.95)); g.addColorStop(0.35, hexA(glow, 0.35)); g.addColorStop(1, hexA(glow, 0));
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, R * 0.22, 0, TAU); ctx.fill();
      ctx.fillStyle = hexA(glow, 1); ctx.beginPath(); ctx.arc(cx, cy, R * 0.028, 0, TAU); ctx.fill();

      /* the graduated horizon ring, fixed in the picture plane */
      ctx.strokeStyle = hexA(line, 0.28); ctx.lineWidth = dpr * 0.8;
      ctx.beginPath(); ctx.arc(cx, cy, R * 1.06, 0, TAU); ctx.stroke();
      ctx.lineWidth = dpr;
      for (var k = 0; k < 72; k++) {
        var a = k * TAU / 72, long = k % 6 === 0, r0 = R * 1.06, r1 = R * (long ? 1.115 : 1.085);
        ctx.strokeStyle = hexA(line, long ? 0.6 : 0.3);
        ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0);
        ctx.lineTo(cx + Math.cos(a) * r1, cy + Math.sin(a) * r1); ctx.stroke();
      }

      ctx.lineCap = 'round';
      for (var i = 0; i < rings.length; i++) {
        var rg = rings[i], az = rg.az0 + rg.rate * t;
        /* project the ring */
        for (var s = 0; s <= SEG; s++) {
          var ph = s * TAU / SEG;
          pt[0] = Math.cos(ph) * rg.r; pt[1] = Math.sin(ph) * rg.r; pt[2] = 0;
          rotX(pt, rg.incl); rotY(pt, az);          /* the ring's own orientation */
          rotY(pt, S.yaw); rotX(pt, S.pitch);        /* the viewer's turn */
          var f = D / (D - pt[2]);
          xs[s] = cx + pt[0] * R * f; ys[s] = cy - pt[1] * R * f; zs[s] = pt[2];
        }
        /* draw in short runs so alpha and weight can follow depth */
        for (s = 0; s < SEG; s += 4) {
          var zm = (zs[s] + zs[s + 4 > SEG ? SEG : s + 4]) * 0.5;
          var depth = clamp((zm + 1) / 2, 0, 1);
          ctx.strokeStyle = hexA(line, 0.22 + 0.7 * depth);
          ctx.lineWidth = dpr * rg.weight * (0.6 + 0.9 * depth);
          ctx.beginPath(); ctx.moveTo(xs[s], ys[s]);
          for (var q = 1; q <= 4 && s + q <= SEG; q++) ctx.lineTo(xs[s + q], ys[s + q]);
          ctx.stroke();
        }
        /* the bead that travels the ring: one intelligence per order */
        var bph = rg.bead0 + rg.beadRate * t;
        pt[0] = Math.cos(bph) * rg.r; pt[1] = Math.sin(bph) * rg.r; pt[2] = 0;
        rotX(pt, rg.incl); rotY(pt, az); rotY(pt, S.yaw); rotX(pt, S.pitch);
        var bf = D / (D - pt[2]), bd = clamp((pt[2] + 1) / 2, 0, 1);
        ctx.fillStyle = hexA(bead, 0.45 + 0.55 * bd);
        ctx.beginPath(); ctx.arc(cx + pt[0] * R * bf, cy - pt[1] * R * bf, dpr * (1.6 + 2.2 * bd), 0, TAU); ctx.fill();
      }
    }

    var hexCache = {};
    function hexA(hex, a) {
      var key = hex + a.toFixed(3);
      if (hexCache[key]) return hexCache[key];
      var h = hex.replace('#', ''), r = parseInt(h.substr(0, 2), 16), gg = parseInt(h.substr(2, 2), 16), b = parseInt(h.substr(4, 2), 16);
      return (hexCache[key] = 'rgba(' + r + ',' + gg + ',' + b + ',' + a.toFixed(3) + ')');
    }

    /* --- the clock ------------------------------------------------------------ */
    function frame(now) {
      raf = 0;
      var dt = last ? Math.min(0.05, (now - last) / 1000) : 0; last = now;
      if (idle) S.t += dt;
      if (!dragging) {
        if (autoRotate) S.yaw += speed * dt;
        S.yaw += S.vyaw * dt; S.pitch = clamp(S.pitch + S.vpitch * dt, -1.2, 1.2);
        var damp = Math.exp(-3.2 * dt); S.vyaw *= damp; S.vpitch *= damp;
        if (Math.abs(S.vyaw) < 0.002) S.vyaw = 0;
        if (Math.abs(S.vpitch) < 0.002) S.vpitch = 0;
      }
      draw();
      var moving = idle || autoRotate || dragging || S.vyaw || S.vpitch;
      if (moving && !paused && visible) raf = global.requestAnimationFrame(frame);
      else last = 0;
    }
    function kick() { if (!raf && !paused && visible) raf = global.requestAnimationFrame(frame); }

    /* --- input ---------------------------------------------------------------- */
    function onDown(e) {
      if (e.button != null && e.button !== 0) return;
      dragging = true; dragId = e.pointerId; moved = 0;
      lastX = e.clientX; lastY = e.clientY; lastMove = performance.now();
      S.vyaw = S.vpitch = 0;
      try { canvas.setPointerCapture(e.pointerId); } catch (err) {}
      canvas.classList.add('is-grabbing'); kick();
    }
    function onMove(e) {
      if (!dragging || e.pointerId !== dragId) return;
      var rect = canvas.getBoundingClientRect(), k = 3.2 / Math.max(1, rect.width);
      var dx = e.clientX - lastX, dy = e.clientY - lastY, now = performance.now(), dt = Math.max(1, now - lastMove) / 1000;
      moved += Math.abs(dx) + Math.abs(dy);
      S.yaw += dx * k; S.pitch = clamp(S.pitch + dy * k, -1.2, 1.2);
      S.vyaw = dx * k / dt; S.vpitch = dy * k / dt;
      lastX = e.clientX; lastY = e.clientY; lastMove = now; kick();
    }
    function onUp(e) {
      if (!dragging || e.pointerId !== dragId) return;
      dragging = false; canvas.classList.remove('is-grabbing');
      if (performance.now() - lastMove > 90) S.vyaw = S.vpitch = 0;  /* held still before release: no fling */
      S.vyaw = clamp(S.vyaw, -6, 6); S.vpitch = clamp(S.vpitch, -6, 6);
      try { canvas.releasePointerCapture(e.pointerId); } catch (err) {}
      kick();
    }
    canvas.addEventListener('pointerdown', onDown);
    canvas.addEventListener('pointermove', onMove);
    canvas.addEventListener('pointerup', onUp);
    canvas.addEventListener('pointercancel', onUp);
    canvas.style.touchAction = 'none';

    var ro = null, io = null;
    if (global.ResizeObserver) { ro = new ResizeObserver(function () { sizeDirty = true; kick(); if (paused || !visible) { draw(); } }); ro.observe(canvas); }
    if (global.IntersectionObserver) {
      io = new IntersectionObserver(function (entries) { visible = entries[0].isIntersecting; if (visible) kick(); });
      io.observe(canvas);
    }

    draw(); kick();

    return {
      pause: function () { paused = true; if (raf) { global.cancelAnimationFrame(raf); raf = 0; } last = 0; },
      play: function () { paused = false; kick(); },
      isPaused: function () { return paused; },
      setIdle: function (v) { idle = !!v; autoRotate = !!v; kick(); },
      setYaw: function (a) { S.yaw = a; if (paused) draw(); else kick(); },
      getYaw: function () { return S.yaw; },
      nudge: function (dyaw, dpitch) { S.yaw += dyaw || 0; S.pitch = clamp(S.pitch + (dpitch || 0), -1.2, 1.2); if (paused) draw(); else kick(); },
      renderNow: function () { sizeDirty = true; draw(); },
      destroy: function () {
        this.pause();
        canvas.removeEventListener('pointerdown', onDown); canvas.removeEventListener('pointermove', onMove);
        canvas.removeEventListener('pointerup', onUp); canvas.removeEventListener('pointercancel', onUp);
        if (ro) ro.disconnect(); if (io) io.disconnect();
      }
    };
  }

  global.Hierarchy = { mount: mount };
})(window);

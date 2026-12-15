/* Methexis Institute: page behaviour. All of it is progressive enhancement. */
(function () {
  'use strict';
  var root = document.documentElement;
  root.classList.remove('no-js');

  var year = document.querySelector('.year');
  if (year) year.textContent = String(new Date().getFullYear());

  /* --- the menu on narrow screens ------------------------------------------ */
  var toggle = document.querySelector('.menu-toggle'), nav = document.getElementById('nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.textContent = open ? 'Close' : 'Menu';
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) { toggle.click(); toggle.focus(); }
    });
  }

  /* --- the armillary on the front page --------------------------------------- */
  var canvas = document.getElementById('rig');
  if (!canvas) return;
  if (!window.Hierarchy || !canvas.getContext || !canvas.getContext('2d')) { root.classList.add('no-rig'); return; }

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var rig;
  try {
    rig = Hierarchy.mount(canvas, {
      line: '#ffffff', bead: '#f2c14e', glow: '#f6d76b',
      autoRotate: !reduce.matches, idle: !reduce.matches, startYaw: 0.4, startPitch: 0.3
    });
  } catch (err) { root.classList.add('no-rig'); return; }
  if (!rig) { root.classList.add('no-rig'); return; }

  var pause = document.querySelector('.pause');
  function reflect() {
    if (!pause) return;
    var p = rig.isPaused();
    pause.setAttribute('aria-pressed', p ? 'true' : 'false');
    pause.textContent = p ? 'Resume' : 'Pause';
  }
  if (pause) pause.addEventListener('click', function () { if (rig.isPaused()) rig.play(); else rig.pause(); reflect(); });
  if (reduce.matches) rig.pause();
  reflect();
  var onPref = function () { rig.setIdle(!reduce.matches); if (reduce.matches) rig.pause(); reflect(); };
  if (reduce.addEventListener) reduce.addEventListener('change', onPref); else if (reduce.addListener) reduce.addListener(onPref);

  /* keyboard: the sphere can be turned without a pointer */
  canvas.setAttribute('tabindex', '0');
  canvas.setAttribute('aria-label', canvas.getAttribute('aria-label') + ' Use the arrow keys to turn it.');
  canvas.addEventListener('keydown', function (e) {
    var s = e.shiftKey ? 0.5 : 0.18;
    if (e.key === 'ArrowLeft') { rig.nudge(-s, 0); e.preventDefault(); }
    else if (e.key === 'ArrowRight') { rig.nudge(s, 0); e.preventDefault(); }
    else if (e.key === 'ArrowUp') { rig.nudge(0, -s); e.preventDefault(); }
    else if (e.key === 'ArrowDown') { rig.nudge(0, s); e.preventDefault(); }
  });
})();

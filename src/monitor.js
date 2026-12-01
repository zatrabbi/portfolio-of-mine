(function () {
  // NanoSense vitals monitor: simulated signals that illustrate what the wristband watches.
  var cv = document.getElementById('vitals');
  if (!cv || !cv.getContext) return;
  var ctx = cv.getContext('2d');
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var el = function (id) { return document.getElementById(id); };
  var out = { hr: el('v-hr'), spo2: el('v-spo2'), g: el('v-g'), state: el('v-state'), detail: el('v-detail'), steps: document.querySelectorAll('.flow__step') };
  var COLORS = { ecg: '#39FF88', pleth: '#2BE4FF', acc: '#FFD23F', alert: '#FF4D6D' };
  var SPEED = 110;           // px per second of signal
  var W = 0, H = 0, dpr = 1, x = 0, prev = null;
  var t = 0, fallAt = 6, mode = 'auto';
  var lastTs = null, running = true, visible = true;
  var sweep = document.getElementById('v-sweep');

  function gauss(p, mu, s, a) { var d = (p - mu) / s; return a * Math.exp(-d * d / 2); }
  function rnd(seed) { var v = Math.sin(seed * 12.9898) * 43758.5453; return v - Math.floor(v); }

  function sinceFall() { return fallAt == null ? -1 : t - fallAt; }
  function hrNow() {
    var f = sinceFall();
    if (f < 0) return 76 + 2 * Math.sin(t * 0.4);
    return 76 + Math.min(36, f * 9) - Math.max(0, f - 12) * 1.2;
  }
  function spo2Now() { var f = sinceFall(); return f < 0 ? 98 : Math.max(94, 98 - f * 0.5); }
  var beat = 0, lastT = 0;
  function ecg(tt) { // PQRST shape driven by the current heart rate
    var p = beat % 1;
    return gauss(p, .10, .025, .12) + gauss(p, .19, .008, -.12) + gauss(p, .21, .010, 1) +
           gauss(p, .235, .010, -.28) + gauss(p, .42, .045, .28) + (rnd(tt * 50) - .5) * .02;
  }
  function pleth(tt) {
    var p = (beat + .82) % 1;
    return gauss(p, .18, .07, 1) + gauss(p, .42, .06, .32) + (rnd(tt * 37) - .5) * .015;
  }
  function accel(tt) { // |a| in g
    var f = sinceFall();
    if (f < -0.35 || f > 3) return (f > 3 ? 1 + (rnd(tt * 91) - .5) * .02 : 1 + Math.sin(tt * 7) * .08 + (rnd(tt * 91) - .5) * .12);
    if (f < 0) return 0.25 + (rnd(tt * 91) - .5) * .05;          // free fall
    if (f < 0.12) return 3.4 - f * 6;                             // impact
    if (f < 1.2) return 1 + Math.sin(f * 30) * 0.9 * Math.exp(-f * 3);
    return 1 + (rnd(tt * 91) - .5) * .03;                         // lying still
  }

  function resize() {
    var r = cv.getBoundingClientRect();
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = Math.max(280, r.width); H = Math.max(200, r.height);
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H); x = 0; prev = null;
  }
  function lanes() { var h = H / 3; return [{ k: 'ecg', y: h * .62, a: h * .42 }, { k: 'pleth', y: h * 1.72, a: h * .34 }, { k: 'acc', y: h * 2.86, a: h * .19 }]; }

  function sample(tt) { return { ecg: ecg(tt), pleth: pleth(tt), acc: accel(tt) }; }

  function drawStep(dt) {
    var steps = Math.max(1, Math.ceil(dt * SPEED / 2));
    var L = lanes();
    for (var i = 0; i < steps; i++) {
      var sdt = dt / steps; t += sdt; beat += sdt * hrNow() / 60;
      var nx = x + sdt * SPEED, s = sample(t);
      if (nx >= W) { nx = 0; x = 0; prev = null; }
      ctx.clearRect(x + 1, 0, 18, H);
      if (prev) {
        L.forEach(function (ln) {
          var y0 = ln.k === 'acc' ? ln.y - (prev[ln.k] - 1) * ln.a : ln.y - prev[ln.k] * ln.a;
          var y1 = ln.k === 'acc' ? ln.y - (s[ln.k] - 1) * ln.a : ln.y - s[ln.k] * ln.a;
          var c = COLORS[ln.k];
          if (ln.k === 'acc' && s.acc > 2) c = COLORS.alert;
          ctx.strokeStyle = c; ctx.lineWidth = 2; ctx.shadowColor = c; ctx.shadowBlur = 10;
          ctx.beginPath(); ctx.moveTo(x, y0); ctx.lineTo(nx, y1); ctx.stroke();
        });
      }
      prev = s; x = nx;
    }
    ctx.shadowBlur = 0;
    if (sweep) sweep.style.transform = 'translateX(' + x + 'px)';
  }

  var lastState = '', lastStep = -1, live = el('v-live');
  var spoken = ['Monitoring normally.', 'Fall detected.', 'Buzzer warning: 15 seconds to cancel a false alarm.', 'SOS sent to family members.'];
  function setState(k, detail, step) {
    if (k + detail === lastState) return; lastState = k + detail;
    if (step !== lastStep) { lastStep = step; if (live && mode === 'manual') live.textContent = 'Simulation: ' + spoken[step]; }
    out.state.textContent = k; out.detail.textContent = detail;
    cv.parentNode.parentNode.setAttribute('data-state', step >= 2 ? 'alert' : 'ok');
    out.steps.forEach(function (s, i) { s.classList.toggle('is-on', i <= step); s.classList.toggle('is-now', i === step); });
  }
  function readouts() {
    out.hr.textContent = Math.round(hrNow());
    out.spo2.textContent = Math.round(spo2Now());
    var f = sinceFall(), peak = (f >= 0 && f < 15.4) ? 3.4 : accel(t);
    out.g.textContent = peak.toFixed(2);
    if (f < -0.35) setState('MONITORING', 'Motion and pulse read every moment, on the wrist', 0);
    else if (f < 0.4) setState('FALL DETECTED', 'Free fall, then a 3.4 g impact · model decided in 2.9 ms', 1);
    else if (f < 15.4) setState('BUZZER · ' + Math.ceil(15.4 - f) + ' s', 'Press twice to cancel a false alarm', 2);
    else setState('SOS SENT', 'SMS to 3 family members · GPS, heart rate, SpO₂', 3);
  }

  function frame(ts) {
    if (!running) return;
    if (lastTs == null) lastTs = ts;
    var dt = Math.min(0.05, (ts - lastTs) / 1000); lastTs = ts;
    if (visible && !document.hidden) {
      drawStep(dt); readouts();
      if (mode === 'auto' && sinceFall() > 24) { fallAt = t + 6; }
    }
    requestAnimationFrame(frame);
  }

  function staticFrame() { // reduced motion: draw one still window with a fall in it
    resize(); t = 0; beat = 0; fallAt = (W / SPEED) * 0.62; prev = null; x = 0;
    var total = W / SPEED - 0.05; drawStep(total); t = fallAt + 0.2; readouts();
    ctx.clearRect(x + 1, 0, W, H);
  }

  var btn = el('v-fall');
  if (btn) btn.addEventListener('click', function () {
    if (reduce) { staticFrame(); return; }
    var f = sinceFall(); if (f >= 0 && f < 18) { fallAt = null; }
    fallAt = t + 0.4; mode = 'manual';
    setTimeout(function () { mode = 'auto'; }, 25000);
  });

  window.addEventListener('resize', function () { reduce ? staticFrame() : resize(); });
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; lastTs = null; }).observe(cv);
  if (reduce) { staticFrame(); }
  else { resize(); drawStep(W / SPEED * 0.6); readouts(); requestAnimationFrame(frame); }
})();

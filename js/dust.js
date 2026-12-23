/* Footer "Let's build": each letter breaks into pixel dust under the pointer
   and reassembles when the pointer leaves it. At rest the crisp HTML text is shown;
   a letter switches to canvas particles only while it is in motion.
   Touch: a tap breaks the letter for a moment. Reduced motion: plain text. */
(() => {
  const el = document.querySelector('[data-dust]');
  if (!el) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // split into letter spans (keeps the text readable to screen readers)
  const text = el.textContent;
  el.setAttribute('aria-label', text);
  el.textContent = '';
  const spans = [...text].map(c => {
    const s = document.createElement('span');
    s.className = 'ch';
    s.setAttribute('aria-hidden', 'true');
    s.textContent = c;
    el.appendChild(s);
    return s;
  });

  // fit the line to the container width
  function fit() {
    el.style.fontSize = '';
    const avail = el.parentElement.clientWidth;
    const base = parseFloat(getComputedStyle(el).fontSize);
    const w = spans[spans.length - 1].getBoundingClientRect().right - spans[0].getBoundingClientRect().left;
    el.style.fontSize = (base * avail / w * 0.995) + 'px';
  }

  if (reduce) { (document.fonts ? document.fonts.ready : Promise.resolve()).then(fit); addEventListener('resize', fit); return; }

  const cv = document.createElement('canvas');
  cv.className = 'dust-canvas';
  cv.setAttribute('aria-hidden', 'true');
  el.appendChild(cv);
  const ctx = cv.getContext('2d');
  const dpr = Math.min(2, devicePixelRatio || 1);

  let letters = [];      // { span, parts: Float32Array, n, state, t, settled }
  let padX = 0, padT = 0, step = 3, fs = 100;
  let raf = 0, last = 0, hover = -1;

  // particle layout per letter: hx, hy, x, y, vx, vy, alpha, delay, seed
  const F = 9;

  function build() {
    fit();
    const er = el.getBoundingClientRect();
    fs = parseFloat(el.style.fontSize);
    step = Math.max(2, Math.round(fs / 110));
    padX = fs * 0.15; padT = fs * 0.7;
    const cw = er.width + padX * 2, ch = er.height + padT + fs * 0.1;
    cv.style.left = -padX + 'px';
    cv.style.top = -padT + 'px';
    cv.style.width = cw + 'px';
    cv.style.height = ch + 'px';
    cv.width = Math.round(cw * dpr);
    cv.height = Math.round(ch * dpr);

    // render the letters once at css scale and sample the ink
    const off = document.createElement('canvas');
    off.width = Math.ceil(cw); off.height = Math.ceil(ch);
    const o = off.getContext('2d');
    const cs = getComputedStyle(el);
    o.font = `${cs.fontWeight} ${fs}px ${cs.fontFamily}`;
    o.textBaseline = 'alphabetic';
    o.fillStyle = '#fff';

    // baseline from the DOM: a zero-height inline-block sits on it
    const mk = document.createElement('span');
    mk.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline';
    el.insertBefore(mk, cv);
    const baseY = mk.getBoundingClientRect().top - er.top + padT;
    mk.remove();

    letters = spans.map(span => {
      const r = span.getBoundingClientRect();
      const x0 = r.left - er.left + padX;
      return { span, x0, w: r.width, parts: null, n: 0, state: 0, t: 0, settled: true };
    });

    letters.forEach(L => {
      if (!L.span.textContent.trim()) return;
      o.clearRect(0, 0, off.width, off.height);
      o.fillText(L.span.textContent, L.x0, baseY);
      const sx = Math.max(0, Math.floor(L.x0 - fs * 0.1));
      const sw = Math.min(off.width - sx, Math.ceil(L.w + fs * 0.25));
      const img = o.getImageData(sx, 0, sw, off.height).data;
      const pts = [];
      for (let y = 0; y < off.height; y += step) {
        for (let x = 0; x < sw; x += step) {
          if (img[(y * sw + x) * 4 + 3] > 120) pts.push(sx + x, y);
        }
      }
      const n = pts.length / 2;
      const p = new Float32Array(n * F);
      const minX = sx, wid = sw;
      for (let i = 0; i < n; i++) {
        const hx = pts[i * 2], hy = pts[i * 2 + 1], b = i * F;
        p[b] = hx; p[b + 1] = hy; p[b + 2] = hx; p[b + 3] = hy;
        p[b + 6] = 1;
        // sweep left→right and bottom→top, plus a little randomness
        p[b + 7] = ((hx - minX) / wid) * 0.32 + (1 - hy / off.height) * 0.12 + Math.random() * 0.14;
        p[b + 8] = Math.random() * 1000;
      }
      L.parts = p; L.n = n;
    });
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    draw();
  }

  function setActive(i) {
    if (i === hover) return;
    if (hover >= 0) letters[hover].state = 0;
    hover = i;
    if (i >= 0 && letters[i] && letters[i].n) {
      const L = letters[i];
      if (L.state !== 1) { L.state = 1; L.t = 0; }
      L.settled = false;
      L.span.classList.add('is-off');
    }
    kick();
  }

  function update(dt) {
    let busy = false;
    for (const L of letters) {
      if (!L.n || L.settled) continue;
      busy = true;
      L.t += dt;
      const p = L.parts;
      let home = true;
      if (L.state === 1) {
        for (let i = 0; i < L.n; i++) {
          const b = i * F;
          if (L.t < p[b + 7]) continue;
          if (p[b + 6] <= 0) continue;
          const s = p[b + 8];
          if (p[b + 4] === 0 && p[b + 5] === 0) {           // just released
            p[b + 4] = (Math.random() - 0.2) * fs * 0.25;
            p[b + 5] = -(0.1 + Math.random() * 0.35) * fs;
          }
          // wind up and to the right, with a wobble
          p[b + 4] += (fs * 0.9 + Math.sin(L.t * 6 + s) * fs * 1.2) * dt;
          p[b + 5] += (-fs * 0.6 + Math.cos(L.t * 5 + s) * fs * 0.8) * dt;
          p[b + 2] += p[b + 4] * dt;
          p[b + 3] += p[b + 5] * dt;
          p[b + 6] -= dt * (0.9 + (s % 1) * 0.9);
        }
      } else {
        const k = 1 - Math.exp(-dt * 7);
        for (let i = 0; i < L.n; i++) {
          const b = i * F;
          if (p[b + 6] <= 0) {
            // respawn a burnt-out particle near where it vanished, faded out
            p[b + 2] = p[b] + (p[b + 2] - p[b]) * 0.6;
            p[b + 3] = p[b + 1] + (p[b + 3] - p[b + 1]) * 0.6;
            p[b + 6] = 0.001;
          }
          p[b + 4] = p[b + 5] = 0;
          p[b + 2] += (p[b] - p[b + 2]) * k;
          p[b + 3] += (p[b + 1] - p[b + 3]) * k;
          p[b + 6] += (1 - p[b + 6]) * k;
          if (Math.abs(p[b] - p[b + 2]) > 0.4 || Math.abs(p[b + 1] - p[b + 3]) > 0.4 || p[b + 6] < 0.97) home = false;
        }
        if (home) {
          for (let i = 0; i < L.n; i++) {
            const b = i * F;
            p[b + 2] = p[b]; p[b + 3] = p[b + 1]; p[b + 6] = 1; p[b + 4] = p[b + 5] = 0;
          }
          L.settled = true;
          L.span.classList.remove('is-off');
        }
      }
    }
    return busy;
  }

  function draw() {
    ctx.clearRect(0, 0, cv.width, cv.height);
    ctx.fillStyle = '#fff';
    for (const L of letters) {
      if (!L.n || L.settled) continue;
      const p = L.parts;
      for (let i = 0; i < L.n; i++) {
        const b = i * F, a = p[b + 6];
        if (a <= 0.01) continue;
        ctx.globalAlpha = a;
        const sz = step * (0.45 + 0.55 * a) + 0.35;   // pixels shrink into dust as they fade
        ctx.fillRect(p[b + 2], p[b + 3], sz, sz);
      }
    }
    ctx.globalAlpha = 1;
  }

  function frame(now) {
    const dt = Math.min(0.05, (now - (last || now)) / 1000);
    last = now;
    const busy = update(dt);
    draw();
    raf = busy ? requestAnimationFrame(frame) : 0;
    if (!busy) last = 0;
  }
  const kick = () => { if (!raf) raf = requestAnimationFrame(frame); };

  function letterAt(x, y) {
    const er = el.getBoundingClientRect();
    if (y < er.top - fs * 0.05 || y > er.bottom + fs * 0.05) return -1;
    for (let i = 0; i < letters.length; i++) {
      const r = letters[i].span.getBoundingClientRect();
      if (x >= r.left && x < r.right) return letters[i].n ? i : -1;
    }
    return -1;
  }

  el.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') setActive(letterAt(e.clientX, e.clientY)); });
  el.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') setActive(-1); });
  let tapT = 0;
  el.addEventListener('pointerdown', e => {
    if (e.pointerType === 'mouse') return;
    setActive(letterAt(e.clientX, e.clientY));
    clearTimeout(tapT);
    tapT = setTimeout(() => setActive(-1), 1100);
  });

  let rt = 0, lastW = innerWidth;
  addEventListener('resize', () => {
    if (innerWidth === lastW) return;   // ignore mobile toolbar height changes
    lastW = innerWidth;
    clearTimeout(rt);
    rt = setTimeout(() => { hover = -1; spans.forEach(s => s.classList.remove('is-off')); build(); }, 150);
  });

  (document.fonts ? document.fonts.ready : Promise.resolve()).then(build);
})();

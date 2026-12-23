/* Hero portrait: 1-bit ordered (Bayer) dither drawn on a canvas over the photo.
   Under the pointer a lens with a dithered edge reveals the real photograph.
   Touch: a tap opens the lens for a moment. Without canvas the plain photo stays. */
(() => {
  const fig = document.querySelector('[data-dither]');
  if (!fig) return;
  const img = fig.querySelector('img');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const CELL = innerWidth < 768 ? 2 : 3;   // css px per dither pixel
  const POS_X = 0.34, POS_Y = 0.5; // matches object-position in CSS
  const B = [0,32,8,40,2,34,10,42,48,16,56,24,50,18,58,26,12,44,4,36,14,46,6,38,60,28,52,20,62,30,54,22,3,35,11,43,1,33,9,41,51,19,59,27,49,17,57,25,15,47,7,39,13,45,5,37,63,31,55,23,61,29,53,21]
    .map(v => (v + 0.5) / 64);

  const cv = document.createElement('canvas');
  cv.setAttribute('aria-hidden', 'true');
  const ctx = cv.getContext('2d');
  let W = 0, H = 0, lum = null, out = null;

  // lens state (in dither-pixel units)
  let mx = 0, my = 0, tx = 0, ty = 0, rad = 0, radT = 0, intro = reduce ? 1 : 0;
  let last = 0, raf = 0, tapTimer = 0;

  function build() {
    const r = img.getBoundingClientRect();
    if (!r.width || !img.naturalWidth) return false;
    const w = r.width - 2, h = r.height - 2;   // inside the 1px border
    W = Math.max(1, Math.round(w / CELL));
    H = Math.max(1, Math.round(h / CELL));
    cv.width = W; cv.height = H;
    cv.style.width = w + 'px';
    cv.style.height = h + 'px';

    // cover-fit the photo into W×H and read luminance
    const off = document.createElement('canvas');
    off.width = W; off.height = H;
    const o = off.getContext('2d');
    const s = Math.max(W / img.naturalWidth, H / img.naturalHeight);
    const dw = img.naturalWidth * s, dh = img.naturalHeight * s;
    o.drawImage(img, (W - dw) * POS_X, (H - dh) * POS_Y, dw, dh);
    let data;
    try { data = o.getImageData(0, 0, W, H).data; } catch (e) { return false; }
    lum = new Float32Array(W * H);
    for (let i = 0; i < W * H; i++) {
      let l = (0.299 * data[i * 4] + 0.587 * data[i * 4 + 1] + 0.114 * data[i * 4 + 2]) / 255;
      l = Math.min(1, Math.max(0, (l - 0.04) * 1.35));  // lift contrast a touch
      lum[i] = Math.pow(l, 0.9);
    }
    out = ctx.createImageData(W, H);
    return true;
  }

  function draw() {
    if (!lum) return;
    const d = out.data;
    const r = rad, r2in = (r * 0.55) ** 2, r2 = r * r;
    for (let y = 0; y < H; y++) {
      for (let x = 0; x < W; x++) {
        const i = y * W + x, th = B[(y & 7) * 8 + (x & 7)];
        let a = 255;
        if (r > 0.5) {
          const dx = x - mx, dy = y - my, dd = dx * dx + dy * dy;
          if (dd < r2) {
            // 1 in the core, falls to 0 at the rim; the rim itself is dithered
            const k = dd < r2in ? 1 : 1 - (Math.sqrt(dd) - r * 0.55) / (r * 0.45);
            if (k > th) a = 0;
          }
        }
        const on = lum[i] * intro > th;
        const p = i * 4;
        d[p] = d[p + 1] = d[p + 2] = on ? 255 : 0;
        d[p + 3] = a;
      }
    }
    ctx.putImageData(out, 0, 0);
  }

  function frame(now) {
    const dt = Math.min(0.05, (now - (last || now)) / 1000);
    last = now;
    const k = 1 - Math.exp(-dt * 10);
    mx += (tx - mx) * k; my += (ty - my) * k;
    rad += (radT - rad) * (1 - Math.exp(-dt * 7));
    if (intro < 1) intro = Math.min(1, intro + dt / 1.4);
    draw();
    const moving = Math.abs(tx - mx) > 0.2 || Math.abs(ty - my) > 0.2 || Math.abs(radT - rad) > 0.3 || intro < 1;
    raf = moving ? requestAnimationFrame(frame) : 0;
    if (!moving) last = 0;
  }
  const kick = () => { if (!raf) raf = requestAnimationFrame(frame); };

  function toLocal(e) {
    const r = cv.getBoundingClientRect();
    return [(e.clientX - r.left) / CELL, (e.clientY - r.top) / CELL];
  }
  const lensR = () => Math.max(W, H) * 0.24;

  cv.addEventListener('pointerenter', e => {
    if (e.pointerType !== 'mouse') return;
    [tx, ty] = toLocal(e); mx = tx; my = ty; radT = lensR(); kick();
  });
  cv.addEventListener('pointermove', e => {
    if (e.pointerType !== 'mouse') return;
    [tx, ty] = toLocal(e); radT = lensR(); kick();
  });
  cv.addEventListener('pointerleave', e => {
    if (e.pointerType !== 'mouse') return;
    radT = 0; kick();
  });
  cv.addEventListener('pointerdown', e => {
    if (e.pointerType === 'mouse') return;
    [tx, ty] = toLocal(e); mx = tx; my = ty; radT = lensR() * 1.2; kick();
    clearTimeout(tapTimer);
    tapTimer = setTimeout(() => { radT = 0; kick(); }, 1600);
  });

  function init() {
    if (!build()) return;
    if (!cv.isConnected) img.after(cv);
    draw(); kick();
  }

  let rt = 0;
  addEventListener('resize', () => {
    clearTimeout(rt);
    rt = setTimeout(() => { if (build()) draw(); }, 150);
  });

  if (img.complete && img.naturalWidth) init();
  else img.addEventListener('load', init, { once: true });
})();

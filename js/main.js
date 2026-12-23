(() => {
  const root = document.documentElement;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Theme: dark by default, remembered in localStorage ---------- */
  const themeBtn = document.querySelector('[data-theme-toggle]');
  const meta = document.querySelector('meta[name="theme-color"]');
  const syncTheme = () => {
    const light = root.getAttribute('data-theme') === 'light';
    themeBtn?.setAttribute('aria-label', light ? 'Switch to dark theme' : 'Switch to light theme');
    meta?.setAttribute('content', light ? '#fafafa' : '#0a0a0a');
  };
  syncTheme();
  themeBtn?.addEventListener('click', () => {
    const next = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    const apply = () => {
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('theme', next); } catch (e) {}
      syncTheme();
    };
    if (document.startViewTransition && !reduced) document.startViewTransition(apply);
    else apply();
  });

  /* ---------- Text roll on hover: the label slides up and back in from below ---------- */
  if (!reduced && matchMedia('(hover: hover) and (pointer: fine)').matches) {
    document.querySelectorAll('.btn, .nav a, .link, a.dd__row .dd__label').forEach((el) => {
      [...el.childNodes].forEach((n) => {
        if (n.nodeType !== 3 || !n.textContent.trim()) return;
        const txt = n.textContent;
        const lead = txt.match(/^\s*/)[0], trail = txt.match(/\s*$/)[0];
        const roll = document.createElement('span');
        roll.className = 'roll';
        const inner = document.createElement('span');
        inner.className = 'roll__t';
        inner.textContent = txt.trim();
        roll.appendChild(inner);
        const frag = document.createDocumentFragment();
        if (lead) frag.append(lead);
        frag.append(roll);
        if (trail) frag.append(trail);
        n.replaceWith(frag);
      });
    });
  }

  /* ---------- Mobile menu ---------- */
  const menuBtn = document.querySelector('[data-menu-btn]');
  const setMenu = (open) => {
    root.classList.toggle('menu-open', open);
    menuBtn?.setAttribute('aria-expanded', String(open));
  };
  menuBtn?.addEventListener('click', () => setMenu(!root.classList.contains('menu-open')));
  document.querySelectorAll('.menu a').forEach((a) => a.addEventListener('click', () => setMenu(false)));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setMenu(false); });
  document.addEventListener('click', (e) => {
    if (root.classList.contains('menu-open') && !e.target.closest('.menu, [data-menu-btn]')) setMenu(false);
  });

  /* active section in the mobile menu */
  const menuLinks = [...document.querySelectorAll('.menu a[href^="#"]')];
  const spyTargets = menuLinks.filter((a) => a.getAttribute('href') !== '#top').map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  if (spyTargets.length) {
    const markActive = () => {
      const y = window.innerHeight * 0.35;
      let cur = null;
      spyTargets.forEach((el) => { if (el.getBoundingClientRect().top <= y) cur = el; });
      const id = cur ? '#' + cur.id : '#top';
      menuLinks.forEach((a) => a.classList.toggle('is-active', a.getAttribute('href') === id));
    };
    markActive();
    window.addEventListener('scroll', markActive, { passive: true });
  }

  /* ---------- Reveal on scroll ---------- */
  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduced) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
    revealEls.forEach((el) => io.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('is-in'));
  }

  /* ---------- "Let's talk" dropdown ---------- */
  document.querySelectorAll('[data-dd]').forEach((dd) => {
    const btn = dd.querySelector('[data-dd-btn]');
    const panel = dd.querySelector('[data-dd-panel]');
    const set = (open) => {
      dd.classList.toggle('is-open', open);
      panel.hidden = !open;
      btn.setAttribute('aria-expanded', String(open));
    };
    btn.addEventListener('click', (e) => { e.stopPropagation(); set(panel.hidden); });
    document.addEventListener('click', (e) => { if (!dd.contains(e.target)) set(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !panel.hidden) { set(false); btn.focus(); } });
  });

  /* ---------- Pixel playground: the pointer paints small squares that vanish one by one ---------- */
  document.querySelectorAll('[data-playground]').forEach((canvas) => {
    const ctx = canvas.getContext('2d');
    const host = canvas.parentElement;
    const CELL = 8;          // grid step (px)
    const SIZE = 6;          // square size (px), 1/4 of the reference
    const HOLD = 500;        // ms a fresh trail stays before it starts to vanish
    const STEP = 18;         // ms between two squares disappearing
    const FADE = 160;        // ms fade of each square
    let w = 0, h = 0, cols = 0, rows = 0, dpr = 1;
    let fg = '#ededed', dot = 'rgba(255,255,255,.08)';
    const live = new Map();  // key -> {c, r, t}
    const dying = [];        // {c, r, t0}
    let last = null, raf = 0, lastKill = 0;

    const readColors = () => {
      const cs = getComputedStyle(document.documentElement);
      fg = cs.getPropertyValue('--fg').trim() || fg;
      dot = cs.getPropertyValue('--line-2').trim() || dot;
    };

    const resize = () => {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = host.clientWidth; h = host.clientHeight;
      canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
      cols = Math.floor(w / CELL); rows = Math.floor(h / CELL);
      kick();
    };

    const ox = () => Math.floor((w - cols * CELL) / 2);
    const oy = () => Math.floor((h - rows * CELL) / 2);

    const add = (c, r, t) => {
      if (c < 0 || r < 0 || c >= cols || r >= rows) return;
      const k = c + ',' + r;
      live.delete(k);                 // re-insert so it moves to the end of the queue
      live.set(k, { c, r, t });
    };

    const line = (a, b, t) => {      // Bresenham between two cells
      let { c: x0, r: y0 } = a; const { c: x1, r: y1 } = b;
      const dx = Math.abs(x1 - x0), dy = -Math.abs(y1 - y0);
      const sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1;
      let err = dx + dy;
      for (;;) {
        add(x0, y0, t);
        if (x0 === x1 && y0 === y1) break;
        const e2 = 2 * err;
        if (e2 >= dy) { err += dy; x0 += sx; }
        if (e2 <= dx) { err += dx; y0 += sy; }
      }
    };

    const cellAt = (e) => {
      const b = canvas.getBoundingClientRect();
      return { c: Math.floor((e.clientX - b.left - ox()) / CELL), r: Math.floor((e.clientY - b.top - oy()) / CELL) };
    };

    const draw = (now) => {
      // retire the oldest squares one at a time
      if (live.size && now - lastKill >= STEP) {
        const [k, v] = live.entries().next().value;
        if (now - v.t >= HOLD) { live.delete(k); dying.push({ c: v.c, r: v.r, t0: now }); lastKill = now; }
      }

      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, w, h);
      const x0 = ox(), y0 = oy(), pad = (CELL - SIZE) / 2;

      ctx.fillStyle = dot;            // dotted grid
      for (let r = 1; r < rows; r += 3) for (let c = 1; c < cols; c += 3) ctx.fillRect(x0 + c * CELL + CELL / 2 - 0.5, y0 + r * CELL + CELL / 2 - 0.5, 1, 1);

      ctx.fillStyle = fg;
      live.forEach(({ c, r }) => ctx.fillRect(x0 + c * CELL + pad, y0 + r * CELL + pad, SIZE, SIZE));
      for (let i = dying.length - 1; i >= 0; i--) {
        const d = dying[i], k = (now - d.t0) / FADE;
        if (k >= 1) { dying.splice(i, 1); continue; }
        ctx.globalAlpha = 1 - k;
        const s = SIZE * (1 - k * 0.5), o = (CELL - s) / 2;
        ctx.fillRect(x0 + d.c * CELL + o, y0 + d.r * CELL + o, s, s);
      }
      ctx.globalAlpha = 1;

      raf = live.size || dying.length ? requestAnimationFrame(draw) : 0;
    };

    function kick() { if (!raf) raf = requestAnimationFrame(draw); }

    canvas.addEventListener('pointermove', (e) => {
      const p = cellAt(e), t = performance.now();
      if (last) line(last, p, t); else add(p.c, p.r, t);
      last = p;
      host.classList.add('is-used');
      kick();
    });
    canvas.addEventListener('pointerleave', () => { last = null; });

    readColors();
    new MutationObserver(() => { readColors(); kick(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    new ResizeObserver(resize).observe(host);
  });

  /* ---------- Back to top ---------- */
  document.querySelectorAll('[data-top]').forEach((a) => a.addEventListener('click', (e) => {
    e.preventDefault();
    scrollTo({ top: 0, behavior: reduced ? 'auto' : 'smooth' });
  }));

  /* ---------- Copy email ---------- */
  const toast = document.querySelector('[data-toast]');
  let toastT = 0;
  const say = (msg) => {
    if (!toast) return;
    toast.textContent = msg;
    toast.classList.add('is-on');
    clearTimeout(toastT);
    toastT = setTimeout(() => toast.classList.remove('is-on'), 1800);
  };
  document.querySelectorAll('[data-copy]').forEach((btn) => {
    btn.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(btn.dataset.copy); say('Email copied'); }
      catch (e) { say(btn.dataset.copy); }
    });
  });

  /* ---------- Scroll progress: fills in whole 6px "pixels" ---------- */
  const bar = document.querySelector('[data-progress]');
  if (bar) {
    const CELL = 6;
    let queued = false;
    const draw = () => {
      queued = false;
      const max = document.documentElement.scrollHeight - innerHeight;
      const p = max > 0 ? Math.min(1, Math.max(0, scrollY / max)) : 0;
      const total = bar.parentElement.clientWidth;
      const cells = p >= 0.999 ? Math.ceil(total / CELL) : Math.floor((p * total) / CELL);
      bar.style.width = `${cells * CELL}px`;
    };
    const req = () => { if (!queued) { queued = true; requestAnimationFrame(draw); } };
    addEventListener('scroll', req, { passive: true });
    addEventListener('resize', req);
    draw();
  }

  /* ---------- Local time in Bangkok, e.g. "21:30 pm" ---------- */
  const clock = document.querySelector('[data-clock]');
  if (clock) {
    const fmt = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', hour12: false, timeZone: 'Asia/Bangkok' });
    const tick = () => {
      const t = fmt.format(new Date());
      clock.textContent = `${t} ${parseInt(t, 10) >= 12 ? 'pm' : 'am'}`;
    };
    tick();
    setInterval(tick, 10000);
  }

  /* ---------- Custom cursor: real mouse devices only ---------- */
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
    const dot = document.createElement('div');
    dot.className = 'cursor';
    dot.setAttribute('aria-hidden', 'true');
    document.body.appendChild(dot);
    root.classList.add('has-cursor');

    let tx = 0, ty = 0, x = 0, y = 0, last = performance.now(), snap = true;

    window.addEventListener('mousemove', (e) => {
      tx = e.clientX; ty = e.clientY;
      if (snap) { x = tx; y = ty; snap = false; }
      dot.style.opacity = '1';
    }, { passive: true });

    document.addEventListener('mouseleave', () => { dot.style.opacity = '0'; snap = true; });
    document.addEventListener('mouseenter', () => { snap = true; });
    window.addEventListener('blur', () => { dot.style.opacity = '0'; snap = true; });

    const loop = (now) => {
      const dt = Math.min(0.1, (now - last) / 1000);
      last = now;
      const k = 1 - Math.exp(-dt * 14);
      x += (tx - x) * k;
      y += (ty - y) * k;
      dot.style.transform = `translate3d(${x}px, ${y}px, 0)`;
      requestAnimationFrame(loop);
    };
    requestAnimationFrame(loop);
  }
})();

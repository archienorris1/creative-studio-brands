// AB Systems motion kit (design system v2). Load after gsap.min.js and studio.js. Everything is drawn from t (one clock).
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const S = () => window.STUDIO;
  const AB = {};

  // lit ground: call once with the root; returns { light } so a piece can move the light to its hero
  AB.ground = function (root, opts = {}) {
    const g = document.createElement('div'); g.className = 'ab-ground';
    const light = document.createElement('div'); light.className = 'ab-light';
    const cv = document.createElement('canvas'); cv.className = 'ab-grain';
    const vig = document.createElement('div'); vig.className = 'ab-vig';
    g.append(light, cv, vig); root.prepend(g);
    const W = +root.dataset.width, H = +root.dataset.height;
    cv.width = Math.round(W / 2); cv.height = Math.round(H / 2);
    // four seeded grain plates, cycled at 15 fps: same t, same picture
    const rng = S().rng(opts.seed || 11), ctx = cv.getContext('2d');
    const plates = [0, 1, 2, 3].map(() => { const im = ctx.createImageData(cv.width, cv.height);
      for (let i = 0; i < im.data.length; i += 4) { const v = rng() * 255 | 0; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; } return im; });
    AB._ground = { light, cv, ctx, plates };
    AB.light(opts.x ?? W / 2, opts.y ?? H / 2, opts.k ?? 1);
    return AB._ground;
  };
  // call every frame from render(t)
  AB.tick = function (t) { const g = AB._ground; if (!g) return; g.ctx.putImageData(g.plates[Math.floor(t * 15) % 4], 0, 0); };
  // move / scale the one cobalt light (k = 0..1 strength)
  AB.light = function (x, y, k = 1, size = 1) { const l = AB._ground && AB._ground.light; if (!l) return;
    l.style.left = x + 'px'; l.style.top = y + 'px'; l.style.opacity = k; l.style.transform = `scale(${size})`; };

  // counter text: from -> to with progress p, optional formatter
  AB.count = (el, from, to, p, fmt) => { const v = from + (to - from) * p; el.textContent = fmt ? fmt(v) : Math.round(v).toLocaleString('en-GB'); };

  // masked word reveal: every .mask > span inside sel slides up from behind its edge
  AB.masks = (sel, t, t0, st = 0.08, dur = 0.5, ease = 'power3.out') =>
    document.querySelectorAll(sel + ' .mask > span').forEach((e, i) => { const p = S().seg(t, t0 + i * st, dur, ease); e.style.transform = `translateY(${(1 - p) * 110}%)`; });

  // the owned motif: two interlocking chain links. Returns an <svg>; draw it with AB.chainDraw(svg, p, join)
  AB.chain = function (parent, { x = 0, y = 0, w = 220, stroke = 16, color = 'var(--accent)', other = 'var(--on-ground)' } = {}) {
    const h = w * 0.44, r = h / 2, lw = w * 0.68, gap = w - lw;
    const svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'ab-chain');
    svg.setAttribute('width', w + stroke * 2); svg.setAttribute('height', h + stroke * 2);
    svg.setAttribute('viewBox', `${-stroke} ${-stroke} ${w + stroke * 2} ${h + stroke * 2}`);
    svg.style.left = x + 'px'; svg.style.top = y + 'px';
    const link = (ox) => `M${ox + r} 0 H${ox + lw - r} A${r} ${r} 0 0 1 ${ox + lw - r} ${h} H${ox + r} A${r} ${r} 0 0 1 ${ox + r} 0 Z`;
    const mk = (d, col) => { const p = document.createElementNS(NS, 'path'); p.setAttribute('d', d); p.setAttribute('stroke', col); p.setAttribute('stroke-width', stroke); svg.appendChild(p); return p; };
    const A = mk(link(0), other), B = mk(link(gap), color);
    // A passes over B on the top crossing: redraw that short piece of A on top
    const over = mk(`M${gap - stroke * 0.8} 0 H${gap + r * 0.9}`, other);
    svg._parts = { A, B, over, gap }; parent.appendChild(svg);
    [A, B].forEach(p => { const L = p.getTotalLength(); p.style.strokeDasharray = `${L} ${L}`; p._L = L; });
    return svg;
  };
  // p: 0..1 draws both links; join: 0..1 slides link B in from apart to interlocked
  AB.chainDraw = function (svg, p, join = 1) {
    const { A, B, over, gap } = svg._parts;
    A.style.strokeDashoffset = A._L * (1 - p); B.style.strokeDashoffset = B._L * (1 - p);
    const dx = (1 - join) * gap * 1.1; B.setAttribute('transform', `translate(${dx} 0)`);
    over.style.opacity = p >= 0.98 && join > 0.85 ? 1 : 0;
  };

  window.AB = AB;
})();

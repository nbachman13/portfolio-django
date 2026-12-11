/* Coverflow: the sliding row of project covers and screenshots.
   The makeFlow function is copied unchanged from the approved design (portfolio-design/index.html):
   flat cards, snap scrolling, ‹ › buttons, dots and arrow keys.

   How Django connects to it: a template places an empty <div class="flow on" data-flow="ID">
   on the page, plus the list of pictures as JSON (from Django's json_script filter) with that ID.
   The bottom of this file finds every such <div> and builds a coverflow inside it. */
(() => {
const flows = new Set();
function makeFlow(root, items, label, start = 0) {
  const ph = it => `<div class="fph">${it.alt}</div>`;
  root.innerHTML = `<div class="ftrack" tabindex="0" role="region" aria-label="${label}">${items.map((it, i) => `<div class="fitem" data-i="${i}">${it.href ? `<a class="flink" href="${it.href}" tabindex="-1">` : ''}${it.src ? `<img src="${it.src}" alt="${it.alt}" loading="lazy" style="background:${it.bg || '#000'}">` : ph(it)}${it.href ? '</a>' : ''}</div>`).join('')}</div>${items.some(it => it.cap) ? '<p class="fcap" aria-live="polite"></p>' : ''}<div class="fctl"><button class="fbtn" type="button" aria-label="Previous" data-go="-1">‹</button><div class="fdots">${items.map((it, i) => `<button type="button" aria-label="${it.alt}" data-dot="${i}"></button>`).join('')}</div><button class="fbtn" type="button" aria-label="Next" data-go="1">›</button></div>`;
  const track = root.querySelector('.ftrack'), els = [...root.querySelectorAll('.fitem')], dots = [...root.querySelectorAll('[data-dot]')], cap = root.querySelector('.fcap');
  const f = { cur: start, raf: 0, root };
  f.layout = () => {
    f.raf = 0;
    if (!root.isConnected || !els.length || !track.clientWidth) return;
    const step = els.length > 1 ? els[1].offsetLeft - els[0].offsetLeft : els[0].offsetWidth;
    const mid = track.scrollLeft + track.clientWidth / 2;
    let best = 0, bd = Infinity;
    els.forEach((el, i) => {
      const off = (el.offsetLeft + el.offsetWidth / 2 - mid) / step;
      const a = Math.max(-1.5, Math.min(1.5, off));
      el.style.zIndex = String(100 - Math.round(Math.abs(off) * 10));
      if (Math.abs(off) < bd) { bd = Math.abs(off); best = i; }
    });
    f.cur = best;
    dots.forEach((d, i) => d.setAttribute('aria-current', String(i === best)));
    els.forEach((el, i) => { const l = el.querySelector('a'); if (l) l.tabIndex = i === best ? 0 : -1; });
    if (cap && items[best].cap) cap.innerHTML = items[best].cap;
  };
  f.go = (i, smooth = true) => {
    const el = els[Math.max(0, Math.min(els.length - 1, i))];
    track.scrollTo({ left: el.offsetLeft + el.offsetWidth / 2 - track.clientWidth / 2, behavior: smooth ? 'smooth' : 'auto' });
  };
  const tick = () => { if (!f.raf) f.raf = requestAnimationFrame(f.layout); };
  f.tick = tick;
  track.addEventListener('scroll', tick, { passive: true });
  track.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight') { e.preventDefault(); f.go(f.cur + 1); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); f.go(f.cur - 1); }
  });
  root.addEventListener('click', e => {
    const g = e.target.closest('[data-go]');
    if (g) return f.go(f.cur + Number(g.dataset.go));
    const d = e.target.closest('[data-dot]');
    if (d) return f.go(Number(d.dataset.dot));
    const it = e.target.closest('.fitem');
    if (it && Number(it.dataset.i) !== f.cur) { e.preventDefault(); f.go(Number(it.dataset.i)); }
  });
  flows.forEach(o => { if (o.root === root) flows.delete(o); });
  flows.add(f);
  f.reset = () => requestAnimationFrame(() => { f.go(start, false); f.layout(); });
  f.reset();
  return f;
}
window.addEventListener('resize', () => flows.forEach(f => f.tick()));

// Build a coverflow for every <div data-flow="..."> on the page.
document.querySelectorAll('[data-flow]').forEach(root => {
  const data = document.getElementById(root.dataset.flow);
  if (!data) return;
  makeFlow(root, JSON.parse(data.textContent), root.dataset.label || 'Pictures', Number(root.dataset.start || 0));
});
})();

// Topic pages: agent switcher, copy buttons, table of contents, and the one scroll moment.
// The page is complete without this file; it only adds behaviour.
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Copy to clipboard: the label swaps to "Copied" and back.
  const copy = async (button, text) => {
    try { await navigator.clipboard.writeText(text); } catch { return; }
    button.dataset.done = '';
    const label = button.textContent;
    button.textContent = 'Copied';
    setTimeout(() => { delete button.dataset.done; button.textContent = label; }, 1600);
  };
  document.querySelectorAll('.code').forEach((block) => {
    const button = block.querySelector('.copy');
    button?.addEventListener('click', () => copy(button, block.querySelector('pre').innerText.trim()));
  });

  // Install terminal: one command, five agents. The indicator slides by transform.
  const term = document.querySelector('[data-term]');
  if (term) {
    const tabs = [...term.querySelectorAll('.agents button')];
    const ind = term.querySelector('.ind');
    const agent = term.querySelector('.term-body [data-agent]');
    const path = term.querySelector('.term-body [data-path]');
    const place = (tab) => { ind.style.width = tab.offsetWidth + 'px'; ind.style.transform = `translateX(${tab.offsetLeft}px)`; };
    const select = (tab) => {
      tabs.forEach((t) => { t.setAttribute('aria-selected', String(t === tab)); t.tabIndex = t === tab ? 0 : -1; });
      agent.textContent = tab.dataset.id;
      path.textContent = tab.dataset.path;
      place(tab);
    };
    tabs.forEach((tab, i) => {
      tab.addEventListener('click', () => select(tab));
      tab.addEventListener('keydown', (e) => {
        const step = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (!step) return;
        const next = tabs[(i + step + tabs.length) % tabs.length];
        next.focus(); select(next);
      });
    });
    requestAnimationFrame(() => place(tabs.find((t) => t.getAttribute('aria-selected') === 'true') || tabs[0]));
    addEventListener('resize', () => place(tabs.find((t) => t.getAttribute('aria-selected') === 'true')));
    const button = term.querySelector('.copy');
    button.addEventListener('click', () => copy(button, term.querySelector('.term-body .cmd').innerText.replace(/^\$\s*/, '').trim()));
  }

  // Table of contents: current section and reading progress.
  const links = [...document.querySelectorAll('.toc a')];
  const sections = links.map((a) => document.getElementById(decodeURIComponent(a.hash.slice(1)))).filter(Boolean);
  const fill = document.querySelector('.toc .fill');
  const main = document.querySelector('.prose');

  // The moment: rows (or words) light up once they reach the middle of the screen.
  const rows = [...document.querySelectorAll('.picks li')];
  const statement = document.querySelector('.statement');
  const words = statement ? [...statement.querySelectorAll('.w')] : [];
  const momentItems = [...rows, ...words];
  if (momentItems.length && !reduce) document.documentElement.classList.add('moment-armed');

  let ticking = false;
  const update = () => {
    ticking = false;
    const line = innerHeight * 0.38;
    let current = sections[0];
    for (const s of sections) if (s.getBoundingClientRect().top <= line) current = s;
    links.forEach((a) => a.toggleAttribute('aria-current', false));
    const active = links[sections.indexOf(current)];
    if (active) active.setAttribute('aria-current', 'true');
    if (fill && main) {
      const r = main.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, (innerHeight * 0.5 - r.top) / r.height));
      fill.style.transform = `scaleY(${p})`;
    }
    if (!reduce) {
      const lightLine = innerHeight * 0.62;
      rows.forEach((el) => { if (el.getBoundingClientRect().top < lightLine) el.classList.add('lit'); });
      if (statement) {
        // Words light in reading order as the statement travels from the bottom of the screen to the middle.
        const r = statement.getBoundingClientRect();
        const p = Math.min(1, Math.max(0, (innerHeight * 0.92 - r.top) / (innerHeight * 0.92 - innerHeight * 0.35)));
        const n = Math.round(p * words.length);
        words.forEach((w, i) => w.classList.toggle('lit', i < n));
      }
    }
  };
  const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll);
  update();
})();

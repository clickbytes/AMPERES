'use strict';
(() => {
  const pages = Array.from(document.querySelectorAll('main > section'));
  const links = Array.from(document.querySelectorAll('nav a'));
  const chooser = document.getElementById('mobileNav');
  // Wide tables need an explicit keyboard scroll target at narrow sizes.
  const scrollRegions = new ResizeObserver((entries) => {
    for (const { target } of entries) {
      if (target.scrollWidth > target.clientWidth) target.tabIndex = 0;
      else target.removeAttribute('tabindex');
    }
  });
  for (const wrap of document.querySelectorAll('.table-wrap')) {
    wrap.setAttribute('role', 'region');
    const heading =
      wrap.closest('.panel')?.querySelector('h2') || wrap.previousElementSibling?.querySelector('h2');
    wrap.setAttribute('aria-label', (heading?.textContent || 'Data') + ' table');
    scrollRegions.observe(wrap);
  }
  for (const a of links) chooser.add(new Option(a.textContent, a.hash));
  chooser.onchange = () => {
    location.hash = chooser.value;
  };
  document.querySelector('.skip').onclick = (e) => {
    e.preventDefault();
    document.getElementById('main').focus();
  };
  function route() {
    const active = pages.find((page) => page.id === location.hash.slice(1)) || pages[0];
    for (const page of pages) page.hidden = page !== active;
    chooser.value = '#' + active.id;
    for (const link of links) {
      if (link.hash === '#' + active.id) {
        link.setAttribute('aria-current', 'page');
        document.title = link.textContent + ' · AMPERES Atlas';
      } else link.removeAttribute('aria-current');
    }
    window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', route);
  route();
})();

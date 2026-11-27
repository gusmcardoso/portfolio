// Site de vendas {gm}: menu do celular, topo ao rolar, link ativo e entrada suave das seções.
(() => {
  const reduzir = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Menu do celular -------------------------------------------------------- */
  const topo = document.getElementById('topo');
  const botao = document.getElementById('navBotao');
  const nav = document.getElementById('nav');

  const abrir = (sim) => {
    topo.classList.toggle('menu-aberto', sim);
    document.body.style.overflow = sim ? 'hidden' : '';
    botao.setAttribute('aria-expanded', String(sim));
    botao.setAttribute('aria-label', sim ? 'Fechar menu' : 'Abrir menu');
  };
  if (topo && botao && nav) {
    botao.addEventListener('click', () => abrir(!topo.classList.contains('menu-aberto')));
    nav.addEventListener('click', (e) => { if (e.target.closest('a')) abrir(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') abrir(false); });
    window.matchMedia('(min-width: 961px)').addEventListener('change', (m) => { if (m.matches) abrir(false); });
  }

  /* Topo com borda depois de rolar ----------------------------------------- */
  const rolar = () => topo && topo.classList.toggle('rolou', window.scrollY > 8);
  rolar();
  window.addEventListener('scroll', rolar, { passive: true });

  /* Link ativo do menu: a página atual ---------------------------------------- */
  const caminho = location.pathname.replace(/index\.html$/, '');
  document.querySelectorAll('.nav__link').forEach((a) => {
    const href = a.getAttribute('href');
    if (href !== '/' && !href.startsWith('/#') && caminho.startsWith(href)) a.classList.add('ativo');
  });
  if (caminho.startsWith('/servicos/')) document.querySelector('.nav__link[href="/#servicos"]')?.classList.add('ativo');
  if (caminho.startsWith('/projetos/')) document.querySelector('.nav__link[href="/#projetos"]')?.classList.add('ativo');

  /* Entrada suave ao rolar --------------------------------------------------- */
  const itens = document.querySelectorAll('.revela');
  if (reduzir || !('IntersectionObserver' in window)) {
    itens.forEach((el) => el.classList.add('visivel'));
    return;
  }
  itens.forEach((el) => {
    const irmaos = [...el.parentElement.children].filter((c) => c.classList.contains('revela'));
    el.style.setProperty('--i', String(Math.min(irmaos.indexOf(el), 4)));
  });
  const io = new IntersectionObserver((entradas) => {
    entradas.forEach((en) => {
      if (en.isIntersecting) { en.target.classList.add('visivel'); io.unobserve(en.target); }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  itens.forEach((el) => io.observe(el));
})();

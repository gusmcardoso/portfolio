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

  /* Grupos do menu (Serviços, Projetos, Como trabalho) ---------------------- */
  // Abre por clique (e ao passar o mouse, em computador); um grupo aberto por vez;
  // fecha ao clicar fora, com Esc ou ao escolher um item.
  const grupos = [...document.querySelectorAll('.nav__grupo')];
  const temMouse = window.matchMedia('(hover: hover) and (min-width: 961px)');
  const fecharGrupos = (exceto) => grupos.forEach((g) => { if (g !== exceto) g.setAttribute('aria-expanded', 'false'); });
  grupos.forEach((g) => {
    const item = g.parentElement;
    let timer;
    g.addEventListener('click', () => {
      const aberto = g.getAttribute('aria-expanded') === 'true';
      fecharGrupos(g);
      g.setAttribute('aria-expanded', String(!aberto));
    });
    item.addEventListener('mouseenter', () => {
      if (!temMouse.matches) return;
      clearTimeout(timer);
      fecharGrupos(g);
      g.setAttribute('aria-expanded', 'true');
    });
    item.addEventListener('mouseleave', () => {
      if (!temMouse.matches) return;
      timer = setTimeout(() => g.setAttribute('aria-expanded', 'false'), 180);
    });
  });
  document.addEventListener('click', (e) => { if (!e.target.closest('.nav__item')) fecharGrupos(); });
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    const aberto = grupos.find((g) => g.getAttribute('aria-expanded') === 'true');
    if (aberto) { fecharGrupos(); aberto.focus(); }
  });
  document.querySelectorAll('.menu a').forEach((a) => a.addEventListener('click', () => fecharGrupos()));

  /* Janelas do "Saiba mais" (planos) ----------------------------------------- */
  // Abre pelo botão com data-janela; fecha no X, clicando no fundo escurecido ou com Esc (nativo do <dialog>).
  document.querySelectorAll('[data-janela]').forEach((b) => {
    const janela = document.getElementById(b.dataset.janela);
    if (!janela || typeof janela.showModal !== 'function') return;
    b.addEventListener('click', () => janela.showModal());
    janela.querySelector('[data-fechar]')?.addEventListener('click', () => janela.close());
    janela.addEventListener('click', (e) => { if (e.target === janela) janela.close(); });
    janela.addEventListener('close', () => b.focus());
  });

  /* Topo com borda depois de rolar ----------------------------------------- */
  const rolar = () => topo && topo.classList.toggle('rolou', window.scrollY > 8);
  rolar();
  window.addEventListener('scroll', rolar, { passive: true });

  /* Link ativo do menu: a página atual ---------------------------------------- */
  const caminho = location.pathname.replace(/index\.html$/, '');
  document.querySelectorAll('a.nav__link').forEach((a) => {
    const href = a.getAttribute('href');
    if (href !== '/' && !href.startsWith('/#') && caminho.startsWith(href)) a.classList.add('ativo');
  });
  if (caminho.startsWith('/servicos/')) document.querySelector('[aria-controls="menu-servicos"]')?.classList.add('ativo');
  if (caminho.startsWith('/projetos/')) document.querySelector('[aria-controls="menu-projetos"]')?.classList.add('ativo');
  if (caminho.startsWith('/garantia/') || caminho.startsWith('/duvidas/')) document.querySelector('[aria-controls="menu-trabalho"]')?.classList.add('ativo');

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

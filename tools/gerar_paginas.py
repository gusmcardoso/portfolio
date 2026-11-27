"""Gera as páginas estáticas do site (início, serviços, projetos, garantia e dúvidas).

Cabeçalho, rodapé e blocos repetidos ficam aqui, num lugar só. Depois de mudar um texto ou um
preço, rode na raiz do repositório:

    python tools/gerar_paginas.py

Os .html gerados são os arquivos publicados (Vercel e Nginx); não edite os .html à mão, edite aqui.
Cada página vira pasta/index.html, então os endereços ficam limpos (/servicos/landing-page/).
"""

from html import escape
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
VERSAO = '20261127c'  # aumente ao mudar o CSS/JS, para o navegador baixar de novo

WHATS = '5563984049968'
TEL = '+5563984049968'
TEL_TEXTO = '(63)&nbsp;98404&#8209;9968'  # espaço e hífen que não quebram (regra do html-validate)
EMAIL = 'gustavo@rodokarlla.com.br'
LINKEDIN = 'https://www.linkedin.com/in/gustavomartinsc'
GITHUB = 'https://github.com/gusmcardoso'
STATUS = 'https://140-238-184-58.sslip.io/status'
SELO = 'https://140-238-184-58.sslip.io/badge/2.svg'

# Script inline liberado pelo hash da CSP (vercel.json e docker/nginx.conf). Não mude sem recalcular.
SCRIPT_NO_JS = "<script>document.documentElement.classList.remove('no-js');</script>"


def wa(msg):
    return f'https://wa.me/{WHATS}?text=' + quote(msg, safe='')


def e(texto):
    return escape(texto, quote=True)


# ─── Ícones (traço, 24×24) ───────────────────────────────────────────────
ICONES = {
    'whats': '<path d="M20.5 3.5A11 11 0 0 0 3.3 17.1L2 22l5-1.3A11 11 0 0 0 20.5 3.5ZM12 20a8 8 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 1 1 12 20Zm4.4-6c-.2-.1-1.4-.7-1.6-.8-.2-.1-.4-.1-.5.1l-.7.9c-.1.2-.3.2-.5.1a6.6 6.6 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.7-1.7c-.2-.4-.4-.4-.5-.4h-.5a.9.9 0 0 0-.6.3 2.7 2.7 0 0 0-.9 2c0 1.2.9 2.4 1 2.5.1.2 1.7 2.7 4.2 3.8 1.6.7 2.2.7 3 .6.5-.1 1.4-.6 1.6-1.1.2-.6.2-1 .1-1.1l-.3-.3Z" fill="currentColor" stroke="none"/>',
    'seta': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'check': '<path d="m5 12 4.5 4.5L19 7"/>',
    'mais': '<path d="M12 5v14M5 12h14"/>',
    'chat': '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12Z"/>',
    'doc': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8Z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
    'chave': '<circle cx="8" cy="15" r="4"/><path d="m10.8 12.2 8.7-8.7M17 6l2 2M15 8l2 2"/>',
    'radar': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M12 12 19 5"/>',
    'loja': '<path d="M4 10v10h16V10M3 6l2-3h14l2 3v2a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0Z"/>',
    'predio': '<path d="M4 21V5l8-3v19M12 9l8 3v9M8 8h.01M8 12h.01M8 16h.01M16 15h.01M16 18h.01M2 21h20"/>',
    'engrenagem': '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1Z"/>',
    'raio': '<path d="M13 2 4 14h7l-1 8 9-12h-7Z"/>',
    'busca': '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    'escudo': '<path d="M12 3 5 6v5c0 4.5 3 8.5 7 10 4-1.5 7-5.5 7-10V6Z"/><path d="m9 12 2 2 4-4"/>',
    'celular': '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
    'painel': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M9 20V9"/>',
    'relogio': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'fechar': '<path d="M6 6l12 12M18 6 6 18"/>',
    'baixo': '<path d="m6 9 6 6 6-6"/>',
    'externo': '<path d="M7 17 17 7M9 7h8v8"/>',
    'tel': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.9.6 2.8.7a2 2 0 0 1 1.7 2Z"/>',
    'email': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
}


def ic(nome, classe='ic'):
    return (f'<svg class="{classe}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONES[nome]}</svg>')


# ─── Conteúdo: serviços ──────────────────────────────────────────────────
SERVICOS = [
    dict(
        slug='landing-page', nome='Landing page', icone='raio', tag='Para captar clientes',
        preco='900', prazo='1 a 2 semanas',
        resumo='Uma página feita para uma coisa só: fazer o visitante chamar você no WhatsApp.',
        lead='Uma página única, rápida e direta, feita para transformar quem chega do Instagram, do Google ou de um anúncio em uma conversa no seu WhatsApp.',
        para_quem=['Profissionais e negócios locais que precisam aparecer bem no Google e no link da bio',
                   'Quem vai anunciar e precisa de uma página que converta',
                   'Lançamento de um serviço, evento ou produto específico'],
        nao_e='Não é para quem precisa de várias páginas, blog ou área de clientes. Nesse caso, o site institucional ou um sistema resolve melhor.',
        inclui=['Design sob medida, pensado primeiro para o celular', 'Textos organizados para levar ao contato',
                'Botão de WhatsApp com mensagem pronta e formulário', 'SEO básico e prévia bonita ao compartilhar o link',
                'Domínio, HTTPS e publicação configurados', 'Página de privacidade (LGPD)',
                '90 dias de correções e de monitoramento inclusos'],
        processo=[('Conversa de 20 minutos', 'Você me conta o negócio, o público e o que a página precisa fazer.'),
                  ('Proposta e referências', 'Envio a proposta com preço fechado e um caminho visual para você aprovar.'),
                  ('Desenvolvimento com prévia', 'Você acompanha por um link e pede ajustes antes de ir para o ar.'),
                  ('No ar e monitorada', 'Publico no seu domínio e a página entra no monitoramento 24h.')],
        tecnico=[('raio', 'Carrega rápido', 'Código próprio, sem construtor pesado e com imagens otimizadas. A página abre rápido até no 4G.'),
                 ('busca', 'Encontrável no Google', 'Títulos, descrição, dados estruturados e prévia para WhatsApp e redes sociais.'),
                 ('escudo', 'Segura e sua', 'HTTPS, cabeçalhos de segurança e hospedagem no seu nome. Você não fica preso a mim.')],
        caso='rodokarlla',
        faq=[('Eu preciso ter os textos e as fotos?', 'Ajuda, mas não é obrigatório. Eu organizo os textos a partir da nossa conversa e indico o que vale fotografar.'),
             ('Dá para mudar a página depois?', 'Sim. Pequenas mudanças estão nos 90 dias de garantia; depois, entram no plano de manutenção ou num orçamento à parte.'),
             ('Onde a página fica hospedada?', 'Numa hospedagem no seu nome (Vercel, por exemplo), sem mensalidade na maioria dos casos. O domínio .com.br custa cerca de R$ 40 por ano.')],
    ),
    dict(
        slug='site-institucional', nome='Site institucional', icone='predio', tag='Para apresentar a empresa',
        preco='1.800', prazo='2 a 3 semanas',
        resumo='Várias páginas para mostrar quem você é, o que faz e onde atende, com painel para editar.',
        lead='Um site completo para a sua empresa passar seriedade: quem vocês são, o que fazem, onde atendem e como falar com a equipe, tudo editável por um painel simples.',
        para_quem=['Empresas que precisam passar confiança para clientes e parceiros',
                   'Negócios com mais de uma unidade, serviço ou público',
                   'Quem quer atualizar textos e fotos sem depender de programador'],
        nao_e='Se o objetivo é só gerar contatos de um serviço, a landing page é mais barata e converte melhor. Se precisa de login e regras de negócio, é sistema.',
        inclui=['Até 6 páginas (início, quem somos, serviços, contato, dúvidas…)', 'Painel para editar textos, fotos e contatos',
                'Mapa e unidades, botão de WhatsApp e telefone', 'SEO com dados da empresa para o Google',
                'Domínio, e-mail profissional e HTTPS configurados', 'Página de privacidade (LGPD)',
                '90 dias de correções e de monitoramento inclusos'],
        processo=[('Conversa e levantamento', 'Entendo a empresa, os serviços e o que o cliente precisa encontrar.'),
                  ('Estrutura e visual', 'Proposta com preço fechado, mapa das páginas e direção visual para aprovar.'),
                  ('Desenvolvimento com prévia', 'Você acompanha cada página por um link e pede ajustes.'),
                  ('Entrega e treinamento', 'Publico, mostro como editar pelo painel e deixo o site monitorado.')],
        tecnico=[('painel', 'Você edita sozinho', 'Tema WordPress feito do zero, sem construtor pesado. Textos, fotos e contatos mudam pelo painel.'),
                 ('busca', 'Pronto para o Google', 'Dados da empresa (endereço, horário, telefone) no formato que o Google entende.'),
                 ('escudo', 'Sem surpresa depois', 'Atualizações, backups e monitoramento 24h. Se cair, eu fico sabendo antes de você.')],
        caso='rodokarlla',
        faq=[('Vou conseguir editar o site?', 'Sim. O painel tem campos com nomes claros (telefone, texto da capa, fotos) e eu mostro como usar na entrega.'),
             ('Vocês fazem o e-mail profissional?', 'Eu configuro o e-mail no seu domínio (ex.: contato@suaempresa.com.br) no provedor que você escolher.'),
             ('E se eu já tiver um site?', 'Eu aproveito o domínio e o que funcionar, e cuido para os endereços antigos não quebrarem no Google.')],
    ),
    dict(
        slug='sistema-sob-medida', nome='Sistema sob medida', icone='engrenagem', tag='Para organizar a operação',
        preco='5.000', prazo='conforme o escopo',
        resumo='Estoque, vendas, agenda ou o que o seu negócio precisar, do jeito que ele funciona.',
        lead='Um sistema feito para a rotina do seu negócio: estoque, vendas, agenda, cobrança ou integrações, com acesso por usuário e de qualquer lugar.',
        para_quem=['Operações que vivem de planilha, papel e grupo de WhatsApp',
                   'Negócios com um processo próprio que os sistemas prontos não atendem',
                   'Quem precisa integrar WhatsApp, Pix, NF-e ou um ERP que já usa'],
        nao_e='Se um sistema pronto (como um ERP de mercado) resolve, eu digo. Às vezes o melhor caminho é integrar, não construir do zero.',
        inclui=['Levantamento da rotina e desenho das telas antes do código', 'Acesso por usuário e níveis de permissão',
                'Painel com os números que importam para você', 'Integrações (WhatsApp, Pix, NF-e, planilhas, ERP)',
                'Hospedagem com backup e monitoramento', 'Entregas por etapas, com o sistema em uso desde cedo',
                '90 dias de correções e de monitoramento inclusos'],
        processo=[('Levantamento', 'Acompanho a rotina, entendo o processo e o que está custando tempo e dinheiro.'),
                  ('Desenho e proposta', 'Telas desenhadas, etapas definidas e preço fechado para cada etapa.'),
                  ('Entregas por etapa', 'Cada etapa vai para uso real antes da próxima, com ajustes no caminho.'),
                  ('Implantação e suporte', 'Treino a equipe, acompanho as primeiras semanas e deixo tudo monitorado.')],
        tecnico=[('escudo', 'Seguro de verdade', 'Senhas protegidas, controle de acesso, limite de tentativas e dados sensíveis fora do alcance público.'),
                 ('chave', 'O código é seu', 'Repositório e acessos no seu nome. Outro desenvolvedor consegue continuar se um dia precisar.'),
                 ('radar', 'Testado e monitorado', 'Testes automáticos, deploy com Docker e monitoramento 24h depois da entrega.')],
        caso='porto-rural',
        faq=[('Por que o preço é "a partir de"?', 'Porque cada sistema tem um tamanho. Depois do levantamento, você recebe o preço fechado de cada etapa antes de começar.'),
             ('Dá para começar pequeno?', 'Sim, e é o recomendado: começamos pelo que mais dói na rotina e o sistema cresce em etapas.'),
             ('E se eu já usar um ERP?', 'Eu integro com ele (Bling e outros) em vez de refazer o que já funciona.')],
    ),
]
SERV = {s['slug']: s for s in SERVICOS}

MANUTENCAO = dict(preco='99', itens=['Hospedagem e domínio acompanhados', 'Backups e atualizações',
                                      'Monitoramento 24h com aviso imediato', 'Pequenos ajustes de texto e imagem todo mês',
                                      'Relatório mensal de disponibilidade e velocidade'])

# ─── Conteúdo: projetos ──────────────────────────────────────────────────
PROJETOS = [
    dict(
        slug='rodokarlla', nome='RODOKARLLA', tag='Site institucional · Transportadora do agro', servico='site-institucional',
        resumo='Site novo para uma transportadora do agro: claro, direto e com o pedido de cotação a um toque.',
        capa='/assets/img/projetos/rodokarlla-v2/01-inicio.webp',
        site='https://rodokarlla.com.br', codigo='https://github.com/gusmcardoso/rodokarlla-tema',
        desafio='A RODOKARLLA agencia fretes, emite os documentos de transporte e leva cargas do agro, com matriz no Tocantins e filiais no Maranhão e no Piauí. A primeira versão do site apostava em efeitos visuais e em muitas seções. Com o uso, ficou claro que o cliente de uma transportadora quer outra coisa: saber rápido se a empresa atende a sua rota e como pedir uma cotação.',
        solucao='Refiz o tema do zero com outra lógica: menos coisa, mais clareza. Fundo claro, a frota real em destaque, os serviços e o "como trabalhamos" logo na página inicial e o botão "Pedir cotação" sempre à vista, abrindo o WhatsApp com origem, destino e carga já perguntados. Tudo continua editável pelo painel do WordPress.',
        passos=[('Capa com a frota', 'Vídeo curto do caminhão da empresa, título direto e dois caminhos: cotação pelo WhatsApp ou ligação.'),
                ('Serviços e processo', 'Os seis serviços e as quatro etapas de uma viagem, na mesma página.'),
                ('Unidades no mapa', 'Os estados com unidade destacados, com CNPJ de cada uma.'),
                ('Contato sem atrito', 'WhatsApp, telefones, e-mail e atendimento 24h em cartões claros.')],
        telas=[('01-inicio', 'Capa com o vídeo da frota e o pedido de cotação'), ('02-servicos', 'Os serviços em uma grade limpa'),
               ('03-como-trabalhamos', 'Como cada viagem é acompanhada'), ('04-unidades', 'Unidades no mapa, com CNPJ'),
               ('05-contato', 'Página de contato com os canais em cartões'), ('06-duvidas', 'Perguntas frequentes em página própria'),
               ('07-quem-somos', 'Quem somos, com a história da empresa')],
        pasta='rodokarlla-v2', formato=(1600, 1000),
        stack=['WordPress', 'PHP', 'CSS', 'JavaScript', 'Customizer API', 'Schema.org'],
        decisoes=['Tema próprio, sem construtor: o site carrega rápido e não quebra com atualização de plugin.',
                  'Menos JavaScript: de 859 para cerca de 100 linhas, só o necessário.',
                  'Botão de cotação com mensagem pronta, para o atendimento já começar com as informações certas.',
                  'Endereços antigos redirecionados (301), sem perder posição no Google.'],
        resultado='Um site que cabe em poucas rolagens, mostra a empresa real e leva o cliente direto ao atendimento, monitorado 24h pelo Uivo.',
    ),
    dict(
        slug='porto-rural', nome='Porto Rural', tag='Sistema sob medida · Agropecuária', servico='sistema-sob-medida',
        resumo='Estoque, balcão e caixa num lugar só, para uma loja agropecuária com mais de 470 produtos.',
        capa='/assets/img/projetos/porto-rural/01-dashboard.webp', site='', codigo='',
        desafio='Uma loja agropecuária vende de tudo: ração, arame, ferragens, veterinária e defensivos, em unidade, metro ou quilo. Controlar centenas de itens, saber o que está acabando, vender no balcão, fechar o caixa e dar entrada nas notas dos fornecedores era feito no papel e na memória.',
        solucao='Um sistema feito dentro da loja, por quem vive a rotina do balcão. O estoque é alimentado pela própria NF-e do fornecedor, o PDV agiliza a venda e o caixa fecha com a conferência por forma de pagamento.',
        passos=[('Entrada pela nota', 'A NF-e do fornecedor (XML ou consulta na SEFAZ) alimenta o estoque, com custo e NCM.'),
                ('Venda no balcão', 'PDV com busca rápida, fila de pedidos e desconto.'),
                ('Caixa conferido', 'Fundo de troco, suprimento, sangria e fechamento por forma de pagamento.'),
                ('Compras na hora certa', 'Alerta de estoque baixo e lista de falta para pedir cotação.')],
        telas=[('01-dashboard', 'Painel com indicadores e alerta de estoque baixo'), ('02-produtos', 'Produtos com custo, preço e margem'),
               ('05-pdv', 'PDV do balcão'), ('06-controle-de-caixa', 'Controle de caixa'),
               ('07-notas-fiscais', 'Notas fiscais dos fornecedores'), ('09-importar-nfe', 'Importação de NF-e por XML ou SEFAZ')],
        pasta='porto-rural', formato=(1600, 1000),
        stack=['TypeScript', 'React', 'tRPC', 'Express', 'MySQL', 'Docker', 'GitHub Actions'],
        decisoes=['Preço sempre validado no servidor, e custo nunca exposto em rotas públicas.',
                  'Senhas com bcrypt, sessão em cookie HttpOnly e limite de tentativas no login.',
                  'Imagem Docker enxuta, sem root, com healthcheck e pipeline de testes a cada envio.',
                  'Auditoria de cada movimentação de estoque.'],
        resultado='Em uso todos os dias na loja. Também foi o projeto que me ensinou quando vale integrar com um ERP de mercado em vez de construir tudo.',
    ),
    dict(
        slug='uivo', nome='Uivo', tag='Produto próprio · Open source', servico='',
        resumo='O monitor que vigia os sites que eu entrego: se cair, eu fico sabendo antes do cliente.',
        capa='/assets/img/projetos/uivo/capa.webp', site='', codigo='https://github.com/gusmcardoso/uivo',
        desafio='Entregar o site é metade do trabalho. A outra metade é garantir que ele continue no ar: certificado que vence, domínio que expira, servidor que fica lento. Esperar o cliente reclamar não é um plano.',
        solucao='Criei um monitor próprio, open source, que confere cada site a cada minuto e avisa na hora se algo sair do normal. É ele que está por trás dos 90 dias de monitoramento inclusos em todo projeto.',
        passos=[('Confere a cada minuto', 'Disponibilidade e tempo de resposta de cada site.'),
                ('Vigia o que vence', 'Certificado de segurança (HTTPS) e domínio, com aviso antes de vencer.'),
                ('Mede a qualidade', 'Nota de desempenho e cabeçalhos de segurança de cada página.'),
                ('Presta contas', 'Relatório mensal por cliente e página de status pública.')],
        telas=[('painel', 'Painel com a situação de cada site'), ('site', 'Detalhe de um site, com gráficos'),
               ('relatorio', 'Relatório mensal para o cliente'), ('status', 'Página de status pública'),
               ('avisos', 'Avisos configuráveis'), ('celular', 'Funciona no celular')],
        pasta='uivo', formato=None,
        stack=['Node.js', 'TypeScript', 'Fastify', 'React', 'SQLite', 'Docker', 'Prometheus', 'Grafana'],
        decisoes=['Roda num container só, com banco embutido: simples de instalar e de fazer backup.',
                  'Token de integrações só no servidor, nunca no navegador.',
                  'Mais de 130 testes automáticos e imagem publicada a cada versão.',
                  'Código aberto (AGPL) no GitHub.'],
        resultado='Monitora em produção os sites dos clientes, inclusive este portfólio (o selo no rodapé mostra o status ao vivo).',
    ),
]
PROJ = {p['slug']: p for p in PROJETOS}

PASSOS = [('Conversa', 'Pelo WhatsApp ou numa chamada de 20 minutos, você me conta o negócio e o objetivo. Sem custo.'),
          ('Proposta', 'Em até 2 dias úteis: preço fechado, prazo e tudo o que está incluso, por escrito.'),
          ('Desenvolvimento', 'Você acompanha por um link de prévia e pede ajustes antes de ir para o ar.'),
          ('Entrega e garantia', 'Publico, mostro como usar e começam os 90 dias de correção e de monitoramento.')]

DIFERENCIAIS = [('chat', 'Você fala com quem faz', 'Sem intermediário e sem telefone de central. Quem atende é quem escreve o código.'),
                ('doc', 'Preço fechado no papel', 'Proposta por escrito antes de começar, com prazo e o que está incluso.'),
                ('chave', 'Tudo no seu nome', 'Domínio, hospedagem, código e acessos são seus. Você não fica preso a mim.'),
                ('radar', 'Eu continuo olhando', '90 dias de monitoramento 24h inclusos. Se cair, eu fico sabendo antes de você.')]

PARA_QUEM = [('loja', 'Negócio local que quer ser encontrado', 'Clínica, loja, oficina, profissional liberal: aparecer no Google e receber contato no WhatsApp.', 'landing-page'),
             ('predio', 'Empresa que precisa passar seriedade', 'Transportadora, indústria, escritório: mostrar a estrutura, as unidades e facilitar o contato.', 'site-institucional'),
             ('engrenagem', 'Operação que vive de planilha e papel', 'Estoque, vendas, agenda ou cobrança espalhados: um sistema que organiza a rotina.', 'sistema-sob-medida')]

FAQ = [
    ('Preço e pagamento', [
        ('Quanto vou investir?', 'Os valores "a partir de" estão em cada plano. Depois de uma conversa rápida, você recebe a proposta com preço fechado, prazo e o que está incluso. Sem surpresa no meio do caminho.'),
        ('Como é o pagamento?', '50% na aprovação da proposta e 50% na entrega, por Pix ou boleto. Sistemas são divididos em etapas, cada uma com o seu valor.'),
        ('Tem mensalidade?', 'Não é obrigatório. Depois dos 90 dias de garantia, o plano de manutenção (a partir de R$ 99/mês) é opcional.'),
    ]),
    ('Prazo e processo', [
        ('Em quanto tempo fica pronto?', 'Landing page: 1 a 2 semanas. Site institucional: 2 a 3 semanas. Sistema: por etapas, definido na proposta. O prazo começa quando os textos e acessos chegam.'),
        ('Eu preciso ter textos e fotos?', 'Ajuda, mas eu organizo os textos a partir da nossa conversa e indico o que vale fotografar.'),
        ('Você atende fora do Tocantins?', 'Atendo o Brasil todo. A conversa é por WhatsApp ou chamada de vídeo, e você acompanha tudo por um link de prévia.'),
    ]),
    ('Depois da entrega', [
        ('O site fica no meu nome?', 'Sim. Domínio, hospedagem, código e acessos ficam no seu nome. Se um dia quiser trocar de desenvolvedor, leva tudo.'),
        ('E se der problema depois da entrega?', 'Por 90 dias, qualquer erro é corrigido sem custo e o site fica monitorado 24h. Veja os detalhes na página de garantia.'),
        ('Vou conseguir mudar textos e fotos?', 'No site institucional, sim, pelo painel. Na landing page, os ajustes entram na garantia ou no plano de manutenção.'),
        ('Já uso um sistema ou uma planilha. Preciso trocar?', 'Não. Primeiro eu vejo o que você já tem: muitas vezes dá para integrar com o Bling, o Mercado Pago ou a sua planilha.'),
    ]),
]


# ─── Blocos comuns ───────────────────────────────────────────────────────
def head(titulo, descricao, caminho):
    url_og = '/assets/img/og-cover.png'
    return f'''<!doctype html>
<html lang="pt-BR" class="no-js">

<head>
  <meta charset="utf-8">
  {SCRIPT_NO_JS}
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(titulo)}</title>
  <meta name="description" content="{e(descricao)}">
  <meta name="author" content="Gustavo Martins">
  <meta name="theme-color" content="#0B0C0A">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{e(titulo)}">
  <meta property="og:description" content="{e(descricao)}">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:image" content="{url_og}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <link rel="icon" href="/assets/img/favicon.ico" sizes="any">
  <link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&amp;family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&amp;display=swap">
  <link rel="stylesheet" href="/assets/css/style.css?v={VERSAO}">
</head>

<body data-pagina="{e(caminho)}">
'''


def grupo_menu(id_, rotulo, itens, rodape=None):
    """Um grupo do menu: botão que abre um painel com itens (nome à esquerda, detalhe à direita)."""
    def item(nome, meta, href):
        detalhe = f'<span class="menu__meta">{e(meta)}</span>' if meta else ''
        return f'<li><a href="{href}"><span class="menu__nome">{e(nome)}</span>{detalhe}</a></li>'

    lis = ''.join(item(*i) for i in itens)
    pe = (f'<a class="menu__rodape" href="{rodape[1]}">{e(rodape[0])} {ic("seta", "ic ic--p")}</a>' if rodape else '')
    return f'''<li class="nav__item">
            <button type="button" class="nav__link nav__grupo" aria-expanded="false" aria-controls="menu-{id_}">{rotulo} {ic('baixo', 'ic ic--p')}</button>
            <div class="menu" id="menu-{id_}"><ul>{lis}</ul>{pe}</div>
          </li>'''


def header():
    servicos = grupo_menu('servicos', 'Serviços',
                          [(s['nome'], f'a partir de R$ {s["preco"]}', f'/servicos/{s["slug"]}/') for s in SERVICOS],
                          ('Garantia de 90 dias + monitoramento', '/garantia/'))
    projetos = grupo_menu('projetos', 'Projetos',
                          [(p['nome'], p['tag'].split(' · ')[0], f'/projetos/{p["slug"]}/') for p in PROJETOS],
                          ('Ver todos os projetos', '/#projetos'))
    trabalho = grupo_menu('trabalho', 'Como trabalho', [
        ('Como funciona', '', '/#como-trabalho'),
        ('Garantia de 90 dias', '', '/garantia/'),
        ('Manutenção mensal', f'R$ {MANUTENCAO["preco"]}/mês', '/garantia/#manutencao'),
        ('Dúvidas frequentes', '', '/duvidas/'),
        ('Quem faz', '', '/#sobre'),
    ])
    return f'''  <a class="pular" href="#conteudo">Pular para o conteúdo</a>
  <header class="topo" id="topo">
    <div class="c topo__in">
      <a class="marca" href="/" aria-label="Gustavo Martins — início">
        <img src="/assets/img/logo/simbolo-escuro.svg" width="213" height="127" alt="">
      </a>
      <nav class="nav" id="nav" aria-label="Principal">
        <ul class="nav__lista">
          {servicos}
          {projetos}
          {trabalho}
          <li class="nav__item"><a href="/#sobre" class="nav__link">Quem faz</a></li>
        </ul>
        <a class="btn btn--p btn--pq" href="{wa('Olá Gustavo, vi seu site e gostaria de um orçamento.')}" target="_blank" rel="noopener">Pedir orçamento</a>
      </nav>
      <button type="button" class="nav-botao" id="navBotao" aria-label="Abrir menu" aria-expanded="false" aria-controls="nav">
        {ic('menu', 'ic ic--abrir')}{ic('fechar', 'ic ic--fechar')}
      </button>
    </div>
  </header>

  <main id="conteudo">
'''


def chamada_final(titulo='Tem um projeto em mente? <em>Vamos tirar do papel.</em>',
                  texto='Me conte o que você precisa. Respondo no mesmo dia pelo WhatsApp e mando a proposta em até 2 dias úteis.',
                  msg='Olá Gustavo, vi seu site e gostaria de um orçamento.'):
    return f'''    <section class="secao chamada" id="contato">
      <div class="c">
        <div class="chamada__caixa revela">
          <h2 class="chamada__titulo">{titulo}</h2>
          <p class="chamada__texto">{texto}</p>
          <div class="acoes">
            <a class="btn btn--p" href="{wa(msg)}" target="_blank" rel="noopener">{ic('whats')} Conversar no WhatsApp</a>
            <a class="btn btn--l" href="mailto:{EMAIL}?subject=Or%C3%A7amento%20pelo%20site">{ic('email')} {EMAIL}</a>
          </div>
          <p class="status"><i></i> Agenda aberta para novos projetos · orçamento sem compromisso</p>
        </div>
      </div>
    </section>
'''


def footer():
    serv = ''.join(f'<li><a href="/servicos/{s["slug"]}/">{e(s["nome"])}</a></li>' for s in SERVICOS)
    proj = ''.join(f'<li><a href="/projetos/{p["slug"]}/">{e(p["nome"])}</a></li>' for p in PROJETOS)
    return f'''  </main>

  <footer class="rodape">
    <div class="c rodape__grade">
      <div class="rodape__marca">
        <img src="/assets/img/logo/simbolo-escuro.svg" width="213" height="127" alt="{{gm}} Gustavo Martins" loading="lazy">
        <p>Sites, landing pages e sistemas sob medida, com preço fechado e monitoramento depois da entrega. Porto Nacional/TO, para todo o Brasil.</p>
      </div>
      <div><h2 class="rodape__titulo">Serviços</h2><ul>{serv}<li><a href="/garantia/#manutencao">Manutenção mensal</a></li></ul></div>
      <div><h2 class="rodape__titulo">Projetos</h2><ul>{proj}</ul></div>
      <div><h2 class="rodape__titulo">Contato</h2><ul>
        <li><a href="{wa('Olá Gustavo, vi seu site e gostaria de um orçamento.')}" target="_blank" rel="noopener">WhatsApp</a></li>
        <li><a href="tel:{TEL}">{TEL_TEXTO}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a> · <a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></li>
      </ul></div>
    </div>
    <div class="c rodape__base">
      <p>© 2026 Gustavo Martins · <a href="/garantia/">Garantia</a> · <a href="/duvidas/">Dúvidas</a></p>
      <a class="selo-uivo" href="{STATUS}" target="_blank" rel="noopener" title="Status do site, monitorado com Uivo"><img src="{SELO}" alt="Monitorado com Uivo" width="200" height="24" loading="lazy"></a>
    </div>
  </footer>

  <script src="/assets/js/main.js?v={VERSAO}" defer></script>
  <!-- Vercel Web Analytics (sem cookies). Só existe no deploy da Vercel; fora dela dá 404, sem efeito na página. -->
  <script defer src="/_vercel/insights/script.js"></script>
</body>

</html>
'''


def trilha(*itens):
    partes = ['<a href="/">Início</a>']
    for texto, href in itens:
        partes.append(f'<a href="{href}">{e(texto)}</a>' if href else f'<span aria-current="page">{e(texto)}</span>')
    return '<nav class="trilha" aria-label="Você está em">' + '<span aria-hidden="true">/</span>'.join(partes) + '</nav>'


def cabeca_secao(rotulo, titulo, texto='', centro=False, id_titulo=''):
    idt = f' id="{id_titulo}"' if id_titulo else ''
    t = f'<p class="cabeca__texto">{texto}</p>' if texto else ''
    return f'''<header class="cabeca{' cabeca--centro' if centro else ''} revela">
          <p class="rotulo">{rotulo}</p>
          <h2 class="cabeca__titulo"{idt}>{titulo}</h2>
          {t}
        </header>'''


def lista_check(itens, classe='checks'):
    return f'<ul class="{classe}">' + ''.join(f'<li>{ic("check")}<span>{e(i)}</span></li>' for i in itens) + '</ul>'


def passos_html(passos):
    return '<ol class="passos">' + ''.join(
        f'<li class="passo revela"><span class="passo__n">{i + 1:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>'
        for i, (t, d) in enumerate(passos)) + '</ol>'


def faq_html(perguntas, abrir_primeira=True):
    return '<div class="faq">' + ''.join(
        f'<details class="faq__item"{" open" if abrir_primeira and i == 0 else ""}><summary>{e(q)}{ic("mais")}</summary><p>{e(a)}</p></details>'
        for i, (q, a) in enumerate(perguntas)) + '</div>'


def cartao_plano(s):
    return f'''<article class="plano revela">
            <div class="plano__topo">{ic(s["icone"], "ic plano__icone")}<span class="plano__tag">{e(s["tag"])}</span></div>
            <h3 class="plano__nome">{e(s["nome"])}</h3>
            <p class="plano__resumo">{e(s["resumo"])}</p>
            <p class="preco"><small>a partir de</small> <strong>R$ {s["preco"]}</strong></p>
            <p class="plano__prazo">{ic("relogio", "ic ic--p")} Prazo: {e(s["prazo"])}</p>
            {lista_check(s["inclui"][:4])}
            <details class="plano__mais">
              <summary>Saiba mais {ic("mais", "ic ic--p")}</summary>
              <p><strong>Para quem é:</strong> {e(s["para_quem"][0])}.</p>
              <p>{e(s["nao_e"])}</p>
            </details>
            <div class="plano__acoes">
              <a class="btn btn--p" href="/servicos/{s["slug"]}/">Ver plano {ic("seta")}</a>
              <a class="btn btn--t" href="{wa(f"Olá Gustavo, vi seu site e quero um orçamento de {s['nome'].lower()}.")}" target="_blank" rel="noopener">Quero este</a>
            </div>
          </article>'''


def cartao_projeto(p, grande=False):
    return f'''<a class="projeto{' projeto--grande' if grande else ''} revela" href="/projetos/{p["slug"]}/">
            <span class="projeto__img"><img src="{p["capa"]}" width="1600" height="1000" alt="{e("Tela do projeto " + p["nome"])}" loading="lazy"></span>
            <span class="projeto__corpo">
              <span class="projeto__tag">{e(p["tag"])}</span>
              <span class="projeto__nome">{e(p["nome"])}</span>
              <span class="projeto__resumo">{e(p["resumo"])}</span>
              <span class="projeto__link">Ver case {ic("seta")}</span>
            </span>
          </a>'''


# ─── Páginas ─────────────────────────────────────────────────────────────
def pagina_inicio():
    rk = PROJ['rodokarlla']
    diferenciais = ''.join(f'<li class="dif revela">{ic(i, "ic dif__icone")}<h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, t, d in DIFERENCIAIS)
    para_quem = ''.join(
        f'<a class="perfil revela" href="/servicos/{s}/">{ic(i, "ic perfil__icone")}<h3>{e(t)}</h3><p>{e(d)}</p><span class="perfil__link">{e(SERV[s]["nome"])} {ic("seta")}</span></a>'
        for i, t, d, s in PARA_QUEM)
    planos = '\n          '.join(cartao_plano(s) for s in SERVICOS)
    projetos = '\n          '.join(cartao_projeto(p, i == 0) for i, p in enumerate(PROJETOS))
    faq_top = [FAQ[0][1][0], FAQ[1][1][0], FAQ[2][1][0], FAQ[2][1][1]]
    return head('Gustavo Martins — Sites, landing pages e sistemas sob medida',
                'Sites que trazem clientes, landing pages e sistemas sob medida, com preço fechado, 90 dias de garantia e monitoramento 24h. Porto Nacional/TO, para todo o Brasil.',
                'inicio') + header() + f'''
    <section class="capa">
      <div class="c capa__grade">
        <div class="capa__texto">
          <p class="selo-agenda"><i></i> Agenda aberta para novos projetos</p>
          <h1 class="capa__titulo">Sites e sistemas que fazem o seu negócio <em>vender mais</em>.</h1>
          <p class="capa__lead">Eu sou o Gustavo. Crio sites, landing pages e sistemas sob medida, com preço fechado, e deixo tudo monitorado depois da entrega.</p>
          <div class="acoes">
            <a class="btn btn--p" href="{wa('Olá Gustavo, vi seu site e gostaria de um orçamento.')}" target="_blank" rel="noopener">{ic('whats')} Pedir orçamento</a>
            <a class="btn btn--l" href="#servicos">Ver planos e preços</a>
          </div>
          {lista_check(['Preço fechado antes de começar', 'Tudo no seu nome', '90 dias de garantia'], 'capa__fatos')}
        </div>
        <a class="vitrine" href="/projetos/rodokarlla/" aria-label="Ver o case da RODOKARLLA">
          <span class="navegador"><span class="navegador__barra" aria-hidden="true"><i></i><i></i><i></i><span>rodokarlla.com.br</span></span>
            <img src="{rk["capa"]}" width="1600" height="1000" alt="Site da RODOKARLLA, feito por Gustavo Martins" fetchpriority="high"></span>
          <span class="celular-moldura" aria-hidden="true"><img src="/assets/img/projetos/rodokarlla-v2/celular.webp" width="390" height="844" alt=""></span>
          <span class="vitrine__selo">{ic('check')}<span><strong>Site no ar</strong>monitorado pelo Uivo</span></span>
        </a>
      </div>
    </section>

    <section class="secao" id="diferenciais">
      <div class="c">
        {cabeca_secao('Por que comigo', 'O que muda trabalhando <em>comigo</em>.')}
        <ul class="difs">{diferenciais}</ul>
      </div>
    </section>

    <section class="secao secao--alt" id="para-quem">
      <div class="c">
        {cabeca_secao('Para quem é', 'Qual destes é o <em>seu caso</em>?', 'Cada negócio precisa de uma coisa. Escolha o que mais parece com o seu e veja o plano.')}
        <div class="perfis">{para_quem}</div>
      </div>
    </section>

    <section class="secao" id="servicos">
      <div class="c">
        {cabeca_secao('Serviços e preços', 'Escolha o ponto de partida. <em>O resto a gente ajusta.</em>', 'Valores de referência. O preço final vem numa proposta por escrito, depois de entender o seu projeto.')}
        <div class="planos">
          {planos}
        </div>
        <div class="manut revela">
          <div>
            <p class="rotulo">Depois dos 90 dias</p>
            <h3>Manutenção e monitoramento mensal</h3>
            <p>Hospedagem, backups, atualizações, pequenos ajustes e monitoramento 24h. Opcional, sem fidelidade.</p>
          </div>
          <div class="manut__lado">
            <p class="preco"><small>a partir de</small> <strong>R$ {MANUTENCAO["preco"]}</strong><small>/mês</small></p>
            <a class="btn btn--l btn--pq" href="/garantia/#manutencao">Ver detalhes {ic('seta')}</a>
          </div>
        </div>
      </div>
    </section>

    <section class="secao secao--alt" id="projetos">
      <div class="c">
        {cabeca_secao('Projetos', 'Não é só portfólio. <em>São projetos no ar.</em>')}
        <div class="projetos">
          {projetos}
        </div>
      </div>
    </section>

    <section class="secao" id="como-trabalho">
      <div class="c">
        {cabeca_secao('Como trabalho', 'Do primeiro oi ao <em>site no ar</em>.')}
        {passos_html(PASSOS)}
        <p class="nota revela">{ic('escudo', 'ic ic--p')} Todo projeto sai com 90 dias de correção sem custo e 90 dias de monitoramento 24h. <a href="/garantia/">Ver a garantia</a></p>
      </div>
    </section>

    <section class="secao secao--alt" id="duvidas">
      <div class="c duvidas-grade">
        <div>
          {cabeca_secao('Dúvidas', 'Antes de você <em>perguntar</em>.')}
          <a class="btn btn--l revela" href="/duvidas/">Ver todas as dúvidas {ic('seta')}</a>
        </div>
        <div class="revela">{faq_html(faq_top)}</div>
      </div>
    </section>

    <section class="secao" id="sobre">
      <div class="c sobre">
        <figure class="sobre__foto revela">
          <img src="/assets/img/sobre/gustavo.webp" width="640" height="800" alt="Gustavo Martins, desenvolvedor de software" loading="lazy">
        </figure>
        <div class="sobre__corpo revela">
          <p class="rotulo">Quem faz</p>
          <h2 class="cabeca__titulo">Gustavo Martins</h2>
          <p class="sobre__cargo">Analista de sistemas · Porto Nacional/TO</p>
          <p class="sobre__texto">Desde 2020 crio sites e sistemas, e também cuido da parte que ninguém vê: servidor, segurança, backups e o deploy que coloca tudo no ar. Como gerente administrativo de uma loja agropecuária, criei o sistema que a equipe usa todos os dias. Por isso falo a língua de quem tem um negócio: antes do código, vem o que faz você vender mais e perder menos tempo.</p>
          <div class="sobre__colunas">
            <div>
              <h3 class="sobre__titulo">Trajetória</h3>
              <ol class="linha">
                <li><span>2020 — hoje</span><strong>Desenvolvedor freelancer</strong>Sites, landing pages e sistemas para clientes</li>
                <li><span>Hoje</span><strong>Gerente administrativo · Porto Rural</strong>Criei e mantenho o sistema da loja</li>
                <li><span>2025</span><strong>DevOps Engineer · DIX Digital</strong>CI/CD, AWS e containers Docker</li>
                <li><span>2022 — 2025</span><strong>Estágios no IFTO</strong>Desenvolvimento full stack e infraestrutura</li>
              </ol>
            </div>
            <div>
              <h3 class="sobre__titulo">Formação</h3>
              <ol class="linha">
                <li><span>2025 — 2026</span><strong>Pós em Análise e Projeto de Software</strong></li>
                <li><span>2021 — 2024</span><strong>Bacharel em Sistemas de Informação</strong>IFTO · Porto Nacional</li>
                <li><span>2018 — 2020</span><strong>Técnico em Informática para Internet</strong>IFTO · Porto Nacional</li>
              </ol>
            </div>
          </div>
          <p class="sobre__links"><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn {ic('externo', 'ic ic--p')}</a><a href="{GITHUB}" target="_blank" rel="noopener">GitHub {ic('externo', 'ic ic--p')}</a></p>
        </div>
      </div>
    </section>

''' + chamada_final() + footer()


def pagina_servico(s):
    caso = PROJ[s['caso']]
    outros = ''.join(
        f'<a class="outro revela" href="/servicos/{o["slug"]}/">{ic(o["icone"], "ic outro__icone")}<span><strong>{e(o["nome"])}</strong><small>a partir de R$ {o["preco"]}</small></span>{ic("seta")}</a>'
        for o in SERVICOS if o['slug'] != s['slug'])
    tecnico = ''.join(f'<li class="tec revela">{ic(i, "ic tec__icone")}<h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, t, d in s['tecnico'])
    msg = f"Olá Gustavo, vi a página de {s['nome'].lower()} e quero um orçamento."
    return head(f'{s["nome"]} — Gustavo Martins',
                f'{s["nome"]} a partir de R$ {s["preco"]}: {s["resumo"]} Preço fechado, 90 dias de garantia e monitoramento.',
                'servico') + header() + f'''
    <section class="pag-topo">
      <div class="c pag-topo__grade">
        <div>
          {trilha(('Serviços', '/#servicos'), (s['nome'], None))}
          <p class="rotulo">{ic(s['icone'], 'ic ic--p')} {e(s['tag'])}</p>
          <h1 class="pag-topo__titulo">{e(s['nome'])}</h1>
          <p class="pag-topo__lead">{e(s['lead'])}</p>
        </div>
        <aside class="caixa-preco">
          <p class="preco"><small>a partir de</small> <strong>R$ {s['preco']}</strong></p>
          <p class="caixa-preco__linha">{ic('relogio', 'ic ic--p')} Prazo: {e(s['prazo'])}</p>
          <p class="caixa-preco__linha">{ic('escudo', 'ic ic--p')} 90 dias de garantia + monitoramento</p>
          <a class="btn btn--p" href="{wa(msg)}" target="_blank" rel="noopener">{ic('whats')} Quero um orçamento</a>
          <a class="btn btn--t" href="#incluso">Ver o que está incluso</a>
        </aside>
      </div>
    </section>

    <section class="secao" id="visao-geral">
      <div class="c duas">
        <div class="revela">
          <p class="rotulo">Visão geral</p>
          <h2 class="cabeca__titulo">Para quem <em>é</em>.</h2>
          {lista_check(s['para_quem'])}
          <p class="aviso">{e(s['nao_e'])}</p>
        </div>
        <div class="revela" id="incluso">
          <p class="rotulo">O que está incluso</p>
          <h2 class="cabeca__titulo">O que você <em>recebe</em>.</h2>
          {lista_check(s['inclui'])}
        </div>
      </div>
    </section>

    <section class="secao secao--alt" id="processo">
      <div class="c">
        {cabeca_secao('Como funciona', 'O processo, <em>passo a passo</em>.')}
        {passos_html(s['processo'])}
      </div>
    </section>

    <section class="secao" id="decisoes">
      <div class="c">
        {cabeca_secao('Decisões técnicas', 'O que tem <em>por trás</em>.')}
        <ul class="tecs">{tecnico}</ul>
      </div>
    </section>

    <section class="secao secao--alt" id="garantia">
      <div class="c">
        <div class="faixa-garantia revela">
          {ic('escudo', 'ic faixa-garantia__icone')}
          <div>
            <h2>90 dias de garantia e de monitoramento</h2>
            <p>Qualquer erro é corrigido sem custo por 90 dias, e o site fica monitorado 24h nesse período. Código, domínio e acessos são seus.</p>
          </div>
          <a class="btn btn--l btn--pq" href="/garantia/">Ver a garantia {ic('seta')}</a>
        </div>
      </div>
    </section>

    <section class="secao" id="projeto-real">
      <div class="c">
        {cabeca_secao('Projeto real', 'Um projeto assim, <em>no ar</em>.')}
        <div class="projetos projetos--um">{cartao_projeto(caso, True)}</div>
      </div>
    </section>

    <section class="secao secao--alt" id="duvidas-servico">
      <div class="c duvidas-grade">
        <div>{cabeca_secao('Dúvidas', 'Sobre <em>' + e(s['nome'].lower()) + '</em>.')}
          <a class="btn btn--l revela" href="/duvidas/">Todas as dúvidas {ic('seta')}</a></div>
        <div class="revela">{faq_html(s['faq'])}</div>
      </div>
    </section>

    <section class="secao" id="outros">
      <div class="c">
        <p class="rotulo revela">Outros serviços</p>
        <div class="outros">{outros}</div>
      </div>
    </section>

''' + chamada_final(f'Pronto para começar a sua <em>{e(s["nome"].lower())}</em>?', msg=msg) + footer()


def pagina_projeto(p):
    def tela(nome, legenda, i):
        larg, alt = p['formato'] or (1600, 1000)
        return (f'<figure class="tela revela"><a href="/assets/img/projetos/{p["pasta"]}/{nome}.webp" target="_blank" rel="noopener">'
                f'<img src="/assets/img/projetos/{p["pasta"]}/{nome}.webp" width="{larg}" height="{alt}" alt="{e(legenda)}" loading="{"eager" if i == 0 else "lazy"}"></a>'
                f'<figcaption>{e(legenda)}</figcaption></figure>')
    telas = ''.join(tela(n, l, i) for i, (n, l) in enumerate(p['telas']))
    links = ''
    if p['site']:
        links += f'<a class="btn btn--p btn--pq" href="{p["site"]}" target="_blank" rel="noopener">Visitar o site {ic("externo")}</a>'
    if p['codigo']:
        links += f'<a class="btn btn--l btn--pq" href="{p["codigo"]}" target="_blank" rel="noopener">Ver o código {ic("externo")}</a>'
    servico = SERV.get(p['servico'])
    ctaserv = (f'<a class="outro revela" href="/servicos/{servico["slug"]}/">{ic(servico["icone"], "ic outro__icone")}<span><strong>Quero um projeto assim</strong><small>{e(servico["nome"])} · a partir de R$ {servico["preco"]}</small></span>{ic("seta")}</a>'
               if servico else '')
    outros = ''.join(cartao_projeto(o) for o in PROJETOS if o['slug'] != p['slug'])
    return head(f'{p["nome"]} — case · Gustavo Martins', p['resumo'], 'projeto') + header() + f'''
    <section class="pag-topo">
      <div class="c">
        {trilha(('Projetos', '/#projetos'), (p['nome'], None))}
        <p class="rotulo">{e(p['tag'])}</p>
        <h1 class="pag-topo__titulo">{e(p['nome'])}</h1>
        <p class="pag-topo__lead">{e(p['resumo'])}</p>
        <div class="acoes">{links}</div>
        <div class="case-capa revela"><img src="{p['capa']}" width="1600" height="1000" alt="{e('Tela principal do projeto ' + p['nome'])}" fetchpriority="high"></div>
      </div>
    </section>

    <section class="secao" id="desafio">
      <div class="c duas">
        <div class="revela"><p class="rotulo">O problema</p><h2 class="cabeca__titulo">O <em>desafio</em>.</h2><p class="prosa">{e(p['desafio'])}</p></div>
        <div class="revela"><p class="rotulo">A solução</p><h2 class="cabeca__titulo">O que eu <em>fiz</em>.</h2><p class="prosa">{e(p['solucao'])}</p></div>
      </div>
    </section>

    <section class="secao secao--alt" id="como-funciona">
      <div class="c">
        {cabeca_secao('Como funciona', 'Na <em>prática</em>.')}
        {passos_html(p['passos'])}
      </div>
    </section>

    <section class="secao" id="telas">
      <div class="c">
        {cabeca_secao('Telas', 'Por <em>dentro</em>.', 'Clique numa tela para ver em tamanho real.')}
        <div class="telas{' telas--livre' if not p['formato'] else ''}">{telas}</div>
      </div>
    </section>

    <section class="secao secao--alt" id="tecnico">
      <div class="c duas">
        <div class="revela"><p class="rotulo">Decisões técnicas</p><h2 class="cabeca__titulo">Do código <em>à produção</em>.</h2>{lista_check(p['decisoes'])}</div>
        <div class="revela"><p class="rotulo">Tecnologias</p><ul class="stack">{''.join(f'<li>{e(t)}</li>' for t in p['stack'])}</ul>
          <p class="rotulo rotulo--espaco">Resultado</p><p class="prosa">{e(p['resultado'])}</p></div>
      </div>
    </section>

    <section class="secao" id="mais">
      <div class="c">
        {('<div class="outros outros--um">' + ctaserv + '</div>') if ctaserv else ''}
        <p class="rotulo revela rotulo--espaco">Outros projetos</p>
        <div class="projetos projetos--dois">{outros}</div>
      </div>
    </section>

''' + chamada_final('Quer algo assim para o <em>seu negócio</em>?') + footer()


def pagina_garantia():
    porTipo = ''.join(f'<li class="tec revela">{ic(s["icone"], "ic tec__icone")}<h3>{e(s["nome"])}</h3><p>90 dias de correção e de monitoramento a partir da publicação.</p><a class="perfil__link" href="/servicos/{s["slug"]}/">Ver plano {ic("seta")}</a></li>' for s in SERVICOS)
    return head('Garantia de 90 dias — Gustavo Martins',
                '90 dias de correção sem custo e 90 dias de monitoramento 24h em todo projeto. Código, domínio e acessos no seu nome.',
                'garantia') + header() + f'''
    <section class="pag-topo">
      <div class="c">
        {trilha(('Garantia', None))}
        <p class="rotulo">{ic('escudo', 'ic ic--p')} Garantia</p>
        <h1 class="pag-topo__titulo">90 dias de garantia e de monitoramento.</h1>
        <p class="pag-topo__lead">Entregar é metade do trabalho. Por 90 dias depois da publicação, eu corrijo qualquer erro sem custo e o seu site fica vigiado 24 horas por dia.</p>
      </div>
    </section>

    <section class="secao" id="pilares">
      <div class="c">
        <ul class="difs">
          <li class="dif revela">{ic('engrenagem', 'ic dif__icone')}<h3>Correção sem custo</h3><p>Algo que deveria funcionar e não funciona? Eu corrijo, sem cobrar, por 90 dias.</p></li>
          <li class="dif revela">{ic('radar', 'ic dif__icone')}<h3>Monitoramento 24h</h3><p>O Uivo confere o site a cada minuto. Se cair, eu fico sabendo antes de você.</p></li>
          <li class="dif revela">{ic('relogio', 'ic dif__icone')}<h3>Resposta em até 24h</h3><p>Você me avisa pelo WhatsApp e recebe o diagnóstico em até 24 horas.</p></li>
          <li class="dif revela">{ic('chave', 'ic dif__icone')}<h3>Tudo é seu</h3><p>Código, domínio, hospedagem e acessos ficam no seu nome, com ou sem garantia.</p></li>
        </ul>
      </div>
    </section>

    <section class="secao secao--alt" id="cobertura">
      <div class="c duas">
        <div class="revela"><p class="rotulo">Está coberto</p><h2 class="cabeca__titulo">O que a garantia <em>cobre</em>.</h2>
          {lista_check(['Erros e falhas no que foi entregue', 'Botões, formulários e links que não funcionam', 'Problemas de exibição no celular ou em navegadores atuais', 'Queda ou lentidão causada pelo código entregue', 'Ajustes pequenos de texto combinados na entrega'])}</div>
        <div class="revela"><p class="rotulo">Não está coberto</p><h2 class="cabeca__titulo">O que fica <em>de fora</em>.</h2>
          {lista_check(['Funcionalidades novas ou páginas a mais (viram um orçamento)', 'Mudanças feitas por terceiros no código ou no painel', 'Conteúdo novo (textos, fotos e produtos) depois da entrega', 'Custos de domínio, hospedagem e serviços de terceiros'], 'checks checks--x')}</div>
      </div>
    </section>

    <section class="secao" id="como-acionar">
      <div class="c">
        {cabeca_secao('Como acionar', 'Simples <em>assim</em>.')}
        {passos_html([('Me avise', 'Mande pelo WhatsApp o que aconteceu, com um print se possível.'), ('Diagnóstico em até 24h', 'Eu confiro, explico a causa e digo o prazo da correção.'), ('Correção no ar', 'Corrijo, publico e te aviso. Sem custo, dentro dos 90 dias.')])}
      </div>
    </section>

    <section class="secao secao--alt" id="manutencao">
      <div class="c duas">
        <div class="revela">
          <p class="rotulo">Depois dos 90 dias</p>
          <h2 class="cabeca__titulo">Manutenção e <em>monitoramento</em> mensal.</h2>
          <p class="prosa">Quando a garantia termina, você escolhe: segue por conta própria (está tudo no seu nome) ou continua comigo no plano mensal, sem fidelidade.</p>
          <p class="preco preco--grande"><small>a partir de</small> <strong>R$ {MANUTENCAO['preco']}</strong><small>/mês</small></p>
          <a class="btn btn--p" href="{wa('Olá Gustavo, quero saber mais sobre o plano de manutenção.')}" target="_blank" rel="noopener">{ic('whats')} Quero o plano mensal</a>
        </div>
        <div class="revela"><p class="rotulo">O que inclui</p>{lista_check(MANUTENCAO['itens'])}</div>
      </div>
    </section>

    <section class="secao" id="por-tipo">
      <div class="c">
        {cabeca_secao('Por tipo de projeto', 'Vale para <em>todos</em>.')}
        <ul class="tecs">{porTipo}</ul>
      </div>
    </section>

''' + chamada_final('Ficou alguma <em>dúvida</em>?', 'Me chame no WhatsApp e eu explico como a garantia funciona no seu caso.', 'Olá Gustavo, tenho uma dúvida sobre a garantia.') + footer()


def pagina_duvidas():
    grupos = ''.join(f'<div class="grupo revela"><h2 class="grupo__titulo">{e(g)}</h2>{faq_html(qs, False)}</div>' for g, qs in FAQ)
    return head('Dúvidas frequentes — Gustavo Martins',
                'Preço, pagamento, prazo, garantia e o que acontece depois da entrega: as dúvidas mais comuns sobre sites e sistemas sob medida.',
                'duvidas') + header() + f'''
    <section class="pag-topo">
      <div class="c">
        {trilha(('Dúvidas', None))}
        <p class="rotulo">Dúvidas frequentes</p>
        <h1 class="pag-topo__titulo">Antes de você perguntar.</h1>
        <p class="pag-topo__lead">As perguntas que eu mais recebo, separadas por assunto. Não achou a sua? Me chame no WhatsApp.</p>
      </div>
    </section>

    <section class="secao secao--cola">
      <div class="c duvidas-pag">
        <div class="grupos">{grupos}</div>
        <aside class="ajuda revela">
          {ic('whats', 'ic ajuda__icone')}
          <h2>Não achou a sua dúvida?</h2>
          <p>Fale direto comigo pelo WhatsApp. Respondo no mesmo dia.</p>
          <a class="btn btn--p" href="{wa('Olá Gustavo, tenho uma dúvida.')}" target="_blank" rel="noopener">Perguntar no WhatsApp</a>
        </aside>
      </div>
    </section>

''' + chamada_final() + footer()


def gravar(caminho, html):
    destino = RAIZ / caminho
    destino.parent.mkdir(parents=True, exist_ok=True)
    html = '\n'.join(linha.rstrip() for linha in html.split('\n'))  # sem espaço no fim das linhas
    destino.write_text(html, encoding='utf-8', newline='\n')
    print('gerado', caminho)


if __name__ == '__main__':
    gravar('index.html', pagina_inicio())
    for s in SERVICOS:
        gravar(f'servicos/{s["slug"]}/index.html', pagina_servico(s))
    for p in PROJETOS:
        gravar(f'projetos/{p["slug"]}/index.html', pagina_projeto(p))
    gravar('garantia/index.html', pagina_garantia())
    gravar('duvidas/index.html', pagina_duvidas())

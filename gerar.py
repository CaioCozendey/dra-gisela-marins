"""Gera o site em ./site.  Uso: python3 gerar.py  (não precisa instalar nada)."""
import html, json, pathlib, urllib.parse

# ===== DADOS (edite aqui e rode de novo) =====
NOME = 'Dra. Gisela Marins'
CRO = 'CRO-RJ 19323'
URL = ''            # domínio final, ex.: 'https://www.seudominio.com.br'
ZAP = '5522998363265'
CEL = '(22) 99836-3265'
FIXO = '(22) 2722-0658'
INSTA = 'https://www.instagram.com/dragiselamarins'
RUA = 'R. Alvarenga Filho, 144, Sala 103'
BAIRRO = 'Parque Avenida Pelinca'
CIDADE, UF, CEP = 'Campos dos Goytacazes', 'RJ', '28035-125'
AVATAR = 'gisela.jpg'
# Casos clínicos: SOMENTE com autorização por escrito do paciente, seguindo as normas do CFO.
# Coloque os arquivos em site/casos/ e liste: ('casos/foto1.jpg', 'Procedimento realizado')
CASOS = []
# =============================================

SAIDA = pathlib.Path(__file__).parent / 'site'
e = html.escape
endereco = f'{RUA}, {BAIRRO}, {CIDADE} - {UF}, {CEP}'
mapa = urllib.parse.quote(endereco)

def zap(msg='Olá, Dra. Gisela! Vim pelo site e gostaria de agendar uma avaliação.'):
    return f'https://wa.me/{ZAP}?text={urllib.parse.quote(msg)}'
def bzap(texto, msg=None, classe='btn'):
    return f'<a class="{classe}" href="{e(zap(msg) if msg else zap())}" target="_blank" rel="noopener">{texto}</a>'
def lista(i): return '<ul class="checks">' + ''.join(f'<li>{x}</li>' for x in i) + '</ul>'

# (arquivo, nome, resumo, o que é, quando procurar, como funciona, cuidados)
T = [
 ('estetica-do-sorriso.html','Estética do sorriso','Forma, proporção e harmonia dos dentes.','Planejamento para melhorar a aparência do sorriso, como facetas e lentes, sempre depois de avaliar a saúde da boca.',['Dentes com formato ou tamanho que incomodam','Pequenos espaços','Desgastes aparentes'],['Avaliação e conversa sobre expectativas','Planejamento','Execução e ajustes','Revisões'],['Não usar os dentes para abrir embalagens','Manter higiene e revisões em dia']),
 ('clareamento.html','Clareamento dental','Dentes mais claros com acompanhamento.','Uso de agentes clareadores sob orientação profissional. O resultado varia de pessoa para pessoa e não muda a cor de restaurações e próteses.',['Dentes amarelados ou manchados'],['Avaliação de dentes e gengivas','Escolha da técnica','Aplicação acompanhada','Orientação de manutenção'],['Avisar sobre sensibilidade','Seguir as orientações sobre alimentos com corantes','Não usar produtos por conta própria']),
 ('aparelho-ortodontico.html','Aparelho ortodôntico','Alinhamento dos dentes e da mordida.','Movimentação gradual dos dentes para melhorar o alinhamento e o encaixe da mordida.',['Dentes apinhados ou separados','Mordida que não encaixa bem'],['Documentação ortodôntica','Instalação do aparelho','Manutenções periódicas','Contenção'],['Higienizar com cuidado ao redor das peças','Evitar alimentos duros e pegajosos','Não faltar às manutenções']),
 ('restauracoes.html','Restaurações','Recuperação de dentes fraturados ou com cárie.','Devolve forma e função a dentes com cárie, desgaste ou pequenas fraturas, inclusive na borda dos dentes da frente.',['Dente lascado','Cárie','Restauração antiga com falhas'],['Exame do dente','Preparo','Restauração','Ajuste e polimento'],['Evitar morder objetos duros','Revisar periodicamente']),
 ('laserterapia.html','Laserterapia','Laser de baixa intensidade como apoio ao tratamento.','Aplicação de luz de baixa intensidade para auxiliar no alívio de dor e na cicatrização em situações selecionadas. Não substitui o tratamento médico ou odontológico indicado.',['Lesões na boca, como aftas e herpes','Outras situações definidas em avaliação'],['Avaliação e diagnóstico','Aplicação em sessões','Acompanhamento'],['Informar doenças e medicamentos em uso','Seguir também as orientações médicas']),
 ('prevencao.html','Prevenção e limpeza','Revisões para manter a boca saudável.','Exame, limpeza profissional e orientação de higiene para prevenir cáries e problemas de gengiva.',['Revisão periódica','Gengiva que sangra','Mau hálito'],['Exame clínico','Limpeza','Orientação personalizada'],['Escovar com creme dental com flúor','Usar fio dental todos os dias']),
]
QUEIXAS = [('Cor dos dentes',1),('Dentes tortos',2),('Formato do sorriso',0),('Dente quebrado',3),('Ferida ou afta',4),('Faz tempo que não vou',5)]

MENU = [('index.html','Início'),('tratamentos.html','Tratamentos'),('sobre.html','Sobre'),('cuidados.html','Cuidados'),('contato.html','Contato')]

def pagina(arq, titulo, desc, corpo, ativo=None, extra=None):
    ativo = ativo or arq
    nav = ''.join(f'<a href="{a}"{" aria-current=\"page\"" if a==ativo else ""}>{n}</a>' for a,n in MENU)
    ld = [{'@context':'https://schema.org','@type':'Dentist','name':f'{NOME} | Cirurgiã-dentista','telephone':'+'+ZAP,'sameAs':[INSTA],
           'address':{'@type':'PostalAddress','streetAddress':f'{RUA}, {BAIRRO}','addressLocality':CIDADE,'addressRegion':UF,'postalCode':CEP,'addressCountry':'BR'}}]
    if extra: ld.append(extra)
    canon = f'<link rel="canonical" href="{URL}/{arq}"><meta property="og:url" content="{URL}/{arq}">' if URL else ''
    (SAIDA/arq).write_text(f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:locale" content="pt_BR">{canon}
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='32' fill='%236E0F3C'/%3E%3Ctext x='32' y='42' font-family='Arial' font-weight='bold' font-size='26' text-anchor='middle' fill='white'%3EGM%3C/text%3E%3C/svg%3E">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;800&family=Figtree:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="estilo.css"><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header><div class="caixa topo"><a class="marca" href="index.html"><img src="{AVATAR}" alt=""><span><b>Gisela Marins</b><small>Cirurgiã-dentista</small></span></a>
<button id="menu" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav" aria-label="Principal">{nav}</nav></div></header>
<main id="conteudo">{corpo}</main>
<footer><div class="caixa colunas3"><div><b>{NOME}</b><p>Cirurgiã-dentista · {CRO}<br>Rejuvenescendo seu sorriso</p></div>
<div><b>Contato</b><p>WhatsApp: <a href="{e(zap())}">{CEL}</a><br>Telefone: <a href="tel:+552227220658">{FIXO}</a><br><a href="{INSTA}">@dragiselamarins</a></p></div>
<div><b>Endereço</b><p>{e(endereco)}</p></div></div>
<p class="caixa aviso">Conteúdo informativo. Indicações e resultados variam e dependem de avaliação presencial.</p></footer>
<a class="flutua" href="{e(zap())}" target="_blank" rel="noopener">WhatsApp</a><script src="site.js"></script></body></html>''', encoding='utf-8')

def capa(sobre, titulo, texto):
    return f'<section class="capa"><div class="caixa"><p class="olho">{sobre}</p><h1>{titulo}</h1><p class="lead">{texto}</p></div></section>'
def chamada(msg=None):
    return f'<section class="chamada"><div class="caixa"><div><h2>Seu próximo sorriso começa numa conversa</h2><p>Agende sua avaliação.</p></div>{bzap("Agendar pelo WhatsApp", msg, "btn claro")}</div></section>'
def cartoes(n=None):
    return '<div class="grade g3">' + ''.join(f'<a class="cartao link area" href="{a}"><h3>{t}</h3><p>{r}</p><span>Saiba mais →</span></a>' for a,t,r,*_ in T[:n]) + '</div>'

chips = ''.join(f'<button type="button" data-s="s{i}" aria-pressed="false">{q}</button>' for i,(q,_) in enumerate(QUEIXAS))
paineis = ''.join(f'<div class="painel" id="s{i}"><h3>{T[k][1]}</h3><p>{T[k][2]}</p><p class="botoes">{bzap("Quero avaliar", f"Olá, Dra. Gisela! O que me incomoda: {q.lower()}. Gostaria de agendar uma avaliação.")}<a href="{T[k][0]}">Ler mais</a></p></div>' for i,(q,k) in enumerate(QUEIXAS))

perg = [('Como agendo uma consulta?','Pelo WhatsApp ou pelo telefone fixo.'),
 ('O clareamento serve para qualquer pessoa?','Não. É preciso avaliar dentes e gengivas antes.'),
 ('Quanto tempo dura o tratamento com aparelho?','Depende de cada caso. A estimativa é dada depois da avaliação.'),
 ('Aceita convênio e quais as formas de pagamento?','Consulte pelo WhatsApp.')]
faq = ''.join(f'<details><summary>{p}</summary><p>{r}</p></details>' for p,r in perg)
ld = {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':p,'acceptedAnswer':{'@type':'Answer','text':r}} for p,r in perg]}
casos = ''
if CASOS:
    casos = '<section><div class="caixa"><p class="olho">Casos clínicos</p><h2>Trabalhos realizados</h2><div class="casos">' + ''.join(f'<figure><img src="{f}" alt="{e(l)}" loading="lazy"><figcaption>{e(l)} · {NOME} · {CRO}</figcaption></figure>' for f,l in CASOS) + '</div><p class="registro">Imagens publicadas com autorização. Os resultados variam de pessoa para pessoa.</p></div></section>'

pagina('index.html',f'{NOME} | Dentista em {CIDADE}',f'Estética do sorriso, clareamento, aparelho, restaurações e laserterapia na Pelinca, {CIDADE}. Agende sua avaliação.', f'''
<section class="hero"><div class="caixa duas"><div><p class="olho">Pelinca · {CIDADE}</p><h1>Rejuvenescendo <em>seu sorriso</em></h1>
<p class="lead">Cuidado odontológico que vai além dos dentes: escuta, planejamento e atenção ao seu bem-estar.</p>
<p class="botoes">{bzap("Agendar avaliação")}<a class="btn linha" href="tratamentos.html">Ver tratamentos</a></p>
<p class="registro">{NOME} · Cirurgiã-dentista · {CRO}</p></div>
<div class="painel-hero"><h2>O que incomoda no seu sorriso?</h2><div class="chips">{chips}</div>{paineis}</div></div></section>
<section><div class="caixa"><p class="olho">Tratamentos</p><h2>Do cuidado diário à estética</h2>{cartoes()}</div></section>{casos}
<section class="suave"><div class="caixa"><p class="olho">Sua jornada</p><h2>Como funciona o atendimento</h2><ol class="grade g3 passos"><li><h3>Avaliação</h3><p>Conversa e exame para entender o que você deseja e o que sua boca precisa.</p></li><li><h3>Planejamento</h3><p>Opções e etapas explicadas antes de começar.</p></li><li><h3>Acompanhamento</h3><p>Revisões para manter o resultado.</p></li></ol></div></section>
<section><div class="caixa estreita"><h2>Perguntas frequentes</h2>{faq}</div></section>{chamada()}''', extra=ld)

pagina('tratamentos.html',f'Tratamentos | {NOME}','Conheça os tratamentos: estética do sorriso, clareamento, ortodontia, restaurações, laserterapia e prevenção.', capa('Tratamentos','O que podemos cuidar','A indicação é sempre feita em avaliação.')+f'<section><div class="caixa">{cartoes()}</div></section>{chamada()}')
for arq,tit,res,oque,quando,etapas,cuid in T:
    passos = ''.join(f'<li><h3>{x}</h3></li>' for x in etapas)
    pagina(arq,f'{tit} em {CIDADE} | {NOME}',f'{tit}: {res}', capa('Tratamento',tit,res)+f'''<section><article class="caixa estreita"><a href="tratamentos.html">← Todos os tratamentos</a><h2>O que é</h2><p>{oque}</p><h2>Quando procurar</h2>{lista(quando)}<h2>Como funciona</h2><ol class="grade g2 passos">{passos}</ol><h2>Cuidados</h2>{lista(cuid)}<p class="alerta">Informação geral. Riscos, limites e alternativas são explicados na consulta.</p></article></section>{chamada(f"Olá, Dra. Gisela! Tenho interesse em {tit.lower()}.")}''', ativo='tratamentos.html')

pagina('sobre.html',f'Sobre a {NOME}',f'{NOME}, cirurgiã-dentista em {CIDADE}. {CRO}.', capa('Sobre','Prazer, Gisela!',f'Cirurgiã-dentista · {CRO}')+f'''<section><div class="caixa estreita"><img class="avatar" src="{AVATAR}" alt="{NOME}"><h2>Cuidado que vai além do sorriso</h2><p class="lead">Atendimento atento à pessoa, para que cada paciente se sinta ouvido e seguro em cada etapa.</p><p>{bzap("Falar com o consultório")} <a class="btn linha" href="{INSTA}" target="_blank" rel="noopener">Ver o Instagram</a></p></div></section>{chamada()}''')

pagina('cuidados.html',f'Cuidados com o sorriso | {NOME}','Dicas de higiene e o que fazer em uma urgência dental.', capa('Cuidados','Seu sorriso em casa','Orientações gerais para o dia a dia.')+'<section><div class="caixa"><div class="grade g3">'+''.join(f'<article class="cartao"><h3>{a}</h3>{lista(b)}</article>' for a,b in [('Todos os dias',['Escovar ao menos duas vezes, com flúor','Usar fio dental','Trocar a escova a cada três meses']),('Com aparelho',['Usar passa-fio e escova interdental','Evitar alimentos duros','Procurar o consultório se uma peça soltar']),('Dente permanente saiu na pancada',['Segurar pela coroa, sem esfregar','Levar em leite ou soro','Ir ao dentista em até uma hora'])])+f'</div></div></section>{chamada()}')

pagina('contato.html',f'Agendar avaliação | {NOME}',f'Agende pelo WhatsApp ou telefone. {endereco}.', capa('Contato','Agende sua avaliação','Preencha e envie pelo WhatsApp.')+f'''
<section><div class="caixa duas topo-alinhado"><form id="form" class="cartao" data-zap="{ZAP}"><label>Seu nome<input name="nome" required maxlength="60" autocomplete="name"></label>
<label>Assunto<select name="assunto"><option>Avaliação geral</option>{"".join(f"<option>{t[1]}</option>" for t in T)}</select></label>
<label>Período preferido<select name="periodo"><option>manhã</option><option>tarde</option></select></label><button class="btn">Enviar pelo WhatsApp</button></form>
<div><h2>Onde estamos</h2><p>{e(endereco)}</p><p>WhatsApp {CEL} · Telefone {FIXO}</p><iframe title="Mapa" src="https://www.google.com/maps?q={mapa}&output=embed" loading="lazy"></iframe><p><a class="btn linha" href="https://www.google.com/maps/search/?api=1&query={mapa}" target="_blank" rel="noopener">Abrir no Google Maps</a></p></div></div></section>''')

if URL:
    arqs = sorted(p.name for p in SAIDA.glob('*.html'))
    (SAIDA/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{URL}/{a}</loc></url>' for a in arqs)+'</urlset>')
    (SAIDA/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
print('Site gerado em', SAIDA)

import { useEffect, useState } from 'react'
import { clinica, casos, zap } from './dados.js'
import { tratamentos, queixas, perguntas } from './conteudo.js'

const menu = [['', 'Início'], ['tratamentos', 'Tratamentos'], ['sobre', 'Sobre'], ['cuidados', 'Cuidados'], ['contato', 'Contato']]
const fora = { target: '_blank', rel: 'noopener noreferrer' }
const porId = (id) => tratamentos.find((t) => t.id === id)
const mapa = encodeURIComponent(clinica.endereco)

function Zap({ msg, className = 'btn', children }) {
  return <a className={className} href={zap(msg)} {...fora}>{children}</a>
}
function Capa({ sobre, titulo, texto }) {
  return <section className="capa"><div className="caixa"><p className="olho">{sobre}</p><h1>{titulo}</h1><p className="lead">{texto}</p></div></section>
}
function Chamada({ msg }) {
  return (
    <section className="chamada"><div className="caixa">
      <div><h2>Seu próximo sorriso começa numa conversa</h2><p>Agende sua avaliação.</p></div>
      <Zap msg={msg} className="btn claro">Agendar pelo WhatsApp</Zap>
    </div></section>
  )
}
function Lista({ itens }) {
  return <ul className="checks">{itens.map((x) => <li key={x}>{x}</li>)}</ul>
}
function Cartoes() {
  return (
    <div className="grade g3">
      {tratamentos.map((t) => <a key={t.id} className="cartao link area" href={`#/tratamento/${t.id}`}><h3>{t.nome}</h3><p>{t.resumo}</p><span>Saiba mais →</span></a>)}
    </div>
  )
}

function Incomodo() {
  const [sel, setSel] = useState(0)
  const q = queixas[sel]
  const t = porId(q.id)
  return (
    <div className="painel-hero">
      <h2>O que incomoda no seu sorriso?</h2>
      <div className="chips">{queixas.map((x, i) => <button type="button" key={x.texto} aria-pressed={i === sel} onClick={() => setSel(i)}>{x.texto}</button>)}</div>
      <div className="painel" aria-live="polite">
        <h3>{t.nome}</h3><p>{t.resumo}</p>
        <p className="botoes"><Zap msg={`Olá, Dra. Gisela! O que me incomoda: ${q.texto.toLowerCase()}. Gostaria de agendar uma avaliação.`}>Quero avaliar</Zap><a href={`#/tratamento/${t.id}`}>Ler mais</a></p>
      </div>
    </div>
  )
}

function Inicio() {
  return (
    <>
      <section className="hero"><div className="caixa duas">
        <div>
          <p className="olho">Pelinca · {clinica.cidade}</p>
          <h1>Rejuvenescendo <em>seu sorriso</em></h1>
          <p className="lead">Cuidado odontológico que vai além dos dentes: escuta, planejamento e atenção ao seu bem-estar.</p>
          <p className="botoes"><Zap>Agendar avaliação</Zap><a className="btn linha" href="#/tratamentos">Ver tratamentos</a></p>
          <p className="registro">{clinica.nome} · Cirurgiã-dentista · {clinica.cro}</p>
        </div>
        <Incomodo />
      </div></section>

      <section><div className="caixa"><p className="olho">Tratamentos</p><h2>Do cuidado diário à estética</h2><Cartoes /></div></section>

      {casos.length > 0 && (
        <section><div className="caixa">
          <p className="olho">Casos clínicos</p><h2>Trabalhos realizados</h2>
          <div className="casos">{casos.map((c) => <figure key={c.foto}><img src={c.foto} alt={c.legenda} loading="lazy" /><figcaption>{c.legenda} · {clinica.nome} · {clinica.cro}</figcaption></figure>)}</div>
          <p className="registro">Imagens publicadas com autorização. Os resultados variam de pessoa para pessoa.</p>
        </div></section>
      )}

      <section className="suave"><div className="caixa">
        <p className="olho">Sua jornada</p><h2>Como funciona o atendimento</h2>
        <ol className="grade g3 passos">
          <li><h3>Avaliação</h3><p>Conversa e exame para entender o que você deseja e o que sua boca precisa.</p></li>
          <li><h3>Planejamento</h3><p>Opções e etapas explicadas antes de começar.</p></li>
          <li><h3>Acompanhamento</h3><p>Revisões para manter o resultado.</p></li>
        </ol>
      </div></section>

      <section><div className="caixa estreita"><h2>Perguntas frequentes</h2>{perguntas.map(([p, r]) => <details key={p}><summary>{p}</summary><p>{r}</p></details>)}</div></section>
      <Chamada />
    </>
  )
}

function Tratamentos() {
  return (
    <>
      <Capa sobre="Tratamentos" titulo="O que podemos cuidar" texto="A indicação é sempre feita em avaliação." />
      <section><div className="caixa"><Cartoes /></div></section>
      <Chamada />
    </>
  )
}

function Tratamento({ t }) {
  return (
    <>
      <Capa sobre="Tratamento" titulo={t.nome} texto={t.resumo} />
      <section><article className="caixa estreita">
        <a href="#/tratamentos">← Todos os tratamentos</a>
        <h2>O que é</h2><p>{t.oque}</p>
        <h2>Quando procurar</h2><Lista itens={t.quando} />
        <h2>Como funciona</h2><ol className="grade g2 passos">{t.etapas.map((x) => <li key={x}><h3>{x}</h3></li>)}</ol>
        <h2>Cuidados</h2><Lista itens={t.cuidados} />
        <p className="alerta">Informação geral. Riscos, limites e alternativas são explicados na consulta.</p>
      </article></section>
      <Chamada msg={`Olá, Dra. Gisela! Tenho interesse em ${t.nome.toLowerCase()}.`} />
    </>
  )
}

function Sobre() {
  return (
    <>
      <Capa sobre="Sobre" titulo="Prazer, Gisela!" texto={`Cirurgiã-dentista · ${clinica.cro}`} />
      <section><div className="caixa estreita">
        <img className="avatar" src={clinica.avatar} alt={clinica.nome} />
        <h2>Cuidado que vai além do sorriso</h2>
        <p className="lead">Atendimento atento à pessoa, para que cada paciente se sinta ouvido e seguro em cada etapa.</p>
        <p className="botoes"><Zap>Falar com o consultório</Zap><a className="btn linha" href={clinica.instagram} {...fora}>Ver o Instagram</a></p>
      </div></section>
      <Chamada />
    </>
  )
}

function Cuidados() {
  const blocos = [
    ['Todos os dias', ['Escovar ao menos duas vezes, com flúor', 'Usar fio dental', 'Trocar a escova a cada três meses']],
    ['Com aparelho', ['Usar passa-fio e escova interdental', 'Evitar alimentos duros', 'Procurar o consultório se uma peça soltar']],
    ['Dente permanente saiu na pancada', ['Segurar pela coroa, sem esfregar', 'Levar em leite ou soro', 'Ir ao dentista em até uma hora']],
  ]
  return (
    <>
      <Capa sobre="Cuidados" titulo="Seu sorriso em casa" texto="Orientações gerais para o dia a dia." />
      <section><div className="caixa"><div className="grade g3">{blocos.map(([a, l]) => <article className="cartao" key={a}><h3>{a}</h3><Lista itens={l} /></article>)}</div></div></section>
      <Chamada />
    </>
  )
}

function Contato() {
  function enviar(e) {
    e.preventDefault()
    const d = new FormData(e.currentTarget)
    window.open(zap(`Olá, Dra. Gisela! Meu nome é ${d.get('nome')}. Gostaria de agendar uma avaliação. Assunto: ${d.get('assunto')}. Período preferido: ${d.get('periodo')}.`), '_blank', 'noopener')
  }
  return (
    <>
      <Capa sobre="Contato" titulo="Agende sua avaliação" texto="Preencha e envie pelo WhatsApp." />
      <section><div className="caixa duas topo-alinhado">
        <form className="cartao" onSubmit={enviar}>
          <label>Seu nome<input name="nome" required maxLength="60" autoComplete="name" /></label>
          <label>Assunto<select name="assunto"><option>Avaliação geral</option>{tratamentos.map((t) => <option key={t.id}>{t.nome}</option>)}</select></label>
          <label>Período preferido<select name="periodo"><option>manhã</option><option>tarde</option></select></label>
          <button className="btn">Enviar pelo WhatsApp</button>
        </form>
        <div>
          <h2>Onde estamos</h2><p>{clinica.endereco}</p>
          <p>WhatsApp {clinica.celular} · Telefone {clinica.fixo}</p>
          <iframe title="Mapa" src={`https://www.google.com/maps?q=${mapa}&output=embed`} loading="lazy" />
          <p><a className="btn linha" href={`https://www.google.com/maps/search/?api=1&query=${mapa}`} {...fora}>Abrir no Google Maps</a></p>
        </div>
      </div></section>
    </>
  )
}

const rota = () => window.location.hash.replace(/^#\/?/, '')

export default function App() {
  const [caminho, setCaminho] = useState(rota)
  const [aberto, setAberto] = useState(false)

  useEffect(() => {
    const mudar = () => { setCaminho(rota()); setAberto(false); window.scrollTo({ top: 0, behavior: 'instant' }) }
    window.addEventListener('hashchange', mudar)
    return () => window.removeEventListener('hashchange', mudar)
  }, [])

  const [pagina, id] = caminho.split('/')
  const t = pagina === 'tratamento' ? porId(id) : undefined
  const atual = t ? 'tratamentos' : menu.some(([m]) => m === pagina) ? pagina : ''
  const titulo = t?.nome ?? (atual && menu.find(([m]) => m === atual)[1])

  useEffect(() => {
    document.title = titulo ? `${titulo} | ${clinica.nome}` : `${clinica.nome} | Dentista em ${clinica.cidade}`
  }, [titulo])

  const Pagina = { tratamentos: Tratamentos, sobre: Sobre, cuidados: Cuidados, contato: Contato }[atual] ?? Inicio

  return (
    <>
      <header><div className="caixa topo">
        <a className="marca" href="#/"><img src={clinica.avatar} alt="" /><span><b>Gisela Marins</b><small>Cirurgiã-dentista</small></span></a>
        <button id="menu" aria-expanded={aberto} aria-controls="nav" onClick={() => setAberto(!aberto)}>Menu</button>
        <nav id="nav" aria-label="Principal">{menu.map(([m, n]) => <a key={n} href={`#/${m}`} aria-current={m === atual ? 'page' : undefined}>{n}</a>)}</nav>
      </div></header>

      <main>{t ? <Tratamento key={t.id} t={t} /> : <Pagina />}</main>

      <footer>
        <div className="caixa colunas3">
          <div><b>{clinica.nome}</b><p>Cirurgiã-dentista · {clinica.cro}<br />Rejuvenescendo seu sorriso</p></div>
          <div><b>Contato</b><p>WhatsApp: <a href={zap()} {...fora}>{clinica.celular}</a><br />Telefone: <a href={clinica.fixoLink}>{clinica.fixo}</a><br /><a href={clinica.instagram} {...fora}>@dragiselamarins</a></p></div>
          <div><b>Endereço</b><p>{clinica.endereco}</p></div>
        </div>
        <p className="caixa aviso">Conteúdo informativo. Indicações e resultados variam e dependem de avaliação presencial.</p>
      </footer>
      <Zap className="flutua">WhatsApp</Zap>
    </>
  )
}

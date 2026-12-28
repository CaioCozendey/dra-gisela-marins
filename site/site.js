const menu = document.getElementById('menu')
menu.onclick = () => menu.setAttribute('aria-expanded', menu.getAttribute('aria-expanded') !== 'true')
const chips = document.querySelectorAll('[data-s]')
function mostrar(id) {
  chips.forEach(c => c.setAttribute('aria-pressed', c.dataset.s === id))
  document.querySelectorAll('.painel').forEach(p => p.hidden = p.id !== id)
}
if (chips.length) { chips.forEach(c => c.onclick = () => mostrar(c.dataset.s)); mostrar('s0') }
const form = document.getElementById('form')
if (form) form.onsubmit = (ev) => {
  ev.preventDefault()
  const d = new FormData(form)
  const msg = `Olá, Dra. Gisela! Meu nome é ${d.get('nome')}. Gostaria de agendar uma avaliação. Assunto: ${d.get('assunto')}. Período preferido: ${d.get('periodo')}.`
  window.open(`https://wa.me/${form.dataset.zap}?text=${encodeURIComponent(msg)}`, '_blank', 'noopener')
}

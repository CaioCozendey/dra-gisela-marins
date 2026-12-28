// ===== Edite aqui os dados do consultório =====
export const clinica = {
  nome: 'Dra. Gisela Marins',
  cro: 'CRO-RJ 19323',
  whatsapp: '5522998363265',
  celular: '(22) 99836-3265',
  fixo: '(22) 2722-0658',
  fixoLink: 'tel:+552227220658',
  instagram: 'https://www.instagram.com/dragiselamarins',
  endereco: 'R. Alvarenga Filho, 144, Sala 103, Parque Avenida Pelinca, Campos dos Goytacazes - RJ, 28035-125',
  cidade: 'Campos dos Goytacazes',
  avatar: 'gisela.jpg', // arquivo dentro de public/
}

// Casos clínicos: SOMENTE com autorização por escrito do paciente, seguindo as normas do CFO.
// Coloque os arquivos em public/casos/ e liste: { foto: 'casos/foto1.jpg', legenda: 'Procedimento realizado' }
export const casos = []

export const zap = (msg = 'Olá, Dra. Gisela! Vim pelo site e gostaria de agendar uma avaliação.') =>
  `https://wa.me/${clinica.whatsapp}?text=${encodeURIComponent(msg)}`

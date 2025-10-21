// parser.js
function norm(t) {
  return t
    .replace(/\r/g, '')
    .replace(/[ \t]+/g, ' ')
    .replace(/[“”]/g, '"')
    .replace(/[’]/g, "'")
    .trim();
}

function findOne(re, text) {
  const m = re.exec(text);
  return m ? m[1].trim() : '';
}

const PARAM_RULES = [
  { key: 'glucosa', labels: ['glucosa', 'glucose'], unitHint: /(mg\/dl|mmol\/l)/i },
  { key: 'hb', labels: ['hemoglobina','hb'], unitHint: /(g\/dl)/i },
  { key: 'hto', labels: ['hematocrito','hto','hct'], unitHint: /(%)/i },
  { key: 'wbc', labels: ['leucocitos','wbc'], unitHint: /(10\^9\/l|10\^3\/µl|k\/µl)/i },
  { key: 'plt', labels: ['plaquetas','plt'], unitHint: /(10\^9\/l|10\^3\/µl|k\/µl)/i },
  { key: 'crea', labels: ['creatinina','crea'], unitHint: /(mg\/dl|µmol\/l)/i },
  { key: 'chol', labels: ['colesterol total','cholesterol total'], unitHint: /(mg\/dl|mmol\/l)/i },
];

function buildParamRegex(label) {
  const l = label.replace(/\s+/g,'[\\s_]*');
  return new RegExp(
    `${l}\\s*[:\\-]?\\s*` +                    // etiqueta
    `([\\d.,]+)\\s*` +                        // valor
    `([a-zµ/%^\\d/]+)?` +                     // unidad opcional
    `(?:\\s*\\(?\\s*(?:ref|rango|vr|valor\\s*ref)\\s*[:\\-]?\\s*([^\\)\\n]+)\\)?)?`, // rango opcional
    'i'
  );
}

function extractParams(text) {
  const out = {};
  for (const p of PARAM_RULES) {
    let found = false;
    for (const label of p.labels) {
      const re = buildParamRegex(label);
      const m = re.exec(text);
      if (m) {
        out[`${p.key}_valor`] = (m[1] || '').replace(',', '.').trim();
        out[`${p.key}_unidad`] = (m[2] || '').trim();
        out[`${p.key}_ref`]    = m[3] ? `(${m[3].trim()})` : '';
        found = true;
        break;
      }
    }
    if (!found) {
      out[`${p.key}_valor`] = '';
      out[`${p.key}_unidad`] = '';
      out[`${p.key}_ref`] = '';
    }
  }
  return out;
}

function parseLabReport(raw) {
  const text = norm(raw);

  const nombre_paciente = findOne(/paciente\s*[:\-]\s*([^\n]+)/i, text) ||
                          findOne(/nombre\s*(?:del\s*)?paciente\s*[:\-]\s*([^\n]+)/i, text);

  const fecha_analitica = findOne(/\bfecha(?:\s*de\s*(?:toma|an[aá]lisis)?)?\s*[:\-]\s*([0-3]?\d[\/\-\.\s][01]?\d[\/\-\.\s][12]\d{3})/i, text)
                        || findOne(/\b(\d{4}[\/\-\.\s][01]?\d[\/\-\.\s][0-3]?\d)\b/, text);

  const laboratorio = findOne(/laboratorio\s*[:\-]\s*([^\n]+)/i, text) ||
                      findOne(/emitido\s*por\s*[:\-]\s*([^\n]+)/i, text);

  const params = extractParams(text);

  const notas = [];
  if (!nombre_paciente) notas.push('Nombre de paciente no encontrado.');
  if (!fecha_analitica) notas.push('Fecha de analítica no encontrada.');
  if (Object.values(params).every(v => v === '')) notas.push('No se detectaron parámetros reconocibles.');

  return {
    nombre_paciente,
    fecha_analitica,
    laboratorio,
    ...params,
    notas_procesamiento: (notas.length ? ('- ' + notas.join('\\n- ')) : 'Sin incidencias. No se realizó interpretación médica.')
  };
}

window.parseLabReport = parseLabReport;

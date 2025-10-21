// app.js
const $ = (id) => document.getElementById(id);
const log = (msg) => { const el = $('log'); el.textContent += `${msg}\n`; el.scrollTop = el.scrollHeight; };
const setOcrRaw = (t) => { $('ocrRaw').textContent = t || ''; };

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

async function ocrImageBitmap(bitmap) {
  const worker = await Tesseract.createWorker();
  try {
    const { data } = await worker.recognize(bitmap, 'spa'); // español
    return data.text || '';
  } finally {
    await worker.terminate();
  }
}

async function pdfToText(file) {
  const pdfjsLib = window.pdfjsLib;
  assert(pdfjsLib, 'PDF.js no se cargó. Revisa la conexión o el bloqueador de anuncios.');

  const arrayBuffer = await file.arrayBuffer();
  const pdf = await pdfjsLib.getDocument({ data: arrayBuffer }).promise;
  let fullText = '';

  for (let p = 1; p <= pdf.numPages; p++) {
    const page = await pdf.getPage(p);
    const viewport = page.getViewport({ scale: 2.0 });
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    canvas.width = viewport.width;
    canvas.height = viewport.height;

    await page.render({ canvasContext: ctx, viewport }).promise;

    const bitmap = await createImageBitmap(canvas);
    const text = await ocrImageBitmap(bitmap);
    fullText += `\n--- Página ${p} ---\n${text}\n`;
    log(`OCR página ${p}/${pdf.numPages} completado`);
  }
  return fullText;
}

async function imageToText(file) {
  const bitmap = await createImageBitmap(file);
  const text = await ocrImageBitmap(bitmap);
  log('OCR imagen completado');
  return text;
}

async function readDocxTemplate(file) {
  const buf = await file.arrayBuffer();
  return new PizZip(buf);
}

function fillDocx(zip, data) {
  const doc = new window.docxtemplater(zip, { paragraphLoop: true, linebreaks: true });
  doc.setData(data);
  doc.render(); // si falta algún placeholder lanza error
  const out = doc.getZip().generate({ type: 'blob' });
  return out;
}

$('processBtn').addEventListener('click', async () => {
  const f = $('fileInput').files[0];
  const tpl = $('tplInput').files[0];
  if (!f || !tpl) { alert('Selecciona analítica y plantilla DOCX'); return; }

  try {
    setOcrRaw(''); $('log').textContent = '';
    log('Iniciando OCR...');

    let text = '';
    if ((f.type && f.type.includes('pdf')) || f.name.toLowerCase().endsWith('.pdf')) {
      text = await pdfToText(f);
    } else {
      text = await imageToText(f);
    }

    setOcrRaw(text);
    log('Extrayendo campos...');

    const parsed = parseLabReport(text); // <- parser.js
    log(JSON.stringify(parsed, null, 2));

    log('Rellenando plantilla DOCX...');
    const zip = await readDocxTemplate(tpl);
    const filled = fillDocx(zip, parsed);

    const safe = (s) => (s || 'paciente').toLowerCase().replace(/[^a-z0-9\-_.]+/gi,'_');
    const outName = `informe_${safe(parsed.nombre_paciente)}_${safe(parsed.fecha_analitica)}.docx`;
    saveAs(filled, outName);
    log('Informe generado y descargado.');
  } catch (e) {
    console.error(e);
    log(`ERROR: ${e.message}`);
    alert('Hubo un problema generando el informe. Revisa el log (debajo) y abre la consola del navegador (F12 → Consola).');
  }
});

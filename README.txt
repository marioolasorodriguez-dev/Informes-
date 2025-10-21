# Analíticas → Informe (limpio y funcional)

## Uso rápido
1) Abre `index.html` con doble clic (Chrome/Edge/Firefox).
2) Sube la analítica (PDF/imagen).
3) Sube tu plantilla `.docx` con los placeholders indicados en el README anterior.
4) Pulsa **Procesar y generar informe** y se descargará un `.docx` rellenado.

## Técnico
- PDF.js 3.11.174 desde cdnjs (expuesto como `window.pdfjsLib`).
- Worker configurado explícitamente para funcionar desde `file://`.
- OCR con Tesseract.js.
- Relleno DOCX con docxtemplater + pizzip. Solo extracción y formateo de datos.

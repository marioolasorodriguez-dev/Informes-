
import argparse
import pytesseract
from pdf2image import convert_from_path
from docx import Document
from parser import parse_analytical_data
import os

def process_pdf_to_word(pdf_path: str, template_path: str, output_path: str):
    """
    Orquesta el proceso completo de conversión de un PDF de analítica a un informe de Word.

    1. Convierte el PDF a imágenes.
    2. Extrae texto de las imágenes usando OCR (Tesseract).
    3. Analiza el texto para extraer los datos clave.
    4. Rellena una plantilla de Word con los datos extraídos.
    5. Guarda el documento final.
    """
    print(f"1. Procesando el archivo PDF: {pdf_path}")

    # --- Paso 1 y 2: Conversión de PDF a texto con OCR ---
    try:
        images = convert_from_path(pdf_path)
        full_text = ""
        for i, img in enumerate(images):
            print(f"   - Leyendo página {i+1}...")
            full_text += pytesseract.image_to_string(img, lang='spa') + "\n"
        print("2. Extracción de texto con OCR completada.")
    except Exception as e:
        print(f"Error durante el procesamiento del PDF: {e}")
        print("Asegúrate de que 'poppler' está instalado y en el PATH del sistema.")
        return

    # --- Paso 3: Análisis del texto ---
    print("3. Analizando texto y extrayendo datos...")
    extracted_data = parse_analytical_data(full_text)

    if not extracted_data:
        print("Advertencia: No se pudo extraer ningún dato de la analítica. El informe se generará vacío.")
    else:
        print(f"   - Datos extraídos: {list(extracted_data.keys())}")

    # --- Paso 4 y 5: Rellenar y guardar el documento de Word ---
    try:
        doc = Document(template_path)
        print("4. Rellenando la plantilla de Word...")

        # Rellenar párrafos
        for p in doc.paragraphs:
            for key, value in extracted_data.items():
                placeholder = f"{{{{{key}}}}}"
                if placeholder in p.text:
                    # Usamos 'inline' para evitar perder el formato del texto (negrita, etc.)
                    inline = p.runs
                    for i in range(len(inline)):
                        if placeholder in inline[i].text:
                            text = inline[i].text.replace(placeholder, str(value))
                            inline[i].text = text

        # Rellenar tablas (si las hubiera en el futuro)
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for p in cell.paragraphs:
                        for key, value in extracted_data.items():
                            placeholder = f"{{{{{key}}}}}"
                            if placeholder in p.text:
                                p.text = p.text.replace(placeholder, str(value))

        doc.save(output_path)
        print(f"5. ¡Éxito! Informe guardado en: {output_path}")

    except Exception as e:
        print(f"Error al rellenar o guardar el documento de Word: {e}")


if __name__ == '__main__':
    # --- Configuración de Argumentos ---
    parser = argparse.ArgumentParser(
        description="Procesa un PDF de analítica, extrae los datos y rellena una plantilla de Word.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument("pdf_file", help="Ruta al archivo PDF de la analítica.")
    parser.add_argument(
        "-t", "--template",
        default="plantilla_informe.docx",
        help="Ruta a la plantilla de Word (.docx). Por defecto: 'plantilla_informe.docx'."
    )
    parser.add_argument(
        "-o", "--output",
        default=None,
        help="Ruta para el archivo de salida (.docx).\n"
             "Por defecto, se guarda junto al PDF con el sufijo '_informe'."
    )

    args = parser.parse_args()

    # --- Definir ruta de salida si no se especifica ---
    if args.output is None:
        base_name = os.path.splitext(os.path.basename(args.pdf_file))[0]
        output_dir = os.path.dirname(args.pdf_file)
        output_filename = f"{base_name}_informe.docx"
        output_path = os.path.join(output_dir, output_filename)
    else:
        output_path = args.output

    # --- Iniciar el proceso ---
    process_pdf_to_word(args.pdf_file, args.template, output_path)

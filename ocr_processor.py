
import pytesseract
from PIL import Image

def extract_text_from_image(image_path):
    """
    Extrae texto de una imagen utilizando Tesseract OCR.

    Args:
        image_path (str): La ruta al archivo de imagen.

    Returns:
        str: El texto extraído de la imagen.
    """
    try:
        with Image.open(image_path) as img:
            # Usar pytesseract para hacer OCR en la imagen, especificando el idioma español
            text = pytesseract.image_to_string(img, lang='spa')
            return text
    except FileNotFoundError:
        return "Error: El archivo de imagen no fue encontrado."
    except Exception as e:
        return f"Ocurrió un error inesperado: {e}"

if __name__ == '__main__':
    # Ruta de la imagen de ejemplo proporcionada por el usuario
    # NOTA: El nombre del archivo puede variar si el usuario sube otro.
    # Por ahora, usamos el que tenemos.
    image_file = 'analítica isa 1 1.png'

    print(f"--- Extrayendo texto de '{image_file}' ---")
    extracted_text = extract_text_from_image(image_file)
    print(extracted_text)
    print("--- Fin de la extracción ---")

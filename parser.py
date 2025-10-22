
import re
from typing import Dict, Any

def clean_and_convert_value(value_str: str) -> str:
    """
    Limpia un valor numérico extraído para su correcto procesamiento.
    - Elimina los puntos usados como separadores de miles.
    - Reemplaza la coma decimal por un punto.
    Ej: "4.770.000" -> "4770000", "14,7" -> "14.7"
    """
    if not isinstance(value_str, str):
        return value_str

    # Eliminar espacios en blanco
    cleaned_str = value_str.strip()

    # Si hay comas, asumimos que es el separador decimal
    if ',' in cleaned_str:
        # Eliminar los puntos de miles y reemplazar la coma decimal
        cleaned_str = cleaned_str.replace('.', '').replace(',', '.')
    # Si no hay comas, pero hay más de un punto, son separadores de miles
    elif cleaned_str.count('.') > 1:
        cleaned_str = cleaned_str.replace('.', '')

    return cleaned_str

def parse_analytical_data(text: str) -> Dict[str, Any]:
    """
    Analiza el texto extraído por OCR de una analítica y extrae los valores clave.

    Args:
        text: El texto en bruto obtenido del OCR.

    Returns:
        Un diccionario con los valores identificados, usando las claves de la plantilla.
    """
    # Diccionario de patrones de búsqueda (expresiones regulares).
    # La clave es el placeholder del documento Word (ej: {{HB}}), y el valor es el patrón para encontrarlo.
    patterns = {
        # Hemograma (Serie Roja)
        'HEM': r"(?:Hematies|Hem)\s*:?\s*([\d.,]+)",
        'HB': r"Hemoglobina\s*:?\s*([\d.,]+)",
        'HTO': r"Hematocrito\s*:?\s*([\d.,]+)",
        'VCM': r"VCM\s*:?\s*([\d.,]+)",
        'HCM': r"HCM\s*:?\s*([\d.,]+)",
        'CHCM': r"CMHC\s*:?\s*([\d.,]+)",

        # Plaquetas
        'PLAQUETAS': r"Plaquetas\s*:?\s*([\d.,]+)",

        # Serie Blanca
        'LEUCOCITOS': r"Leucocitos\s*:?\s*([\d.,]+)",

        # Bioquímica y Vitaminas
        'GLUCOSA': r"(?:GLUCOSA\s*BASAL|Glucosa)\s*:?\s*([\d.,]+)",
        'PCR': r"Proteína\s*C\s*Reactiva\s*\(PCR\)\s*(?:ultrasensible)?\s*\*?\s*([\d.,]+)",
        'VIT_B12': r"Vitamina\s*B12\s*(?:\(Técnica\s*ICMA\))?\s*([\d.,]+)",
        'AC_FOLICO': r"Ácido\s*Fólico\s*(?:\(Técnica\s*ICMA\))?\s*([\d.,]+)",
        'FERRITINA': r"Ferritina\s*:?\s*([\d.,]+)",
        'HIERRO': r"Hierro\s*:?\s*([\d.,]+)",

        # Otros
        'VSG': r"VSG\s*:?\s*([\d.,]+)",
        'CREAT': r"Creat\.\s*:?\s*([\d.,]+)",
        'TSH': r"TSH\s*:?\s*([\d.,]+)",
    }

    extracted_data = {}

    # Iterar sobre cada patrón, buscarlo en el texto y guardar el resultado
    for key, pattern in patterns.items():
        # re.IGNORECASE hace que la búsqueda no distinga mayúsculas/minúsculas
        # re.DOTALL permite que '.' incluya saltos de línea, por si el valor está debajo
        match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
        if match:
            # El grupo 1 es el valor capturado por los paréntesis en el patrón
            value = match.group(1)
            extracted_data[key] = clean_and_convert_value(value)

    return extracted_data

if __name__ == '__main__':
    # Texto de ejemplo para probar el parser. Combina fragmentos de las imágenes.
    sample_text = """
    Hematología
    SERIE ROJA          Valor hallado       Valor de referencia
    Hematies:           4.770.000 /ul       4.2-5.4 jul (10%)
    Hemoglobina:        14,7 g/dl           12-16 g/dl
    Hematocrito:        42,5 %              37-47%
    VCM:                89,1 u?             80 - 96 43
    HCM:                30,8 pg             27-31 pg
    CMHC:               34,6 %              31.5-37%

    SERIE PLAQUETAR
    Plaquetas:          278.000 /ul         130 - 450 jul (10%)

    Leucocitos: 7.410 /ul

    Pruebas Reumáticas
    Proteína C Reactiva (PCR) ultrasensible * 0,72 mg/dL   <0.3 mg/dL

    Vitamina B12 (Técnica ICMA)   434,00 pg/mL      200 - 950 pg/mL
    Ácido Fólico (Técnica ICMA)   14,10 ng/mL       3-17 ng/mL

    Bioquímica: Glucosa 123 mg/dl, Creat. 0,7 mg/dl, TSH 0,39 µU/m.
    """

    data = parse_analytical_data(sample_text)

    print("--- Datos extraídos por el Parser ---")
    import json
    print(json.dumps(data, indent=2))
    print("------------------------------------")

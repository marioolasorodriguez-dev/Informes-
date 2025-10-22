
from docx import Document

# Crear un nuevo documento
doc = Document()

# --- Encabezado ---
# Usamos placeholders para los datos del paciente que podrían estar en la analítica o introducirse manualmente
doc.add_paragraph("{{NOMBRE_PACIENTE}}")
doc.add_paragraph("{{SEGURO_PACIENTE}}")
p = doc.add_paragraph()
p.add_run("{{FECHA_INFORME}}").alignment = 2 # Alinear a la derecha

# --- Cuerpo del informe ---
doc.add_paragraph(
    "Paciente de 65 años remitida para estudio de hiperferritinemia y linfocitosis. "
    "Tiene cifras levemente altas de ambos parámetros al menos desde hace un par de años. "
    "Está asintomática. Otros antecedentes: Hiperlipemia. Cirugías de hemorroides, "
    "apéndice, ovarios y trompas. No toma medicación salvo complementos alimenticios "
    "para el hueso y el cartílago. Exploración física sin hallazgos"
)

doc.add_paragraph("\n● Exploraciones Complementarias:")

# --- Hemograma ---
doc.add_paragraph(
    "o\tHemograma: Hem {{HEM}} * 10^6/L, Hb {{HB}} g/dL, Hto {{HTO}} %, VCM {{VCM}} fl, "
    "HCM {{HCM}} pg, CHCM {{CHCM}} g/dL, Leucocitos: {{LEUCOCITOS}}/L (fórmula normal). "
    "Plaquetas: {{PLAQUETAS}}/L."
)

# --- Otros parámetros ---
doc.add_paragraph("o\tVSG: {{VSG}} mm. Proteína C reactiva: {{PCR}} mg/dl. Reticulocitos {{RETICULOCITOS}} %.")
doc.add_paragraph("o\tCoagulación: Act P {{ACT_P}} %, TTPA {{TTPA}}”.")
doc.add_paragraph(
    "o\tBioquímica: Glucosa {{GLUCOSA}} mg/dl, Creat. {{CREAT}} mg/dl, GOT {{GOT}} UI/L, "
    "GPT {{GPT}} UI/L, GGT {{GGT}} UI/L, LDH {{LDH}} UI/L, F. alc. {{F_ALC}} UI/L, "
    "Bilirrubina tot. {{BILI_TOT}} mg/dl."
)

# --- Proteínas ---
doc.add_paragraph(
    "o\tProteínas totales {{PROT_TOTALES}} g/dl . Proteinograma: Albúmina: {{ALBUMINA}}%, "
    "α1-globulinas: {{A1_GLOB}} %; α2-globulinas: {{A2_GLOB}}%; β-globulinas: {{B_GLOB}} %; "
    "γ-globulinas {{G_GLOB}} %. Inmunofijación: {{INMUNOFIJACION}}. "
    "Dosificación Inmunoglobulinas : IgG: {{IGG}} mg/dl ; IgA:{{IGA}} mg/dl; IgM: {{IGM}} mg/ dl. "
    "Beta 2 microglobulina {{B2_MICRO}} µg/mL. Cadenas ligeras Kappa en suero {{CLK_SUERO}} mg/dl. "
    "Cadenas Lambda en suero: {{CLL_SUERO}} mg/dl. Cociente: {{COCIENTE_CL}}"
)

# --- Resto de pruebas ---
doc.add_paragraph("o\tFR, ANA y ENA: {{FR_ANA_ENA}}.")
doc.add_paragraph("o\tAcido fólico {{AC_FOLICO}} ng/mL. Vitamina B12 {{VIT_B12}} pg/ml. T4 {{T4}} µg/dl. TSH {{TSH}} µU/m.")
doc.add_paragraph("o\tHierro {{HIERRO}} /dL, TIBC {{TIBC}} mg/dL, % saturación {{SATURACION}}%, Ferritina {{FERRITINA}} ng/mL.")
doc.add_paragraph("o\tSerología: HbsAg, Anti-HCV y HIV {{SEROLOGIA_VIRUS}}.")
doc.add_paragraph("o\tEritropoyetina {{ERITROPOYETINA}} mU/ml.")
doc.add_paragraph(
    "o\tEstudio de hemoglobinas: Hemoglobina A2: {{HBA2}} %. Hemoglobina F: {{HBF}} %. "
    "Electroforesis de hemoglobinas: {{ELECTROFORESIS_HB}}"
)
doc.add_paragraph("o\tBiología molecular:\tMutación del gen de la hemocromatosis: {{MUTACION_HEMOCROMATOSIS}}.")
doc.add_paragraph("o\tOrina 24 horas: Diuresis {{DIURESIS}} cc. La orina problema con proteínas totales de {{PROT_ORINA}} mg/24h, "
                  "no presenta por inmunofijación ni inmunoelectroforesis {{INMUNO_ORINA}}.")

# --- Estudios adicionales (manuales) ---
doc.add_paragraph("o\tSerie Osea: {{SERIE_OSEA}}.")
doc.add_paragraph("o\tRx Torax: {{RX_TORAX}}.")
doc.add_paragraph("o\tEcografía abdominal: {{ECO_ABDOMINAL}}.")
doc.add_paragraph("o\tEstudio medular:")
doc.add_paragraph("o\tAspirado medular: {{ASPIRADO_MEDULAR}}.")
doc.add_paragraph("o\tBiopsia medular: {{BIOPSIA_MEDULAR}}.")
doc.add_paragraph("o\tInmunofenotipo medular: {{INMUNOFE_MEDULAR}}")
doc.add_paragraph("o\tCitogenética en médula ósea: {{CITOGENETICA_MO}}.")
doc.add_paragraph("o\tBiología molecular: {{BIOLOGIA_MO_MEDULA}}.")


# --- Juicio Clínico y Comentarios (manuales) ---
doc.add_paragraph("\n● Juicio Clínico: {{JUICIO_CLINICO}}")
doc.add_paragraph("\n● Comentarios y Evolución:\n{{COMENTARIOS_EVOLUCION}}")
doc.add_paragraph("\n● Tratamiento:\n{{TRATAMIENTO}}")


# Guardar el documento
doc.save("plantilla_informe.docx")

print("Plantilla 'plantilla_informe.docx' creada con éxito.")

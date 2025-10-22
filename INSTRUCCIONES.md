
# Guía de Instalación y Uso - Extractor de Analíticas

Esta guía explica cómo instalar y utilizar la herramienta para procesar automáticamente los informes de analíticas en PDF y generar un borrador de informe en formato Word.

---

## Requisitos Previos (Se instalan una sola vez)

Antes de usar la herramienta, necesitas instalar 3 programas en tu ordenador. **Este proceso solo se realiza la primera vez.**

### 1. Python 3

Python es el lenguaje de programación en el que está escrita la herramienta.

- **Descarga:** Ve a la página oficial de Python: [https://www.python.org/downloads/](https://www.python.org/downloads/)
- **Instalación:**
    1. Ejecuta el instalador que has descargado.
    2. **¡MUY IMPORTANTE!** En la primera pantalla del instalador, asegúrate de marcar la casilla que dice **"Add Python to PATH"** o **"Agregar Python al PATH"**. Esto es fundamental.
    3. Completa la instalación con las opciones por defecto.

### 2. Tesseract OCR (El "Lector" de PDFs)

Tesseract es el motor de Reconocimiento Óptico de Caracteres (OCR) que "lee" el texto de los PDFs escaneados.

- **Descarga:** Descarga el instalador para Windows desde este enlace oficial:
  - [https://github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki) (Busca la versión más reciente, por ejemplo `tesseract-ocr-w64-setup-v5.X.X...exe`).
- **Instalación:**
    1. Ejecuta el instalador.
    2. Durante la instalación, te preguntará por los componentes a instalar. Asegúrate de seleccionar el **paquete de idioma español ("Spanish")** para que pueda reconocer correctamente los informes.
    3. Sigue la instalación con las opciones por defecto. El instalador debería añadir Tesseract al PATH del sistema automáticamente.

### 3. Poppler (El "Manipulador" de PDFs)

Poppler es una herramienta que nuestro script necesita para convertir las páginas del PDF en imágenes que Tesseract pueda leer.

- **Descarga:** Descarga la versión más reciente desde este enlace (es un archivo `.zip`):
  - [https://github.com/oschwartz10612/poppler-windows/releases/](https://github.com/oschwartz10612/poppler-windows/releases/)
- **Instalación:**
    1. Descomprime el archivo `.zip` en una ubicación fácil de recordar y que no vayas a borrar. Por ejemplo, directamente en tu disco `C:\`. La ruta te quedaría así: `C:\poppler-23.11.0` (la versión puede cambiar).
    2. **¡MUY IMPORTANTE!** Ahora debes añadir esta herramienta al PATH del sistema para que el script pueda encontrarla:
        - Abre el menú de inicio y busca "Editar las variables de entorno del sistema".
        - En la ventana que se abre, haz clic en "Variables de entorno...".
        - En la sección "Variables del sistema", busca la variable `Path` y haz doble clic sobre ella.
        - Haz clic en "Nuevo" y pega la ruta a la carpeta `bin` que está dentro de donde descomprimiste Poppler. Por ejemplo: `C:\poppler-23.11.0\Library\bin`.
        - Acepta todas las ventanas.

---

## Configuración del Proyecto

1.  **Crea una carpeta:** Crea una carpeta en tu ordenador donde guardarás los archivos de la herramienta. Por ejemplo, en `Mis Documentos\ExtractorAnaliticas`.
2.  **Copia los archivos:** Copia todos los archivos que te he proporcionado (`main.py`, `parser.py`, `requirements.txt`, `plantilla_informe.docx`) en esa carpeta.
3.  **Abre una terminal:**
    - Ve a la carpeta que acabas de crear.
    - En la barra de direcciones del explorador de archivos, escribe `cmd` y pulsa Enter. Se abrirá una terminal negra directamente en esa ubicación.
4.  **Instala las librerías de Python:** En esa terminal, escribe el siguiente comando y pulsa Enter. Esto instalará automáticamente todas las librerías de Python necesarias.
    ```bash
    pip install -r requirements.txt
    ```

---

## Cómo Usar la Herramienta

¡Ya está todo listo! Para procesar una analítica, sigue estos pasos:

1.  Coloca el archivo PDF de la analítica en una carpeta de tu elección.
2.  Abre una terminal (`cmd`) como hiciste en el paso anterior, dentro de la carpeta de la herramienta.
3.  Ejecuta el siguiente comando, reemplazando `"ruta\completa\al\archivo.pdf"` con la ruta real de tu archivo. **Es recomendable usar comillas por si la ruta tiene espacios.**

    ```bash
    python main.py "C:\Users\TuUsuario\Desktop\Analiticas\paciente_juan_perez.pdf"
    ```

4.  El script empezará a trabajar. Verás mensajes en la pantalla indicando el progreso.
5.  Al terminar, se creará un **nuevo archivo de Word** en la misma carpeta donde estaba el PDF original. El archivo se llamará igual que el PDF, pero con el sufijo `_informe.docx`.

### Opcional: Especificar un nombre de salida

Si quieres que el informe se guarde con un nombre o en una ubicación diferente, puedes usar el argumento `-o`:

```bash
python main.py "ruta\al\analisis.pdf" -o "ruta\de\salida\informe_personalizado.docx"
```

---

## Solución de Problemas Comunes

- **Error "Tesseract is not installed or it's not in your PATH"**: Significa que Tesseract no se instaló correctamente o no se añadió al PATH. Revisa el Paso 1.2.
- **Error relacionado con "Poppler"**: Significa que Poppler no está correctamente configurado en el PATH del sistema. Revisa con mucho cuidado el Paso 1.3.

¡Y eso es todo! Con estos pasos, podrás automatizar la parte más tediosa de la creación de tus informes.

# Guía Didáctica: Conversor de CV a Formato ATS

## Índice
1. [Propósito](#propósito)
2. [Requisitos previos](#requisitos-previos)
3. [Instalación](#instalación)
4. [Uso básico](#uso-básico)
5. [Funcionalidades avanzadas](#funcionalidades-avanzadas)
6. [Personalización](#personalización)
7. [Solución de problemas](#solución-de-problemas)
8. [Preguntas frecuentes](#preguntas-frecuentes)

## 1. Propósito

Esta herramienta convierte currículums en varios formatos (PDF, DOCX, ODT, DOC, TXT) a un formato limpio y compatible con los filtros de los **Sistemas de Seguimiento de Solicitudes (ATS)**. El script elimina elementos que dificultan la lectura automatizada y aplica un formato estándar.

## 2. Requisitos previos

- **Python 3.6+** instalado
- **LibreOffice** instalado (necesario para convertir PDF, ODT y DOC)
- **Módulos Python**:
  - `python-docx` (`pip install python-docx`)
  - `lxml` (`pip install lxml`)

## 3. Instalación

```bash
# Clonar o descargar el repositorio
git clone https://github.com/tuusuario/conv_cv_noats.git
cd conv_cv_noats

# Instalar dependencias
pip install -r requirements.txt

# Verificar que LibreOffice esté instalado
libreoffice --version
```

## 4. Uso básico

### Desde la línea de comandos:

```bash
# Convertir un PDF
python ats_cv_converter.py curriculum.pdf

# Convertir un DOCX
python ats_cv_converter.py curriculum.docx

# Convertir un ODT
python ats_cv_converter.py curriculum.odt

# Convertir un DOC (viejo formato Word)
python ats_cv_converter.py curriculum.doc

# Convertir un TXT
python ats_cv_converter.py curriculum.txt
```

### Ubicación de los archivos de salida:

Los archivos se generan en el mismo directorio que el original:

- `curriculum_ats.docx` → CV limpio en formato Word
- `curriculum_ats.txt` → Versión en texto plano

## 5. Funcionalidades avanzadas

### Exportar aformatos adicionales:

El script puede exportar el CV procesado a otros formatos:

```bash
# Exportar a PDF
python ats_cv_converter.py curriculum.pdf --export pdf

# Exportar a ODT
python ats_cv_converter.py curriculum.pdf --export odt

# Exportar a DOC (formato Word antiguo)
python ats_cv_converter.py curriculum.pdf --export doc

# Exportar a DOCX (copia adicional)
python ats_cv_converter.py curriculum.pdf --export docx

# Exportar a todos los formatos
python ats_cv_converter.py curriculum.pdf --export all
```

### Modo interactivo:

Si no se especifica `--export`, el script preguntará al finalizar el procesamiento:

```
¿Desea exportar el CV a algún formato adicional?
  1. No, solo los generados por defecto (.docx y .txt)
  2. ODT
  3. DOC (formato Word antiguo)
  4. PDF
  5. Docx (copia adicional)
Opción (1-5):
```

### Modo no interactivo (para scripts):

```bash
# Directamente exportar a PDF sin preguntas
python ats_cv_converter.py curriculum.pdf --export pdf
```

## 6. Personalización

### Cambiar la fuente y tamaño:

Modificar las constantes al inicio del script `ats_cv_converter.py`:

```python
ATS_FONT = "Arial"        # Fuente por defecto
ATS_FONT_SIZE = 11        # Tamaño de fuente por defecto
ATS_HEADING_SIZE = 12     # Tamaño de encabezado por defecto
```

### Añadir nuevos formatos de salida:

La función `export_to_format()` en `ats_cv_converter.py` puede extenderse para soportar formatos adicionales. Se requiere LibreOffice para conversiones que no sean `.docx`.

## 7. Solución de problemas

### Error: "No se encontró LibreOffice"

Instalar LibreOffice desde https://www.libreoffice.org/ y asegurarse de que el comando `soffice` o `libreoffice` esté en el PATH del sistema.

### Error al convertir PDF a DOCX:

Algunos archivos PDF pueden no ser compatibles con la conversión a DOCX de LibreOffice. Si ocurre esto, intente convertir el PDF a otro formato primero o use el archivo original si es DOCX/ODT.

### Advertencias de "No se pudo exportar a [formato]":

Significa que LibreOffice encontró un error durante la conversión. Verifique que el documento de entrada no esté dañado.

## 8. Preguntas frecuentes

### P: ¿El contenido se pierde durante la conversión?
**R:** No, el contenido textual (experiencia, educación, habilidades) se conserva. Solo se eliminan estructuras como tablas, imágenes, encabezados y pies de página que dificultan la lectura ATS.

### P: ¿Puedo procesar varios archivos a la vez?
**R:** Actualmente el script procesa un archivo a la vez. Puede usar un bucle shell para procesar múltiples archivos.

### P: ¿Funciona en Windows?
**R:** Sí, el script ha sido actualizado para ser compatible con Windows y Linux. En Windows, busque LibreOffice en las rutas de instalación comunes.

### P: ¿Qué hago si el script falla durante la conversión a PDF?
**R:** Verifique que LibreOffice esté actualizado y que el archivo de entrada no esté dañado. Algunos documentos complejos pueden requerir ajustes manuales antes de la conversión.

## Apéndice: Windows

1. Instala WSL2 con `wsl --install` y trabaja desde la distro Ubuntu.
2. Para sincronizar espejos desde PowerShell, define `GITLAB_TOKEN` o `GH_TOKEN` y ejecuta el `.ps1` correspondiente en `scripts/`.
3. Comprueba el resultado con `git status` y con `git ls-remote` en ambas plataformas.


## Apéndice: Android

1. Instala Termux desde F-Droid (no desde Google Play) y ejecuta `pkg update && pkg install git openssh`.
2. Clona el repositorio y entra en él: `git clone <url> && cd <repo>`.
3. Para sincronizar espejos desde el móvil, define `GITLAB_TOKEN` o `GH_TOKEN` y ejecuta `scripts/mirror-to-gitlab.termux.sh` o `scripts/mirror-to-github.termux.sh`.
4. Verifica con `git status`, `git ls-remote` y comprobando que los cambios aparecen en la otra plataforma.


## Apéndice: versión Windows (.NET)

1. Instala el SDK de .NET 10 y abre PowerShell en `dotnet/MirrorNet`.
2. Compila con `dotnet publish -c Release -r win-x64 --self-contained false`.
3. Define `GITLAB_TOKEN` o `GH_TOKEN` y ejecuta `MirrorNet.exe --to=gitlab` o `--to=github`.
4. El programa comprueba cada código de salida de `git` y avisa si falla algo.

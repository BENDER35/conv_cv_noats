# Didactic Guide: ATS CV Format Converter

## Table of Contents
1. [Purpose](#purpose)
2. [Prerequisites](#prerequisites)
3. [Installation](#installation)
4. [Basic Usage](#basic-usage)
5. [Advanced Features](#advanced-features)
6. [Customization](#customization)
7. [Troubleshooting](#troubleshooting)
8. [FAQs](#faqs)

## 1. Purpose

This tool converts curricula in various formats (PDF, DOCX, ODT, DOC, TXT) into a clean format suitable for Applicant Tracking Systems (ATS) filters. The script removes elements that hinder automated reading and applies standard formatting.

## 2. Prerequisites

- **Python 3.6+** installed
- **LibreOffice** installed (required to convert PDF, ODT and DOC)
- **Python modules**:
  - `python-docx` (`pip install python-docx`)
  - `lxml` (`pip install lxml`)

## 3. Installation

```bash
# Clone or download the repository
git clone https://github.com/your-user/conv_cv_noats.git
cd conv_cv_noats

# Install dependencies
pip install -r requirements.txt

# Verify LibreOffice is installed
libreoffice --version
```

## 4. Basic Usage

### From the command line:

```bash
# Convert a PDF
python ats_cv_converter.py curriculum.pdf

# Convert a DOCX
python ats_cv_converter.py curriculum.docx

# Convert an ODT
python ats_cv_converter.py curriculum.odt

# Convert a DOC (old Word format)
python ats_cv_converter.py curriculum.doc

# Convert a TXT
python ats_cv_converter.py curriculum.txt
```

### Output file locations:

Files are generated in the same directory as the original:

- `curriculum_ats.docx` → Clean CV in Word format
- `curriculum_ats.txt` → Plain text version

## 5. Advanced Features

### Export to additional formats:

The script can export the processed CV to other formats:

```bash
# Export to PDF
python ats_cv_converter.py curriculum.pdf --export pdf

# Export to ODT
python ats_cv_converter.py curriculum.pdf --export odt

# Export to DOC (old Word format)
python ats_cv_converter.py curriculum.pdf --export doc

# Export to DOCX (additional copy)
python ats_cv_converter.py curriculum.pdf --export docx

# Export to all formats
python ats_cv_converter.py curriculum.pdf --export all
```

### Interactive mode:

If `--export` is not specified, the script will prompt after processing:

```
Would you like to export the CV to an additional format?
  1. No, only the default generated (.docx and .txt)
  2. ODT
  3. DOC (old Word format)
  4. PDF
  5. Docx (additional copy)
Option (1-5):
```

### Non-interactive mode (for scripts):

```bash
# Directly export to PDF without prompts
python ats_cv_converter.py curriculum.pdf --export pdf
```

## 6. Customization

### Change font and size:

Modify the constants at the top of `ats_cv_converter.py`:

```python
ATS_FONT = "Arial"        # Default font
ATS_FONT_SIZE = 11        # Default font size
ATS_HEADING_SIZE = 12     # Default heading size
```

### Add new output formats:

The `export_to_format()` function in `ats_cv_converter.py` can be extended to support additional formats. LibreOffice is required for conversions other than `.docx`.

## 7. Troubleshooting

### Error: "No LibreOffice found"

Install LibreOffice from https://www.libreoffice.org/ and ensure the `soffice` or `libreoffice` command is in your system PATH.

### Error converting PDF to DOCX:

Some PDF files may not be compatible with LibreOffice's DOCX conversion. If this occurs, try converting the PDF to another format first or use the original file if it's DOCX/ODT.

### Warnings "Failed to export to [format]":

This means LibreOffice encountered an error during conversion. Check that the input document is not corrupted.

## 8. FAQs

### Q: Is content lost during conversion?
**A:** No, the textual content (experience, education, skills) is conserved. Only structures like tables, images, headers and footers that hinder ATS reading are removed.

### Q: Can I process multiple files at once?
**A:** Currently the script processes one file at a time. You can use a shell loop to process multiple files.

### Q: Does it work on Windows?
**A:** Yes, the script has been updated to be compatible with Windows and Linux. On Windows, LibreOffice is searched in common installation paths.

### Q: What if the script fails during PDF conversion?
**A:** Verify that LibreOffice is updated and that the input file is not corrupted. Complex documents may require manual adjustments before conversion.
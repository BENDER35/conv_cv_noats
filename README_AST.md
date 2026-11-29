# CV to ATS Format Converter

[Español](README.md) · [English](README_EN.md) · [Bable/Asturianu](README_AST.md) · [Guía ES](GUIA_DIDACTICA.md) · [Guía EN](GUIA_DIDACTICA_EN.md) · [Guía AST](GUIA_DIDACTICA_AST.md)

> Documentación en castellán, inglés y bable/asturianu.

## Descripción

Converts a curriculum (PDF / DOCX / ODT / DOC / TXT) into a format suitable for passing through Applicant Tracking Systems (ATS) filters.

## Ficheros principales

- `ats_cv_converter.py`
- `setup_remotes.sh`


## Requisitos

- Git y un terminal con Bash (Linux, macOS o WSL).
- Python 3 o PowerShell, según el script.
- Permisos d’execución: `chmod +x *.sh`.

## Instalación

```bash
git clone https://github.com/conv_cv_noats.git
cd conv_cv_noats
chmod +x *.sh scripts/*.sh 2>/dev/null || true
```

## Usu

```bash
pip install -r requirements.txt
python ats_cv_converter.py curriculum.pdf
python ats_cv_converter.py curriculum.docx
python ats_cv_converter.py curriculum.odt
python ats_cv_converter.py curriculum.doc
python ats_cv_converter.py curriculum.txt
```

Usa siempres `--help` pa ver les opciones reales.

## Espeyu automáticu

Sincronización bidireccional GitHub ↔ GitLab con GitHub Actions y GitLab CI. Los tokens guárden(se) como secretos (`GITLAB_TOKEN` en GitHub, `GH_TOKEN` en GitLab).

- GitHub: `conv_cv_noats`
- GitLab: `BENDER_5000/conv_cv_noats`

Pa forzar una sincronización manual, executa `scripts/mirror-to-gitlab.sh` o `scripts/mirror-to-github.sh`.

## Llicencia

Mira el ficheru `LICENSE` del repositoriu.

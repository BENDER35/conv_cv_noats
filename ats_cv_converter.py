#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Convierte un currículum (PDF / DOCX / ODT / DOC / TXT) a un formato apto
para pasar el filtro de los ATS (Applicant Tracking Systems).

El script:
  1. Convierte el archivo a .docx usando LibreOffice (headless) si no es .docx.
  2. Elimina tablas, imágenes, encabezados/pies de página y párrafos vacíos.
  3. Aplica una fuente estándar legible por ATS (Arial) y tamaño 11.
  4. Normaliza los títulos a párrafos con formato ATS (negrita, fuente estándar).
  5. Guarda como "<nombre>_ats.docx" y "<nombre>_ats.txt"
  6. Opcionalmente exporta a otros formatos: ODT, DOC, PDF

Uso:
    python ats_cv_converter.py curriculum.pdf
    python ats_cv_converter.py curriculum.docx
    python ats_cv_converter.py curriculum.pdf --export pdf
    python ats_cv_converter.py curriculum.pdf --export all

Requisitos:
    pip install python-docx
    (LibreOffice debe estar instalado para convertir desde PDF/ODT/DOC)
"""

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.shared import Pt

ATS_FONT = "Arial"
ATS_FONT_SIZE = 11
ATS_HEADING_SIZE = 12

HEADING_HINTS = ("heading", "título", "titulo")


# --------------------------------------------------------------------------- #
# Utilidades
# --------------------------------------------------------------------------- #
def normalize_ws(text: str) -> str:
    """Colapsa espacios en blanco y elimina espacios sobrantes."""
    return " ".join((text or "").split())


def local_name(element) -> str:
    """Devuelve el nombre local de un elemento XML (sin namespace)."""
    tag = str(element.tag)
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


# --------------------------------------------------------------------------- #
# System detection
# --------------------------------------------------------------------------- #
def get_office_binary() -> str | None:
    """Busca la instalación de LibreOffice/Office en el sistema.

    Returns el path a 'soffice' o None si no se encuentra.
    Funciona en Linux y Windows.
    """
    # Linux paths
    linux_exes = ["soffice", "libreoffice"]
    # Windows paths (common install locations)
    windows_exes = [
        "soffice.exe",
        "libreoffice.exe",
        r"C:\Program Files\LibreOffice\program\soffice.exe",
        r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
    ]

    # First try shutil.which (works cross-platform)
    for exe in linux_exes + windows_exes:
        path = shutil.which(exe)
        if path:
            return path

    # On Windows, also check common install locations
    if sys.platform == "win32":
        import os

        program_files = os.environ.get("PROGRAMFILES", r"C:\Program Files")
        common_paths = [
            r"\LibreOffice\program\soffice.exe",
            r"\LibreOffice\program\libreoffice.exe",
        ]
        for base in [program_files, program_files.replace("(x86)", "x86")]:
            for exe in ["soffice.exe", "libreoffice.exe"]:
                full_path = Path(base) / exe
                if full_path.exists():
                    return str(full_path)

    return None


# --------------------------------------------------------------------------- #
# Conversión a .docx
# --------------------------------------------------------------------------- #
def convert_to_docx(input_path: Path, workdir: Path) -> Path:
    if input_path.suffix.lower() == ".docx":
        return input_path

    office = get_office_binary()
    if not office:
        raise RuntimeError(
            "No se encontró LibreOffice. Instálalo desde https://www.libreoffice.org/ "
            "para que el script pueda convertir archivos PDF/ODT/DOC."
        )
    out_path = workdir / f"{input_path.stem}.docx"
    cmd = [
        office, "--headless", "--convert-to", "docx",
        "--outdir", str(workdir), str(input_path),
    ]
    proc = subprocess.run(
        cmd, capture_output=True, text=True, timeout=300
    )
    if proc.returncode != 0 or not out_path.exists():
        raise RuntimeError(
            f"No se pudo convertir '{input_path}' a .docx con LibreOffice.\n"
            f"Salida: {proc.stdout}\n{proc.stderr}"
        )
    return out_path


# --------------------------------------------------------------------------- #
# Export to format
# --------------------------------------------------------------------------- #
def export_to_format(doc: Document, output_path: Path) -> None:
    """Exporta el documento a el formato solicitado.

    Soporta: docx (guardado directo), odt, doc y pdf (usando LibreOffice).
    """
    suffix = output_path.suffix.lower()
    if suffix == ".docx":
        output_path.parent.mkdir(parents=True, exist_ok=True)
        doc.save(str(output_path))
    elif suffix == ".odt":
        _export_odt(doc, output_path)
    elif suffix == ".doc":
        _export_doc(doc, output_path)
    elif suffix == ".pdf":
        _export_pdf(doc, output_path)
    else:
        raise ValueError(f"Formato no soportado: {suffix}")


def _export_odt(doc: Document, output_path: Path) -> None:
    workdir = Path(tempfile.mkdtemp(prefix="ats_cv_export_"))
    try:
        input_docx = workdir / "tmp.docx"
        doc.save(str(input_docx))
        office = get_office_binary()
        if not office:
            raise RuntimeError(
                "LibreOffice no encontrado, no se puede exportar a ODT."
            )
        cmd = [
            office, "--headless", "--convert-to", "odt",
            "--outdir", str(workdir), str(input_docx),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        if proc.returncode != 0 or not (workdir / "tmp.odt").exists():
            raise RuntimeError(
                f"Error al convertir a ODT.\nSalida: {proc.stdout}\n{proc.stderr}"
            )
        import shutil as _shutil
        _shutil.copy2(str(workdir / "tmp.odt"), str(output_path))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


def _export_doc(doc: Document, output_path: Path) -> None:
    workdir = Path(tempfile.mkdtemp(prefix="ats_cv_export_"))
    try:
        input_docx = workdir / "tmp.docx"
        doc.save(str(input_docx))
        office = get_office_binary()
        if not office:
            raise RuntimeError(
                "LibreOffice no encontrado, no se puede exportar a DOC."
            )
        cmd = [
            office, "--headless", "--convert-to", "doc",
            "--outdir", str(workdir), str(input_docx),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        if proc.returncode != 0 or not (workdir / "tmp.doc").exists():
            raise RuntimeError(
                f"Error al convertir a DOC.\nSalida: {proc.stdout}\n{proc.stderr}"
            )
        import shutil as _shutil
        _shutil.copy2(str(workdir / "tmp.doc"), str(output_path))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


def _export_pdf(doc: Document, output_path: Path) -> None:
    workdir = Path(tempfile.mkdtemp(prefix="ats_cv_export_"))
    try:
        input_docx = workdir / "tmp.docx"
        doc.save(str(input_docx))
        office = get_office_binary()
        if not office:
            raise RuntimeError(
                "LibreOffice no encontrado, no se puede exportar a PDF."
            )
        cmd = [
            office, "--headless", "--convert-to", "pdf",
            "--outdir", str(workdir), str(input_docx),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        if proc.returncode != 0 or not (workdir / "tmp.pdf").exists():
            raise RuntimeError(
                f"Error al convertir a PDF.\nSalida: {proc.stdout}\n{proc.stderr}"
            )
        import shutil as _shutil
        _shutil.copy2(str(workdir / "tmp.pdf"), str(output_path))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


# --------------------------------------------------------------------------- #
# Document processing
# --------------------------------------------------------------------------- #
def clean_document(doc) -> None:
    """Aplica todas las correcciones de formato para pasar filtros ATS."""
    # Remove tables
    for table in list(doc.tables):
        doc.element.body.remove(table._tbl)

    # Remove graphics/images
    for paragraph in doc.paragraphs:
        for run in paragraph.runs:
            for child in list(run._r):
                if local_name(child) in ("blip", "drawing", "pict", "object"):
                    run._r.remove(child)

    # Clear paragraph text (used for headers/footers)
    def clear_paragraph_text(paragraph) -> None:
        parent = paragraph._p
        if parent is None:
            return
        for child in list(paragraph._p):
            if local_name(child) == "r":
                parent.remove(child)

    # Clear headers and footers
    containers = (
        "header", "footer",
        "first_page_header", "first_page_footer",
        "even_page_header", "even_page_footer",
    )
    for section in doc.sections:
        for name in containers:
            container = getattr(section, name, None)
            if container is None:
                continue
            try:
                paragraphs = list(container.paragraphs)
            except Exception:
                continue
            for paragraph in paragraphs:
                clear_paragraph_text(paragraph)

    # Set paragraph text with ATS formatting
    def set_paragraph_text(paragraph, text: str):
        is_heading = False
        try:
            style_name = (paragraph.style.name or "").lower()
        except Exception:
            style_name = ""
        is_heading = style_name.startswith("heading") or style_name.startswith(
            tuple(h.strip() for h in HEADING_HINTS if h.strip())
        )

        bold = False
        for run in paragraph.runs:
            try:
                if run.font.bold:
                    bold = True
                    break
            except Exception:
                bold = True

        parent = paragraph._p
        if parent is not None:
            for child in list(paragraph._p):
                if local_name(child) == "r":
                    parent.remove(child)

        text = normalize_ws(text)
        run = None
        if text:
            run = paragraph.add_run(text)
            run.font.name = ATS_FONT
            run.font.size = Pt(ATS_HEADING_SIZE if is_heading else ATS_FONT_SIZE)
            run.font.bold = True if is_heading else bold
        return is_heading

    # Process paragraphs
    for paragraph in doc.paragraphs:
        was_heading = set_paragraph_text(paragraph, paragraph.text)
        if was_heading:
            for run in paragraph.runs:
                run.font.bold = True
                run.font.size = Pt(ATS_HEADING_SIZE)

    # Remove empty paragraphs
    for paragraph in list(doc.paragraphs):
        if not normalize_ws(paragraph.text):
            parent = paragraph._p.getparent()
            if parent is not None:
                parent.remove(paragraph._p)

    # Set normal style
    normal = doc.styles["Normal"]
    normal.font.name = ATS_FONT
    normal.font.size = Pt(ATS_FONT_SIZE)


def docx_to_text(doc) -> str:
    """Genera una versión en texto plano (ideal para lectura por ATS)."""
    lines = []
    for paragraph in doc.paragraphs:
        text = normalize_ws(paragraph.text)
        if not text:
            continue
        is_heading = False
        try:
            style_name = (paragraph.style.name or "").lower()
            is_heading = style_name.startswith("heading") or style_name.startswith(
                tuple(h.strip() for h in HEADING_HINTS if h.strip())
            )
        except Exception:
            is_heading = False
        if is_heading and lines and lines[-1].strip():
            lines.append("")
        lines.append(text)
    return "\n".join(lines).strip() + "\n"


# --------------------------------------------------------------------------- #
# Text file handling
# --------------------------------------------------------------------------- #
def clean_text_file(input_path: Path, output_dir: Path) -> None:
    text = input_path.read_text(encoding="utf-8", errors="replace")
    lines = []
    for line in text.splitlines():
        cleaned = normalize_ws(line)
        if cleaned:
            lines.append(cleaned)
    content = "\n".join(lines).strip() + "\n"
    out_path = output_dir / f"{input_path.stem}_ats.txt"
    out_path.write_text(content, encoding="utf-8")
    print(f"[OK] CV limpio guardado en: {out_path}")


# --------------------------------------------------------------------------- #
# Prompt for export formats
# --------------------------------------------------------------------------- #
def prompt_export_formats() -> list | None:
    """Pregunta al usuario si desea exportar a otro formato.

    Devuelve una lista de sufijos (ej. [".odt", ".pdf"]) o None si no hay
    deseos de exportar adicionalmente.
    """
    print("\n¿Desea exportar el CV a algún formato adicional?")
    print("  1. No, solo los generados por defecto (.docx y .txt)")
    print("  2. ODT")
    print("  3. DOC (formato Word antiguo)")
    print("  4. PDF")
    print("  5. Docx (copia adicional)")
    choice = input("Opción (1-5): ").strip().lower()

    if choice in ("1", "no", "n"):
        return None
    elif choice in ("2", "odt"):
        return [".odt"]
    elif choice in ("3", "doc"):
        return [".doc"]
    elif choice in ("4", "pdf"):
        return [".pdf"]
    elif choice in ("5", "docx"):
        return [".docx"]
    elif choice == "all":
        return [".odt", ".doc", ".pdf", ".docx"]
    else:
        print("Opción no reconocida, se toman los por defecto.")
        return None


# --------------------------------------------------------------------------- #
# Main processing
# --------------------------------------------------------------------------- #
def process_document(input_path: Path, output_dir: Path, export_formats: list | None = None) -> None:
    workdir = Path(tempfile.mkdtemp(prefix="ats_cv_"))
    try:
        docx_path = convert_to_docx(input_path, workdir)
        doc = Document(str(docx_path))
        clean_document(doc)

        out_docx = output_dir / f"{input_path.stem}_ats.docx"
        doc.save(str(out_docx))

        out_txt = output_dir / f"{input_path.stem}_ats.txt"
        out_txt.write_text(docx_to_text(doc), encoding="utf-8")

        print(f"[OK] CV compatible con ATS guardado en: {out_docx}")
        print(f"[OK] Versión texto para ATS guardada en:  {out_txt}")

        # Exportar a formatos adicionales si se solicitaron
        if export_formats:
            for fmt in export_formats:
                out_path = output_dir / f"{input_path.stem}_ats{fmt}"
                try:
                    export_to_format(doc, out_path)
                    print(f"[OK] Exportado a {fmt.upper()} guardado en: {out_path}")
                except Exception as e:
                    print(f"[WARN] No se pudo exportar a {fmt}: {e}")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


# --------------------------------------------------------------------------- #
# Argument parsing
# --------------------------------------------------------------------------- #
def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Convierte un currículum a formato compatible con ATS"
    )
    parser.add_argument(
        "input_file",
        help="Ruta del archivo de currículum a procesar (PDF, DOCX, ODT, DOC, TXT)"
    )
    parser.add_argument(
        "--export",
        choices=["none", "odt", "doc", "pdf", "docx", "all"],
        default=None,
        help="Formato(s) de exportación adicional (none|odt|doc|pdf|docx|all). "
             "Si no se especifica, se preguntará interactivamente. "
            "Los valores odt/doc/pdf/docx se convertirán automáticamente a .odt/.doc/.pdf/.docx"
    )
    return parser.parse_args(argv)


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
def main(argv=None) -> int:
    args = parse_args(argv)
    input_path = Path(args.input_file).expanduser().resolve()

    if not input_path.exists():
        print(f"[ERROR] No se encontró el archivo: {input_path}")
        return 1

    output_dir = input_path.parent
    suffix = input_path.suffix.lower()

    print(f"[INFO] Procesando: {input_path}")

    try:
        # Determine export formats
        if args.export:
            # Map choices to suffixes
            format_map = {
                "odt": [".odt"],
                "doc": [".doc"],
                "pdf": [".pdf"],
                "docx": [".docx"],
                "all": [".odt", ".doc", ".pdf", ".docx"],
            }
            export_formats = format_map.get(args.export, [])
        else:
            # Modo interactivo (solo en entornos con terminal)
            export_formats = prompt_export_formats()

        if suffix == ".txt":
            clean_text_file(input_path, output_dir)
        else:
            process_document(input_path, output_dir, export_formats=export_formats)
    except Exception as exc:
        print(f"[ERROR] {exc}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
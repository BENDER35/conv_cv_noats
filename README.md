# Mirror Status
- GitHub: https://github.com/BENDER35/conv_cv_noats
- GitLab: https://gitlab.com/BENDER_5000/conv_cv_noats

This project is mirrored between GitHub and GitLab for backup and accessibility.


Converts a curriculum (PDF / DOCX / ODT / DOC / TXT) into a format suitable
for passing through Applicant Tracking Systems (ATS) filters.

## What the script does:

1. **Converts** the file to `.docx` using LibreOffice (headless) if the origin
   is not a `.docx`.
2. **Removes** tables, images, forms, textboxes, headers and footers,
   and empty paragraphs.
3. **Applies** ATS-readable standard font (Arial) and size 11 (titles in
   bold, size 12).
4. **Normalizes** text (removes extra spaces).
5. **Saves** as `<name>_ats.docx` and generates a plain text version
   `<name>_ats.txt`.

## Installation

```bash
pip install -r requirements.txt
```

> Additionally, [LibreOffice](https://www.libreoffice.org/) must be installed
> to convert PDF/ODT/DOC files.

## Usage

```bash
python ats_cv_converter.py curriculum.pdf
python ats_cv_converter.py curriculum.docx
python ats_cv_converter.py curriculum.odt
python ats_cv_converter.py curriculum.doc
python ats_cv_converter.py curriculum.txt
```

Output files are generated alongside the original:

- `curriculum_ats.docx` → Clean CV in Word format (no tables, images, etc.)
- `curriculum_ats.txt` → Plain text version for direct ATS reading

## Generated CV Features

- No tables (ATS reads better continuous text blocks).
- No images, charts or textboxes.
- No headers/footers with data.
- Standard font (Arial) and uniform font size.
- Bold titles with standard style.

## Note

The textual content (experience, education, skills) is conserved; only
structures that hinder automated ATS reading are removed.

## Uso en Windows

- **WSL2 (recomendado):** `wsl --install`, después abre Ubuntu y ejecuta los scripts `.sh` como en Linux.
- **PowerShell nativo:** los scripts de espejo tienen versión `.ps1` en `scripts/`:

```powershell
$env:GITLAB_TOKEN = "tu-token-de-gitlab"
.\scripts\mirror-to-gitlab.ps1
$env:GH_TOKEN = "tu-token-de-github"
.\scripts\mirror-to-github.ps1
```

- Si el script principal solo existe en Bash, ejecútalo desde WSL o Git Bash.


## Uso en Android

- **Termux (recomendado):** instala Termux desde F-Droid y ejecuta `pkg update && pkg install git openssh`; después clona el repositorio con `git clone <url>`.
- **Scripts de espejo para Termux:** están en `scripts/` con el sufijo `.termux.sh`:

```bash
export GITLAB_TOKEN="tu-token-de-gitlab"
./scripts/mirror-to-gitlab.termux.sh
export GH_TOKEN="tu-token-de-github"
./scripts/mirror-to-github.termux.sh
```

- Los scripts `.sh` originales también funcionan en Termux. Si alguna herramienta requiere escritorio, usa `proot-distro install ubuntu`.


## Versión Windows (.NET)

El espejo también está implementado en C#/.NET 10 en `dotnet/MirrorNet`:

```powershell
cd dotnet\MirrorNet
dotnet publish -c Release -r win-x64 --self-contained false
$env:GITLAB_TOKEN = "tu-token-de-gitlab"
.\bin\Release\net10.0\win-x64\publish\MirrorNet.exe --to=gitlab
$env:GH_TOKEN = "tu-token-de-github"
.\bin\Release\net10.0\win-x64\publish\MirrorNet.exe --to=github
```

Los repositorios de destino ya vienen configurados en `mirror.json`; también puedes indicarlos con `--repo=owner/name.git`.

<!-- PLATAFORMAS:INICIO -->
## Plataformas: Windows · Android (APK) · Termux y espejo GitHub <-> GitLab

| Plataforma | Versión en este repo | Uso |
|---|---|---|
| Linux | Programa principal del repo (`ats_cv_converter.py`) | Ejecuta el programa como indica el README principal |
| Windows | `windows/conv-cv-noats.cmd` / `windows/conv-cv-noats.ps1` | `powershell -ExecutionPolicy Bypass -File windows\conv-cv-noats.ps1 --list` · `windows\conv-cv-noats.cmd` |
| Android (APK) | `android/conv-cv-noats.apk` (WebView + puente a Termux) | Instala el APK y pulsa «Ejecutar en Termux» (requiere Termux de F-Droid) |
| Termux | `termux/conv-cv-noats.sh` | `bash termux/conv-cv-noats.sh --install` · `bash termux/conv-cv-noats.sh --list` · `bash termux/conv-cv-noats.sh --run 1` |

- **Espejo bidireccional automático:** GitHub: https://github.com/BENDER35/conv_cv_noats · GitLab: https://gitlab.com/BENDER_5000/conv_cv_noats
- GitLab → GitHub: *push mirror* nativo de GitLab (Settings → Repository → Mirroring) + respaldo `mirror-pull-gitlab.yml`.
- GitHub → GitLab: workflow `mirror-to-gitlab.yml` + `scripts/mirror.sh --to gitlab` (sin `--force`; si diverge, avisa).
- Verificar sin escribir: `bash scripts/mirror.sh --to gitlab --verify` y `bash scripts/mirror.sh --to github --verify`.
- Detalle completo y comandos de compilación: [`PLATAFORMAS.md`](PLATAFORMAS.md).
<!-- PLATAFORMAS:FIN -->

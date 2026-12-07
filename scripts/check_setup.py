"""Check project skills and, optionally, the local Moodle integration."""

import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {"campus-virtual-uma", "estudio-uma", "practicas-uma", "redaccion-uma"}


def project_errors():
    for name in sorted(SKILLS):
        paths = [ROOT / client / "skills" / name / "SKILL.md" for client in (".agents", ".claude")]
        if not all(path.is_file() for path in paths):
            yield f"Falta una copia de la skill {name}."
            continue
        first, second = [path.read_text(encoding="utf-8") for path in paths]
        if first != second:
            yield f"Las copias de {name} son distintas."
        if not re.match(r"^---\nname: " + name + r"\ndescription: [^\n]+\n---\n", first):
            yield f"Metadatos incorrectos para {name}."
    if not (ROOT / "AGENTS.md").exists() or "@AGENTS.md" not in (ROOT / "CLAUDE.md").read_text(encoding="utf-8"):
        yield "Faltan las instrucciones comunes para Codex y Claude Code."
    if "university_root" not in tomllib.loads((ROOT / "config.example.toml").read_text(encoding="utf-8"))["local"]:
        yield "Falta la opción de la carpeta de la universidad."


def moodle_status():
    command = shutil.which("uma")
    if not command:
        raise RuntimeError("Instala CLI-CV-UMA y comprueba que uma está en PATH.")
    for action in ("status", "courses"):
        process = subprocess.run([command, "--json", action], capture_output=True, encoding="utf-8", timeout=60)
        result = json.loads(process.stdout)
        if process.returncode:
            raise RuntimeError(result["error"]["message"])
        if action == "status" and not result["authenticated"]:
            raise RuntimeError("Ejecuta uma login para completar iDUMA.")
    return len(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--moodle", action="store_true", help="Comprueba también la sesión y las matrículas de Moodle.")
    args = parser.parse_args()
    errors = list(project_errors())
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Codex y Claude Code: {len(SKILLS)} skills disponibles en ambos proyectos de instrucciones.")
    if args.moodle:
        try:
            print(f"Moodle: sesión activa y {moodle_status()} cursos accesibles.")
        except (ValueError, KeyError, RuntimeError, subprocess.SubprocessError) as exc:
            print(str(exc), file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

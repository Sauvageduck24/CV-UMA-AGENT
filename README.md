# CV-UMA-AGENT

Proyecto para Codex y Claude Code que combina consulta del Campus Virtual, estudio y apoyo a prácticas y trabajos de la Universidad de Málaga. Usa [CLI-CV-UMA](https://github.com/Sauvageduck24/CLI-CV-UMA) y su comando `uma` como interfaz de solo lectura al sitio de Informática.

## Empezar

1. Si tienes los dos repositorios en carpetas vecinas, instala el CLI desde PowerShell con `python -m pip install ..\CLI-CV-UMA\agent-harness`. Si ya tienes `uma`, comprueba `uma --version`.
2. Ejecuta `uma login` para entrar en iDUMA cuando la sesión lo requiera. `uma --json status` comprueba la sesión.
3. Abre esta carpeta como proyecto en **Codex** o **Claude Code**. En terminal puedes ejecutar `codex` o `claude` desde la raíz. Codex usa `AGENTS.md` y `.agents/skills`. Claude Code importa esas instrucciones mediante `CLAUDE.md` y usa `.claude/skills`.
4. Para habilitar una biblioteca local, copia `config.example.toml` a `config.local.toml` y ajusta la ruta. El archivo local queda fuera de Git.

### Ejemplos

- «Mira qué entregas tengo esta semana y marca cuáles siguen pendientes».
- «Hazme cinco preguntas de repaso de mis apuntes del tema 2, una por una. Dame una pista si me atasco».
- «Comprueba si mi cuaderno de prácticas cubre lo que pide el enunciado. Mete solo las capturas que demuestran algo».
- «Pásame mi borrador a Word con el estilo de las prácticas de SEM, en dos páginas si cabe».

Puedes invocar una skill directamente con `$redaccion-uma` en Codex o `/redaccion-uma` en Claude Code. En [pautas de estilo](references/estilo.md) se resume cómo redacta el agente por defecto. La [plantilla breve](templates/cuaderno.md) sirve para un cuaderno con evidencias.

## Verificar la instalación

```powershell
python scripts/check_setup.py
python scripts/check_setup.py --moodle
```

La primera comprobación valida los archivos de ambos asistentes. La segunda verifica también la sesión de Moodle y el acceso al listado de matrículas. Las sesiones de `uma` pertenecen al usuario local de Windows. Los asistentes necesitan ejecutar el CLI desde ese entorno para utilizar la sesión.

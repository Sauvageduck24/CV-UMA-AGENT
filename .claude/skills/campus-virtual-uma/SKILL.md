---
name: campus-virtual-uma
description: Consulta el Moodle de Informática de la UMA con uma para cursos, tareas, plazos, calificaciones, avisos y materiales.
---

1. Ejecuta `uma --json status`. Ante una sesión caducada, abre `uma login` cuando el usuario haya pedido consultar Moodle y pueda completar iDUMA. Si falta el CLI, consulta la instalación del README.
2. Resuelve la asignatura con `uma --json courses`. Si dos cursos encajan igual, solicita el grupo o el ID. Para ver qué ofrece un curso usa `uma --json discover --course CURSO`.
3. Plazos. Combina `uma --json calendar` y `uma --json assignments --course CURSO`. Identifica el curso, el enlace y la fecha con zona horaria. Usa `uma --json submission CURSO MÓDULO` si hace falta saber qué figura como entregado.
4. Materiales y avisos. Usa `uma --json resources CURSO`, `uma --json materials CURSO` o `uma --json announcements CURSO`. Usa `topics` y `discussion` para un hilo concreto. Usa `grades` solo para la consulta solicitada.
5. Descarga o sincroniza a un destino local fuera de Git cuando sea parte del encargo. Consulta `references/fuentes.md` desde la raíz antes de introducir contenido docente en un modelo. Devuelve los enlaces y los metadatos necesarios cuando los permisos de uso del contenido sean desconocidos.

La lista de matrículas se limita al sitio de Informática. Una fecha ausente en la interfaz significa que Moodle no mostró fecha. Presenta los estados de entrega tal como los devuelve Moodle.

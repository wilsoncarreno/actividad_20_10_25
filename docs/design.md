Documento de Diseño
Modelos de Clases
Clase Task

Representa una única tarea dentro de la lista de tareas.

Es una dataclass inmutable (frozen) con los siguientes atributos:

id: int — Identificador único de la tarea

title: str — Título o descripción de la tarea

priority: Priority — Nivel de prioridad (BAJA, MEDIA, ALTA)

status: Status — Estado actual (PENDIENTE, EN_PROGRESO, COMPLETADA)

Clase TaskManager

Administra una colección de tareas con generación automática de identificadores.

Métodos:

add_task(title: str, priority: Priority = MEDIUM, status: Status = PENDING) -> Task — Agrega una nueva tarea y la devuelve

update_task(task_id: int, **updates) -> Task — Actualiza una tarea existente usando argumentos con nombre

get_by_status(status: Status) -> List[Task] — Obtiene todas las tareas con un estado específico

get_task(task_id: int) -> Task — Obtiene una tarea por su identificador

Enumeraciones (Enums)
Priority

LOW → BAJA

MEDIUM → MEDIA

HIGH → ALTA

Status

PENDING → PENDIENTE

IN_PROGRESS → EN_PROGRESO

COMPLETED → COMPLETADA

Arquitectura

La aplicación sigue una arquitectura por capas simple:

Capa de Datos: Las clases Task y TaskManager manejan el almacenamiento y manipulación de la información.

Capa de Lógica de Negocio: TaskManager provee los métodos para operar sobre las tareas con gestión automática de identificadores.

Capa de Presentación: (Futura) Interfaz de línea de comandos (CLI) o interfaz gráfica (GUI).

Enfoque TDD

Este proyecto fue desarrollado siguiendo el enfoque de Desarrollo Guiado por Pruebas (TDD):

Escribir primero las pruebas que fallen

Implementar el código mínimo necesario para que pasen

Refactorizar el código manteniendo la cobertura de pruebas

Repetir el proceso para cada nueva funcionalidad

Notas de Implementación

La clase Task usa dataclasses.dataclass(frozen=True) para garantizar la inmutabilidad.

TaskManager genera automáticamente identificadores únicos para cada tarea nueva.

Todos los métodos mantienen una cobertura de pruebas del 100%.

La API usa argumentos con nombre (keyword arguments) para mejorar la legibilidad y el mantenimiento del código.
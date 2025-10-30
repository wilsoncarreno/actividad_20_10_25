Pruebas de Lista de Tareas (Todo List Testing)

Una aplicación simple de gestión de tareas desarrollada en Python, siguiendo el enfoque de Desarrollo Guiado por Pruebas (TDD).

Funcionalidades

Crear y administrar tareas con prioridades

Rastrear el estado de las tareas (pendiente, en progreso, completada)

Filtrar tareas por estado

Instalación

Clonar el repositorio

Instalar las dependencias:

pip install -r requirements.txt

Uso

Ejecutar las pruebas:

pytest


Ejecutar con reporte de cobertura:

coverage run -m pytest
coverage report

Desarrollo

Este proyecto sigue la metodología TDD (Test-Driven Development):

Rojo (Red): Escribir pruebas que fallen

Verde (Green): Implementar el código mínimo necesario para que las pruebas pasen

Refactorizar (Refactor): Mejorar el código sin romper las pruebas existentes

Estructura del Proyecto

(Mantiene la misma organización de archivos y carpetas que el original)
```
todo-list-testing/
├── src/
│   ├── __init__.py
│   ├── task.py
│   └── task_manager.py
├── tests/
│   ├── test_task.py
│   └── test_manager.py
├── docs/
│   └── design.md
├── .gitignore
├── requirements.txt
└── README.md
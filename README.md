# aprendizaje-autonomo-2-logica
DISEÑO DE DIAGRAMAS DE FUNCIONALIDAD Y ARQUITECTURA PREVIO AL DESARROLLO DE SOFTWARE 
# Generador Seguro de Contraseñas - Aprendizaje Autónomo 2
Proyecto desarrollado para la asignatura **Lógica de Programación (UIDE)**, basado en el diseño previo de funcionalidad y arquitectura por capas.
## Estructura del Repositorio
- `diagramas/`: Contiene el Diagrama de Casos de Uso, Diagrama de Flujo y Diagrama de Arquitectura (4 capas).
- `src/generador_seguro.py`: Módulo de generación criptográfica (`secrets`) con bucles de construcción y mezcla aleatoria.
- `src/logica_servicios.py`: Capa de validación de reglas (longitud 8–64, selección mínima y evaluación de fortaleza con condicionales).
- `src/main.py`: Capa de presentación (GUI en `tkinter`) y gestión del portapapeles del sistema.

## Ejecución
```bash

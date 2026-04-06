# youtube_archive

Archivo local de contenido de canales de YouTube para análisis posteriores.

## Objetivo
Guardar, por canal y por fecha:
- títulos
- URLs
- fecha detectada
- duración
- descripción
- transcript (si se consigue)
- resumen por video
- resumen combinado diario

## Canales activos
- José Luis Cava
- Marc Vidal
- Daniel Lacalle

## Estructura
- `JoseLuisCava/YYYY-MM-DD/`
- `MarcVidal/YYYY-MM-DD/`
- `DanielLacalle/YYYY-MM-DD/`
- `combined/YYYY-MM-DD-*.md`

## Reglas
- No borrar históricos sin pedirlo.
- Priorizar contenido reciente y relevante.
- Si no hay transcript, guardar metadata + resumen inferido con cautela.

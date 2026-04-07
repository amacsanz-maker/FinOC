# YOUTUBE_BRIEF_WORKFLOW.md

## Objetivo
Generar un resumen diario en español de los videos recientes de canales de YouTube seleccionados y enviarlo por email a `acidotony@gmail.com` desde la cuenta local `amacsanz@gmail.com` cuando sea posible.

Canales seguidos actualmente:
- José Luis Cava
- Marc Vidal
- Daniel Lacalle
- KManuS88

## Flujo diario
1. Revisar los canales configurados.
2. Detectar videos nuevos del día completo.
3. Extraer título, fecha relativa, descripción y, si se puede, transcripción.
4. Archivar el contenido en `youtube_archive/` por canal y fecha.
5. Actualizar índice maestro, tags temáticos y transcripts si están disponibles.
6. Revisar si aparecieron términos, conceptos o teorías nuevas y actualizar `LEARNING_MAP_MARKETS.md`.
7. Resumir por canal separando explícitamente:
   - tópicos de finanzas tratados
   - noticias tratadas en el video
   - opiniones puntuales del YouTuber
   - temas de tecnología
   - otros temas
8. Generar resumen conjunto al final del día, una vez recogido el contenido publicado en la jornada:
   - puntos en común
   - diferencias de enfoque
   - qué vigilar
   - resumen ejecutivo
9. Enviar email solo a `acidotony@gmail.com`.

## Reglas
- No enviar a ningún otro destinatario.
- El resumen debe generarse al final del día, no durante la jornada.
- Si no hay videos nuevos, mandar un correo corto indicando que no hubo contenido nuevo relevante.
- Priorizar precisión sobre velocidad.
- Si no hay transcripción, inferir con cautela a partir de título + descripción y decirlo internamente.

## Salida objetivo
- Asunto breve y claro
- Resumen por canal
- Conclusión conjunta
- Enfoque Telegram/email: corto, profesional, fácil de escanear

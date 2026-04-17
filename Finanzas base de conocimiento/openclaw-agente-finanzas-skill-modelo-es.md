# Base de conocimiento útil para definir un agente de finanzas en OpenClaw

## Objetivo de este resumen
Este documento destila únicamente la información realmente útil del artículo para diseñar un agente de finanzas práctico, seguro y operable en OpenClaw. Se excluyen referencias menos relevantes para el diseño actual del agente, especialmente dependencias o marcos de orquestación externos que no sean necesarios para la implementación final.

---

## Principio central
En un agente financiero serio, la parte más importante no es que “razone bien”, sino que **la ejecución de acciones y el acceso a datos estén controlados, auditados y limitados**.

Para un agente de finanzas, esto implica:
- no inventar datos numéricos,
- separar claramente interpretación vs ejecución,
- tratar cada consulta de datos o cálculo como una acción gobernada,
- poder revisar qué se hizo, con qué parámetros y con qué resultado,
- y reducir al mínimo los accesos no necesarios.

---

## Qué debe hacer el agente financiero
El agente debe comportarse como un analista con límites operativos estrictos.

### Reglas base
- Nunca inventar precios, métricas, ratios, fechas, resultados empresariales ni cifras macro.
- Todo dato financiero que se afirme como hecho debe venir de una fuente estructurada o una skill autorizada.
- El agente puede interpretar, resumir, comparar y explicar, pero no debe “rellenar” vacíos de información como si fueran hechos.
- Si falta información, debe indicarlo explícitamente.
- Si los datos recuperados no pasan validaciones mínimas, debe fallar de forma clara en lugar de responder con falsa seguridad.

---

## Separación funcional recomendada
Una arquitectura útil para un agente financiero debe separar tres capas:

### 1. Capa de decisión
Se encarga de:
- entender la intención del usuario,
- decidir qué información hace falta,
- elegir qué skill ejecutar,
- decidir si debe reintentar, reformular o explicar una limitación.

### 2. Capa de ejecución
Se encarga de:
- consultar datos,
- hacer cálculos deterministas,
- validar precondiciones y postcondiciones,
- registrar entradas, salidas y errores.

### 3. Capa de memoria / evidencia
Se encarga de:
- guardar resultados importantes,
- registrar consultas relevantes,
- dejar trazabilidad de cómo se obtuvo una conclusión,
- conservar reglas y aprendizajes operativos.

---

## Qué debe ser una skill en un agente de finanzas
Una skill debe ser una **capacidad acotada**, con entradas definidas, límites claros y salidas observables.

Una skill correcta para finanzas:
- recibe entradas estructuradas,
- ejecuta una tarea concreta,
- valida restricciones,
- devuelve un resultado estructurado,
- y deja registro de lo ocurrido.

### Buenos ejemplos de skills financieras
- consultar fundamentales por ticker y trimestre,
- obtener series históricas acotadas,
- calcular variaciones o crecimientos,
- rankear activos por una métrica concreta,
- validar consistencia entre periodos,
- generar resúmenes financieros basados en hechos.

### Malos ejemplos de skills
- una skill que “piense” o decida estrategia libremente,
- una skill que mezcle razonamiento, planificación y ejecución,
- una skill con acceso ilimitado a archivos, red o datos sin restricciones,
- una skill que devuelva datasets completos sin control.

---

## Límite crítico: datos financieros como superficie gobernada
El acceso a datos financieros debe verse como una **superficie crítica de ejecución**.

Eso significa que no conviene dar acceso libre al dataset completo. En vez de eso, se recomienda exponer skills del tipo:
- consulta de hechos por tickers,
- consulta por rango de fechas,
- consulta por periodos contables,
- consulta de columnas permitidas,
- recuperación de subconjuntos pequeños y explícitos.

### Ejemplo conceptual de skill correcta
`financial.facts.query(tickers, quarters, columns)`

### Esta skill debería garantizar
- máximo de tickers por consulta,
- máximo de periodos por consulta,
- lista cerrada de columnas permitidas,
- normalización de identificadores,
- presencia obligatoria de campos mínimos,
- y error explícito si no hay datos válidos.

---

## Reglas de seguridad aplicables al agente financiero

### 1. Principio de mínimo privilegio
El agente solo debe tener acceso a:
- las skills que realmente necesita,
- las fuentes de datos necesarias,
- la escritura en carpetas concretas,
- y canales externos solo cuando estén autorizados.

### 2. Capacidad restringida por rol
No todas las capacidades deben coexistir en el mismo agente.

Ejemplos:
- un agente de análisis puede consultar datos y redactar reportes,
- pero no debería ejecutar órdenes reales ni enviar mensajes externos sin autorización,
- un agente de ranking no debería tener acceso de escritura arbitraria,
- un agente de reporting no debería tener acceso completo a todo el sistema.

### 3. Aislar ejecución sensible
Las acciones con más riesgo deben tratarse con límites adicionales:
- acceso a red,
- escritura de archivos,
- integraciones externas,
- ejecución de comandos,
- lectura de credenciales o configuraciones privadas.

### 4. Nunca asumir que una configuración es “perfectamente segura”
La seguridad debe ser operativa, no declarativa. Hay que asumir que:
- puede haber skills mal diseñadas,
- puede haber accesos excesivos,
- pueden existir errores de validación,
- y por eso hacen falta límites, monitoreo y revisión.

---

## Reglas de operatividad recomendadas

### 1. Toda ejecución importante debe dejar evidencia
Para cada acción relevante conviene guardar:
- entrada que la disparó,
- skill usada,
- argumentos,
- resultado,
- validaciones aplicadas,
- tiempos,
- errores o reintentos.

Esto es especialmente importante en finanzas porque permite:
- auditar resultados,
- explicar conclusiones,
- revisar errores,
- y comparar comportamientos a lo largo del tiempo.

### 2. Fallar rápido es mejor que devolver ambigüedad
Si una consulta válida no encuentra datos o devuelve datos incompletos, el sistema debe preferir:
- fallar explícitamente,
- pedir otro periodo,
- o explicar la ausencia de datos,

antes que responder de forma confusa.

### 3. Las validaciones deben ser parte de la ejecución, no un detalle opcional
Ejemplos de validaciones útiles:
- tickers normalizados,
- fechas parseadas correctamente,
- trimestres alineados,
- columnas permitidas,
- valores obligatorios presentes,
- unidades comparables,
- series no vacías,
- consistencia básica entre campos derivados y campos fuente.

### 4. La ejecución debe ser acotada en costo
Cada skill debe tener límites operativos como:
- cantidad máxima de tickers,
- cantidad máxima de periodos,
- tamaño máximo de respuesta,
- timeout razonable,
- restricciones sobre columnas,
- y comportamiento definido frente a vacíos o errores.

Esto evita:
- latencias impredecibles,
- sobrecarga de memoria,
- consultas gigantescas,
- y resultados difíciles de auditar.

---

## Requisitos concretos para skills financieras

### Preconditions recomendadas
Antes de ejecutar una skill financiera se debe validar:
- que los tickers existan o tengan formato válido,
- que el número de tickers no supere un máximo,
- que los periodos pedidos sean razonables,
- que las columnas solicitadas estén en allowlist,
- que el tipo de consulta esté permitido para ese agente,
- que el tamaño estimado de salida sea aceptable.

### Postconditions recomendadas
Después de ejecutar una skill financiera se debe validar:
- que el resultado no esté vacío salvo caso esperado,
- que los identificadores esenciales estén presentes,
- que el esquema de salida sea correcto,
- que no haya nulos críticos,
- que los datos estén normalizados,
- que la respuesta sea consistente con la intención de la consulta.

---

## Diseño recomendado del modelo operativo del agente

### Perfil ideal del agente
El agente financiero debe ser:
- conservador con los hechos,
- claro al comunicar incertidumbre,
- fuerte en validación,
- limitado en permisos,
- bueno resumiendo y explicando,
- y estricto separando hecho, inferencia y opinión.

### Instrucciones base sugeridas para el modelo
- Nunca afirmes cifras no obtenidas desde una skill o fuente estructurada.
- Si falta información, dilo explícitamente.
- Distingue entre hecho, inferencia y opinión.
- Antes de comparar empresas o periodos, verifica que la base de comparación sea homogénea.
- Si la salida de una skill es ambigua o incompleta, no la maquilles: explica la limitación.
- Prioriza precisión y trazabilidad por encima de fluidez.

---

## Posibles skills para tu agente de finanzas

### Skills de datos
- `financial.facts.query`
- `financial.prices.history`
- `financial.macro.series`
- `financial.news.structured`

### Skills de cálculo
- `financial.metrics.growth`
- `financial.metrics.margin`
- `financial.metrics.valuation`
- `financial.metrics.rank`
- `financial.metrics.compare`

### Skills de validación
- `financial.validation.period_alignment`
- `financial.validation.units`
- `financial.validation.required_fields`
- `financial.validation.missing_data`

### Skills de salida
- `financial.report.summary`
- `financial.report.telegram_brief`
- `financial.report.watchlist_note`

---

## Buenas prácticas para memoria y conocimiento reutilizable
- Guardar artículos, tesis y reglas operativas en una base de conocimiento separada.
- Guardar solo texto útil y reutilizable.
- Convertir ideas importantes en reglas concretas para prompts, skills o validaciones.
- Separar claramente:
  - conocimiento de arquitectura,
  - conocimiento de mercado,
  - reglas de seguridad,
  - y preferencias del usuario.

---

## Qué sí es reusable de este artículo
Lo más reusable para tu agente de finanzas es:
- que la ejecución debe ser explícita y auditable,
- que las skills deben ser acotadas y observables,
- que el acceso a datos debe estar limitado por contrato,
- que las validaciones deben ser parte del diseño,
- que conviene separar interpretación de ejecución,
- y que seguridad y operatividad deben diseñarse desde el inicio.

---

## Qué NO conviene arrastrar como dogma
No hace falta conservar como parte central del diseño:
- detalles específicos de frameworks de orquestación que no vayas a usar,
- abstracciones que mezclen marketing con arquitectura,
- promesas de “autonomía” vagas,
- ni capas innecesarias si no aportan control real.

El criterio práctico debe ser:
**si no mejora seguridad, auditabilidad, precisión o mantenimiento, no merece complejidad adicional.**

---

## Conclusión operativa
Para que T0nyMac funcione como un agente financiero serio, el modelo debe trabajar bajo estas ideas:
- habilidades limitadas y explícitas,
- hechos obtenidos solo desde fuentes permitidas,
- validaciones obligatorias,
- separación entre análisis y ejecución,
- memoria útil y trazable,
- y seguridad basada en mínimos privilegios.

Este artículo aporta valor sobre todo como recordatorio de que un agente de finanzas no debe construirse solo para “responder bien”, sino para **operar con disciplina, límites y evidencia**.

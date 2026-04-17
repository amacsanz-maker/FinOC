# Reglas de conocimiento reutilizable para el agente financiero

## Objetivo

Convertir artículos, documentos, notas y material externo en conocimiento práctico que sirva para mejorar el agente financiero, sus skills, su seguridad y su operatividad.

## Qué conservar

Guardar solo contenido que ayude a:
- definir límites del agente,
- diseñar skills útiles,
- mejorar seguridad,
- mejorar operatividad,
- mejorar validaciones,
- mejorar memoria y trazabilidad,
- o mejorar la calidad del análisis financiero.

## Qué descartar

Descartar o resumir agresivamente:
- marketing,
- autopromoción del autor,
- explicaciones demasiado genéricas,
- comparaciones irrelevantes con frameworks no usados,
- promesas vagas de autonomía,
- ejemplos que no se traducen en reglas concretas.

## Cómo traducir conocimiento externo

Transformar ideas del tipo:
- “la ejecución debe ser auditable”

en reglas concretas como:
- registrar input, herramienta usada, output, validaciones y tiempos;
- guardar artefactos clave para auditoría;
- separar hecho de interpretación.

Transformar ideas del tipo:
- “las skills deben ser seguras”

en reglas concretas como:
- limitar columnas,
- limitar tamaño de consulta,
- aplicar allowlists,
- usar mínimo privilegio,
- fallar explícitamente si faltan campos obligatorios.

## Formato recomendado de extracción

Cuando un documento valga la pena, guardar:

### 1. Tesis útil
Una frase con la idea central.

### 2. Reglas operativas
Bullets cortos y accionables.

### 3. Implicaciones para el agente
Qué cambia en prompts, skills, validaciones, scripts o memoria.

### 4. Riesgos
Qué puede salir mal si se aplica mal la idea.

## Criterio editorial

Si una idea no mejora al menos una de estas dimensiones, probablemente no merece guardarse:
- precisión,
- auditabilidad,
- seguridad,
- mantenibilidad,
- reutilización.

## Caso aplicado: artículo sobre OpenClaw y agente financiero

Lo reusable del artículo es:
- separar razonamiento y ejecución,
- tratar la ejecución como algo explícito,
- limitar acceso a datos,
- validar antes y después,
- registrar artefactos,
- evitar acceso libre a datasets completos,
- diseñar skills pequeñas, deterministas y acotadas.

Lo no esencial para este skill es:
- dependencia conceptual de frameworks específicos de orquestación,
- detalles de observabilidad que no cambian el trabajo real del agente,
- promesas arquitectónicas sin traducción operativa.

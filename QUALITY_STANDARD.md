# Estándar de calidad editorial

Una entrada generada no equivale a una clase terminada.

| Estado | Evidencia mínima |
|---|---|
| Inventariada | OA, nivel, asignatura, eje y fuente oficial |
| Secuenciada | posición, prerrequisitos y duración justificada |
| Desarrollada | explicación específica, ejemplo resuelto, práctica, apoyo, profundización y evaluación |
| Revisada | control disciplinar, pedagógico, documental, accesible y de derechos |
| Publicada | Markdown y HTML válidos, navegables y comprobados en Pages |

Los conteos públicos muestran estos estados por separado. Una clase puede estar desarrollada y publicada sin estar revisada. **Desarrollo interno completo** significa que no quedan secuencias ni borradores pendientes; **revisada** exige evidencia humana competente. La documentación no debe usar “completa” sin indicar cuál de esos estados describe.

## Contrato mínimo por clase

Cada clase debe tener identificador, nivel, asignatura, OA, posición, propósito, meta para estudiantes, explicación disciplinar, vocabulario, conocimientos previos, error previsible, materiales, inicio, modelado, práctica guiada e individual, apoyo, profundización, cierre, evidencia, criterio de éxito, decisión posterior, accesibilidad y fuentes. Además, toda clase desarrollada publica cinco componentes utilizables sin completar una plantilla:

1. un insumo concreto reproducible o una especificación segura para prepararlo;
2. una consigna exacta para estudiantes;
3. una referencia de respuesta que permita modelar y corregir sin imponer una única forma;
4. una pauta de cuatro niveles con descriptores observables;
5. una distribución explícita de 45 minutos que conserva modelado, práctica y evidencia individual.

## Criterios de una clase desarrollada

### Especificidad disciplinar

- Nombra el contenido real del OA.
- Explica una decisión, relación o procedimiento propio de la disciplina.
- Incluye un ejemplo y un error plausible.
- Define un producto o desempeño reconocible.
- Evita párrafos intercambiables entre asignaturas.

### Coherencia pedagógica

- El inicio aporta información sobre conocimientos previos.
- El modelado hace visible el razonamiento, no solo el resultado.
- La práctica guiada prepara el desempeño individual.
- El ticket recoge evidencia vinculada a los criterios.
- La decisión posterior depende de lo observado.

### Acceso y desafío

- El apoyo cambia la vía de acceso sin sustituir el OA.
- Las formas de respuesta son pertinentes a la acción cognitiva.
- La profundización exige explicar, comparar, crear, mejorar o transferir.
- La versión de 45 minutos conserva el núcleo.
- La seguridad y el cuidado aparecen cuando la actividad lo exige.

### Viabilidad

- Los materiales pueden prepararse en un contexto escolar real.
- Existe alternativa cuando la conectividad no es esencial al OA.
- La organización permite participación amplia.
- Las transiciones no consumen la mayor parte del bloque.
- La evidencia puede recogerse de cada estudiante.

## Criterios de revisión humana

Una revisión completa cubre:

| Dimensión | Evidencia esperada |
|---|---|
| Disciplinar | conceptos, ejemplos, procedimientos y vocabulario contrastados |
| Pedagógica | progresión, carga, práctica y evaluación revisadas |
| Accesibilidad | apoyos y vías de respuesta analizados sin reducir el OA |
| Cultural | contexto, lenguaje y representaciones sin estereotipos |
| Documental | fuente, enlaces y distinción entre oficial y editorial |
| Derechos | materiales, privacidad y atribución comprobados |

El [protocolo de revisión](docs/REVISION_HUMANA.md) define responsables, severidad, registro y condición para cambiar el estado.

## Señales de rechazo

Una clase no cumple el estándar si:

- usa una actividad genérica que no permite reconocer la asignatura;
- promete aprendizaje sin evidencia observable;
- entrega todas las respuestas durante el apoyo;
- llama profundización a más ejercicios idénticos;
- confunde participación, conducta o velocidad con dominio;
- exige exposición de experiencias sensibles;
- inventa una fuente, obligatoriedad o revisión;
- depende de un recurso externo sin alternativa ni condiciones de uso;
- contiene material protegido o datos personales sin autorización.

## Comprobación automática

Los validadores revisan estructura, campos, conteos, estados, archivos, anclas y documentos esenciales. También exigen:

- separación verificable entre 16.415 clases desarrolladas, 4.156 experiencias integradas y 0 propuestas pendientes;
- índices completos de 1° a 8° básico;
- 149 guías de asignatura: 92 para los ocho niveles básicos completos, once para 1° medio, once para 2° medio, dieciocho para 3° medio y diecisiete para 4° medio;
- paridad documental: ningún índice o guía de un nivel completo puede tener menor profundidad estructural que su equivalente;
- syllabus, rúbrica, FAQ, guía para familias y protocolo de revisión;
- portada documental HTML;
- ausencia de contenido heredado ajeno al curso;
- presencia de los cinco componentes de uso de aula en cada una de las 16.415 clases desarrolladas;
- ausencia de criterios de relleno, códigos usados como falsa diferenciación y defectos de puntuación conocidos.
- referencias de habilidad, OA, prerrequisito, error, intervención e ítem válidas dentro del sistema longitudinal;
- fuente, versión, limitaciones y tipo de alineamiento explícitos para cada marco externo;
- separación verificable entre observación, patrón, hipótesis, diagnóstico pedagógico, intervención y reevaluación;
- rechazo de datos personales y de porcentajes o estados de dominio sin evidencia diversa y decisión profesional explícita.

La automatización detecta ausencia y deriva; no certifica verdad disciplinar ni pertinencia humana.

## Cuaderno del estudiante

La planificación docente no basta: una clase sólo está desarrollada para quien aprende cuando publica un **cuaderno del estudiante** con:

1. qué aprenderé y para qué sirve, y qué debo saber antes;
2. explicación disciplinar suficiente y vocabulario;
3. ejemplos resueltos paso a paso y errores frecuentes con su corrección;
4. ejercicios de recuperación, comprensión, aplicación, razonamiento y desafío, con todos sus datos escritos, y una situación auténtica;
5. autoevaluación y solucionario razonado;
6. una actividad abierta con ejemplo de respuesta, criterios, evidencias aceptables, errores frecuentes y retroalimentación.

Reglas de autoría:

- El cuaderno es la única fuente de verdad del insumo, la consigna y la referencia de respuesta de su clase; ningún generador por palabras clave puede reemplazarlos.
- Se prohíbe delegar en el lector la invención de los casos («prepara tres casos»).
- Una plantilla determinista sólo se admite si es válida para el contenido del OA; el validador limita la dominancia de una misma plantilla y rechaza enunciados idénticos entre clases.
- Las respuestas aritméticas se recalculan automáticamente con `scripts/validate_student_lessons.py`.
- La validación automática y la revisión profesional se registran por separado: ningún cuaderno se declara revisado sin evidencia humana.

## Protocolo por nivel

Cada nivel se publica en `main` sólo después de este recorrido, y se registra en el changelog:

1. **Insumo oficial.** Cada cuaderno se escribe a partir del texto oficial del OA, su fuente enlazada y los títulos de las clases planificadas, no de plantillas.
2. **Validación automática.** `validate_student_lessons.py` (estructura, mínimos, aritmética, repeticiones) y `audit_content.py` (línea base de repetición).
3. **Análisis de alineación.** `audit_alignment.py` contrasta cada cuaderno con el OA y el título, mide la legibilidad y deja un índice de lectura prioritaria en `docs/ANALISIS_ALINEACION.md`.
4. **Lectura humana de las marcadas.** Se leen las clases marcadas, se corrigen los desajustes y se anota en el mismo documento qué se leyó y con qué resultado.
5. **Revisión profesional.** Los contenidos sensibles o de datos (salud, historia, artistas, pueblos originarios, idiomas) se listan en `docs/REVISION_PENDIENTE_CUADERNOS.md`. Ningún cuaderno se declara revisado sin evidencia humana.
6. **Publicación.** Documentación, estados y cobertura sincronizados; pruebas, enlaces, PDF y workflows en verde.

<!-- REL:calidad -->
## Religión: reglas adicionales

Redacción propia sin traducciones bíblicas; toda creencia atribuida a su tradición; sin proselitismo ni juicios sobre otras creencias; sin textos sagrados reproducidos; sin pedir declarar la fe ni datos de la familia; ejercicios cerrados sobre el relato o la enseñanza; actividades abiertas válidas para quien no cree o cree distinto; Religión declarada optativa y sin aprobación ni revisión de la autoridad religiosa.

<!-- /REL:calidad -->

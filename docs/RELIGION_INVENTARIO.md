# Religión · inventario y lógica de la Fase D

[⬅️ Documentación](README.md) · [Índice de Religión](religion/README.md) · [Avance de las asignaturas nuevas](AVANCE_ASIGNATURAS_NUEVAS.md)

Fecha de lectura de las fuentes: 2026-12-01.

> **Importante.** La asignatura de Religión es **optativa** (Decreto 924 de 1983 del Ministerio de Educación) y se imparte con programas aprobados por el Ministerio a propuesta de cada autoridad religiosa. El material de este repositorio **no está aprobado ni revisado por ninguna autoridad religiosa ni por una persona**; esa revisión se requiere antes de usarlo en el aula.

## 1. Fuentes

| Credo | Documento | Autoridad | Cobertura del documento | Enlace |
|---|---|---|---|---|
| Católico | Asignatura Religión Católica: Bases Curriculares y Programa de Estudio (2020) | Área de Educación de la Conferencia Episcopal de Chile | 12 cursos (1.º básico a 4.º medio), 70 OA (5 en 1.º y en 2.º básico; 6 en cada uno de los otros diez), 4 unidades por curso, 38 semanas y 8 objetivos actitudinales (OAA) | [PDF en iglesia.cl](https://www.iglesia.cl/documentos_sac/19062020_614pm_5eed38bfd5224.pdf) |
| Evangélico | Programa de Religión Evangélica, Enseñanza Básica (diciembre de 2017; declara el Decreto Exento N.º 1655 de 2017) | CONAEV e Iglesia para la Doctrina Cristiana | 1.º a 8.º básico; unidades 0 a 5 con objetivos propios y una lista oficial de temas de clases por unidad | [PDF en conaevbiobio.cl](https://conaevbiobio.cl/wp-content/uploads/2020/03/Programa-de-ense%C3%B1anza-b%C3%A1sica.pdf) |

**Advertencia de procedencia.** Los dos PDF están publicados en sitios de las instituciones religiosas, no en un sitio del Ministerio de Educación. El proyecto no verificó en una fuente oficial del Estado los decretos que los aprueban, ni que sean las versiones vigentes. Pueden cambiar o dejar de estar disponibles.

**Pendientes declarados.** Fuentes secundarias mencionan otros programas aprobados (judío; ortodoxo, DE 145 de 1988; adventista, entre otros), pero no se obtuvo su texto: no se publica nada de ellos y no se inventa su contenido. Tampoco hay programa evangélico de Enseñanza Media entre las fuentes obtenidas.

## 2. Lógica pedagógica

- **Católica.** Cada OA se trabaja en 6 clases: (1) experiencia y preguntas de partida; (2) lo que dice la fuente (relato o enseñanza, citada por referencia); (3) comprensión y vocabulario; (4) ejemplo aplicado a la vida de la edad; (5) diálogo y reflexión respetando a quien no comparte la creencia; (6) cierre y autoevaluación. Cada unidad indica los OAA que la acompañan según el programa. Las etapas son organización pedagógica del proyecto.
- **Evangélica.** La dosificación la fija el programa: **una clase por tema oficial**, ligada a los objetivos de su unidad. Las líneas «Evaluación de la Unidad» no se cuentan como clases.
- **Cada clase** tiene plan docente y cuaderno del estudiante con las reglas vigentes del repositorio: al menos 12 ejercicios cerrados en cinco tramos (3/3/3/2/2), al menos 2 ejemplos resueltos, solucionario razonado y actividad abierta con rúbrica. Autor y lector independiente (instancias de IA distintas) por asignatura.

## 3. Reglas de contenido

1. Redacción original: no se copian textos largos de los programas ni traducciones bíblicas; se citan libro, capítulo y versículo y el relato se cuenta con palabras propias.
2. Se cita el código del objetivo, no su texto oficial: la ficha muestra una paráfrasis del proyecto.
3. Toda creencia se atribuye («según el programa católico/evangélico», «en esta tradición se enseña»); nunca se presenta como hecho comprobado.
4. Sin proselitismo, sin comparar ni juzgar otras creencias, sin pedir declarar la fe ni datos de la familia.
5. Los ejercicios cerrados evalúan lo que cuenta el relato o enseña la tradición, nunca la creencia personal.
6. Las actividades abiertas aceptan a quien no cree o cree distinto.

## 4. Arquitectura: cursos propios, no dentro de los niveles comunes

| Decisión | Detalle |
|---|---|
| Cursos | `religion-1-basico` a `religion-8-basico` y `religion-1-medio` a `religion-4-medio` (orden 21 a 32). Un curso solo aparece cuando tiene contenido. |
| Asignaturas | `religion-catolica` y `religion-evangelica` |
| Códigos | `REL-<CAT\|EVA>-<1B…8B, 1M…4M>-OAR-nn`. En la católica `nn` es el número de OA del programa; en la evangélica es el número de unidad (0 a 5), porque el programa dosifica por unidad y tema. |
| Cobertura | `religion-optativa` |
| Fuente | [`sources/religion-programas.json`](../sources/religion-programas.json), separada del snapshot de Currículum Nacional |
| Carpetas | `curriculum/religion-<nivel>/<asignatura>/` y guías en `docs/religion/` |

**Por qué cursos propios.** Religión es optativa, tiene varios credos excluyentes entre sí y su fuente no es Currículum Nacional. Dentro de los niveles comunes habría cambiado sus cifras (por ejemplo, las clases de 1.º básico), sumado dos asignaturas que ningún estudiante cursa a la vez, mezclado derechos de autor distintos en el mismo snapshot y arrastrado la materia a las guías y PDF por nivel. Como cursos propios:

- las cifras de los niveles comunes **no cambian**; solo crecen los totales del catálogo, y se declara en el [CHANGELOG](../CHANGELOG.md);
- no entra en los PDF por nivel ni en el plan de desarrollo del currículo común;
- **sí aparece en el catálogo** (`curriculum/catalog.json`) y en el portal; cualquier exportación de datos puede excluirla con un solo filtro (`coverage != "religion-optativa"` o `course_order < 21`) y no está obligada a incluirla.

## 5. 1.º básico: cifras confirmadas contando en los textos

| Asignatura | Unidades del programa | Objetivos en el catálogo | Clases | Semanas que declara el programa |
|---|---:|---:|---:|---:|
| Religión Católica | 4 | 5 OA | 30 | 38 |
| Religión Evangélica | 6 (unidades 0 a 5) | 6 (una por unidad; 38 objetivos de unidad) | 39 | 40 |
| **Total** | | **11** | **69** | |

- La estimación previa era de 68 clases (38 evangélicas). El conteo de temas oficiales por unidad da 5 + 7 + 3 + 9 + 8 + 7 = **39**.
- En el programa católico, los OA 1, 3 y 4 aparecen en dos unidades; cada OA se publica una vez, con sus 6 clases, y la ficha indica todas sus unidades.
- Las semanas por unidad evangélica son 3, 8, 3, 10, 8 y 8; el número de clases lo da la lista de temas, no las semanas.

### Referencias del programa evangélico que se ajustaron

El PDF evangélico trae algunas citas con errores evidentes o que no corresponden al tema. Se usó la referencia que sí lo sostiene y cada caso queda anotado en la [guía](religion/1-basico-religion-evangelica.md): Santa Cena, arresto, resurrección, cristianismo hoy (no se usa Marcos 16:17-18 por la edad), responsabilidad ante la creación («Salmo1:15:16»), situación histórica (Mateo 19:23), milagros («Lucas 1:29-31»), juicio de Jesús, Hechos 4:14 y Juan 5:30 y 47. Una autoridad evangélica debe confirmarlas.

## 6. Plan de la fase

| Nivel | Religión Católica | Religión Evangélica | Total | Estado |
|---|---:|---:|---:|---|
| 1.º básico | 30 | 39 | 69 | publicado |
| 2.º básico | 30 | ≈35 | ≈65 | pendiente |
| 3.º básico | 36 | ≈35 | ≈71 | pendiente |
| 4.º básico | 36 | ≈28 | ≈64 | pendiente |
| 5.º básico | 36 | ≈39 | ≈75 | pendiente |
| 6.º básico | 36 | ≈34 | ≈70 | pendiente |
| 7.º básico | 36 | ≈36 | ≈72 | pendiente |
| 8.º básico | 36 | ≈34 | ≈70 | pendiente |
| 1.º a 4.º medio | 36 cada uno | sin programa obtenido | 144 | pendiente |
| **Total estimado** | **420** | **≈280** | **≈700** | 69 publicadas |

Las cifras evangélicas de 2.º a 8.º básico son estimaciones y se confirman contando temas en la sesión de cada nivel.

## 7. Cómo agregar un nivel

1. Leer las páginas del nivel en los programas y escribir la dosificación en `sources/religion-programas.json` (entrada `cursos["<n>-basico"]`; el generador del dato de 1.º básico se conserva como modelo fuera del repositorio).
2. Generar las fichas, escribir los cuadernos `scripts/student_content_rel*.py` (autor) y hacer la lectura independiente.
3. Comprobar con `scripts/check_student_module.py`, actualizar guías y cifras, correr validadores y pruebas y publicar.

La estructura (cursos, códigos, validadores, generador, portal, sitemap, guías y pruebas) ya admite los doce niveles: un nivel nuevo solo agrega datos y contenido.

## 8. Límites

- Escrito y leído por IA; sin revisión humana ni de autoridad religiosa.
- Los PDF se leyeron como texto extraído; no se revisaron imágenes ni anexos gráficos.
- Sin audio, video ni materiales impresos propios; las sugerencias de actividades y evaluaciones de los programas no se reproducen.
- El bloque de 90 minutos del proyecto es una organización propia y puede partirse o acortarse.

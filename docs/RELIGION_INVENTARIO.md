# Religión · inventario y lógica de la Fase D

[⬅️ Documentación](README.md) · [Índice de Religión](religion/README.md) · [Avance de las asignaturas nuevas](AVANCE_ASIGNATURAS_NUEVAS.md)

Fecha de lectura de las fuentes: 2026-12-01.

> **Importante.** La asignatura de Religión es **optativa** (Decreto 924 de 1983 del Ministerio de Educación) y se imparte con programas aprobados por el Ministerio a propuesta de cada autoridad religiosa. El material de este repositorio **no está aprobado ni revisado por ninguna autoridad religiosa ni por una persona**; esa revisión se requiere antes de usarlo en el aula.

## 1. Fuentes

| Credo | Documento | Autoridad | Cobertura del documento | Enlace |
|---|---|---|---|---|
| Católico | Asignatura Religión Católica: Bases Curriculares y Programa de Estudio (2020) | Área de Educación de la Conferencia Episcopal de Chile | 12 cursos (1.º básico a 4.º medio), 70 OA (5 en 1.º y en 2.º básico; 6 en cada uno de los otros diez), 4 unidades por curso, 38 semanas y 8 objetivos actitudinales (OAA) | [PDF en iglesia.cl](https://www.iglesia.cl/documentos_sac/19062020_614pm_5eed38bfd5224.pdf) |
| Evangélico | Programa de Religión Evangélica, Enseñanza Básica (diciembre de 2017; declara el Decreto Exento N.º 1655 de 2017) | CONAEV e Iglesia para la Doctrina Cristiana | 1.º a 8.º básico; unidades 0 a 5 con objetivos propios y una lista oficial de temas de clases por unidad | [PDF en conaevbiobio.cl](https://conaevbiobio.cl/wp-content/uploads/2020/03/Programa-de-ense%C3%B1anza-b%C3%A1sica.pdf) |
| Evangélico (media) | Programa de Religión Evangélica, Enseñanza Básica y Media, edición 2020 (declara el Decreto Exento N.º 372 de 2020) | CONAEV e Iglesia para la Doctrina Cristiana | 1.º a 4.º medio; 17 unidades con objetivos propios y una lista de temas de clases por unidad. Consultado el 2026-12-01 | [PDF en conaevbiobio.cl](https://conaevbiobio.cl/wp-content/uploads/2025/06/Programa-Religion-Evangelica-2020.pdf) |
| Ortodoxo | Decreto Exento N.º 145 de 1988, Programas de Estudio de Religión Ortodoxa para la Educación General Básica (Diario Oficial, 10-09-1988) | Ministerio de Educación Pública (el decreto no nombra a la institución religiosa que lo elaboró) | 1.º a 8.º básico; solo objetivos generales y específicos por año, sin unidades, horas ni pasajes bíblicos | [Texto en LeyChile (BCN)](https://www.bcn.cl/leychile/navegar?idNorma=130833) |

**Advertencia de procedencia.** Los dos PDF están publicados en sitios de las instituciones religiosas, no en un sitio del Ministerio de Educación. El proyecto no verificó en una fuente oficial del Estado los decretos que los aprueban, ni que sean las versiones vigentes. Pueden cambiar o dejar de estar disponibles.

**Pendientes declarados.** Fuentes secundarias mencionan otros programas aprobados (judío, adventista, entre otros), pero no se obtuvo su texto (el ortodoxo sí se obtuvo: ver la sección 9): no se publica nada de ellos y no se inventa su contenido. El programa evangélico de Enseñanza Media se obtuvo después (edición 2020) y se incorporó en la sección 5 decies.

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

## 5 bis. 2.º básico: cifras confirmadas contando en los textos

| Asignatura | Unidades del programa | Objetivos en el catálogo | Clases | Semanas que declara el programa |
|---|---:|---:|---:|---:|
| Religión Católica | 4 | 5 OA | 30 | 38 |
| Religión Evangélica | 5 (unidades 0 a 4) | 5 (una por unidad; 38 objetivos de unidad) | 38 | 38 (suma de sus unidades) |
| **Total** | | **10** | **68** | |

- La estimación previa era de unas 65 clases (unas 35 evangélicas). El conteo de temas oficiales por unidad da 3 + 6 + 9 + 10 + 10 = **38**.
- En el programa católico, el OA 3 aparece en las unidades 1 y 3, y el OA 4 en las unidades 2, 3 y 4; cada OA se publica una vez, con sus 6 clases.
- Las semanas por unidad evangélica son 3, 5, 10, 10 y 10.

### Referencias y datos de 2.º básico que se ajustaron

Cada caso queda anotado en la [guía evangélica](religion/2-basico-religion-evangelica.md) y requiere confirmación de la autoridad religiosa:

- La unidad 3 llama «primo» a Lot; Génesis 11:27 y 12:5 lo presentan como sobrino de Abram, y así se escribe.
- «Dios cubre al ser humano con su provisión» no trae referencia: se usan Génesis 3:21 y 4:15.
- Génesis 19 se usa solo en los versículos 15 a 17 y 29, por la edad; la «pureza» se atribuye al programa y se trabaja como corazón limpio.
- Génesis 14:17ss se acota a 14:17-20; el cambio de nombre de Sara está en 17:15-16, fuera del rango citado (17:1-14).
- Hebreos 11:1-10 se amplía al versículo 11 para incluir el ejemplo de Sara, porque el programa pide hombres y mujeres.
- El programa llama joven a Abel; el relato no indica su edad.
- Los relatos sensibles (Caín y Abel, el diluvio, la cruz, Génesis 16 y 22) se cuentan sin detalles y requieren revisión de especialista antes del aula.

## 5 ter. 3.º básico: cifras confirmadas contando en los textos

| Asignatura | Unidades del programa | Objetivos en el catálogo | Clases | Semanas que declara el programa |
|---|---:|---:|---:|---:|
| Religión Católica | 4 | 6 OA | 36 | 38 |
| Religión Evangélica | 5 (unidades 0 a 4) | 5 (una por unidad; 39 objetivos de unidad) | 38 | 40 (suma de sus unidades) |
| **Total** | | **11** | **74** | |

- La estimación previa era de unas 71 clases (unas 35 evangélicas). El conteo de temas oficiales por unidad da 3 + 5 + 11 + 7 + 12 = **38**.
- En el programa católico, los OA 3 y 5 aparecen en dos unidades; cada OA se publica una vez, con sus 6 clases.
- El programa evangélico trae citas que no existen o que no corresponden («Lucas 29:46», «Éxodo 20:27», Éxodo 15:22-28, Lucas 22:1-9 para la cena, Hechos 5:31 para el Espíritu). Se usó la referencia que sostiene cada tema y queda anotada en la [guía evangélica](religion/3-basico-religion-evangelica.md).
- La historia de José omite todo contenido sexual y requiere lectura previa de la persona adulta.

## 5 quater. 4.º básico: cifras confirmadas contando en los textos

| Asignatura | Unidades del programa | Objetivos en el catálogo | Clases | Semanas que declara el programa |
|---|---:|---:|---:|---:|
| Religión Católica | 4 | 6 OA | 36 | 38 |
| Religión Evangélica | 5 (unidades 0 a 4) | 5 (una por unidad; 34 objetivos de unidad) | 31 | 36 (suma de sus unidades) |
| **Total** | | **11** | **67** | |

- La estimación previa era de unas 64 clases (unas 28 evangélicas). El conteo de temas oficiales por unidad da 3 + 8 + 7 + 6 + 7 = **31**.
- En el programa católico, los OA 2 y 4 aparecen en dos unidades; cada OA se publica una vez, con sus 6 clases.
- Referencias ajustadas en la evangélica: «Juan 2:5» se lee como 1 Juan 2:5, «2 Pedro 1:14» como 2 Pedro 1:4 y la victoria de Gedeón está en Jueces 7, no en Jueces 6. El programa atribuye a David salmos que la Biblia presenta de otra autoría. Cada caso queda anotado en la [guía evangélica](religion/4-basico-religion-evangelica.md).
- Los relatos de Josué, Jueces y David se cuentan sin combates, muertes ni contenido íntimo.

## 5 quinquies. 5.º básico: cifras confirmadas contando en los textos

| Asignatura | Unidades del programa | Objetivos en el catálogo | Clases | Semanas que declara el programa |
|---|---:|---:|---:|---:|
| Religión Católica | 4 | 6 OA | 36 | 38 |
| Religión Evangélica | 6 (unidades 0 a 5) | 6 (una por unidad; 40 objetivos de unidad) | 39 | 40 (suma de sus unidades) |
| **Total** | | **12** | **75** | |

- El conteo de temas oficiales por unidad da 4 + 5 + 8 + 8 + 7 + 7 = **39**, igual a la estimación previa.
- En el programa católico, los OA 2 y 5 aparecen en dos unidades; cada OA se publica una vez, con sus 6 clases.

### Referencias y datos de 5.º básico que se ajustaron

Cada caso queda anotado en la [guía evangélica](religion/5-basico-religion-evangelica.md) y requiere confirmación de la autoridad religiosa:

- El tema «Jerusalén es cautiva de Asiria (2 Reyes 17:5-12)» no corresponde: ese pasaje trata de Samaria. La clase se titula sobre la caída de Jerusalén ante Babilonia (2 Reyes 24-25).
- Las lecturas cristianas de los profetas se atribuyen a la tradición y se señala que el pueblo judío lee esos textos de otra manera.
- Los relatos sensibles (violencia, sitios, muertes, matrimonios) se omiten o se mencionan sin detalles.

## 5 sexies. 6.º básico: cifras confirmadas contando en los textos

| Asignatura | Unidades del programa | Objetivos en el catálogo | Clases | Semanas que declara el programa |
|---|---:|---:|---:|---:|
| Religión Católica | 4 | 6 OA | 36 | 38 |
| Religión Evangélica | 5 (unidades 0 a 4) | 5 (una por unidad; 34 objetivos de unidad) | 34 | 34 (suma de sus unidades) |
| **Total** | | **11** | **70** | |

- El conteo de temas oficiales por unidad da 4 + 4 + 4 + 11 + 11 = **34**, igual a la estimación previa.
- En el programa católico, los OA 3 y 5 aparecen en dos unidades; cada OA se publica una vez, con sus 6 clases.

### Referencias y datos de 6.º básico que se ajustaron

Cada caso queda anotado en la [guía evangélica](religion/6-basico-religion-evangelica.md) y requiere confirmación de la autoridad religiosa:

- Citas con errata o que no sostienen su tema: «Marcos 11-10», «Romano 1:4», «4.12» y «Lucas 5-7»; Isaías 63:1-2 se reemplaza por Isaías 61:1-2 y Colosenses 1:20 se amplía a 1:19-20.
- No se usa Marcos 16:17-18 por la edad, ni se reproduce el folleto de una organización que el programa sugiere.
- Un dato usa una fuente externa (Tácito, *Anales* 15.44) y requiere revisión de especialista.

## 5 septies. 7.º básico: cifras confirmadas contando en los textos

| Asignatura | Unidades del programa | Objetivos en el catálogo | Clases | Semanas que declara el programa |
|---|---:|---:|---:|---:|
| Religión Católica | 4 | 6 OA | 36 | 38 |
| Religión Evangélica | 5 (unidades 0 a 4) | 5 (una por unidad; 38 objetivos de unidad) | 36 | 38 (suma de sus unidades) |
| **Total** | | **11** | **72** | |

- El conteo de temas oficiales por unidad da 4 + 8 + 9 + 11 + 4 = **36**, igual a la estimación previa.
- En el programa católico, los OA 2 y 5 aparecen en dos unidades; cada OA se publica una vez, con sus 6 clases.
- El programa católico numera dos veces una actitud «OAA 6» con redacciones distintas; se usa la numeración común a los niveles.

### Referencias y dosificación de 7.º básico que se ajustaron

Cada caso queda anotado en la [guía evangélica](religion/7-basico-religion-evangelica.md) y requiere confirmación de la autoridad religiosa:

- El tercer viaje de Pablo no tiene número propio en el programa y va junto con el segundo.
- Se ajustaron referencias de Juan 3, Hechos 8, 1 Corintios 5 y 11, Hechos 12, Apocalipsis 2 y Efesios 5.
- Datos históricos de Tácito y Josefo sin cotejar con los textos; afectividad, sexualidad y autocuidado requieren especialista.

## 5 octies. 8.º básico: cifras confirmadas contando en los textos

| Asignatura | Unidades del programa | Objetivos en el catálogo | Clases | Semanas que declara el programa |
|---|---:|---:|---:|---:|
| Religión Católica | 4 | 6 OA | 36 | 38 |
| Religión Evangélica | 6 (unidades 0 a 5) | 6 (una por unidad; 38 objetivos de unidad) | 35 | 37 (suma de sus unidades) |
| **Total** | | **12** | **71** | |

- La estimación previa era de unas 70 clases (unas 34 evangélicas). El conteo de temas oficiales por unidad da 4 + 5 + 4 + 11 + 5 + 6 = **35**; los temas «Introducción» cuentan.
- En el programa católico, los OA 3 y 5 aparecen en dos unidades; cada OA se publica una vez, con sus 6 clases.

### Referencias de 8.º básico que se ajustaron

Cada caso queda anotado en la [guía evangélica](religion/8-basico-religion-evangelica.md) y requiere confirmación de la autoridad religiosa:

- Citas con errata o que no sostienen su tema: Isaías 45:18, Lucas 2:13-17, Joel 2:18 (se usa 2:28), «Juan 2:15-17» (1 Juan 2:15-17), «Mateos 9:13», 2 Samuel 11:2 (se usa 2 Samuel 12) y Marcos 16:15-19 (solo el versículo 15).
- Pueblos originarios, comparación entre religiones, evolución y cuerpo humano, sacramentos, dones, Trinidad y profecías requieren especialista o autoridad religiosa.

## 5 nonies. Enseñanza Media: cifras confirmadas contando en los textos

| Nivel | Unidades del programa | Objetivos en el catálogo | Clases | Semanas que declara el programa |
|---|---:|---:|---:|---:|
| 1.º medio | 4 | 6 OA | 36 | 38 |
| 2.º medio | 4 | 6 OA | 36 | 38 |
| 3.º medio | 4 | 6 OA | 36 | 38 |
| 4.º medio | 4 | 6 OA | 36 | 38 |
| **Total** | | **24** | **144** | |

- En esta tabla solo cuenta la Religión Católica; las demás asignaturas de media tienen sus propias secciones (5 decies y 9 bis).
- El plan docente de media trabaja con fuentes, argumentos y diálogo; el de básica no cambió.
- Ajustes: en 1.º medio (OA 3, clase 4) se cuenta además la pregunta de Lucas 10:25-29, fuera del rango citado; en 2.º medio se agregó Lumen gentium 28 (OA 4, clase 3); en 3.º medio se corrigió la idea de OA 2, clase 6 (Compendio 582), y las formulaciones sobre la Trinidad se declaran como lectura posterior; en 4.º medio (OA 6, clase 2) lo referido a Urías se atribuye a 2 Samuel 11.
- Biblia, documentos de la Iglesia y textos civiles o filosóficos citados se contrastaron de memoria, sin los textos fuente. Las fichas sobre judaísmo, islam, budismo y pueblos originarios requieren especialista o la comunidad.

## 5 decies. Religión Evangélica de Enseñanza Media

Fuente: edición 2020 del programa de CONAEV (ver sección 1). El PDF se extrae en columnas, así que el orden de los temas de cada fila se reconstruyó con criterio. Se trabaja una clase por tema de la columna «Temas de clases»; los contenidos sin tema propio se integran en la clase de su fila y quedan anotados en la ficha.

| Nivel | Unidades | Clases | Semanas que declara el programa |
|---|---:|---:|---:|
| 1.º medio | 3 (5 + 11 + 11 temas) | 27 | 28 |
| 2.º medio | 5 (5 + 5 + 10 + 6 + 5 temas) | 31 | 30 |
| 3.º medio | 4 (5 + 4 + 10 + 10 temas) | 29 | 30 |
| 4.º medio | 5 (10 + 6 + 4 + 5 + 5 temas) | 30 | 30 |
| **Total** | **17** | **117** | |

- Códigos `REL-EVA-<n>M-OAR-<unidad>` con el número oficial de la unidad (1 a 5). El documento de origen de media es propio (`programas_media` en la fuente).
- El plan docente de media trabaja con fuentes, argumentos y diálogo; se agregó la variante para las clases evangélicas de media.
- El programa trae citas con errores o que no corresponden al tema; se usó la referencia que sostiene cada tema y cada caso queda anotado en la ficha de la clase y en la guía evangélica de su nivel. Ejemplos: Marcos 16:15-16 no se usa; Efesios 1:17 pasó a 1:20-23; Mateo 28:18-21 a 28:18-20; «Éxodo 28» se leyó como Ezequiel 28; Romanos 8:28-29 no se usa para el matrimonio.
- Temas delicados atribuidos al programa y sin proselitismo: familia, matrimonio y noviazgo (1.º medio), política y economía (2.º), historia de la Iglesia y la Reforma (3.º) y apologética (4.º). Ninguna clase juzga a otras confesiones, religiones ni a quien no cree.
- Biblia, datos históricos y científicos se contrastaron de memoria, sin los textos fuente. Requieren autoridad evangélica y, en historia, ciencia, familia y sexualidad, especialistas. Cada nivel pasó por un autor y un lector independiente (ambos modelos de IA); no hay revisión humana ni de la autoridad religiosa.

## 9 bis. Religión Bahá'í (Enseñanza Media): incorporada

Estado a 2026-12-01: **media (1.º a 4.º medio) incorporada** con una clase por contenido oficial; **básica no incorporada** (sin texto del programa).

- **Decreto verificado:** Decreto Exento 266, Ministerio de Educación Pública, promulgado el 23-09-1991 y publicado el 28-10-1991 («Aprueba programas de estudio de Religión Bahá'í para la Educación Media»). Firma el ministro Ricardo Lagos Escobar y transcribe el subsecretario Raúl Allard Neumann. LeyChile, idNorma 20837: https://www.bcn.cl/leychile/navegar?idNorma=20837 (versión única, vigente). Visto: Ley 18.956 y Decretos Supremos de Educación 2.039/1980 y 924/1983.
- **Qué contiene:** objetivos generales y específicos y contenidos por unidad de los cuatro cursos (3, 3, 4 y 5 unidades), sin horas, semanas ni clases. El artículo 2 dice que los programas deben adecuarse a los objetivos fundamentales y contenidos mínimos que fije el Ministerio. Texto extraído de la página de LeyChile (la exportación XML pide API-KEY y el PDF de LeyChile trae solo la portada): `C:\dev\_trabajo-cuadernos\religion\religion_bahai_decreto266_1991.txt`.
- **Autoridad religiosa:** el decreto no nombra a la entidad bahá'í que propuso el programa; el proyecto no la atribuye.
- **Básica:** un proyecto educativo escolar (fuente secundaria) cita un «Decreto Superior de Educación Exento 9, del 18/01/99» para el programa bahá'í de básica; un estudio académico dice que obtuvo una copia física del programa de básica de una persona entrevistada. No se encontró el decreto en LeyChile ni el texto del programa en curriculumnacional.cl, Mineduc, el estudio ni sitios de la comunidad; **no se reconstruye** y queda pendiente (se desbloquea con el decreto de 1999 y su PDF, o por Ley de Transparencia al Mineduc).
- **Dosificación (propia del proyecto, `sources/religion-programas.json`, credo `BAH`, código `REL-BAH-<nivel>-OAR-nn`, asignatura `religion-bahai`):** una clase por contenido oficial (o por pareja de contenidos muy cortos; los largos —los doce principios, las leyes, el estudio de documentos— se reparten en dos clases). 1.º medio: 3 unidades y 20 clases; 2.º medio: 3 unidades y 15 clases; 3.º medio: 4 unidades y 33 clases; 4.º medio: 5 unidades y 37 clases. Total: 15 unidades y 105 clases.
- **Reglas propias:** no se reproducen ni citan textos sagrados ni documentos de la comunidad; todo se atribuye («según la fe bahá'í»); las prácticas (oración, ayuno, matrimonio, entierro) se describen como lo que hacen las personas bahá'ís; los temas sensibles (castidad, matrimonio, muerte, sustancias, violencia) llevan límites de cuidado y datos de salud neutros.
- **Límites:** datos históricos y doctrinales escritos por IA, **sin revisión de una autoridad bahá'í ni humana**; la lista de los «doce principios» varía entre fuentes; las obras que el programa pide estudiar («La Promesa de la Paz Mundial», la declaración sobre la naturaleza, «Los Siete Valles», la Declaración de Sevilla) no se reproducen y las aporta el docente.

## 6. Plan de la fase

| Nivel | Católica | Evangélica | Ortodoxa | Bahá'í | Total | Estado |
|---|---:|---:|---:|---:|---:|---|
| 1.º básico | 30 | 39 | 4 | — | 73 | por publicar en la tanda de religiones nuevas |
| 2.º básico | 30 | 38 | 3 | — | 71 | por publicar en la tanda de religiones nuevas |
| 3.º básico | 36 | 38 | 4 | — | 78 | por publicar en la tanda de religiones nuevas |
| 4.º básico | 36 | 31 | 5 | — | 72 | por publicar en la tanda de religiones nuevas |
| 5.º básico | 36 | 39 | 5 | — | 80 | por publicar en la tanda de religiones nuevas |
| 6.º básico | 36 | 34 | 5 | — | 75 | por publicar en la tanda de religiones nuevas |
| 7.º básico | 36 | 36 | 6 | — | 78 | por publicar en la tanda de religiones nuevas |
| 8.º básico | 36 | 35 | 5 | — | 76 | por publicar en la tanda de religiones nuevas |
| 1.º medio | 36 | 27 | — | 20 | 83 | por publicar en la tanda de religiones nuevas |
| 2.º medio | 36 | 31 | — | 15 | 82 | por publicar en la tanda de religiones nuevas |
| 3.º medio | 36 | 29 | — | 33 | 98 | por publicar en la tanda de religiones nuevas |
| 4.º medio | 36 | 30 | — | 37 | 103 | por publicar en la tanda de religiones nuevas |
| **Total** | **420** | **407** | **37** | **105** | **969** | 710 publicadas; 259 por publicar |

Todas las cifras están contadas en los programas. La tanda de religiones nuevas agrega la Evangélica de Enseñanza Media (117), la Ortodoxa de básica (37) y la Bahá'í de media (105).

## 9 ter. Religiones con programa aprobado cuyo texto no se obtuvo

No se incorpora contenido de ninguna de las tres; reconstruirlo de memoria sería inventar un programa oficial. Las notas conservan lo que se probó y cómo retomarlo.

### Religión Adventista del Séptimo Día: intento de obtención (1 de diciembre de 2026)

**Resultado: no se obtuvo el texto del programa. No se incorpora ningún contenido adventista.**

- **Existencia.** El diario Emol (3 de junio de 2019) lista «Adventista del Séptimo Día» entre las 15 religiones con programa. Un contrato de servicios educacionales 2025 de un colegio adventista chileno afirma que el programa de Religión Adventista fue aprobado por «Decreto Exento N.º 191 del 8 de marzo de 2019», para 1.º a 8.º básico y 1.º a 4.º medio.
- **Decreto sin verificar.** Ese número y esa fecha provienen solo de un documento escolar. No se pudo confirmarlos en el Diario Oficial, en LeyChile (bcn.cl, la búsqueda devolvió error 401) ni en el listado de normativa de transparencia del Mineduc (solo muestra los decretos católico, evangélico y metodista). No se cita como verificado.
- **Dónde se buscó y qué se encontró.** Currículum Nacional (portal de Religión y páginas de 1.º a 6.º básico): solo el Decreto 924, sin programas por credo. Biblioteca Digital Mineduc: solo el programa católico y estudios generales. Transparencia Mineduc, normativas: sin entrada adventista. Sitios de educación adventista (educacionadventista.cl y .com, adventistas.cl): sin programa de Religión descargable. Informes escolares (PEI y reglamentos de colegios adventistas): citan decretos generales, sin el texto del programa.
- **Alcance.** No se sabe qué cursos cubre con certeza (el contrato dice 1.º básico a 4.º medio). Sin el texto no se puede dosificar ni escribir cuadernos: reconstruirlo de memoria sería inventar un programa oficial.
- **Para retomarlo.** Pedir el programa y el decreto a la Unidad de Currículum y Evaluación del Mineduc, o al departamento de educación de la Iglesia Adventista en Chile, o consultar el Diario Oficial (decretos exentos de 2019).

### Religión Judía: sin programa obtenible (2026-12-01)

Estado: **no incorporada**. No se encontró ni se pudo obtener el texto del programa oficial, y por regla del proyecto no se reconstruye contenido de memoria.

Lo que sí se verificó:

- El Decreto 924 (1983, Diario Oficial 07-01-1984) exige programas aprobados por el Mineduc a propuesta de la autoridad religiosa (art. 6).
- Un artículo del Observatorio de la Religión en la Escuela (ore.fundacion-sm.org) cita «una ordenanza de 2016» con los credos cuyos programas están aprobados, y entre ellos nombra la Judía. Es una cita de segunda mano; no entrega número de decreto ni niveles, y no se halló la ordenanza.

Lo que se probó y no dio el programa:

- LeyChile (bcn.cl), por la búsqueda del sitio y la API `obtxml`: las consultas «religion judia», «judio», «israelita» y «programas religion» devuelven decretos de otros credos (católico, ortodoxo D.E. 145/1988, anglicano D.E. 75/1985, presbiteriano, luterano, bahá'í) y la Res. Ex. 1.261/2002, que es un plan de estudio del Instituto Hebreo de Santiago (no un programa de religión). **No existe un decreto judío publicado en LeyChile.** Tampoco se halló en el listado de actos del Diario Oficial del Mineduc (transparencia.mineduc.cl, que sí lista el D.E. 1.546/2016 de la Iglesia Metodista).
- curriculumnacional.cl: la página de Religión solo remite al Decreto 924 y no aloja programas judíos.
- Artículos académicos (cuadernosjudaicos.uchile.cl, revistas.uft.cl): bloqueados por verificación anti-robots; no se intentó eludirla.
- Sin acceso verificado a la Biblioteca Digital Mineduc ni a sitios de la comunidad judía de Chile (búsquedas web sin resultados útiles).

**Número de decreto verificado: ninguno.** Para avanzar hace falta que alguien con acceso consulte a la Unidad de Currículum y Evaluación del Mineduc o a la Comunidad Judía de Chile y entregue el texto del programa y su decreto. Sin eso no se publican clases de Religión Judía.

### Religión Metodista: bloqueada (sin texto del programa)

Estado a 2026-12-01: **no se incorporó**, porque no se pudo obtener el texto del programa.

- **Decreto verificado:** Decreto Exento 1.546, de 1 de diciembre de 2016, Ministerio de Educación (Subsecretaría de Educación, firma la subsecretaria Valentina Quiroga Canahuate). Publicado el 16-12-2016 como extracto. LeyChile, idNorma 1098039: https://www.leychile.cl/N?i=1098039&f=2016-12-16 . El listado de transparencia del Mineduc lo repite con el mismo texto.
- **Qué dice el extracto (única fuente oficial hallada):** «se han aprobado programas de estudio para la Religión de la Iglesia Metodista de Chile, para la educación básica y media». No trae objetivos, unidades, niveles ni horas.
- **Lo que se probó y falló:**
  1. LeyChile: búsqueda por «metodista», «iglesia metodista» y «programas de estudio religión 2016». Solo aparece el extracto (1098039); no hay decreto con el texto del programa. La exportación XML (`obtxml`) ahora exige API-KEY.
  2. Transparencia Mineduc (listado normativo, copia guardada por la sesión judía): solo el mismo extracto con enlace a LeyChile.
  3. curriculumnacional.cl, sección Religión (1.º a 6.º básico) y el decreto 924: no listan programa metodista ni enlazan PDF de credos.
  4. Sitio de la Iglesia Metodista de Chile (metodistachile.cl): la búsqueda devuelve error 406; sin documento de programa.
  5. Búsquedas web generales (programa, pdf, Mineduc): solo proyectos educativos de colegios metodistas, ninguno con el programa.
- **Decisión:** no se inventa ni reconstruye contenido a partir de doctrina general; sin el programa no hay dosificación verificable. Se desbloquea si el Mineduc o la Iglesia Metodista de Chile entrega el PDF del programa (por ejemplo por Ley de Transparencia al Mineduc, pidiendo el expediente del decreto 1.546/2016).
- Copias de lo obtenido: `C:\dev\_trabajo-cuadernos\religion\metodista\` (extracto en `d1546.txt`).

## 7. Cómo agregar un nivel

1. Leer las páginas del nivel en los programas y escribir la dosificación en `sources/religion-programas.json` (entrada `cursos["<n>-basico"]` o `cursos["<n>-medio"]`; el generador del dato de 1.º básico se conserva como modelo fuera del repositorio).
2. Generar las fichas, escribir los cuadernos `scripts/student_content_rel*.py` (autor) y hacer la lectura independiente.
3. Comprobar con `scripts/check_student_module.py`, actualizar guías y cifras, correr validadores y pruebas y publicar.

La estructura (cursos, códigos, validadores, generador, portal, sitemap, guías y pruebas) ya admite los doce niveles: un nivel nuevo solo agrega datos y contenido.

## 8. Límites

- Escrito y leído por IA; sin revisión humana ni de autoridad religiosa.
- Los PDF se leyeron como texto extraído; no se revisaron imágenes ni anexos gráficos.
- Sin audio, video ni materiales impresos propios; las sugerencias de actividades y evaluaciones de los programas no se reproducen.
- El bloque de 90 minutos del proyecto es una organización propia y puede partirse o acortarse.

## 9. Religión Ortodoxa (credo ORT)

**Fuente verificada.** Decreto Exento N.º 145, del Ministerio de Educación Pública, dictado el 22 de agosto de 1988 y publicado el 10 de septiembre de 1988 (Diario Oficial 33169). Se obtuvo su texto completo desde LeyChile (BCN, idNorma 130833, XML oficial) y figura como no derogado. Aprueba los programas de Religión Ortodoxa de 1.º a 8.º año de Educación General Básica. El decreto no nombra a la institución religiosa que elaboró el programa.

**Qué trae y qué no.** Solo objetivos generales y específicos por año (35 objetivos específicos en total). No trae unidades, horas, actividades, evaluaciones ni pasajes bíblicos. No se obtuvo ningún programa ortodoxo de Enseñanza Media: no se publica nada para media.

**Dosificación (del proyecto).** Una clase por objetivo específico, un bloque por año (`REL-ORT-<n>B-OAR-01`). Dos objetivos se dividen en dos clases porque nombran dos temas distintos: 4.º (José y Moisés con los mandamientos) y 5.º (siete sacramentos). Resultado: 4, 3, 4, 5, 5, 5, 6 y 5 clases de 1.º a 8.º, **37 clases**. Títulos, ideas y referencias bíblicas son elección del proyecto, con redacción propia, y cada nota lo declara.

**Donde el decreto pide más que conocer.** Los objetivos hablan de «despertar el deseo de asistir», «difundir» o «motivar». Las clases solo enseñan a conocer, sin invitar a creer, asistir ni difundir.

**Límites.** Escrito y leído por IA; sin revisión humana ni de autoridad ortodoxa. Los pasajes y las definiciones simples los eligió el proyecto. Códigos: `REL-ORT-<1B..8B>-OAR-01`; asignatura `religion-ortodoxa`.

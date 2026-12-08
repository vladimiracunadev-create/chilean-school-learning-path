# Changelog

## 2026-12-08 · Actualización general de la documentación

- Corregido un error de conteo: el README y el estado editorial sumaban Religión y Francés dentro de EPJA («4.181 clases en 29 asignaturas»); EPJA tiene 2.352 clases en 24 asignaturas.
- El desglose de objetivos vuelve a sumar el total (4.280 oficiales del Mineduc, 153 de Religión y 120 módulos de Francés) y la tabla de cobertura incorpora las filas de Francés.
- Actualizados el cierre de EPJA, la Fase E y el resumen «Qué hay hoy» del README y del roadmap, con límites y pendientes.
## 2026-12-08 · Inglés 5.º y 6.º básico: 152 cuadernos del estudiante

- **152 clases** de Inglés de 5.º y 6.º básico (76 por nivel, OA 01 a 16) que estaban desarrolladas sin cuaderno del estudiante ahora lo tienen: textos en inglés originales con apoyo en español, ejemplos resueltos, ejercicios en cinco niveles y actividad abierta con rúbrica. Cada módulo pasó por un lector de IA distinto del autor.
- Nueva prueba `tests/test_doc_counters.py`: la integración continua falla si las insignias, el resumen «Qué hay hoy», `docs/COBERTURA.md` o la cifra de clases sin cuaderno no coinciden con el catálogo y los cuadernos.
- Límites: sin revisión humana ni de especialista; sin audio, video ni imágenes (la escucha la lee un adulto y los dibujos van descritos); la pronunciación se explica de forma aproximada.
## 2026-12-08 · Lengua Indígena 7.º y 8.º básico: cuadernos del estudiante

- **84 cuadernos** nuevos (41 de 7.º y 43 de 8.º), para los objetivos del sector (DS 280/2009), comunes a aymara, quechua, mapuzugun y rapa nui.
- Trabajan las habilidades de cada objetivo (situar la fuente, escuchar o leer, comparar, atribuir, escribir, investigar) con comunidades, personas y textos **inventados y rotulados**. No enseñan a hablar la lengua ni reproducen relatos, textos o prácticas reales: eso corresponde a la educadora o el educador tradicional y a la comunidad.
- Las pocas palabras en lengua originaria se copian por programa desde los diccionarios del repositorio (programas marcados como dominio público), con página.
- Cada módulo pasó por un lector de IA distinto del autor. Sin revisión de hablantes, de las comunidades ni de especialistas, y así lo declara cada cuaderno.

## 2026-11-23 · Fase C (EPJA): EPJA media nivel 2

- Se publica la modalidad de Educación de Personas Jóvenes y Adultas (cursos `epja-basica-n1`, `epja-basica-n2`, `epja-media-n1` y `epja-media-n2`, cobertura `formacion-epja`) con los objetivos de los [programas de estudio EPJA](https://www.curriculumnacional.cl/Curriculum/Bases_Curriculares/epja): cada actividad de desempeño es un objetivo y sus clases son las horas pedagógicas del programa. Catálogo: 21.483 registros (17.327 clases y 4.156 integradas) y 4.553 OA. Total EPJA publicado: 4.181 clases en 29 asignaturas; cuaderno del estudiante escrito en 4.181 de 4.181 (el resto figura como pendiente). Tono de persona adulta o joven, guía propia por asignatura y navegación entre objetivos.
- Límites: escrito y leído por IA, sin revisión profesional humana; no se contrastó con el Currículum Nacional más allá del sitio oficial; los módulos electivos de proyecto o problemas no suman clases; el bloque de clase de 90 minutos se puede partir o acortar. Detalle en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md) y en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-12-08 · EPJA: Educación Media Nivel 2 y Educación Física y Salud

- **336 clases** nuevas: Lengua y Literatura, Matemática y Ciencias Naturales de Media Nivel 2 (3.º y 4.º medio) y Educación Física y Salud de media, cada una con cuaderno del estudiante.
- Fuente: programas de estudio de la Unidad de Currículum del Mineduc de marzo de 2022 (Acuerdo CNED N.º 019/2022). Pueden volver a publicarse antes de 2027.
- Cada módulo pasó por un lector de IA distinto del autor.
- Límites: sin revisión humana ni de especialista, sin audio, video, imágenes, experimentos ni práctica motriz reales. Siguen sin programa encontrado Educación Ciudadana e Inglés de media y la formación en oficios. Detalle en [docs/EPJA_INVENTARIO.md](docs/EPJA_INVENTARIO.md).

## 2026-12-08 · Diccionarios de lenguas originarias

- **43 diccionarios** por nivel (1.º a 8.º básico) de mapuzugun, aymara, quechua, rapa nui, kunza, kawésqar y yagán: **5.470 entradas** copiadas de los repertorios lingüísticos de programas del Mineduc, con página.
- Solo fuentes que permiten reutilizar: fichas CC BY-NC-SA (1.º a 6.º) o Dominio público (7.º y 8.º). Quedan fuera los 7 programas sin obras derivadas, Lengua Indígena aymara de 7.º, colla y diaguita; ver `docs/LENGUAS_ORIGINARIAS_FUENTES.md`.
- Cotejo contra los PDF por lectores de IA. Sin revisión humana, de hablantes ni de las comunidades; sin pronunciación ni ejemplos.
- Página nueva `docs/IDIOMAS_SIN_PROGRAMA.md`: qué idiomas no tienen programa vigente, qué se encontró y cómo puede enseñarlos un colegio. Sin revisión legal profesional.
## 2026-11-23 · Fase C (EPJA): EPJA basica nivel 3

- Se publica la modalidad de Educación de Personas Jóvenes y Adultas (cursos `epja-basica-n1`, `epja-basica-n2`, `epja-media-n1` y `epja-media-n2`, cobertura `formacion-epja`) con los objetivos de los [programas de estudio EPJA](https://www.curriculumnacional.cl/Curriculum/Bases_Curriculares/epja): cada actividad de desempeño es un objetivo y sus clases son las horas pedagógicas del programa. Catálogo: 21.099 registros (16.943 clases y 4.156 integradas) y 4.473 OA. Total EPJA publicado: 3.797 clases en 25 asignaturas; cuaderno del estudiante escrito en 3.797 de 3.797 (el resto figura como pendiente). Tono de persona adulta o joven, guía propia por asignatura y navegación entre objetivos.
- Límites: escrito y leído por IA, sin revisión profesional humana; no se contrastó con el Currículum Nacional más allá del sitio oficial; los módulos electivos de proyecto o problemas no suman clases; el bloque de clase de 90 minutos se puede partir o acortar. Detalle en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md) y en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-12-08 · EPJA: Educación Básica Nivel 3

- **288 clases** nuevas de Lenguaje y Comunicación, Matemática y Ciencias Naturales (equivale a 7.º y 8.º básico), cada una con cuaderno del estudiante.
- Fuente: programas de estudio de la Unidad de Currículum del Mineduc de marzo de 2022 (Acuerdo CNED N.º 019/2022), que antes no se habían encontrado. Pueden volver a publicarse antes de 2027.
- Cada módulo pasó por un lector de IA distinto del autor.
- Límites: sin revisión humana ni de especialista, sin audio, video, imágenes ni experimentos reales. Siguen sin programa encontrado Historia e Inglés de este nivel. Detalle en [docs/EPJA_INVENTARIO.md](docs/EPJA_INVENTARIO.md).

## 2026-12-08 · Diccionarios de consulta: japonés

- Diccionario de consulta de japonés, sin clases, cuadernos ni objetivos: A1 527, A2 731, B1 1.031 entradas, sin repetir entre etapas.
- Escritura japonesa con kana y rōmaji; equivalencia muy aproximada con JLPT N5 a N3, sin copiar sus listas; sin acento tonal.
- Cada archivo dice qué se encontró (07-12-2026) y cómo lo implementan los colegios (art. 31 de la Ley General de Educación; examen JLPT).
- Cada entrada pasó por un lector de IA distinto del autor. Límites: sin revisión humana ni audio; la pronunciación no se cotejó con un diccionario de pronunciación.

## 2026-12-08 · Diccionarios de consulta: chino mandarín

- Diccionario de consulta de chino mandarín, sin clases, cuadernos ni objetivos: A1 526, A2 728, B1 1.026 entradas, sin repetir entre etapas.
- Caracteres simplificados, pinyin con tonos y clasificadores; equivalencia muy aproximada con los primeros niveles HSK, sin copiar sus listas.
- Cada archivo dice qué se encontró (07-12-2026) y cómo lo implementan los colegios (art. 31 de la Ley General de Educación; docentes apoyados por el Mineduc y examen HSK).
- Cada entrada pasó por un lector de IA distinto del autor. Límites: sin revisión humana ni audio; la pronunciación no se cotejó con un diccionario de pronunciación.

## 2026-12-08 · Diccionarios de consulta: portugués

- Diccionario de consulta de portugués, sin clases, cuadernos ni objetivos: A1 516, A2 725, B1 1.001 entradas, sin repetir entre etapas.
- Portugués de Brasil: sustantivos con artículo y plural; verbos con presente y pasado.
- Cada archivo dice qué se encontró (07-12-2026) y cómo lo implementan los colegios (art. 31 de la Ley General de Educación; certificado Celpe-Bras).
- Cada entrada pasó por un lector de IA distinto del autor. Límites: sin revisión humana ni audio; la pronunciación no se cotejó con un diccionario de pronunciación.
## 2026-12-08 · Religión Católica: pasajes bíblicos en Torres Amat

- Las **372 clases** de Religión Católica con pasaje bíblico muestran ahora la traducción católica de Félix Torres Amat (edición de Barcelona, 1883-1884, de la Vulgata), de dominio público, en lugar de la Reina-Valera 1909. Incluye el pasaje deuterocanónico (Sabiduría 11), que antes no se mostraba.
- Texto: 1.009 versículos de 35 libros. Transcripción digital Emendatio (CC0) y **segunda lectura propia, versículo a versículo contra la imagen**: 6 correcciones de tilde o puntuación y una errata de imprenta. Prueba de control: 13 errores sembrados, 13 detectados.
- Ortografía de 1884 sin modernizar; cuando la numeración de la Vulgata difiere de la referencia, la página lo avisa. Las clases evangélicas y ortodoxas siguen con la Reina-Valera 1909.
- Límites: lectura hecha por instancias de IA; sin revisión humana ni de autoridad religiosa; no es la Biblia de uso litúrgico en Chile. Fuentes y licencia en `sources/biblia/README.md`.

## 2026-12-08 · Diccionarios de consulta: italiano

- Diccionario de consulta de italiano, sin clases, cuadernos ni objetivos: A1 504, A2 748, B1 1.062 entradas, sin repetir entre etapas.
- Sustantivos con artículo y plural; verbos con presente y passato prossimo. La AFI sigue el italiano estándar; e/o abiertas y s/z cambian según la región.
- Cada archivo dice qué se encontró (07-12-2026) y cómo lo implementan los colegios (art. 31 de la Ley General de Educación; certificación CILS).
- Cada entrada pasó por un lector de IA distinto del autor. Límites: sin revisión humana ni audio; la pronunciación no se cotejó con un diccionario de pronunciación.

## 2026-12-08 · Diccionarios de consulta: alemán

- Primer diccionario de consulta (idiomas sin programa vigente del Mineduc encontrado), separado de las asignaturas: sin clases, cuadernos ni objetivos.
- Alemán por etapas, sin repetir entradas: A1 529, A2 700, B1 1.071. Sustantivos con artículo y plural; verbos con presente y Perfekt; AFI y pronunciación aproximada.
- Cada archivo dice qué se encontró (07-12-2026) y cómo lo implementan los colegios (art. 31 de la Ley General de Educación y apoyo DSD/ZfA).
- Cada entrada pasó por un lector de IA distinto del autor. Límites: sin revisión humana ni audio; la AFI se revisó sin cotejarla con un diccionario de pronunciación.

## 2026-12-08 · Fase E (Idiomas): Francés, 3.º medio

- **120 clases** de Francés de 3.º medio (3 unidades × 5 módulos × 8 lecciones), cada una con cuaderno del estudiante y recorridas una por vez. Habilidad principal: 24 comprensión auditiva, 60 lectora, 12 expresión oral y 24 escrita.
- Diccionario de francés de 3.º medio: 415 palabras y 62 verbos, sin repetir otros niveles.
- Cada módulo y el diccionario pasaron por un lector de IA distinto del autor.
- Avance de la fase de francés: 860 de 860 clases (100,0 %). Análisis del nivel en [docs/IDIOMAS_INVENTARIO.md](docs/IDIOMAS_INVENTARIO.md).
- Límites: programa de 2002 con vigencia no comprobada; escrito y leído por IA, sin audio y sin revisión humana.

## 2026-12-08 · Fase E (Idiomas): Francés, 1.º medio

- **120 clases** de Francés de 1.º medio (3 unidades × 5 módulos × 8 lecciones), cada una con cuaderno del estudiante y recorridas una por vez. Habilidad principal: 30 comprensión auditiva, 30 lectora, 36 expresión oral y 24 escrita.
- Diccionario de francés de 1.º medio: 409 palabras y 122 verbos, sin repetir otros niveles.
- Cada módulo y el diccionario pasaron por un lector de IA distinto del autor.
- Avance de la fase de francés: 740 de 860 clases (86,0 %). Análisis del nivel en [docs/IDIOMAS_INVENTARIO.md](docs/IDIOMAS_INVENTARIO.md).
- Límites: programa de 2002 con vigencia no comprobada; escrito y leído por IA, sin audio y sin revisión humana.

## 2026-12-08 · Fase E (Idiomas): Francés, 4.º medio

- **120 clases** de Francés de 4.º medio en 15 módulos, cada una con cuaderno del estudiante: dos unidades comunicativas y una de preparación inspirada en el DELF A4 (práctica propia, no es material oficial). Habilidad principal: lectora 30, auditiva 30, escrita 36, oral 24.
- Diccionario de francés de 4.º medio: 675 palabras y 138 verbos, sin repetir los de niveles anteriores.
- Cuadernos y diccionario releídos por lectores de IA distintos de sus autores.
- Corrección: las fichas de enseñanza media rotulaban la fuente como «Tomo I»; es el Tomo II. Desde 6.º ya no dicen que no se exige haber estudiado francés.
- Fuente: Programas de Estudio de Francés del Mineduc (2002), cuya vigencia no se comprobó. Lecturas de hasta unas 300 palabras, bajo las 400 del programa. Sin audio y sin revisión humana.
- Avance de la fase de francés: 620 de 860 clases (72,1 %).

## 2026-12-08 · Fase E (Idiomas): Francés, 2.º medio

- **120 clases** de Francés de 2.º medio en 15 módulos, cada una con cuaderno del estudiante: dos unidades comunicativas y una de preparación inspirada en el DELF A2 (práctica propia, no es material oficial). Habilidad principal: lectora 30, auditiva 30, escrita 24, oral 36.
- Diccionario de francés de 2.º medio: 528 palabras y 96 verbos, sin repetir los de niveles anteriores.
- Cuadernos y diccionario releídos por lectores de IA distintos de sus autores.
- Fuente: Programas de Estudio de Francés del Mineduc (2002), cuya vigencia no se comprobó. Lecturas más breves que las de la prueba. Sin audio y sin revisión humana.
- Avance de la fase de francés: 500 de 860 clases (58,1 %).
## 2026-12-07 · Fase E (Idiomas): Francés, 7.º básico

- **120 clases** de Francés de 7.º básico (3 unidades × 5 módulos × 8 lecciones), cada una con cuaderno del estudiante y recorridas una por vez. La habilidad principal sigue el reparto del programa: 30 comprensión auditiva, 24 lectora, 30 expresión oral y 36 escrita.
- Diccionario de francés de 7.º básico: 396 palabras y 103 verbos, sin repetir los niveles anteriores.
- Cada módulo y el diccionario pasaron por un lector de IA distinto del autor.
- Avance de la fase de francés: 380 de 860 clases (44,2 %). Análisis del nivel en [docs/IDIOMAS_INVENTARIO.md](docs/IDIOMAS_INVENTARIO.md).
- Límites: programa de 2002 con vigencia no comprobada; escrito y leído por IA, sin audio y sin revisión humana.

## 2026-12-08 · Fase E (Idiomas): Francés, 8.º básico

- **120 clases** de Francés de 8.º básico en 15 módulos, cada una con cuaderno del estudiante: dos unidades comunicativas y una de preparación inspirada en el DELF A1 (práctica propia, no es material oficial). Habilidad principal: lectora 24, auditiva 30, escrita 36, oral 30.
- Diccionario de francés de 8.º básico: 495 palabras y 97 verbos, sin repetir los de niveles anteriores publicados.
- Cuadernos y diccionario releídos por lectores de IA distintos de sus autores.
- Idiomas: el recuadro «Ticket de salida» ya no repite la palabra «Ticket».
- Fuente: Programas de Estudio de Francés del Mineduc (2002), cuya vigencia no se comprobó. Los textos de lectura y escucha son más breves que los de la prueba salvo en parte de la simulación. Sin audio y sin revisión humana.
- Avance de la fase de francés: 260 de 860 clases (30,2 %).

## 2026-12-07 · Fase E (Idiomas): Francés, 6.º básico

- **70 clases** de Francés de 6.º básico en 15 módulos, cada una con cuaderno del estudiante, con progresión respecto de 5.º (usted, tercera persona, cantidades, pasado con *être*, cuartos y precios, obligación y futuro cercano). Habilidad principal: auditiva 28, lectora 21, oral 11, escrita 10. Catálogo: 20.091 registros (15.935 clases y 4.156 integradas) y 4.335 objetivos; las cifras de los niveles comunes no cambian.
- Diccionario de francés de 6.º básico: 371 palabras y 60 verbos, sin repetir los de 5.º.
- Cuadernos y diccionario releídos por lectores de IA distintos de sus autores, que corrigieron ejercicios con respuesta múltiple, un itinerario erróneo y detalles de francés, pronunciación y cultura.
- Portada: el menú superior ya no se desborda en ventanas medianas; en móvil es una fila deslizable.
- Fuente: Programas de Estudio de Francés del Mineduc (2002), cuya vigencia no se comprobó. Sin audio y sin revisión humana.
- Avance de la fase de francés: 140 de 860 clases (16,3 %).

## 2026-12-07 · Fase E (Idiomas): Francés, 5.º básico

- Primer curso de idiomas, optativo y separado de los niveles comunes (`idiomas-<nivel>`, cobertura `idiomas-optativo`): **70 clases** de Francés de 5.º básico en 15 módulos, cada una con cuaderno del estudiante (textos y diálogos originales con apoyo en español, vocabulario, gramática en contexto, pronunciación para hispanohablantes y cultura francófona). Catálogo: 20.021 registros (15.865 clases y 4.156 integradas) y 4.320 objetivos; las cifras de los niveles comunes no cambian.
- Diccionario de francés de 5.º básico: 330 palabras y 51 verbos, con AFI, pronunciación aproximada, significado y ejemplos.
- Navegación igual a la de Religión: una clase por vez, «Clase N de M del curso», anterior y siguiente, puerta de entrada en la portada, página por idioma y guías. Prueba `tests/test_languages.py`.
- Fuente: Programas de Estudio de Francés del Mineduc (2002). Son anteriores a las Bases Curriculares actuales y no se comprobó que sigan vigentes.
- Avance de la fase de francés: 70 de 860 clases (8,1 %). Detalle en [docs/IDIOMAS_INVENTARIO.md](docs/IDIOMAS_INVENTARIO.md).
- Límites: escrito y leído por IA; sin audio y sin revisión humana.

## 2026-12-02 · Religión: recuadro «Antes» y coherencia de contadores

- En la primera clase de cada curso de Religión el recuadro «Antes» aparecía vacío; ahora dice «Inicio del curso · Esta es la primera clase». Una prueba nueva (`test_no_navigation_box_is_empty`) exige que ningún recuadro de navegación de las 969 clases quede vacío.
- Documentación: el inventario de Religión pasa de «710 publicadas; 259 por publicar» a «969 publicadas»; el avance de las fases deja de mostrar «Por contar / Sin avance» en las fases C y D, que ya tienen su sección; el roadmap enumera las religiones publicadas y las pendientes (Judía, Adventista y Metodista, sin programa obtenible).
- About de GitHub: 15.795 clases + 4.156 integraciones, 4.152 OA oficiales, EPJA y Religión optativa (969 clases: Católica, Evangélica, Ortodoxa y Bahá'í), con las cifras del catálogo.
- Seguridad: el escaneo de secretos se autentica con el token del flujo para no fallar por el límite anónimo de la API de GitHub.

## 2026-12-01 · Religión: el texto de los pasajes bíblicos dentro de cada clase

- Cada clase de Religión que cita pasajes (814 de 969: Católica 371, Evangélica 407, Ortodoxa 36; la Bahá'í no cita Biblia) muestra en «El pasaje de esta clase» el texto en la **Reina-Valera 1909**, de **dominio público** (eBible.org), con la licencia y la fuente a la vista, un aviso de que es una traducción antigua y la invitación a usar la Biblia que indique la comunidad o el establecimiento. Los pasajes largos se pliegan en pantalla y se abren siempre al imprimir.
- Banco `sources/biblia/reina-valera-1909.json`: solo los 5.356 versículos citados (1.585 referencias distintas), con procedencia y licencia (`sources/biblia/README.md`, `THIRD_PARTY_NOTICES.md`). Analizador `scripts/religion_bible.py` y prueba `tests/test_religion_bible.py`, que falla si alguna referencia de las 969 clases no se interpreta o no se explica.
- No se copian traducciones modernas, el Catecismo, el magisterio ni los escritos bahá'ís (tienen titular). Sin texto de Torres Amat digital fiable, la católica usa la Reina-Valera 1909 con aviso. Salmos con numeración católica se muestran completos; Oseas 2,21-22 se ajusta a 2:19-20.
- Límites: sin revisión humana ni de autoridad religiosa.
## 2026-12-01 · Religión: claridad dentro de cada clase

- Cada clase de Religión abre con la tarjeta **«Lo esencial de esta clase»**: meta para estudiantes, los pasos en orden con sus minutos (Inicio, Modelado, Práctica guiada, Desempeño individual y Ticket de salida) y qué se lleva el estudiante. Los pasos son enlaces a su lugar en la clase.
- El resto se agrupa en cinco bloques con nombre y etiqueta «Para el docente» o «Para el estudiante»: preparación y materiales, paso a paso en la clase, cuaderno del estudiante, evaluación (ticket, criterios, pauta) y apoyo y profundización. Los bloques largos (cuaderno, pauta de cuatro niveles, distribución de 45 minutos, actividades complementarias y control de dificultades) están plegados con un título explícito y se abren solos al imprimir.
- La primera pantalla muestra el título, «Clase N de M del curso», los botones anterior/siguiente y lo esencial de la clase (la página pasó de unos 8.400 px a unos 3.900). El objetivo oficial, derechos y procedencia, alineación curricular y fuentes pasaron a un bloque plegable «Sobre este objetivo y su fuente» debajo de la clase; el aviso de que no hay revisión de la autoridad religiosa sigue visible arriba. Los enlaces a la guía, la entrada y los objetivos vecinos van bajo la clase. El contenido y los textos no cambian: solo su presentación (se comparó palabra por palabra con la versión anterior). Nueva prueba `tests/test_religion_clarity.py`.
- **Puerta de entrada a Religión desde la portada:** enlace «Religión» en el menú de la portada y de los 12 niveles, botón en la primera pantalla, una tarjeta por religión publicada (hoy Católica, Evangélica, Ortodoxa y Bahá'í, calculadas desde los datos) con sus niveles, número de clases y «Empezar» hacia su clase 1, y la nota de la portada ahora enlaza al índice de Religión. Cada página `credo-*` y cada guía de nivel abren con el botón «Empezar por la clase 1» y la tabla de niveles trae un enlace a la primera clase de cada uno. Al elegir un nivel de Religión en el explorador aparece un aviso con «Empezar» y la guía. Nueva prueba `tests/test_religion_entry.py`.

## 2026-12-01 · Fase D (Religión): religiones nuevas, Evangélica de media (117), Ortodoxa de básica (37) y Bahá'í de media (105)

- Se publica Religión, asignatura optativa, en cursos propios (`religion-<nivel>`, cobertura `religion-optativa`) que no alteran las cifras de los niveles comunes ni entran en sus PDF. Religión Católica de 1.º básico: 30 clases en 5 objetivos. Religión Evangélica de 1.º básico: 39 clases en 6 objetivos. Religión Ortodoxa de 1.º básico: 4 clases en 1 objetivos. Religión Católica de 2.º básico: 30 clases en 5 objetivos. Religión Evangélica de 2.º básico: 38 clases en 5 objetivos. Religión Ortodoxa de 2.º básico: 3 clases en 1 objetivos. Religión Católica de 3.º básico: 36 clases en 6 objetivos. Religión Evangélica de 3.º básico: 38 clases en 5 objetivos. Religión Ortodoxa de 3.º básico: 4 clases en 1 objetivos. Religión Católica de 4.º básico: 36 clases en 6 objetivos. Religión Evangélica de 4.º básico: 31 clases en 5 objetivos. Religión Ortodoxa de 4.º básico: 5 clases en 1 objetivos. Religión Católica de 5.º básico: 36 clases en 6 objetivos. Religión Evangélica de 5.º básico: 39 clases en 6 objetivos. Religión Ortodoxa de 5.º básico: 5 clases en 1 objetivos. Religión Católica de 6.º básico: 36 clases en 6 objetivos. Religión Evangélica de 6.º básico: 34 clases en 5 objetivos. Religión Ortodoxa de 6.º básico: 5 clases en 1 objetivos. Religión Católica de 7.º básico: 36 clases en 6 objetivos. Religión Evangélica de 7.º básico: 36 clases en 5 objetivos. Religión Ortodoxa de 7.º básico: 6 clases en 1 objetivos. Religión Católica de 8.º básico: 36 clases en 6 objetivos. Religión Evangélica de 8.º básico: 35 clases en 6 objetivos. Religión Ortodoxa de 8.º básico: 5 clases en 1 objetivos. Religión Bahá'í de 1.º medio: 20 clases en 3 objetivos. Religión Católica de 1.º medio: 36 clases en 6 objetivos. Religión Evangélica de 1.º medio: 27 clases en 3 objetivos. Religión Bahá'í de 2.º medio: 15 clases en 3 objetivos. Religión Católica de 2.º medio: 36 clases en 6 objetivos. Religión Evangélica de 2.º medio: 31 clases en 5 objetivos. Religión Bahá'í de 3.º medio: 33 clases en 4 objetivos. Religión Católica de 3.º medio: 36 clases en 6 objetivos. Religión Evangélica de 3.º medio: 29 clases en 4 objetivos. Religión Bahá'í de 4.º medio: 37 clases en 5 objetivos. Religión Católica de 4.º medio: 36 clases en 6 objetivos. Religión Evangélica de 4.º medio: 30 clases en 5 objetivos. Catálogo: 19.951 registros (15.795 clases y 4.156 integradas) y 4.305 OA y unidades.
- Fuentes: programa católico de la Conferencia Episcopal (2020), programas evangélicos de CONAEV (básica 2017; básica y media, edición 2020, con documento propio para media) y programa ortodoxo (Decreto Exento 145 de 1988), publicados en sitios de las instituciones religiosas o en LeyChile; redacción propia, referencias bíblicas sin reproducir traducciones. Religión Bahá'í de media: Decreto Exento 266 de 1991 del Ministerio de Educación (LeyChile); no se reproducen textos sagrados.
- Límites: escrito y leído por IA; sin aprobación ni revisión de la autoridad religiosa y sin revisión humana, ambas requeridas antes del aula. Avance de la fase: 969 clases publicadas, todas con cuaderno. Detalle en [docs/RELIGION_INVENTARIO.md](docs/RELIGION_INVENTARIO.md).

## 2026-12-01 · Religión: una clase por vez

- Cada página de objetivo de Religión muestra **una sola clase**: la primera al abrirla, o la que indica el enlace. Antes se apilaban las seis o más clases y costaba sentir el recorrido; ahora se avanza y se retrocede con botones grandes «← Clase anterior» y «Clase siguiente →» arriba y abajo de cada clase, que cruzan de un objetivo al siguiente y de una unidad a otra, con el título de la clase. La última clase del curso ofrece «Volver a la guía».
- La barra «Clases de este OA» marca la clase que se está viendo y enlaza a la guía del curso y a la página de entrada de la religión. Funciona sin JavaScript (CSS `:target`); un script pequeño (`site/lesson-pager.js`) solo agrega `aria-current` y lleva el foco al título de la clase. Al imprimir se muestran todas las clases.
- Vale para todas las religiones y niveles porque se calcula desde los datos. El contenido de las clases no cambia.

## 2026-12-01 · Religión: navegación entre clases

- Las clases de Religión siguen una ruta: el orden de las unidades del programa, que ahora recorren «anterior» y «siguiente» también entre objetivos. Cada clase muestra «Clase N de M del curso», la unidad, una barra de avance y, en la católica, las seis etapas del objetivo con la actual resaltada.
- Cada clase indica con su título qué se hizo antes, qué se hace ahora y qué viene después, y termina con «Clase anterior», «Guía del curso» y «Clase siguiente». Las migas de pan y la barra superior enlazan a la guía del curso y al índice de Religión.
- El contenido de las clases no cambia; solo su navegación (páginas HTML y fichas Markdown).

## 2026-12-01 · Fase D (Religión): 1.º a 4.º medio (Religión Católica) y cierre de la fase

- Se publica Religión, asignatura optativa, en cursos propios (`religion-<nivel>`, cobertura `religion-optativa`) que no alteran las cifras de los niveles comunes ni entran en sus PDF. Religión Católica de 1.º medio: 36 clases en 6 objetivos. Religión Católica de 2.º medio: 36 clases en 6 objetivos. Religión Católica de 3.º medio: 36 clases en 6 objetivos. Religión Católica de 4.º medio: 36 clases en 6 objetivos. Catálogo: 19.692 registros (15.536 clases y 4.156 integradas) y 4.265 OA y unidades.
- Fuente: programa católico de la Conferencia Episcopal (2020), publicado en un sitio de la institución religiosa; redacción propia, referencias bíblicas y de documentos sin reproducir sus textos. Enseñanza Media tiene un plan docente propio.
- Cierre de la fase D: pendiente declarado la Religión Evangélica de Enseñanza Media (sin programa obtenido). Las citas se contrastaron de memoria; las prácticas de otras religiones y de pueblos originarios requieren especialista o la comunidad.
- Límites: escrito y leído por IA; sin aprobación ni revisión de la autoridad religiosa y sin revisión humana, ambas requeridas antes del aula. Avance de la fase: 710 de 710 clases dosificadas. Detalle en [docs/RELIGION_INVENTARIO.md](docs/RELIGION_INVENTARIO.md).

## 2026-12-01 · Fase D (Religión): 5.º, 6.º, 7.º y 8.º básico

- Se publica Religión, asignatura optativa, en cursos propios (`religion-<nivel>`, cobertura `religion-optativa`) que no alteran las cifras de los niveles comunes ni entran en sus PDF. Religión Católica de 5.º básico: 36 clases en 6 objetivos. Religión Evangélica de 5.º básico: 39 clases en 6 objetivos. Religión Católica de 6.º básico: 36 clases en 6 objetivos. Religión Evangélica de 6.º básico: 34 clases en 5 objetivos. Religión Católica de 7.º básico: 36 clases en 6 objetivos. Religión Evangélica de 7.º básico: 36 clases en 5 objetivos. Religión Católica de 8.º básico: 36 clases en 6 objetivos. Religión Evangélica de 8.º básico: 35 clases en 6 objetivos. Catálogo: 19.548 registros (15.392 clases y 4.156 integradas) y 4.241 OA y unidades.
- Fuentes: programa católico de la Conferencia Episcopal (2020), programas evangélicos de CONAEV (básica 2017; básica y media, edición 2020, con documento propio para media) y programa ortodoxo (Decreto Exento 145 de 1988), publicados en sitios de las instituciones religiosas o en LeyChile; redacción propia, referencias bíblicas sin reproducir traducciones.
- Las citas del programa evangélico que no existen o no sostienen su tema se reemplazaron y quedan anotadas en las guías y en el inventario; los relatos sensibles se cuentan sin detalles y requieren revisión de especialista.
- Límites: escrito y leído por IA; sin aprobación ni revisión de la autoridad religiosa y sin revisión humana, ambas requeridas antes del aula. Avance de la fase: 566 de 710 clases estimadas. Detalle en [docs/RELIGION_INVENTARIO.md](docs/RELIGION_INVENTARIO.md).

## 2026-12-01 · Fase D (Religión): 2.º, 3.º y 4.º básico

- Se publica Religión, asignatura optativa, en cursos propios (`religion-<nivel>`, cobertura `religion-optativa`) que no alteran las cifras de los niveles comunes ni entran en sus PDF. Religión Católica de 2.º básico: 30 clases en 5 objetivos. Religión Evangélica de 2.º básico: 38 clases en 5 objetivos. Religión Católica de 3.º básico: 36 clases en 6 objetivos. Religión Evangélica de 3.º básico: 38 clases en 5 objetivos. Religión Católica de 4.º básico: 36 clases en 6 objetivos. Religión Evangélica de 4.º básico: 31 clases en 5 objetivos. Catálogo: 19.260 registros (15.104 clases y 4.156 integradas) y 4.195 OA y unidades.
- Fuentes: programa católico de la Conferencia Episcopal (2020), programas evangélicos de CONAEV (básica 2017; básica y media, edición 2020, con documento propio para media) y programa ortodoxo (Decreto Exento 145 de 1988), publicados en sitios de las instituciones religiosas o en LeyChile; redacción propia, referencias bíblicas sin reproducir traducciones.
- Las citas del programa evangélico que no existen o no sostienen su tema se reemplazaron y quedan anotadas en las guías y en el inventario; los relatos sensibles se cuentan sin detalles y requieren revisión de especialista.
- Límites: escrito y leído por IA; sin aprobación ni revisión de la autoridad religiosa y sin revisión humana, ambas requeridas antes del aula. Avance de la fase: 278 de 709 clases estimadas. Detalle en [docs/RELIGION_INVENTARIO.md](docs/RELIGION_INVENTARIO.md).

## 2026-12-01 · Fase D (Religión): 1.º básico (69 clases de Religión Católica y Evangélica)

- Se publica Religión, asignatura optativa, en cursos propios (`religion-<nivel>`, cobertura `religion-optativa`) que no alteran las cifras de los niveles comunes ni entran en sus PDF. Religión Católica de 1.º básico: 30 clases en 5 objetivos. Religión Evangélica de 1.º básico: 39 clases en 6 objetivos. Catálogo: 19.051 registros (14.895 clases y 4.156 integradas) y 4.163 OA y unidades.
- Fuentes: programa católico de la Conferencia Episcopal (2020), programas evangélicos de CONAEV (básica 2017; básica y media, edición 2020, con documento propio para media) y programa ortodoxo (Decreto Exento 145 de 1988), publicados en sitios de las instituciones religiosas o en LeyChile; redacción propia, referencias bíblicas sin reproducir traducciones.
- Límites: escrito y leído por IA; sin aprobación ni revisión de la autoridad religiosa y sin revisión humana, ambas requeridas antes del aula. Avance de la fase: 69 de 700 clases estimadas. Detalle en [docs/RELIGION_INVENTARIO.md](docs/RELIGION_INVENTARIO.md).

## 2026-11-26 · 1.º básico: 122 correcciones en el cuaderno de Matemática

- Se corrigen 122 piezas de 66 clases de Matemática de 1.º básico: respuestas erróneas o incoherentes, enunciados confusos o sin los datos necesarios, ejercicios que copiaban un ejemplo resuelto, tareas que solo se entendían junto a la anterior y 12 explicaciones de respuesta escritas con multiplicación.
- La entrada «1° básico: segunda lectura crítica de las 691 clases» (2026-10-30) registra haber corregido, entre otras cosas, la multiplicación: en Matemática seguía presente. Otras asignaturas de 1.º básico usan «×» y no se han revisado.
- Los casos salieron de una lectura asistida por IA registrada en [learning-path-datasets](https://github.com/vladimiracunadev-create/learning-path-datasets). Se mantienen los ejercicios que repiten lo que enseña la explicación. No cambian objetivos ni clases.
- Límites: redactado por IA, con dos lecturas ciegas de otros agentes de IA; algunos textos cambiaron después y no tuvieron otra lectura. El mantenedor autorizó aplicarlos, lo que no es una revisión profesional ni cambia el estado editorial.

## 2026-11-26 · 1.º básico: 13 preguntas y 22 definiciones del cuaderno del estudiante

- Se reescriben 13 preguntas que se respondían copiando, tenían redacción confusa o quedaban adelantadas en el mismo cuaderno, o repetían un ejemplo, en Historia, Geografía y Ciencias Sociales (5), Matemática (3), Lenguaje y Comunicación (2), Música (2) y Tecnología (1).
- Se precisan 22 definiciones del glosario («palabras importantes») que eran imprecisas para 6 años, en Artes Visuales, Educación Física y Salud, Historia, Geografía y Ciencias Sociales, Lenguaje y Comunicación, Matemática y Música. Solo cambian las clases señaladas.
- Los casos salieron del informe de limpieza de [learning-path-datasets](https://github.com/vladimiracunadev-create/learning-path-datasets). No cambian objetivos ni clases.
- Límites: redactados por IA y leídos a ciegas por otros agentes de IA; el mantenedor autorizó aplicarlos, lo que no es una revisión profesional ni cambia el estado editorial. Algunas definiciones conservan observaciones de lectura registradas en el repositorio de datasets.

## 2026-11-26 · 1.º básico: 24 preguntas del cuaderno del estudiante corregidas

- Se reescriben 24 preguntas de 1.º básico que entregaban su propia respuesta, la tenían resuelta en un ejemplo o actividad del mismo cuaderno, o pedían ordenar palabras ya ordenadas: Ciencias Naturales 7, Lenguaje y Comunicación 5, Historia, Geografía y Ciencias Sociales 4, Inglés (propuesta) 2, Música 2, Artes Visuales 1, Educación Física y Salud 1, Matemática 1 y Tecnología 1.
- Los casos salieron del informe de limpieza de [learning-path-datasets](https://github.com/vladimiracunadev-create/learning-path-datasets), salvo uno detectado al redactar. Cambian pregunta, respuesta y razón; los objetivos de aprendizaje y las clases no cambian.
- Límites: redactadas por IA y leídas a ciegas por otros agentes de IA; el mantenedor autorizó aplicarlas, lo que no es una revisión profesional ni cambia el estado editorial. Quedan 4 preguntas señaladas sin cambiar por tener dudas abiertas, y las reglas de búsqueda no detectan todos los casos.

## 2026-11-24 · Datasets, skills y agentes para crear datasets de conocimiento

- Se incorporan a este repositorio 4 skills generales (`dataset-conocimiento-extraer`, `dataset-verificar`, `dataset-construir-publicar`, `dataset-pack-nuevo`) y 4 agentes (`extractor-conocimiento`, `verificador-independiente`, `curador-datasets`, `auditor-derechos-datos`) en `.claude/`, copiados del repositorio [learning-path-datasets](https://github.com/vladimiracunadev-create/learning-path-datasets).
- Nueva guía `docs/DATASETS_Y_AGENTES.md` y enlace desde el README: explica que este repositorio es la fuente, que el dataset JSONL de 1.º básico y la base vectorial viven en el repositorio de datasets, y cómo se conectan por un commit fijo.
- Límites: el dataset publicado cubre solo 1.º básico; todo el contenido es asistido por IA sin revisión humana profesional; los datos escolares son CC BY-NC-SA 4.0; la búsqueda vectorial por defecto es léxica; las skills y los agentes se verificaron en estructura y enlaces, no en calidad de salida.

## 2026-11-23 · Fase C (EPJA): bloque 7: Educación Media Nivel 1

- Se publica la modalidad de Educación de Personas Jóvenes y Adultas (cursos `epja-basica-n1`, `epja-basica-n2`, `epja-media-n1` y `epja-media-n2`, cobertura `formacion-epja`) con los objetivos de los [programas de estudio EPJA](https://www.curriculumnacional.cl/Curriculum/Bases_Curriculares/epja): cada actividad de desempeño es un objetivo y sus clases son las horas pedagógicas del programa. Catálogo: 18.982 registros (14.826 clases y 4.156 integradas) y 4.152 OA. Total EPJA publicado: 1.680 clases en 17 asignaturas; cuaderno del estudiante escrito en 1.680 de 1.680 (el resto figura como pendiente). Tono de persona adulta o joven, guía propia por asignatura y navegación entre objetivos.
- Bloque 7: **Educación Media Nivel 1** con 482 clases cerradas en 6 asignaturas (Matemática 96, Lengua y Literatura 96, Ciencias Naturales 98, Historia, Geografía y Ciencias Sociales 96, y las diferenciadas Artes Visuales 48 y Filosofía 48, estas dos con el mismo código en Nivel 1 y Nivel 2). Cada clase lleva 13 ejercicios cerrados, ejemplos resueltos y actividad abierta con rúbrica; escritas por IA y leídas por otra instancia que resolvió cada ejercicio. Ciencias Naturales suma 98 y no 96 porque las actividades del módulo 4 suman 26 horas y no las 24 declaradas. Sin mapas, audio, video, laboratorio ni producción artística real: se reemplazan por tablas, guiones y descripciones escritas.
- Límites: escrito y leído por IA, sin revisión profesional humana; no se contrastó con el Currículum Nacional más allá del sitio oficial; los módulos electivos de proyecto o problemas no suman clases; el bloque de clase de 90 minutos se puede partir o acortar. Detalle en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md) y en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-23 · Fase C (EPJA): bloque 6: Inglés optativo de Educación Básica Nivel 2 y su diccionario

- Bloque 6: **Inglés · EPJA Básica N2** con 96 clases cerradas (4 módulos de 24 horas, 16 desempeños de 6 clases), cuaderno del estudiante de nivel A1 para personas adultas escrito por IA y leído por otra instancia de IA que resolvió cada ejercicio; nuevo **diccionario de inglés EPJA** (273 palabras y 51 verbos, vocabulario adulto que no repite los 12 diccionarios escolares) en [docs/diccionarios/epja-basica-n2/ingles.md](docs/diccionarios/epja-basica-n2/ingles.md). Con cuaderno escrito y leído: 910 de 1.390 clases únicas (65 %). Límites: sin audio ni video (los «videos» del programa se trabajan como transcripción escrita), pronunciación aproximada y sin revisión de un especialista en inglés.
- Se publica la modalidad de Educación de Personas Jóvenes y Adultas (cursos `epja-basica-n1`, `epja-basica-n2`, `epja-media-n1` y `epja-media-n2`, cobertura `formacion-epja`) con los objetivos de los [programas de estudio EPJA](https://www.curriculumnacional.cl/Curriculum/Bases_Curriculares/epja): cada actividad de desempeño es un objetivo y sus clases son las horas pedagógicas del programa. Catálogo: 18.404 registros (14.248 clases y 4.156 integradas) y 4.024 OA. Total EPJA publicado: 1.102 clases en 11 asignaturas; cuaderno del estudiante escrito en 1.102 de 1.102 (el resto figura como pendiente). Tono de persona adulta o joven, guía propia por asignatura y navegación entre objetivos.
- Límites: escrito y leído por IA, sin revisión profesional humana; no se contrastó con el Currículum Nacional más allá del sitio oficial; los módulos electivos de proyecto o problemas no suman clases; el bloque de clase de 90 minutos se puede partir o acortar. Detalle en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md) y en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-23 · Fase C (EPJA): Bloques 3 y 4: instrumentales y Nivel 2 basico

- Se publica la modalidad de Educación de Personas Jóvenes y Adultas (cursos `epja-basica-n1`, `epja-basica-n2`, `epja-media-n1` y `epja-media-n2`, cobertura `formacion-epja`) con los objetivos de los [programas de estudio EPJA](https://www.curriculumnacional.cl/Curriculum/Bases_Curriculares/epja): cada actividad de desempeño es un objetivo y sus clases son las horas pedagógicas del programa. Catálogo: 18.308 registros (14.152 clases y 4.156 integradas) y 4.008 OA. Total EPJA publicado: 1.006 clases en 10 asignaturas; cuaderno del estudiante escrito en 1.006 de 1.006 (el resto figura como pendiente). Tono de persona adulta o joven, guía propia por asignatura y navegación entre objetivos.
- Límites: escrito y leído por IA, sin revisión profesional humana; no se contrastó con el Currículum Nacional más allá del sitio oficial; los módulos electivos de proyecto o problemas no suman clases; el bloque de clase de 90 minutos se puede partir o acortar. Detalle en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md) y en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).
- Cierre de jornada: 814 clases únicas de 1.390 con programa publicado (59 %) tienen cuaderno escrito y leído; las 192 de las instrumentales se publican con los mismos cuadernos en Media Nivel 1 y Nivel 2, por eso el catálogo cuenta 1.006. Pendientes: Inglés optativo de Nivel 2 (96) y Media Nivel 1 (480); el Nivel 3 básico no tiene programa publicado. Detalle en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-23 · Fase C (EPJA): Bloque 2: Lenguaje y Matematica de Nivel 1 basico

- Se publica la modalidad de Educación de Personas Jóvenes y Adultas (cursos `epja-basica-n1`, `epja-basica-n2`, `epja-media-n1` y `epja-media-n2`, cobertura `formacion-epja`) con los objetivos de los [programas de estudio EPJA](https://www.curriculumnacional.cl/Curriculum/Bases_Curriculares/epja): cada actividad de desempeño es un objetivo y sus clases son las horas pedagógicas del programa. Catálogo: 17.540 registros (13.384 clases y 4.156 integradas) y 3.816 OA. Total EPJA publicado: 238 clases en 2 asignaturas; cuaderno del estudiante escrito en 238 de 238 (el resto figura como pendiente). Tono de persona adulta o joven, guía propia por asignatura y navegación entre objetivos.
- Límites: escrito y leído por IA, sin revisión profesional humana; no se contrastó con el Currículum Nacional más allá del sitio oficial; los módulos electivos de proyecto o problemas no suman clases; el bloque de clase de 90 minutos se puede partir o acortar. Detalle en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md) y en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-23 · Fase C (EPJA): arquitectura y Lenguaje y Comunicación del Nivel 1 básico

- Se publica la modalidad de Educación de Personas Jóvenes y Adultas (cursos `epja-basica-n1`, `epja-basica-n2`, `epja-media-n1` y `epja-media-n2`, cobertura `formacion-epja`) con los objetivos de los [programas de estudio EPJA](https://www.curriculumnacional.cl/Curriculum/Bases_Curriculares/epja): cada actividad de desempeño es un objetivo y sus clases son las horas pedagógicas del programa. Catálogo: 17.420 registros (13.264 clases y 4.156 integradas) y 3.800 OA. Total EPJA publicado: 118 clases en 1 asignatura; cuaderno del estudiante escrito en 0 de 118 (el resto figura como pendiente). Tono de persona adulta o joven, guía propia por asignatura y navegación entre objetivos.
- Límites: escrito y leído por IA, sin revisión profesional humana; no se contrastó con el Currículum Nacional más allá del sitio oficial; los módulos electivos de proyecto o problemas no suman clases; el bloque de clase de 90 minutos se puede partir o acortar. Detalle en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md) y en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-17 · Fase B (lote): Atención de Enfermería (con menciones Adulto Mayor y Enfermería)

- Se publican las especialidades técnico-profesionales indicadas (cursos `3-medio-tp` y `4-medio-tp`, cobertura `formacion-diferenciada-tp`) con los objetivos de aprendizaje de las [Bases Curriculares de Formación Diferenciada Técnico-Profesional](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/70892:Bases-Curriculares-Formacion-Diferenciada-Tecnico-Profesional) (el propio PDF declara el Decreto Supremo de Educación N.º 452/2013; edición 2016; sin módulos). Catálogo: 17.302 registros (13.146 clases y 4.156 integradas) y 3.784 OA. Total TP publicado: 2.745 clases en 35 especialidades; cada una con guía propia, cuaderno del estudiante (13 ejercicios cerrados en tramos 3/3/3/2/2, ejemplos resueltos, actividad abierta con rúbrica), navegación entre clases y lectura independiente (autor y lector asistidos por IA; no es revisión profesional).
- Límites: solo conceptos y casos en papel; sin taller, laboratorio, equipos, software real ni práctica en terreno; en riesgo medio o alto no hay procedimientos operativos y el cuaderno no habilita para trabajar. Contenidos para especialistas en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md); avance en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-17 · Fase B (lote): Metalurgia Extractiva y Química Industrial (con menciones Laboratorio Químico y Planta Química)

- Se publican las especialidades técnico-profesionales indicadas (cursos `3-medio-tp` y `4-medio-tp`, cobertura `formacion-diferenciada-tp`) con los objetivos de aprendizaje de las [Bases Curriculares de Formación Diferenciada Técnico-Profesional](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/70892:Bases-Curriculares-Formacion-Diferenciada-Tecnico-Profesional) (el propio PDF declara el Decreto Supremo de Educación N.º 452/2013; edición 2016; sin módulos). Catálogo: 17.234 registros (13.078 clases y 4.156 integradas) y 3.769 OA. Total TP publicado: 2.677 clases en 34 especialidades; cada una con guía propia, cuaderno del estudiante (13 ejercicios cerrados en tramos 3/3/3/2/2, ejemplos resueltos, actividad abierta con rúbrica), navegación entre clases y lectura independiente (autor y lector asistidos por IA; no es revisión profesional).
- Límites: solo conceptos y casos en papel; sin taller, laboratorio, equipos, software real ni práctica en terreno; en riesgo medio o alto no hay procedimientos operativos y el cuaderno no habilita para trabajar. Contenidos para especialistas en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md); avance en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-17 · Fase B (lote): Mecánica de Mantenimiento de Aeronaves, Asistencia en Geología y Explotación Minera

- Se publican las especialidades técnico-profesionales indicadas (cursos `3-medio-tp` y `4-medio-tp`, cobertura `formacion-diferenciada-tp`) con los objetivos de aprendizaje de las [Bases Curriculares de Formación Diferenciada Técnico-Profesional](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/70892:Bases-Curriculares-Formacion-Diferenciada-Tecnico-Profesional) (el propio PDF declara el Decreto Supremo de Educación N.º 452/2013; edición 2016; sin módulos). Catálogo: 17.101 registros (12.945 clases y 4.156 integradas) y 3.740 OA. Total TP publicado: 2.544 clases en 32 especialidades; cada una con guía propia, cuaderno del estudiante (13 ejercicios cerrados en tramos 3/3/3/2/2, ejemplos resueltos, actividad abierta con rúbrica), navegación entre clases y lectura independiente (autor y lector asistidos por IA; no es revisión profesional).
- Límites: solo conceptos y casos en papel; sin taller, laboratorio, equipos, software real ni práctica en terreno; en riesgo medio o alto no hay procedimientos operativos y el cuaderno no habilita para trabajar. Contenidos para especialistas en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md); avance en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-17 · Fase B (lote): Construcciones Metálicas y Mecánica Automotriz

- Se publican las especialidades técnico-profesionales indicadas (cursos `3-medio-tp` y `4-medio-tp`, cobertura `formacion-diferenciada-tp`) con los objetivos de aprendizaje de las [Bases Curriculares de Formación Diferenciada Técnico-Profesional](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/70892:Bases-Curriculares-Formacion-Diferenciada-Tecnico-Profesional) (el propio PDF declara el Decreto Supremo de Educación N.º 452/2013; edición 2016; sin módulos). Catálogo: 16.901 registros (12.745 clases y 4.156 integradas) y 3.694 OA. Total TP publicado: 2.344 clases en 29 especialidades; cada una con guía propia, cuaderno del estudiante (13 ejercicios cerrados en tramos 3/3/3/2/2, ejemplos resueltos, actividad abierta con rúbrica), navegación entre clases y lectura independiente (autor y lector asistidos por IA; no es revisión profesional).
- Límites: solo conceptos y casos en papel; sin taller, laboratorio, equipos, software real ni práctica en terreno; en riesgo medio o alto no hay procedimientos operativos y el cuaderno no habilita para trabajar. Contenidos para especialistas en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md); avance en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-17 · Fase B (lote): Agropecuaria (con menciones Agricultura, Pecuaria y Vitivinícola) y Mecánica Industrial (con menciones Mantenimiento Electromecánico, Máquinas-Herramientas y Matricería)

- Se publican las especialidades técnico-profesionales indicadas (cursos `3-medio-tp` y `4-medio-tp`, cobertura `formacion-diferenciada-tp`) con los objetivos de aprendizaje de las [Bases Curriculares de Formación Diferenciada Técnico-Profesional](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/70892:Bases-Curriculares-Formacion-Diferenciada-Tecnico-Profesional) (el propio PDF declara el Decreto Supremo de Educación N.º 452/2013; edición 2016; sin módulos). Catálogo: 16.755 registros (12.599 clases y 4.156 integradas) y 3.660 OA. Total TP publicado: 2.198 clases en 27 especialidades; cada una con guía propia, cuaderno del estudiante (13 ejercicios cerrados en tramos 3/3/3/2/2, ejemplos resueltos, actividad abierta con rúbrica), navegación entre clases y lectura independiente (autor y lector asistidos por IA; no es revisión profesional).
- Límites: solo conceptos y casos en papel; sin taller, laboratorio, equipos, software real ni práctica en terreno; en riesgo medio o alto no hay procedimientos operativos y el cuaderno no habilita para trabajar. Contenidos para especialistas en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md); avance en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-17 · Fase B (lote): sectores Maderero (Forestal y Muebles y Terminaciones en Madera) y Marítimo (Acuicultura, Operaciones Portuarias, Pesquería y Tripulación de Naves Mercantes y Especiales)

- Se publican las especialidades técnico-profesionales indicadas (cursos `3-medio-tp` y `4-medio-tp`, cobertura `formacion-diferenciada-tp`) con los objetivos de aprendizaje de las [Bases Curriculares de Formación Diferenciada Técnico-Profesional](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/70892:Bases-Curriculares-Formacion-Diferenciada-Tecnico-Profesional) (el propio PDF declara el Decreto Supremo de Educación N.º 452/2013; edición 2016; sin módulos). Catálogo: 16.548 registros (12.392 clases y 4.156 integradas) y 3.611 OA. Total TP publicado: 1.991 clases en 25 especialidades; cada una con guía propia, cuaderno del estudiante (13 ejercicios cerrados en tramos 3/3/3/2/2, ejemplos resueltos, actividad abierta con rúbrica), navegación entre clases y lectura independiente (autor y lector asistidos por IA; no es revisión profesional).
- Límites: solo conceptos y casos en papel; sin taller, laboratorio, equipos, software real ni práctica en terreno; en riesgo medio o alto no hay procedimientos operativos y el cuaderno no habilita para trabajar. Contenidos para especialistas en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md); avance en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-17 · Fase B (lote): sector Construcción (Montaje Industrial, Construcción con sus menciones Edificación, Obras Viales e Infraestructura y Terminaciones de la Construcción)

- Se publican las especialidades técnico-profesionales indicadas (cursos `3-medio-tp` y `4-medio-tp`, cobertura `formacion-diferenciada-tp`) con los objetivos de aprendizaje de las [Bases Curriculares de Formación Diferenciada Técnico-Profesional](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/70892:Bases-Curriculares-Formacion-Diferenciada-Tecnico-Profesional) (el propio PDF declara el Decreto Supremo de Educación N.º 452/2013; edición 2016; sin módulos). Catálogo: 16.076 registros (11.920 clases y 4.156 integradas) y 3.509 OA. Total TP publicado: 1.519 clases en 19 especialidades; cada una con guía propia, cuaderno del estudiante (13 ejercicios cerrados en tramos 3/3/3/2/2, ejemplos resueltos, actividad abierta con rúbrica), navegación entre clases y lectura independiente (autor y lector asistidos por IA; no es revisión profesional).
- Límites: solo conceptos y casos en papel; sin taller, laboratorio, equipos, software real ni práctica en terreno; en riesgo medio o alto no hay procedimientos operativos y el cuaderno no habilita para trabajar. Contenidos para especialistas en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md); avance en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-17 · Fase B (lote): especialidades Vestuario y Confección Textil, Electrónica, Electricidad, Instalaciones Sanitarias y Refrigeración y Climatización

- Se publican las especialidades técnico-profesionales indicadas (cursos `3-medio-tp` y `4-medio-tp`, cobertura `formacion-diferenciada-tp`) con los objetivos de aprendizaje de las [Bases Curriculares de Formación Diferenciada Técnico-Profesional](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/70892:Bases-Curriculares-Formacion-Diferenciada-Tecnico-Profesional) (el propio PDF declara el Decreto Supremo de Educación N.º 452/2013; edición 2016; sin módulos). Catálogo: 15.874 registros (11.718 clases y 4.156 integradas) y 3.462 OA. Total TP publicado: 1.317 clases en 17 especialidades; cada una con guía propia, cuaderno del estudiante (13 ejercicios cerrados en tramos 3/3/3/2/2, ejemplos resueltos, actividad abierta con rúbrica), navegación entre clases y lectura independiente (autor y lector asistidos por IA; no es revisión profesional).
- Límites: solo conceptos y casos en papel; sin taller, laboratorio, equipos, software real ni práctica en terreno; en riesgo medio o alto no hay procedimientos operativos y el cuaderno no habilita para trabajar. Contenidos para especialistas en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md); avance en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-17 · Fase B (lote): sector Alimentación (Gastronomía con sus menciones y Elaboración Industrial de Alimentos), Atención de Párvulos y objetivos genéricos A-L

- Se publican las especialidades técnico-profesionales indicadas (cursos `3-medio-tp` y `4-medio-tp`, cobertura `formacion-diferenciada-tp`) con los objetivos de aprendizaje de las [Bases Curriculares de Formación Diferenciada Técnico-Profesional](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/70892:Bases-Curriculares-Formacion-Diferenciada-Tecnico-Profesional) (el propio PDF declara el Decreto Supremo de Educación N.º 452/2013; edición 2016; sin módulos). Catálogo: 15.524 registros (11.368 clases y 4.156 integradas) y 3.382 OA. Total TP publicado: 967 clases en 12 especialidades; cada una con guía propia, cuaderno del estudiante (13 ejercicios cerrados en tramos 3/3/3/2/2, ejemplos resueltos, actividad abierta con rúbrica), navegación entre clases y lectura independiente (autor y lector asistidos por IA; no es revisión profesional).
- Límites: solo conceptos y casos en papel; sin taller, laboratorio, equipos, software real ni práctica en terreno; en riesgo medio o alto no hay procedimientos operativos y el cuaderno no habilita para trabajar. Contenidos para especialistas en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md); avance en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-17 · Fase B (lote): sectores Gráfico (Dibujo Técnico y Gráfica) y Hotelería y Turismo (Servicios de Hotelería y Servicios de Turismo)

- Se publican las especialidades técnico-profesionales indicadas (cursos `3-medio-tp` y `4-medio-tp`, cobertura `formacion-diferenciada-tp`) con los objetivos de aprendizaje de las [Bases Curriculares de Formación Diferenciada Técnico-Profesional](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/70892:Bases-Curriculares-Formacion-Diferenciada-Tecnico-Profesional) (el propio PDF declara el Decreto Supremo de Educación N.º 452/2013; edición 2016; sin módulos). Catálogo: 15.217 registros (11.061 clases y 4.156 integradas) y 3.308 OA. Total TP publicado: 660 clases en 9 especialidades; cada una con guía propia, cuaderno del estudiante (13 ejercicios cerrados en tramos 3/3/3/2/2, ejemplos resueltos, actividad abierta con rúbrica), navegación entre clases y lectura independiente (autor y lector asistidos por IA; no es revisión profesional).
- Límites: solo conceptos y casos en papel; sin taller, laboratorio, equipos, software real ni práctica en terreno; en riesgo medio o alto no hay procedimientos operativos y el cuaderno no habilita para trabajar. Contenidos para especialistas en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md); avance en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-17 · Fase B (lote): sector Tecnología y Comunicaciones (Programación, Conectividad y Redes y Telecomunicaciones)

- Se publican las especialidades técnico-profesionales indicadas (cursos `3-medio-tp` y `4-medio-tp`, cobertura `formacion-diferenciada-tp`) con los objetivos de aprendizaje de las [Bases Curriculares de Formación Diferenciada Técnico-Profesional](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/70892:Bases-Curriculares-Formacion-Diferenciada-Tecnico-Profesional) (el propio PDF declara el Decreto Supremo de Educación N.º 452/2013; edición 2016; sin módulos). Catálogo: 14.927 registros (10.521 clases y 4.156 integradas) y 3.244 OA. Total TP publicado: 370 clases en 5 especialidades; cada una con guía propia, cuaderno del estudiante (13 ejercicios cerrados en tramos 3/3/3/2/2, ejemplos resueltos, actividad abierta con rúbrica), navegación entre clases y lectura independiente (autor y lector asistidos por IA; no es revisión profesional).
- Límites: solo conceptos y casos en papel; sin taller, laboratorio, equipos, software real ni práctica en terreno; en riesgo medio o alto no hay procedimientos operativos y el cuaderno no habilita para trabajar. Contenidos para especialistas en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md); avance en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-17 · Fase B (lote): sector Administración (Administración con sus menciones Logística y Recursos Humanos, y Contabilidad)

- Se publican las especialidades técnico-profesionales indicadas (cursos `3-medio-tp` y `4-medio-tp`, cobertura `formacion-diferenciada-tp`) con los objetivos de aprendizaje de las [Bases Curriculares de Formación Diferenciada Técnico-Profesional](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/70892:Bases-Curriculares-Formacion-Diferenciada-Tecnico-Profesional) (el propio PDF declara el Decreto Supremo de Educación N.º 452/2013; edición 2016; sin módulos). Catálogo: 14.677 registros (10.521 clases y 4.156 integradas) y 3.182 OA. Total TP publicado: 120 clases en 2 especialidades; cada una con guía propia, cuaderno del estudiante (13 ejercicios cerrados en tramos 3/3/3/2/2, ejemplos resueltos, actividad abierta con rúbrica), navegación entre clases y lectura independiente (autor y lector asistidos por IA; no es revisión profesional).
- Límites: solo conceptos y casos en papel; sin taller, laboratorio, equipos, software real ni práctica en terreno; en riesgo medio o alto no hay procedimientos operativos y el cuaderno no habilita para trabajar. Contenidos para especialistas en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md); avance en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).

## 2026-11-16 · Fase A: 27 electivos de 3° y 4° medio (Formación Diferenciada Humanístico-Científica)

- Se incorporan al catálogo los 27 electivos humanístico-científicos de 3° y 4° medio del Currículum Nacional (consultados el 16-nov-2026; 4° medio ofrece los mismos 27 con los mismos OA «3y4»): 165 OA, que cuentan en los dos niveles, y 1.560 clases (780 por nivel). Cursos nuevos `3-medio-hc` y `4-medio-hc`, con cobertura `formacion-diferenciada-hc`. Catálogo: 14.557 registros (10.401 clases y 4.156 integradas) y 3.153 OA.
- Las 1.560 clases tienen cuaderno del estudiante (explicación, ejemplos resueltos, 13 ejercicios cerrados en tramos 3/3/3/2/2, actividad abierta con rúbrica); como los OA son compartidos, hay 780 cuadernos únicos que sirven a ambos niveles. Se trabajó un electivo a la vez (máximo dos): un autor y luego un lector independiente (ambos asistidos por IA, no revisión profesional) que resolvió los ejercicios y corrigió en el mismo archivo; 28 enunciados idénticos entre asignaturas se desambiguaron.
- Área por área: Matemática (4 electivos, 184 clases), Lengua y literatura (3, 168), Ciencias (5, 286), Historia (3, 186), Filosofía (3, 164), Artes (6, 428) y Educación física y salud (3, 144). Índice en [docs/electivos-hc/README.md](docs/electivos-hc/README.md) y seguimiento en [docs/AVANCE_ASIGNATURAS_NUEVAS.md](docs/AVANCE_ASIGNATURAS_NUEVAS.md).
- Las herramientas de verificación reconocen los códigos de los electivos (por ejemplo MA-GE3D-3y4-OAC-01) y cuentan los OA compartidos en los dos niveles; las cifras fijas de validadores y pruebas se actualizaron.
- Guías y navegación: cada electivo tiene su guía en `docs/electivos-hc/<asignatura>.md` (qué se aprende en cada clase, OA por OA, límites y fuentes) y el índice enlaza a esas guías. Las fichas y páginas de clase de los electivos traen índice de clases del OA, «Clase anterior» y «Clase siguiente», paso al OA vecino y enlace a la guía.
- Siguen abiertos: sin audio, video, imágenes, laboratorio ni software reales (todo se describe por escrito); obras, textos y fuentes reales con derechos, a cargo del docente; los títulos de las clases son una derivación mecánica del OA y no unidades oficiales; ningún cuaderno tiene revisión profesional humana ni se contrastó con la web oficial más allá del texto de los OA; la lectura independiente de Geografía, territorio y desafíos socioambientales no fue del todo a ciegas (el lector vio las claves). Los contenidos para especialistas están en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md).

## 2026-11-16 · Diccionarios de español e inglés de 1° básico a 4° medio

- Nueva carpeta `docs/diccionarios/` con un diccionario de español y uno de inglés por cada uno de los 12 niveles, enlazada desde el README principal y con un índice que muestra el vocabulario nuevo y acumulado por nivel.
- Español: sílabas, clase, significado sencillo, sinónimos, antónimos y ejemplo; los verbos traen presente, pasado (ayer) y futuro (mañana). Total: 7.095 palabras y 1.154 verbos.
- Inglés: traducción, IPA, cómo suena para hispanohablantes, significado en español y ejemplo traducido; los verbos traen pasado, y en los niveles altos incluyen verbos compuestos (phrasal verbs). Total: 4.334 palabras y 762 verbos.
- Cada nivel trae solo palabras nuevas y no repite ninguna de los anteriores (validado por `scripts/generate_dictionaries.py`, que además comprueba que las sílabas reconstruyan la palabra); pruebas en `tests/test_dictionaries.py`.
- Límites declarados: selecciones propias (no son listados oficiales ni reemplazan a la RAE o a un diccionario de inglés), escritas con asistencia de IA y sin revisión de especialistas en lingüística o idiomas; los IPA y las pronunciaciones escritas salen de memoria del autor y no se cotejaron con una fuente; no hay audio; conjugaciones irregulares y silabeo sin segunda lectura humana.

## 2026-11-16 · 3° y 4° medio (Formación General): cuaderno del estudiante de 17 asignaturas, con segunda lectura crítica

- Las clases de 3° medio (495) y 4° medio (466) de Formación General tienen cuaderno del estudiante (explicación, ejemplos resueltos, ejercicios con solucionario, actividad abierta con criterios). Como los OA con código «3y4» son idénticos en ambos niveles (67 OA, 339 clases), un solo cuaderno sirve a los dos: son 622 cuadernos únicos de Matemática, Inglés, Lengua y Literatura, Educación Ciudadana, Chile y la región latinoamericana, Mundo global, Filosofía, Seguridad y autocuidado, Bienestar y salud, Ambiente y sostenibilidad, Tecnología y sociedad, Educación Física y Salud 1 y 2, Música, Teatro, Artes Visuales y Danza.
- Se trabajó una asignatura a la vez (máximo dos): un autor y luego un lector independiente (asistido por IA, no revisión profesional) que resolvió o verificó los ejercicios y corrigió en el mismo archivo. Entre lo corregido: unos 770 ítems de Lenguaje y unos 215 de Inglés con la respuesta correcta más larga, unas 1.300 justificaciones de Educación Ciudadana, enunciados imposibles o con más de una respuesta en Danza, Filosofía y Educación Física, ejercicios de mirar el Sol y de puntero láser en Tecnología, afirmaciones de salud e institucionales inseguras y sugerencias corporales inadecuadas. Se reescribieron 67 enunciados idénticos a los de otras asignaturas y niveles.
- Las herramientas de verificación reconocen ahora los códigos de Formación General (por ejemplo FG-FILO-3M-OAC-01) y cuentan los OA compartidos en los dos niveles.
- Siguen abiertos: audio, video, mapas, imágenes y software reales; obras, textos y casos reales con derechos de autor; pueblos originarios (educador tradicional); hechos, normas y datos de salud y seguridad por contrastar con una fuente; protocolos de protección por validar con convivencia escolar; decisiones que dependen del programa oficial. Sin revisión profesional humana ni contraste con el sitio oficial del Currículum Nacional.

## 2026-11-05 · 2° medio: cuaderno del estudiante de las 11 asignaturas, con segunda lectura crítica

- Las 744 clases de 2° medio tienen cuaderno del estudiante (explicación, ejemplos resueltos, ejercicios con solucionario, actividad abierta con criterios): Matemática (55), Lengua y Literatura (146), Ciencias Naturales (85), Historia, Geografía y Ciencias Sociales (142), Inglés propuesta (66), Inglés oficial (81), Educación Física (28), Orientación (52), Música (31), Artes Visuales (30) y Tecnología (28). Las fichas de actitud y Lengua Indígena son integración transversal y no llevan cuaderno propio.
- Se trabajó una asignatura a la vez (máximo dos): un autor y luego un lector independiente (asistido por IA, no revisión profesional) que resolvió o verificó los ejercicios y corrigió en el mismo archivo. Entre lo corregido: unas 1.200 preguntas de Lenguaje y las de Inglés oficial donde la respuesta correcta era la más larga, respuestas erróneas (pulsos en Música, conteos en Inglés, una ruta de horas en Tecnología), más de 100 restas de años triviales y datos históricos imprecisos en Historia, un protocolo de imágenes íntimas que pedía guardar la imagen (Orientación), indicaciones de primeros auxilios incompletas (Educación Física), y regla de «neither…nor» y estilo indirecto mal enseñados en Inglés. Se reescribieron 5 enunciados idénticos a los de otras asignaturas.
- El análisis de alineación cubre ahora 1° básico a 2° medio, y la lista de contenidos para especialistas incluye 2° medio.
- Siguen abiertos: software y programas reales, audio, video y pronunciación, obras y textos reales con derechos de autor, pueblos originarios (educador tradicional), números de ayuda por verificar, protocolos de protección por validar con convivencia escolar, hechos y fechas históricas por contrastar con una fuente y decisiones que dependen del programa oficial. Sin revisión profesional humana ni contraste con el sitio oficial del Currículum Nacional.

## 2026-11-04 · 1° medio: tercera lectura crítica de las 11 asignaturas

- Una tercera pasada independiente (asistida por IA, no revisión profesional) releyó los 19 bloques de 1° medio, resolviendo cada ejercicio cerrado, y corrigió unas 800 ediciones puntuales: unos 95 ejercicios triviales de Historia reemplazados por preguntas de contenido, más de 150 distractores absurdos reescritos como errores plausibles de estudiante, ejercicios que regalaban la respuesta o repetían un ejemplo resuelto, preguntas con más de una respuesta válida, términos usados antes de enseñarse y datos inseguros suavizados.
- Defectos relevantes: en Lengua y Literatura una opción con « » delataba la respuesta correcta en 13 preguntas; una tabla de Historia (OA 16 clase 2) quedó incoherente tras una corrección previa y se rehízo; Inglés propuesta y oficial dejaron de compartir temas (abejas, reciclaje, huerto, ciclo del agua); `shall` en tercera persona pasó a `will`; en Inglés oficial se agregaron «and lastly» y «as a result» y se reforzó el reconocimiento de géneros; en Ciencias se acotaron experimentos con lámpara, vidrio y elástico; en Orientación se reemplazaron ejercicios de sí/no por casos con alternativas plausibles; en Educación Física se corrigió un dato imposible de porcentajes.
- Siguen abiertos, sin cambios: software, audio y pronunciación reales, obras y fuentes reales, pueblos originarios con educador tradicional, hechos y fechas sin contraste con fuente externa y decisiones que dependen del programa oficial.

## 2026-11-04 · 1° medio: cuaderno del estudiante de las 11 asignaturas, segunda lectura crítica y corrección de la puntuación al reordenar opciones

- Las 753 clases de 1° medio tienen cuaderno del estudiante (explicación, ejemplos resueltos, ejercicios con solucionario, actividad abierta con criterios), escritas en 19 bloques de trabajo: Matemática (66), Lengua y Literatura (143), Ciencias Naturales (100), Historia, Geografía y Ciencias Sociales (132), Inglés propuesta (65), Inglés oficial (80), Educación Física (28), Orientación (52), Música (32), Artes Visuales (29) y Tecnología (26). Las fichas de actitud y Lengua Indígena son integración transversal y no llevan cuaderno propio.
- Cada clase fue releída por un segundo lector independiente (asistido por IA, no revisión profesional). Corrigieron datos históricos y científicos inexactos, unas 150 consignas de Historia que citaban fuentes que no estaban en el enunciado, más de 130 preguntas de recuperación de Orientación que regalaban la definición, unas 60 de Matemática que repetían un ejemplo, errores de ortografía y gramática enseñados, riesgos de seguridad y de protección en línea, supuestos sobre la familia, y solapes de contexto entre Inglés propuesta e Inglés oficial. Se reescribieron 39 enunciados idénticos a los de otros niveles.
- Se corrigió el reordenamiento automático de opciones A/B y A/B/C: cuando una opción traía su propio «?» o «.», la puntuación se duplicaba al final («??», «..») y la opción desplazada quedaba sin su signo. Ahora cada opción conserva su puntuación al cambiar de lugar. Afecta a las preguntas de todos los niveles.
- El análisis de alineación cubre ahora 1° básico a 1° medio, y la lista de contenidos para especialistas incluye 1° medio.
- Siguen abiertos: software y programas reales, audio, video y pronunciación, obras y textos reales con derechos de autor, pueblos originarios (educador tradicional), números de ayuda por verificar, protocolos de protección por validar con convivencia escolar, hechos y fechas históricas por contrastar con una fuente y decisiones que dependen del programa oficial. Sin revisión profesional humana ni contraste con el sitio oficial del Currículum Nacional.

## 2026-11-02 · Revisión de 8° básico

- Se revisó de nuevo 8° básico: no hay fuentes citadas sin entregar, las preguntas de «une», «clasifica» y «ordena» conservan su respuesta original, el reparto de la respuesta correcta quedó equilibrado (dos opciones: A 1.285 y B 1.235; tres opciones: A 147, B 196 y C 177) y no hay billetes ni monedas inexistentes.
- Se corrigieron dos preguntas de Música (OA 07, clase 4) que decían «en esa misma encuesta» con los datos dos ejercicios antes: ahora traen sus datos.
- Los chequeos de revisión de cada nivel quedaron en un solo script, `chequeos.py`, guardado fuera del repo junto a los demás scripts de trabajo.

## 2026-11-02 · 8° básico: cuaderno del estudiante de las 11 asignaturas y segunda lectura crítica

- Las 728 clases de 8° básico tienen cuaderno del estudiante (explicación, ejemplos resueltos, ejercicios con solucionario, actividad abierta con criterios), escritas en 19 bloques de trabajo: Matemática (77), Lengua y Literatura (155), Ciencias Naturales (74), Historia (117), Inglés propuesta (65), Inglés oficial (80), Educación Física (26), Orientación (49), Música (30), Artes Visuales (29) y Tecnología (26). Las fichas de actitud y Lengua Indígena de 8° son integración transversal y no llevan cuaderno propio.
- Cada clase fue releída por un segundo lector independiente (asistido por IA, no revisión profesional) que la contrastó con el OA y el título de la clase, resolvió los ejercicios cerrados y corrigió datos falsos o dudosos, enunciados imposibles o ambiguos, ejercicios que usaban términos no enseñados o texto no entregado, alternativas absurdas, riesgos de seguridad y de protección en línea, y supuestos sobre la familia. Se cerraron vacíos frente al OA dentro de las clases existentes y se reescribieron más de 50 enunciados idénticos entre asignaturas.
- El análisis de alineación cubre ahora 1° a 8° básico, y la lista de contenidos para especialistas incluye 8° básico.
- Siguen abiertos: software y programas reales, audio, video y escucha, obras y textos reales con derechos de autor, lengua y relatos reales de cada pueblo (educador tradicional), números de ayuda por verificar, protocolos ante grooming por validar con convivencia escolar y decisiones que dependen del programa oficial. Sin revisión profesional humana ni contraste con el sitio oficial del Currículum Nacional.

## 2026-10-31 · Revisión de 7° básico y balanceo de preguntas de tres alternativas

- Se revisó de nuevo 7° básico: las referencias a «la misma tabla», «el caso anterior» y similares entregan sus datos en el ejercicio vecino, y no se hallaron billetes ni monedas inexistentes.
- En las preguntas de tres alternativas (A, B, C) la correcta caía en la B más de la mitad de las veces. Ahora el registro la reparte entre las tres posiciones, de forma determinista, igual que en las de dos alternativas.
- Las preguntas de «une», «clasifica», «ordena» y las que responden con varias letras («a = x, b = y») no se reordenan: ahí las letras son etiquetas de una lista y no alternativas. Esta protección también corrige los casos de ese tipo que el balanceo de dos alternativas pudo haber alterado.
- El script de publicación ahora se detiene si las pruebas fallan.

## 2026-10-31 · 7° básico: cuaderno del estudiante de las 11 asignaturas y segunda lectura crítica

- Las 719 clases de 7° básico tienen cuaderno del estudiante (explicación, ejemplos resueltos, ejercicios con solucionario, actividad abierta con criterios), escritas en 19 bloques de trabajo. Por primera vez entran como asignaturas propias Lengua y Literatura (147 clases) e Inglés oficial (80 clases), además de Inglés propuesta (65). Las fichas de actitud y Lengua Indígena de 7° son integración transversal y no llevan cuaderno propio.
- Cada clase fue releída por un segundo lector independiente (asistido por IA, no revisión profesional) que la contrastó con el OA y el título de la clase, resolvió los ejercicios cerrados y corrigió datos falsos o dudosos, enunciados imposibles o ambiguos, ejercicios que usaban términos no enseñados o texto no entregado, alternativas absurdas, riesgos de seguridad y de protección en línea, y supuestos sobre la familia. Se cerraron vacíos frente al OA dentro de las clases existentes y se reescribieron unos 60 enunciados idénticos entre asignaturas.
- Dos módulos se sobrescribieron por error entre autores (Inglés 6° OA 11 y 12, e Inglés oficial 7° OA 11) y se reescribieron; no quedó contenido perdido.
- El análisis de alineación cubre ahora 1° a 7° básico, y la lista de contenidos para especialistas incluye 7° básico.
- Siguen abiertos: software y programas reales, audio, video y escucha, obras y textos reales con derechos de autor, lengua y relatos reales de cada pueblo (educador tradicional), números de ayuda por verificar, anticoncepción de emergencia y decisiones que dependen del programa oficial. Sin revisión profesional humana ni contraste con el sitio oficial del Currículum Nacional.

## 2026-10-31 · Posición de la respuesta correcta en las preguntas A/B

- La revisión de 5° y 6° básico mostró que, en las preguntas con dos alternativas, la correcta estaba casi siempre en la A (por ejemplo 1.381 contra 183 en 5° básico). Ahora la posición de la correcta se decide por un valor derivado del propio enunciado y de sus dos alternativas, y la clave de respuestas se reescribe en consecuencia. Queda cerca de la mitad y la mitad, de 1° a 6° básico. Las preguntas con tres o más alternativas, las de ordenar y las cuyo «porqué» nombra una letra no se tocan.

## 2026-10-31 · 6° básico: cuaderno del estudiante de las 11 asignaturas y segunda lectura crítica

- Las 876 clases de 6° básico tienen cuaderno del estudiante (explicación, ejemplos resueltos, ejercicios con solucionario, actividad abierta con criterios), escritas en 21 bloques de trabajo con el brief ampliado con los defectos hallados en 1° a 5° básico.
- Cada clase fue releída por un segundo lector independiente (asistido por IA, no revisión profesional) que la contrastó con el OA y el título de la clase, resolvió los ejercicios cerrados y corrigió afirmaciones falsas o dudosas, ejercicios que citaban un texto no entregado, ejercicios idénticos al ejemplo resuelto, 328 ejercicios A/B con la respuesta siempre en la A, cifras irreales, riesgos de seguridad y de protección en línea, atribuciones culturales inventadas y supuestos sobre la familia. Se cerraron vacíos frente al OA dentro de las clases existentes y se reescribieron más de 60 enunciados idénticos entre asignaturas.
- El análisis de alineación cubre ahora 1° a 6° básico, y la lista de contenidos para especialistas incluye 6° básico.
- Siguen abiertos: software y programas reales, audio, video y escucha de música, obras de arte y textos reales con derechos de autor, lengua y relatos reales de cada pueblo (educador tradicional), números de ayuda por verificar y decisiones que dependen del programa oficial. Sin revisión profesional humana ni contraste con el sitio oficial del Currículum Nacional.

## 2026-10-31 · 5° básico: revisión posterior del cuaderno

- Se revisó de nuevo el cuaderno de 5° básico: las 11.817 respuestas con cálculo siguen verificadas por el validador, y se buscaron ejercicios que citan un texto, imagen o tabla que el enunciado no entrega.
- Se corrigieron 6 ejercicios de Inglés (comprensión oral, OA 02, OA 04 y OA 08) que decían «en el texto de Ines / del cartero / del sándwich / del huerto / anterior» sin entregar el texto: ahora cada uno trae su pasaje.
- Los montos de dinero de Matemática (billetes de $1.000 a $20.000 y monedas de $10, $50, $100 y $500) coinciden con las denominaciones en circulación en Chile; sigue pendiente su contraste con una fuente oficial del Banco Central.
- Siguen abiertas las mismas limitaciones: sin revisión profesional humana y sin contraste con el sitio oficial del Currículum Nacional.

## 2026-10-30 · 5° básico: cuaderno del estudiante de las 11 asignaturas y segunda lectura crítica

- Las 844 clases de 5° básico tienen cuaderno del estudiante (explicación, ejemplos resueltos, ejercicios con solucionario, actividad abierta con criterios), escritas en 22 bloques de trabajo con el brief ampliado con los defectos hallados en 1° a 4° básico.
- Cada clase fue releída por un segundo lector independiente (asistido por IA, no revisión profesional) que la contrastó con el OA y el título de la clase, resolvió los ejercicios cerrados y corrigió afirmaciones falsas (rima asonante, virus y célula, adobe y teja como prueba de lo colonial), unos 190 ejercicios de Lenguaje que citaban un texto no entregado, ejercicios idénticos al ejemplo resuelto, cifras irreales, riesgos de seguridad y de protección en línea, ritos y atribuciones culturales inventados, y estereotipos. Se cerraron vacíos frente al OA dentro de las clases existentes y se reescribieron 53 enunciados de definición idénticos entre asignaturas.
- El análisis de alineación cubre ahora 1° a 5° básico, y la lista de contenidos para especialistas incluye 5° básico. A diferencia de 4° básico, no se halló un desajuste entre el texto del OA y los títulos de las clases que obligara a cambiar el contenido.
- Siguen abiertos: software y programas reales (hojas de cálculo, geometría, presentaciones), audio, video y escucha de música, obras de arte y textos reales con derechos de autor, lengua y relatos reales de cada pueblo (educador tradicional), y decisiones que dependen del programa oficial. Sin revisión profesional humana.

## 2026-10-30 · 4° básico: cuaderno del estudiante de las 11 asignaturas y segunda lectura crítica

- Las 811 clases de 4° básico tienen cuaderno del estudiante (explicación, ejemplos resueltos, ejercicios con solucionario, actividad abierta con criterios), escritas en 21 bloques de trabajo con el brief ampliado con los defectos hallados en 1° a 3° básico.
- Cada clase fue releída por un segundo lector independiente (asistido por IA, no revisión profesional) que la contrastó con el OA y el título de la clase, resolvió los ejercicios cerrados y corrigió respuestas falsas (99 − 45, ruta del nervio óptico, cifras del interior de la Tierra), datos inseguros, ejercicios no enseñados, textos que no se entregaban, aritmética fuera de nivel y riesgos de seguridad. Se cerraron vacíos frente al OA dentro de las clases existentes (ortografía de Lenguaje OA 21, hojas de cálculo de Tecnología OA 05, entre otros) y se reescribieron 70 enunciados de definición idénticos entre asignaturas.
- Se documenta un desajuste del currículo: en Lenguaje (OA 11 a 18) y en Lengua y Cultura (OA 10 a 16) el texto del OA no coincide con los títulos de las clases. No se corrigió; se anota en el análisis de alineación.
- El análisis de alineación cubre ahora 1° a 4° básico, y la lista de contenidos para especialistas incluye 4° básico.
- Siguen abiertos: escucha de al menos 20 músicas, 45 obras de arte al año, textos reales con derechos de autor, lengua y relatos reales de cada pueblo (educador tradicional), software, audio y video, y decisiones que dependen del programa oficial. Sin revisión profesional humana.

## 2026-10-30 · 3° básico: cuaderno del estudiante de las 11 asignaturas y segunda lectura crítica

- Las 757 clases de 3° básico tienen cuaderno del estudiante (explicación, ejemplos resueltos, ejercicios con solucionario, actividad abierta con criterios), escritas en 21 bloques de trabajo con el brief ampliado con los defectos más frecuentes de 1° y 2° básico.
- Cada clase fue releída por un segundo lector independiente (asistido por IA, no revisión profesional) que la contrastó con el OA y el título de la clase, resolvió cada ejercicio cerrado y corrigió errores de respuesta, datos falsos o dudosos, ejercicios no enseñados, aritmética fuera de nivel y riesgos de seguridad. Se cerraron vacíos frente al OA dentro de las clases existentes y se reescribieron 79 enunciados de definición idénticos entre asignaturas.
- El análisis de alineación cubre ahora 1°, 2° y 3° básico, y la lista de contenidos para especialistas incluye 3° básico. El teléfono 147 (Fono Niños de Carabineros) se confirmó en ChileAtiende.
- Siguen abiertos: escucha de al menos 20 músicas, 45 obras de arte al año, textos reales con derechos de autor, lengua y relatos reales de cada pueblo (educador tradicional), software, audio y video, y decisiones que dependen del programa oficial. Sin revisión profesional humana.

## 2026-10-30 · 2° básico: cuaderno del estudiante de las 11 asignaturas y segunda lectura crítica

- Las 721 clases de 2° básico tienen cuaderno del estudiante (explicación, ejemplos resueltos, ejercicios con solucionario, actividad abierta con criterios): 701 nuevas en 20 bloques de trabajo y las 20 de Matemática OA 1 a 5 existentes.
- Cada clase fue releída por un segundo lector independiente (asistido por IA, no revisión profesional) que la contrastó con el OA y el título de la clase, resolvió cada ejercicio cerrado y corrigió errores de respuesta, datos falsos o dudosos, ejercicios no enseñados, contenido de otros niveles y riesgos de seguridad. Se cerraron vacíos frente al OA dentro de las clases existentes (por ejemplo la anécdota y el relato de hechos en Lenguaje, o los pueblos chango, rapa nui y huilliche en Historia).
- Se reescribieron 50 enunciados de definición idénticos entre asignaturas. El análisis de alineación cubre ahora 1° y 2° básico, y la lista de contenidos para especialistas incluye 2° básico.
- Siguen abiertos: obras y textos reales con derechos de autor (Lenguaje, Artes, Música), lengua y eventos reales de cada pueblo (educador tradicional), software educativo, y tres decisiones que dependen del programa oficial (reloj de 24 horas, 1 m = 100 cm, aristas y vértices). Sin revisión profesional humana.

## 2026-10-30 · 1° básico: vacíos de cobertura frente al OA cerrados

- Inglés OA 3 (contraste /w/-/th/) y OA 7 (ocupaciones y comida), Tecnología OA 3 (fibras y plásticos) y OA 6 (libro digital, simulador, interactivo y creativo) se incorporaron a las clases existentes, reemplazando ejercicios repetitivos sin aumentar su número.
- En Historia se reemplazaron las restas de años de cuatro cifras, fuera del rango numérico del nivel, por comparación, orden de fechas y saltos cortos.
- Siguen abiertos Lenguaje OA 9 y 17 (obras completas y poemas de autor, por derechos de autor) y la lengua indígena real, que corresponde a un educador o educadora tradicional. Sin revisión profesional humana.

## 2026-10-30 · 1° básico: segunda lectura crítica de las 691 clases

- Cada una de las 691 clases de 1° básico fue releída por un segundo lector independiente (asistido por IA, no revisión profesional): contrastó el cuaderno con el OA y el título de la clase, resolvió cada ejercicio cerrado y corrigió en el mismo archivo errores de respuesta, datos falsos o dudosos, contradicciones internas, ejercicios no enseñados, contenido de otros niveles (multiplicación, centímetros, restas de años) y riesgos de seguridad.
- El resumen por asignatura y los vacíos de cobertura frente al OA que no se resolvieron (Inglés OA 3 y 7, Tecnología OA 3 y 6, obras completas de Lenguaje, lengua indígena real) quedan en [Análisis de alineación](docs/ANALISIS_ALINEACION.md); los contenidos para especialistas, en [Revisión profesional pendiente](docs/REVISION_PENDIENTE_CUADERNOS.md).

## 2026-10-30 · Análisis de alineación con el OA oficial (1° básico)

- Nuevo `scripts/audit_alignment.py` y página [Análisis de alineación](docs/ANALISIS_ALINEACION.md): contrasta cada cuaderno con el texto oficial del OA y el título de la clase planificada, mide la legibilidad y ordena las clases para lectura prioritaria. Es una heurística de triage; sobre-marca (sobre todo Inglés) y lo declara.
- Se leyeron manualmente ocho clases marcadas contra su OA; todas resultaron coherentes. La lectura completa de las 691 clases por una persona sigue pendiente.
- Se documenta en el estándar de calidad el protocolo por nivel (insumo oficial, validación, alineación, lectura de marcadas, revisión profesional, publicación).

## 2026-10-30 · Panel de cobertura más claro

- El panel de cobertura del material del estudiante usa ahora las **clases desarrolladas** como denominador y muestra «Pendientes» y «Estado» por nivel; las experiencias integradas de habilidades y actitudes se informan aparte. Con esto 1° básico figura como **completo** (691 de 691), en vez de parecer parcial por contar 343 experiencias integradas que no son clases propias.

## 2026-10-30 · Cuaderno del estudiante: 1° básico completo (11 asignaturas)

- Las 691 clases desarrolladas de 1° básico, en sus once asignaturas (Lenguaje, Matemática, Ciencias Naturales, Historia, Artes Visuales, Música, Educación Física, Orientación, Tecnología, Inglés y Lengua y Cultura de los Pueblos Originarios), publican cuaderno del estudiante con explicación, ejemplos resueltos, ejercicios con solucionario y actividad abierta con criterios. El total del proyecto sube a 711 clases con cuaderno.
- Los cuadernos se redactaron por bloques de OA en paralelo y se validaron con `scripts/check_student_module.py` y `scripts/validate_student_lessons.py`.
- El validador ahora trata un enunciado idéntico entre asignaturas distintas como error; las 28 repeticiones detectadas se contextualizaron por asignatura. Dentro de una misma asignatura se admite como repaso y se informa en el panel de cobertura.
- Nueva página [Revisión profesional pendiente de los cuadernos](docs/REVISION_PENDIENTE_CUADERNOS.md), con los contenidos que los autores marcaron para revisión especializada. **Ninguna clase tiene revisión profesional.**

## 2026-10-30 · Cuaderno del estudiante: lote 7 (1° básico, Matemática OA 19 y 20)

- Las 9 clases de `MA01 OA 19` y `MA01 OA 20` (recolección de datos y pictogramas) publican cuaderno del estudiante. Con este lote **Matemática de 1° básico queda completa con cuaderno** (20 OA y 83 clases); siguen pendientes las otras diez asignaturas del nivel.
- Las respuestas calculadas por el generador ahora muestran el cálculo realizado en su explicación.
- Sin revisión profesional.

## 2026-10-30 · Cuaderno del estudiante: lote 6 (1° básico, Matemática OA 15 a 18)

- Las 16 clases de `MA01 OA 15` a `MA01 OA 18` (líneas rectas y curvas, duración con unidades no estandarizadas, secuencia temporal y longitud) publican cuaderno del estudiante con ejemplos resueltos, ejercicios con solucionario y actividad abierta con criterios.
- 1° básico acumula 74 clases con cuaderno; siguen pendientes Matemática OA 19 y 20 y las otras diez asignaturas. Sin revisión profesional.

## 2026-10-29 · Cuaderno del estudiante: lote 5 (1° básico, Matemática OA 12 a 14)

- Las 12 clases de `MA01 OA 12` a `MA01 OA 14` (igualdad y equilibrio, posición y lenguaje espacial, figuras 2D y cuerpos 3D) publican cuaderno del estudiante con ejemplos resueltos, ejercicios con solucionario y actividad abierta con criterios.
- 1° básico acumula 58 clases con cuaderno; siguen pendientes Matemática OA 15 a 20 y las otras diez asignaturas. Sin revisión profesional.

## 2026-10-29 · Cuaderno del estudiante: lote 4 (1° básico, Matemática OA 9 a 11)

- Las 14 clases de `MA01 OA 09` a `MA01 OA 11` (problemas de sumar y restar, operaciones inversas y patrones) publican cuaderno del estudiante con ejemplos resueltos, ejercicios con solucionario y actividad abierta con criterios.
- 1° básico acumula 46 clases con cuaderno; siguen pendientes Matemática OA 12 a 20 y las otras diez asignaturas. Sin revisión profesional.

## 2026-10-29 · Cuaderno del estudiante: lote 3 (1° básico, Matemática OA 4 a 8)

- Las 20 clases de `MA01 OA 04` a `MA01 OA 08` (comparar y ordenar hasta 20, estimar, componer, cálculo mental y decenas y unidades) publican cuaderno del estudiante con ejemplos resueltos, ejercicios con solucionario y actividad abierta con criterios.
- El validador detectó y obligó a corregir una resta con nueve ejercicios de la misma plantilla y enunciados repetidos entre cursos.
- 1° básico queda con 32 clases con cuaderno; restan Matemática OA 9 a 20 y las otras diez asignaturas. Sin revisión profesional.

## 2026-10-29 · Cuaderno del estudiante: lote 2 (1° básico, Matemática OA 1 a 3)

- Se inicia el recorrido nivel por nivel desde 1° básico: las 12 clases de `MA01 OA 01` a `MA01 OA 03` (conteo con saltos, ordinales y números hasta 20) publican explicación, ejemplos resueltos, ejercicios con solucionario y actividad abierta con criterios.
- El validador acepta justificaciones de tres palabras para esta etapa inicial, siempre con respuesta y verificación aritmética cuando corresponde.
- Quedan pendientes las demás clases de 1° básico (Matemática OA 4 a 20 y las otras diez asignaturas) antes de pasar a 2° básico; ningún cuaderno tiene revisión profesional.

## 2026-10-29 · Cuaderno del estudiante: lote 1 (2° básico, Matemática OA 1 a 5)

- Se añade la capa `scripts/student_lessons.py` y su primer lote de contenido: las 20 clases de `MA02 OA 01` a `MA02 OA 05` publican explicación, ejemplos resueltos, 17 ejercicios o preguntas con respuesta razonada por clase, errores frecuentes, autoevaluación y una actividad abierta con criterios.
- En esas clases el insumo, la consigna y la referencia de respuesta proceden del cuaderno y dejan de elegirse por palabras clave; se corrige el caso de descomposición aditiva que recibía tarjetas sin relación con el OA.
- Nuevo validador `scripts/validate_student_lessons.py` (estructura, mínimos, respuestas aritméticas recalculadas, enunciados repetidos y plantillas dominantes), integrado en CI.
- Nuevos paneles generados: [cobertura real del material del estudiante](docs/COBERTURA_ESTUDIANTE.md) y [auditoría de contenido](docs/AUDITORIA_CONTENIDO.md) con la línea base reproducible de repetición de consignas.
- Aclaración editorial: “desarrollada” describe la planificación docente. Sólo 20 de 12.997 clases tienen cuaderno del estudiante y ninguna tiene revisión profesional; el resto permanece pendiente.

## 2026-10-03 · Separación estricta por instrumento

- `docs/EVALUACIONES_COMPLEMENTARIAS.md` y `docs/ENSAYOS_EJEMPLO.md` dejan de concatenar instrumentos y pasan a ser índices breves.
- Cada uno de los trece Markdown individuales contiene ahora su propia explicación, historia, rutas, matriz, muestras, claves, rúbricas, cálculo y decisiones pedagógicas.
- Las guías individuales ya no enlazan un banco Markdown común para encontrar sus muestras: toda la lectura permanece dentro del archivo del instrumento seleccionado.
- Los PDF pasan de 51 a 64 para publicar un archivo independiente por instrumento, además de los índices y compilaciones curriculares existentes.
- Se añade una prueba automática que impide volver a insertar secciones de instrumentos dentro de los dos Markdown generales.

## 2026-10-03 · Guías individuales, trayectoria PAES y cobertura honesta

- Se retira de las superficies pedagógicas actuales el rótulo **Prompt Maestro**, porque describe una instrucción de trabajo con IA y no una categoría educativa; lo reemplaza un estado de implementación organizado por ocho capacidades, con evidencia y límites.
- Cada uno de los trece instrumentos o familias recibe su propio Markdown extenso y navegable, además de una versión HTML generada y un índice común para docentes.
- PAES deja de aparecer como contenido aislado de 4° medio: Competencia Lectora, M1, M2, Ciencias e Historia recorren antecedentes de básica, consolidación, razonamiento y transferencia en media mediante OA y clases existentes.
- La progresión PAES se rotula como correspondencia pedagógica inferida y se distingue del temario oficial vigente; enlazar un OA como antecedente no significa afirmar que sea contenido directo de la prueba.
- Las 45 piezas de tres tareas dejan de llamarse ensayos y pasan a llamarse **muestras breves calculables**. Se declara cobertura parcial y se fija el criterio futuro: matriz por versión y tareas para todos sus contenidos antes de usar “ensayo completo”.
- Las páginas de instrumentos incorporan una composición visual más clara: identidad del instrumento, aviso de trayectoria, secciones editoriales, rutas multinivel, cobertura visible y acceso directo a la guía individual.
- Las compilaciones PDF incorporan las trece guías, el índice y el nuevo estado de implementación; Markdown continúa enlazando Markdown y HTML enlazando HTML.
- Se añade una memoria operativa interna en `scripts/CONTINUIDAD_TRABAJO.md` para conservar requisitos, decisiones y criterios de aceptación cuando la conversación se compacte; no se publica en el portal.

## 2026-10-03 · Centro visible de evaluaciones y ensayos conectados

- Se amplía la documentación de los trece instrumentos o familias: definición, motivo de existencia, historia, antecesores, responsable, primera aplicación, periodicidad, diseño, lectura de resultados, límites y uso docente, siempre con fuentes institucionales.
- Se incorporan dos omisiones del panorama anterior: **Impulso Lector 2026**, separado de SIMCE y organizado en precursores, comprensión y fluidez, y la familia de **Estudios Nacionales** muestrales de lectura, escritura, formación ciudadana, inglés y competencias técnico-profesionales.
- Los ensayos originales pasan de 37 a 45 variantes; los ocho ejemplos nuevos conservan cálculo didáctico 0–4, criterios visibles, clases existentes, intervención y reevaluación, sin simular escalas oficiales.
- Las páginas dejan de ofrecer una lista genérica de OA: cada variante incorpora una ruta visual **preparar → enseñar/practicar → comprobar**, con nombre del contenido, clase existente exacta, fase, evidencia, intervención y reevaluación.
- El estado del Prompt Maestro pasa de quince etiquetas resumidas a una matriz completa de treinta bloques con evidencia visible, resultado concreto y trabajo pendiente.
- El diseño web incorpora navegación interna, datos esenciales, líneas de tiempo, tarjetas de antecedentes, paneles de resultados/límites y rutas curriculares adaptables a móvil.
- Se crea una entrada inequívoca llamada **Evaluaciones complementarias** desde la portada, la documentación, competencias y los doce niveles; ya no es necesario conocer la palabra técnica “marcos”.
- PAES, SIMCE, DIA, PISA, TIMSS, PIRLS, ERCE, ICILS, ICCS, ECES y evaluación interna tienen páginas identificables con propósito, población, documentos institucionales, estado real y límites.
- Cada variante escolar documentada enlaza OA, contenidos y clases existentes como referencias pedagógicas; comprensión lectora reúne PAES Lectora, SIMCE Lectura, DIA, PISA Lectura, PIRLS y ERCE sin tratarlas como equivalentes.
- Se publican 45 miniensayos originales con clave, rúbrica, cálculo interactivo de 0 a 4 puntos y decisión posterior; ningún resultado se convierte artificialmente en escala oficial.
- Las descargas pasan de 49 a 51 PDF: se agregan una guía docente de instrumentos/brechas/estado y una compilación completa de los 45 ensayos.
- El informe de brechas previo se conserva como línea base histórica y se añade un estado actual que indica brecha cerrada, parcial y acción pendiente, además de una tabla explícita para todos los bloques del prompt maestro.
- Markdown enlaza documentación Markdown; HTML enlaza páginas HTML. Los JSON permanecen como soporte técnico y no como interfaz docente.

## 2026-10-02 · Competencias y marcos legibles para docentes

- Los archivos JSON dejan de ser la interfaz pública: permanecen como fuente técnica validada, mientras habilidades, progresiones, marcos y tareas se presentan en páginas pedagógicas navegables.
- Se publica una respuesta directa sobre PAES, SIMCE, PISA, TIMSS y PIRLS que distingue qué se implementó, qué relación es oficial o inferida, cuántas tareas existen y qué afirmaciones no corresponden.
- Las seis tareas originales ahora tienen fichas completas con estímulo, consigna, respuesta, solución explicada, criterios, rúbrica, prerrequisitos, OA y enlaces a clases existentes.
- El README y el centro documental enlazan guías Markdown para docentes; el sitio enlaza sus equivalentes HTML, sin obligar a interpretar identificadores técnicos.
- La validación automática impide que las vistas docentes vuelvan a enlazar JSON como lectura principal o exhiban tipos internos sin traducir.

## 2026-10-02 · Novedades públicas sin caché obsoleta

- La portada solicita `catalog.json` y `updates.json` sin reutilizar respuestas almacenadas, de modo que una publicación nueva sea visible inmediatamente después del despliegue.
- El generador calcula una versión corta desde `app.js`, `catalog.json` y `updates.json`; `index.html` la agrega tanto al script como a cada solicitud de datos, por lo que el CDN no puede confundir una publicación nueva con la anterior.
- La validación automática comprueba el contrato de actualización tanto en el script como en la portada y evita que vuelva a publicarse un sitio que oculte contenido reciente.
- Se conserva el historial completo: esta corrección no sustituye ni reescribe las entradas que explican la capa longitudinal y el flujo de formatos.

## 2026-10-02 · Flujo versionado y estándares Markdown, HTML y PDF

- Se documenta el ciclo completo fuente → versión → regeneración → validación → `main` → CI → GitHub Pages, incluyendo responsables, estados, rollback y comprobación posterior al despliegue.
- Se establece Markdown como representación canónica de lectura; los enlaces internos Markdown→Markdown y HTML→HTML pasan a verificarse en todo el repositorio, sin mezclar superficies.
- Los 3.047 documentos Markdown quedan sujetos a un contrato visual automatizado: UTF-8, un solo H1, jerarquía de títulos, bloques cercados balanceados, enlaces no vacíos y navegación interna coherente.
- Las 49 compilaciones PDF se declaran salidas derivadas del Markdown canónico, con versión documental visible, metadatos, índice, marcadores, enlaces, fuentes únicas y validación de lectura; nunca se editan manualmente.

## 2026-10-02 · README principal con mapa de la capa longitudinal

- El README principal enumera ahora el contenido nuevo con sus cifras verificables y sus fuentes editables: 86 habilidades, 6 progresiones, 36 etapas, 43 enlaces a 37 OA distintos, 5 relaciones interdisciplinarias, 8 patrones de error y 6 tareas originales.
- Se documenta la conexión completa `LE04 OA 04` → clases existentes → progresión → habilidades → tarea → observación → posible patrón → intervención con el mismo OA → reevaluación en una situación nueva.
- Se distingue en el punto de entrada del repositorio qué proviene del currículo oficial, qué es una inferencia pedagógica revisable y qué es una propuesta propia del proyecto.
- La validación automática exige que el README conserve el inventario, las fuentes y la explicación de reutilización; una futura ampliación no puede quedar oculta solo en archivos técnicos.

## 2026-10-02 · Competencias, evidencia y evaluación longitudinal

- Se agrega una taxonomía transversal versionada y seis progresiones demostrativas desde 1° básico hasta 4° medio, enlazadas a OA y clases existentes sin modificar el currículo.
- Se incorporan un banco inicial de tareas originales, esquemas JSON, patrones de error, intervenciones y un ciclo determinista de observación, hipótesis, práctica, reevaluación y transferencia.
- PAES, SIMCE, PISA, TIMSS, PIRLS y evaluaciones internas se modelan como marcos desacoplados con fuente, versión, alcance, limitaciones y correspondencias pedagógicas explícitamente inferidas.
- Se publica una vista web para estudiantes y docentes, con evidencia sintética trazable y sin porcentajes de dominio ficticios.
- CI, Pages y controles de seguridad se separan en workflows con permisos mínimos, acciones fijadas por SHA, matrices de Python y verificación de reproducibilidad.
- La portada publica automáticamente las tres novedades más recientes con fecha, resumen y acceso al historial; CI impide que esta vista quede desincronizada del changelog.

## 2026-10-01 · Apps de apoyo del aprendizaje en 5° básico

- Se analizan Pañuelo al Viento, Mi Aventura con el Violín y Mi Aventura con la Guitarra antes de integrarlas como recursos opcionales para niñas y niños alrededor de los 10 años.
- Se modifican siete clases de 5° básico: dos de `EF05 OA 05` y cinco de Música (`MU05 OA 01`, `03`, `04`, `07` y `08`), sin alterar los conteos curriculares.
- Cada integración declara propósito, mediación adulta o docente, evidencia válida, límites y una alternativa equivalente sin aplicación, dispositivo o instrumento propio.
- Se publica una guía de correspondencia curricular y se incorpora la misma información en las fichas Markdown, las guías de asignatura y GitHub Pages.

## 2026-10-01 · Enumeraciones completas en el README

- La sección “De dónde sale el contenido” incorpora las reconstrucciones de 3° y 4° medio, sus cifras, fuentes oficiales y separación entre OA oficial y explicación pedagógica interna.
- Una nueva validación estructural exige los doce índices de nivel en cada sección del README que presenta un recorrido completo; una enumeración truncada ya no puede pasar CI.
- Se conserva el historial anterior sin reescribir afirmaciones fechadas.

## 2026-10-01 · Coherencia integral del README y el syllabus

- Se corrige la contradicción del README que ubicaba las 8.841 clases desarrolladas y las 4.156 experiencias integradas dentro de “No es”, pese a declararlas como estado actual en el resto de la documentación.
- Las rutas docentes, el procedimiento de uso, la lista documental y el pie del README incluyen ahora 3° y 4° medio, sin terminar artificialmente en 2° medio.
- El syllabus completa su estructura por nivel desde 7° básico hasta 4° medio con OA, clases, integraciones y enlaces a las 149 guías verificables.
- Los validadores comprueban que el README no vuelva a contradecir sus cifras actuales y que las superficies principales mantengan alcance, terminología y enlaces coherentes.

## 2026-10-01 · Conteos inequívocos y explicación OA por OA en 3° y 4° medio

- Se corrige la terminología vigente: 12.997 corresponde a registros pedagógicos, compuestos por 8.841 clases disciplinares y 4.156 experiencias de integración transversal; estas últimas no son clases independientes.
- Las 18 guías de 3° medio y las 17 de 4° medio incorporan explicación pedagógica para cada OA: significado para la enseñanza, punto de entrada, conceptos explícitos, progresión, evidencia y fuente oficial.
- Los índices de ambos niveles explicitan qué está resuelto —desarrollo interno y 0 pendientes— y qué continúa pendiente: revisión profesional, pilotaje y certificación externa.
- El índice curricular distingue clases, experiencias integradas y propuestas pendientes, y los validadores impiden que vuelvan a omitirse las explicaciones OA por OA.

## 2026-10-01 · 4° medio completo y trayectoria escolar cerrada

- Desarrollo de los 91 OA de Formación General de 4° medio en 466 clases pedagógicas distribuidas en diecisiete denominaciones curriculares.
- Cada ficha conserva la fuente oficial del OA y distingue la prescripción curricular de la progresión, los criterios, los recursos y las decisiones pedagógicas internas.
- El catálogo queda en 8.841 clases desarrolladas y 4.156 experiencias integradas: 12.997 propuestas, 2.823 OA y 0 pendientes desde 1° básico hasta 4° medio.
- Publicación del índice de nivel, mapa técnico, vista web y diecisiete guías de asignatura de 4° medio, con continuidad explícita desde 3° medio y orientación de egreso.
- Sincronización de documentación vigente, plan maestro, portal, cobertura, estado editorial, roadmap, metodología, pruebas y validadores. La revisión profesional y el pilotaje de aula continúan pendientes.

## 2026-10-01 · 3° medio completo

- Desarrollo de los 85 OA y 419 clases restantes en dieciséis denominaciones de Formación General, conservando los 13 OA y 76 clases ya desarrollados de Matemática y Lengua y Literatura.
- 3° medio alcanza 98 OA, 495 clases desarrolladas, dieciocho guías de asignatura y 0 propuestas pendientes.
- Cada ficha enlaza su OA oficial de Currículum Nacional y separa la fuente oficial de la progresión, los criterios y las decisiones pedagógicas internas.
- Estado global actualizado a 8.375 clases desarrolladas y 4.156 experiencias integradas; las 466 propuestas pendientes corresponden a 4° medio.
- Sincronización de catálogo, plan maestro, portal, cobertura, estado editorial, roadmap, metodología, pruebas y validadores. La revisión humana y el pilotaje continúan pendientes.

## 2026-10-01 · Matemática y Lengua y Literatura de 3° medio

- Desarrollo de los 4 OA de Matemática de Formación General en 17 clases sobre números complejos, incerteza y probabilidad condicional, modelos exponenciales y logarítmicos y relaciones métricas de la circunferencia.
- Desarrollo de los 9 OA de Lengua y Literatura en 59 clases sobre interpretación y efecto estético, géneros discursivos y comunidades digitales, recursos multimodales, producción, diálogo e investigación ética.
- Cada ficha conserva la fuente oficial del OA y distingue los criterios de progresión pedagógica interna; el nivel mantiene 419 propuestas pendientes y revisión humana pendiente.
- Publicación del índice parcial, mapa técnico, vista web y dos guías de asignatura de 3° medio, con continuidad explícita desde 2° medio.
- Estado global actualizado a 7.956 clases desarrolladas y 4.156 experiencias integradas; quedan 885 propuestas pendientes entre 3° y 4° medio.

## 2026-09-30 · 2° medio completo

- Se completaron Ciencias Naturales, Historia, Inglés e Inglés (Propuesta) con 374 clases disciplinares y 217 experiencias integradas nuevas.
- Se completaron Artes Visuales, Música, Educación Física y Salud, Orientación y Tecnología con 169 clases disciplinares y 117 experiencias integradas nuevas.
- 2° medio alcanza 744 clases desarrolladas, 456 experiencias integradas y 0 propuestas pendientes en sus once denominaciones.
- El proyecto suma 7.880 clases desarrolladas y 4.156 experiencias integradas; desde 1° básico hasta 2° medio hay diez niveles consecutivos con desarrollo interno completo.
- Se añadieron nueve guías y se reconciliaron README, portal, cobertura, estado editorial, roadmap, metodología, syllabus, validadores y plan maestro. La revisión humana continúa pendiente.

## 2026-09-30 · Matemática y Lengua y Literatura de 2° medio

- Se desarrollaron los 36 OA disciplinares de ambas asignaturas en 201 clases específicas: 55 de Matemática y 146 de Lengua y Literatura.
- Se integraron 29 OA de habilidades y actitudes mediante 122 experiencias: 89 en Matemática y 33 en Lengua y Literatura.
- Se publicaron el índice, el mapa técnico, la vista web y dos guías de asignatura de 2° medio, manteniendo explícitas las 877 propuestas pendientes del resto del nivel.
- El proyecto suma 7.337 clases desarrolladas y 3.822 experiencias integradas; la revisión humana continúa pendiente.

## 2026-09-30 · 1° medio completo

- Se completaron Artes Visuales, Música, Educación Física y Salud, Orientación y Tecnología con 167 clases disciplinares y 117 experiencias integradas nuevas.
- 1° medio alcanza 753 clases desarrolladas, 456 experiencias integradas y 0 propuestas pendientes en sus once denominaciones.
- El proyecto suma 7.136 clases desarrolladas y 3.700 experiencias integradas; desde 1° básico hasta 1° medio hay nueve niveles consecutivos con desarrollo interno completo.
- Se añadieron cinco guías y se reconciliaron README, portal, cobertura, estado editorial, roadmap, metodología, syllabus, validadores y plan maestro.

## 2026-09-30 · Cuatro nuevas asignaturas desarrolladas de 1° medio

- Se completaron Ciencias Naturales, Historia, Geografía y Ciencias Sociales, Inglés e Inglés (Propuesta) de 1° medio con 377 clases disciplinares y 217 experiencias integradas nuevas.
- El nivel alcanza 586 clases desarrolladas, 339 experiencias integradas y conserva 284 propuestas secuenciadas en cinco asignaturas.
- El total del proyecto queda en 6.969 clases desarrolladas y 3.583 experiencias integradas; se añadieron cuatro guías y se sincronizaron portal, README, estado editorial, roadmap, cobertura y validadores.

## 2026-09-30 — Matemática y Lengua y Literatura de 1° medio

- Desarrollo completo de los 15 OA disciplinares de Matemática en 66 clases y 21 OA transversales mediante 89 experiencias integradas.
- Desarrollo completo de los 24 OA disciplinares de Lengua y Literatura en 143 clases y 8 OA de actitudes mediante 33 experiencias integradas.
- Publicación del índice parcial de 1° medio, mapa técnico, vista web y dos guías de asignatura con continuidad desde 8° básico.
- Estado global actualizado a 6.592 clases desarrolladas y 3.366 experiencias integradas; las otras asignaturas de 1° medio conservan 878 propuestas secuenciadas y el nivel no se declara completo.

## 2026-09-30 — Navegación completa y coherencia del README principal

- Incorporación de badges, secciones disciplinares y enlaces directos para 7° y 8° básico; el README principal ahora informa y enlaza las 92 guías resueltas de 1° a 8°.
- Corrección de rutas incompletas que sólo orientaban a docentes de 1° a 3°, del flujo de mejora limitado hasta 5° y de la referencia obsoleta a seis asignaturas desarrolladas de 8°.
- Separación explícita entre los ocho niveles completos y las 3.370 propuestas futuras de 1° a 4° medio.
- Nuevo control automático que exige en el README el índice y cada guía de asignatura de los ocho niveles completos, además de comprobar sus enlaces locales.

## 2026-09-30 — 8° básico completo

- Desarrollo de las seis asignaturas restantes: Educación Física y Salud (26 clases), Orientación (49), Tecnología (26), Inglés (80), Inglés (Propuesta) (65) y Lengua Indígena (43).
- Integración de 65 experiencias transversales nuevas en Educación Física y Salud, Inglés y Tecnología, observables dentro del contenido y sin contarlas como clases adicionales.
- Cierre del nivel en 771 clases desarrolladas, 430 experiencias integradas, 253 OA, doce denominaciones curriculares y 0 propuestas pendientes.
- Publicación de seis guías nuevas y consolidación del índice, mapa técnico, syllabus, plan maestro, cobertura y GitHub Pages para declarar completos los niveles de 1° a 8° básico.
- Estado global actualizado a 6.383 clases desarrolladas y 3.244 experiencias integradas; la revisión humana especializada continúa pendiente.

## 2026-09-30 — Ciencias, Historia, Artes y Música de 8° básico

- Desarrollo completo de Ciencias Naturales en 74 clases disciplinares y 89 experiencias integradas, con experimentación, modelos, evidencia y resguardos de seguridad.
- Desarrollo completo de Historia, Geografía y Ciencias Sociales en 117 clases disciplinares y 91 experiencias integradas, con fuentes, contextualización, contraste y argumentación histórica.
- Desarrollo completo de Artes Visuales en 29 clases disciplinares y 33 experiencias integradas, y de Música en 30 clases disciplinares y 37 experiencias integradas, con creación, interpretación, apreciación y reflexión específicas.
- Publicación de cuatro guías nuevas y actualización del índice, mapa técnico y GitHub Pages: 8° queda con seis asignaturas desarrolladas, 482 clases, 365 integraciones y 354 propuestas pendientes.
- Estado global actualizado a 6.094 clases desarrolladas y 3.179 experiencias integradas; la revisión humana especializada continúa pendiente.

## 2026-09-30 — Matemática y Lengua y Literatura de 8° básico

- Desarrollo completo de los 17 OA disciplinares de Matemática en 77 clases y 19 OA transversales en 82 experiencias integradas.
- Desarrollo completo de los 26 OA disciplinares de Lengua y Literatura en 155 clases y 8 OA transversales en 33 experiencias integradas, incorporando el piloto previo dentro del recorrido completo.
- Publicación del índice de 8°, dos guías de asignatura, mapa técnico y vista específica en GitHub Pages, con continuidad explícita desde 7° básico.
- Estado global actualizado a 5.844 clases desarrolladas y 2.929 experiencias integradas; 8° conserva 854 propuestas pendientes en las demás asignaturas.

## 2026-09-30 — 7° básico completo

- Cierre de las doce denominaciones curriculares en 760 clases disciplinares, 515 experiencias transversales integradas, 275 OA y 0 propuestas pendientes.
- Publicación del mapa técnico, índice completo, doce guías de asignatura y vista específica en GitHub Pages, con continuidad explícita desde 6° básico.
- Estado global actualizado a 5.619 clases desarrolladas y 2.814 experiencias integradas; la revisión humana especializada continúa pendiente.
- Sincronización de la portada, el plan maestro y la documentación para retirar referencias vigentes que aún presentaban 7° como parcial o futuro.

## 2026-09-30 — Paquete de calidad para 4.859 clases desarrolladas

- Incorporación por clase de un recurso concreto, una consigna exacta, una referencia de respuesta, una lista de preparación y una pauta analítica de cuatro niveles.
- Sustitución de la mención genérica a 45 minutos por una distribución explícita de activación, modelado, práctica guiada, desempeño individual y ticket.
- Eliminación de códigos de OA usados como relleno de unicidad y de frases genéricas detectadas en el barrido de 1° a 6° básico.
- Nuevos controles automáticos de paridad por clase en Markdown y HTML, junto con rechazo de regresiones de redacción conocidas.
- Protocolo y esquemas trazables para revisión humana y pilotaje de aula; ambos estados permanecen pendientes hasta contar con evidencia real.

## 2026-09-30 — 6° básico completo

- Desarrollo de las once denominaciones pendientes: 854 clases disciplinares y 334 experiencias transversales integradas.
- Cierre del nivel en 952 clases desarrolladas, 422 experiencias integradas, 301 OA, doce denominaciones curriculares y 0 propuestas pendientes.
- Publicación de doce guías de asignatura con continuidad desde 5°, mapa técnico, índice completo y vista específica en GitHub Pages.
- Secuencias diferenciadas por disciplina y OA, con evidencia individual, dificultades observables, apoyo, profundización y resguardos culturales, físicos, emocionales y digitales.
- Estado global actualizado a 4.859 clases desarrolladas y 2.299 experiencias integradas; la revisión humana especializada continúa pendiente.

## 2026-09-29 — Matemática de 6° básico completa

- Desarrollo de los 24 OA disciplinares en 98 clases específicas y diferenciadas.
- Integración de 14 habilidades y 6 actitudes mediante 88 experiencias observables dentro del contenido, sin contarlas como clases adicionales.
- Progresión desde factores, razones, porcentajes, fracciones y decimales hacia álgebra, geometría, medición, distribuciones y azar.
- Publicación de guía de asignatura, índice parcial del nivel y vista específica de 6° básico; las demás asignaturas permanecen explícitamente pendientes.
- Estado global actualizado a 4.005 clases desarrolladas y 1.965 experiencias integradas, con revisión humana pendiente.

## 2026-09-29 — 5° básico completo

- Desarrollo de las nueve denominaciones pendientes: 575 clases disciplinares y 247 experiencias transversales integradas.
- Cierre del nivel en 920 clases desarrolladas, 420 experiencias integradas, 295 OA y 0 propuestas pendientes.
- Publicación de doce guías de asignatura con continuidad desde 4°, mapa técnico, índice completo y vista específica en GitHub Pages.
- Inclusión diferenciada de Inglés e Inglés (Propuesta), tal como aparecen en el inventario curricular oficial del nivel.
- Verificación automática de unicidad pedagógica, seguridad, privacidad, resguardos culturales, fuentes, licencias y reproducibilidad; revisión humana pendiente.
- Estado global actualizado a 3.907 clases desarrolladas y 1.877 experiencias integradas.

## 2026-09-29 — Matemática, Lenguaje y Ciencias de 5° básico

- Desarrollo de 71 OA disciplinares en 345 clases específicas: 115 de Matemática, 166 de Lenguaje y Comunicación y 64 de Ciencias Naturales.
- Integración de 40 OA de habilidades y actitudes mediante 173 experiencias dentro del contenido, sin duplicarlas como clases independientes.
- Progresiones diferenciadas por OA, con anclas concretas, errores frecuentes, evidencia individual, apoyo, profundización y transferencia.
- Publicación de tres guías equivalentes, índice parcial de 5° y vista específica en GitHub Pages; las otras nueve denominaciones curriculares permanecen explícitamente pendientes.
- Estado global actualizado a 3.332 clases desarrolladas y 1.630 experiencias integradas, con revisión humana pendiente.

## 2026-09-29 — 4° básico completo

- Desarrollo pedagógico de las diez asignaturas restantes de 4° básico, conservando Matemática: el nivel suma 811 clases disciplinares en 175 OA de contenido.
- Integración de 93 OA de habilidades y actitudes mediante 384 experiencias situadas dentro del contenido, sin duplicarlas como clases independientes.
- Guías equivalentes para las once asignaturas, mapa técnico, índice del nivel, vista de GitHub Pages y documentación general actualizados.
- Estado global actualizado a 2.987 clases desarrolladas y 1.457 experiencias integradas; 1°, 2°, 3° y 4° básico quedan completos con revisión humana pendiente.
- Pruebas de cobertura, unicidad pedagógica, resguardos culturales, generación y coherencia documental ampliadas para todo el nivel.

## 2026-09-29 — Matemática de 4° básico completa

- Desarrollo de los 27 OA disciplinares en 118 clases específicas y diferenciadas.
- Integración de 14 OA de habilidades y 6 OA de actitudes mediante 87 experiencias, sin contarlas como clases independientes.
- Progresión desde números hasta 10.000, cuatro operaciones, fracciones y decimales hacia patrones, ecuaciones, geometría, medición, área, volumen, datos y azar.
- Nueva guía de asignatura con continuidad desde 3°, recorrido OA por OA, evidencia, dificultades, acceso y profundización.
- Estado global actualizado a 2.298 clases desarrolladas y 1.160 experiencias integradas; 4° básico permanece en desarrollo en sus otras asignaturas.

## 2026-09-29 — Desarrollo interno completo de 3° básico

- Cierre de las once asignaturas de 3° básico con 757 clases disciplinares, 379 experiencias integradas y 0 propuestas pendientes.
- Matemática, Lenguaje, Ciencias, Historia, Artes, Educación Física, Inglés, Lengua y Cultura, Música, Orientación y Tecnología cuentan con secuencias diferenciadas, evidencia observable y continuidad con 2°.
- Resguardos explícitos de privacidad y actuación institucional en Orientación; seguridad física, digital y de herramientas en Tecnología; escucha segura en Música; y pertinencia cultural en Lengua y Cultura.
- Publicación del mapa completo, once guías de asignatura, vista específica en GitHub Pages y paridad documental con 1° y 2° básico.
- Estado global actualizado a 2.180 clases desarrolladas y 1.073 experiencias integradas; la revisión profesional humana continúa pendiente y no se confunde con CI verde.

## 2026-09-29 — Paridad documental entre 1° y 2° básico

- El índice narrativo de 2° básico alcanza el mismo contrato documental que 1°: propósito, problemas, resultados, prerrequisitos, recorrido, progresión, ritmo, anatomía, evaluación, estados y documentos relacionados.
- Las once guías de 2° incorporan continuidad con 1°, resultados, punto de entrada, método disciplinar, anatomía, ejes, recorrido completo de OA, observación, materiales, recuperación, acceso y fuentes.
- Se añade `docs/SEGUNDO_BASICO.md` como equivalente técnico de `docs/PRIMERO_BASICO.md` y el centro documental enlaza ambas guías por asignatura.
- La portada pública de documentación muestra las once tarjetas completas de 1° y las once de 2° con la misma jerarquía visual, enlaces directos y descripción pedagógica.
- El README principal presenta ambos niveles con insignias, métricas, once accesos por asignatura y reglas de mejora equivalentes, sin privilegiar visualmente a 1° básico.
- El validador y las pruebas rechazan futuras regresiones donde 2° tenga menor profundidad documental que 1°.

## 2026-09-29 — Desarrollo interno completo de 2° básico

- Cierre de las once asignaturas de 2° básico con 721 clases disciplinares, 351 experiencias integradas y 0 propuestas pendientes.
- Desarrollo de Lenguaje, Ciencias e Historia; Artes Visuales, Música y Educación Física; y finalmente Orientación, Tecnología, Inglés y Lengua y Cultura de los Pueblos Originarios Ancestrales.
- Clases diferenciadas por disciplina y OA, con modelado, práctica guiada, desempeño individual, evidencia, apoyo y profundización específicos.
- Resguardos explícitos de privacidad en Orientación, seguridad en Tecnología y Educación Física, comunicación comprensible sin exigir acento nativo en Inglés y fuentes comunitarias, no invención lingüística y no apropiación en Lengua y Cultura.
- Publicación de once guías de asignatura, mapa completo del nivel, catálogo, documentación general y portal de GitHub Pages sincronizados.
- Estado global actualizado a 1.434 clases desarrolladas y 694 experiencias integradas; la revisión profesional humana continúa pendiente y no se confunde con CI verde.

## 2026-09-28 — 2° básico definido y Matemática desarrollada

- Se delimitaron las once asignaturas, 247 OA y 1.072 propuestas de 2° básico.
- Matemática quedó desarrollada en 22 OA disciplinares, 93 clases y 64 experiencias que integran 15 OA de habilidades y actitudes.
- Las otras diez asignaturas conservan 915 propuestas en estado secuenciada, sin plantillas presentadas como contenido terminado.
- Se añadieron mapa web, documentación del nivel, guía de Matemática, validaciones estructurales y pruebas de especificidad.
- La revisión profesional humana continúa pendiente y no se confunde con CI verde.

## 2026-09-28 — Desarrollo interno completo de 1° básico

- Desarrollo de Música, Educación Física y Salud, Orientación, Tecnología, Inglés (Propuesta) y Lengua y Cultura de los Pueblos Originarios Ancestrales: 336 clases disciplinares y 114 experiencias transversales nuevas.
- Cierre de las once asignaturas de 1° básico con 691 clases disciplinares, 343 experiencias integradas y 0 borradores.
- Auditoría de variedad pedagógica sobre Ciencias, Historia y Artes Visuales: aperturas, modelados, prácticas, desempeños y tickets reescritos con movimientos propios de cada disciplina.
- Resguardos explícitos de privacidad en Orientación, seguridad y acceso en Educación Física, comunicación comprensible sin exigir acento nativo en Inglés y fuentes comunitarias, no invención lingüística y no apropiación en Lengua y Cultura.
- Pruebas nuevas para impedir clases intercambiables por repetición textual y para verificar cobertura completa de OA y actitudes por asignatura.

## 2026-09-28 — Ciencias, Historia y Artes Visuales de 1° básico

- Desarrollo completo de 12 OA y 49 clases de Ciencias Naturales, con indagación, diseño, seguridad y evidencia observable.
- Desarrollo completo de 15 OA y 68 clases de Historia, Geografía y Ciencias Sociales, con temporalidad, fuentes, territorio y ciudadanía.
- Desarrollo completo de 5 OA y 24 clases de Artes Visuales, con observación, experimentación, creación y apreciación fundamentada.
- Integración no duplicada de 33 OA transversales mediante 132 experiencias de habilidades y actitudes.
- Estado de 1° básico actualizado a 355 clases desarrolladas, 229 experiencias integradas y 450 borradores; Música queda como siguiente asignatura.
- Validadores, pruebas, documentación Markdown/HTML y portal actualizados desde la misma fuente.

## 2026-09-25 — Auditoría y endurecimiento de licencias

- Separación expresa entre hechos/metadatos, redacción oficial MINEDUC y elaboración pedagógica original.
- Avisos de derechos regenerados en las 2.823 fichas Markdown y HTML, sin relicenciar texto oficial.
- `DATA-LICENSE.md` consolidado como nombre canónico y protegido contra aliases obsoletos.
- Inventario de datasets y activos, procedencia del snapshot, enlaces legales y avisos generados cubiertos por el validador.
- Guías de uso comercial e historial de licenciamiento, auditoría técnica y DCO 1.1 para contribuciones futuras.
- Catálogo schema 8 con `rights_notice` heredado por las salidas JSON.

## 2026-09-24 — Corrección del estado pedagógico

- Reclasificación de 1.020 textos automáticos de 1° básico como borradores, no clases desarrolladas.
- Primera reconstrucción disciplinar de Matemática `MA01 OA 01` y Lenguaje `LE01 OA 03`, con alineación a indicadores oficiales, ejemplos, dificultades y evidencia.
- Estado verificable corregido a 14 clases desarrolladas y 1.020 borradores en 1° básico; 36 desarrolladas en todo el repositorio.
- Documentación y portal actualizados para distinguir inventario, borrador, desarrollo, revisión y publicación.

> Corrección: una versión anterior declaró 1.034 clases desarrolladas en 1° básico. Esa afirmación se retiró al comprobar que 1.020 provenían de plantillas generales sin desarrollo específico por OA.

## 2026-09-24 — Arquitectura documental pedagógica

- Portada documental visual dentro de GitHub Pages, conectada con el portal y la vista del nivel.
- README profesional con badges, navegación, cobertura, anatomía, evaluación, inclusión, fuentes y arquitectura.
- Syllabus, rúbrica, FAQ, guía para familias y protocolo de revisión humana.
- Índice narrativo de 1° básico y 11 guías de asignatura con propósito, resultados, prerrequisitos, método, ejes, recorrido OA por OA, evidencia y recuperación.
- Guía docente, metodología, roadmap y contribución alineados con los estados editoriales verificables.
- Reemplazo de rutas heredadas del antiguo programa de licenciamiento por rutas propias del currículo escolar.
- Validación automática de documentos esenciales, las 11 guías completas y la ausencia de términos heredados.

## 2026-09-24 — Portal curricular profesional y CI reproducible

- 1° básico desarrollado por completo: 1.034 clases, 237 OA y 11 asignaturas, más 22 clases piloto conservadas en otros niveles.
- Nueva vista profesional del nivel con mapa de contenidos, métricas, ejes y acceso por asignatura, acompañada de documentación específica.
- Fuente estructurada persistente y contrato automático para impedir que contenido genérico se contabilice como desarrollado.
- Nuevas fichas de clase con meta estudiantil, materiales, criterios observables, ticket, decisión posterior y adaptación a 45 minutos.
- Portal rediseñado con búsqueda tolerante a tildes, filtros combinables, URL compartible, carga progresiva, tema claro/oscuro y diseño adaptable.
- 12.997 clases con identificador estable enlazadas a 2.823 páginas HTML de OA, además de sus fuentes Markdown.
- Sitemap, manifest, icono, 404 útil, metadatos Open Graph, canonical, impresión y navegación anterior/siguiente.
- Estados editoriales explícitos para separar inventario, secuenciación, desarrollo, revisión y publicación.
- Workflow único con acciones fijadas por SHA, generación determinista, validación, tests y despliegue condicionado.
- Retiro del prompt maestro y del generador, manifiesto, tests e informes heredados del antiguo programa de licenciamiento.

## 1.0.0 — 2026-09-14
- MIT para software.
- CC BY-NC-SA 4.0 para contenido educativo.
- Política de datasets/terceros/marca.
- Licenciamiento comercial separado.
- Registro de fuentes.
- Validador, tests y CI.
- Prompt maestro de auditoría.
- Migración específica del programa pedagógico.

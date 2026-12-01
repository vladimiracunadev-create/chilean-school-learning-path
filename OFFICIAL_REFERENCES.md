# Fuentes oficiales

- [Cursos y niveles](https://www.curriculumnacional.cl/curriculum/cursos-y-niveles)
- [Bases Curriculares](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Bases-curriculares/)
- [Programas de estudio](https://www.curriculumnacional.cl/portal/Documentos-Curriculares/Programas/)
- [Textos Escolares 2026](https://www.curriculumnacional.cl/noticias/ministerio-educacion-pone-disposicion-catalogo-textos-escolares-2026)
- [Lecturas sugeridas](https://www.curriculumnacional.cl/portal/Tipo/Lecturas/Lecturas-sugeridas/)
- [Educación de Personas Jóvenes y Adultas (EPJA) · bases y programas de estudio](https://www.curriculumnacional.cl/Curriculum/Bases_Curriculares/epja) — Decreto 10 de 2024 y programas de estudio por asignatura; el detalle de lo publicado está en [docs/EPJA_INVENTARIO.md](docs/EPJA_INVENTARIO.md) y la extracción en `sources/epja-programas.json`.
- [Religión Católica · Bases Curriculares y Programa de Estudio (2020)](https://www.iglesia.cl/documentos_sac/19062020_614pm_5eed38bfd5224.pdf) — Conferencia Episcopal de Chile; PDF en el sitio de la institución religiosa. Ver [docs/RELIGION_INVENTARIO.md](docs/RELIGION_INVENTARIO.md).
- [Religión Evangélica · Programa de Enseñanza Básica (2017)](https://conaevbiobio.cl/wp-content/uploads/2020/03/Programa-de-ense%C3%B1anza-b%C3%A1sica.pdf) — CONAEV; PDF en el sitio de una institución religiosa; el decreto que declara no se verificó en una fuente del Estado.
- [Ley General de Educación](https://www.bcn.cl/leychile/navegar?idNorma=1006043)
- [Ley 17.336](https://www.bcn.cl/leychile/navegar?idNorma=28933)

## Marcos de evaluación consultados

Estos marcos no reemplazan las Bases Curriculares ni alteran los OA. Se conservan como vistas desacopladas y con versión explícita:

- [DEMRE · Pruebas de Acceso a la Educación Superior](https://portaldemre.demre.cl/paes/factores-seleccion/pruebas-acceso-paes) — proceso de admisión 2027.
- [Agencia de Calidad de la Educación · SIMCE](https://www.agenciaeducacion.cl/evaluar/simce/) — información vigente consultada el 2 de octubre de 2026.
- [OCDE · PISA 2025 Assessment and Analytical Framework](https://www.oecd.org/en/publications/pisa-2025-assessment-and-analytical-framework_86c36975-en.html) — publicado en 2026.
- [IEA · TIMSS 2027 Assessment Frameworks](https://timss2027.org/frameworks/) — marco del ciclo 2027.
- [IEA · PIRLS 2026 Assessment Frameworks](https://www.iea.nl/publications/assessment-framework/pirls-2026-assessment-frameworks) — marco del ciclo 2026.

Las relaciones entre estos documentos y `competencies/taxonomy.v1.json` son correspondencias pedagógicas inferidas del proyecto, salvo que el registro indique de forma explícita `official_alignment`. Véase [Marcos de evaluación](docs/ASSESSMENT_FRAMEWORKS.md).

## Relación con Pañuelo al Viento

El README de **Pañuelo al Viento** cita `EF05 OA 05` y `EF06 OA 05` de Currículum Nacional. Esos mismos objetivos forman parte de este catálogo porque aquí se incorpora la oferta curricular general de 5° y 6° básico:

- [EF05 OA 05](curriculum/5-basico/educacion-fisica-salud/ef05-oa-05.md): danza nacional, pasos básicos y música folclórica.
- [EF06 OA 05](curriculum/6-basico/educacion-fisica-salud/ef06-oa-05.md): el mismo objetivo oficial para 6° básico.

La coincidencia termina en la fuente oficial. Este repositorio **no importa** las 24 clases, 72 actividades, diagramas ni laboratorios propios de Pañuelo al Viento. Sus secuencias se generan dentro de este proyecto y permanecen diferenciadas del texto curricular de MINEDUC. La presencia de un OA oficial tampoco implica patrocinio, aprobación ni revisión ministerial del contenido desarrollado.

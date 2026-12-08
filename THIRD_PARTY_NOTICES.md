# Avisos de terceros

La presencia de una fuente en bibliografía, enlaces, metadatos, tests o procesos de ingestión
no transfiere sus derechos al proyecto.

Registrar como mínimo:

- `id`
- `title`
- `author_or_owner`
- `source_url`
- `resource_type`
- `license`
- `license_url`
- `redistributed`
- `modified`
- `commercial_allowed`
- `status`
- `notes`

## Software externo

Conservar avisos exigidos por MIT, Apache-2.0, BSD, GPL, MPL u otras licencias aplicables.

### Bitstream Vera

Las compilaciones de `output/pdf/` incrustan subconjuntos de Bitstream Vera, distribuida con ReportLab. Copyright (c) 2003 Bitstream, Inc. All Rights Reserved. Bitstream Vera es una marca de Bitstream, Inc. La licencia permite usar, copiar, combinar, publicar, distribuir y vender copias de la tipografía, con la condición de conservar sus avisos; por ello el texto íntegro de la licencia se añade al final de cada PDF generado.

## Programas de Religión

| id | title | author_or_owner | source_url | resource_type | license | redistributed | modified | commercial_allowed | status | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| rel-cat-2020 | Asignatura Religión Católica: Bases Curriculares y Programa de Estudio | Conferencia Episcopal de Chile, Área de Educación | https://www.iglesia.cl/documentos_sac/19062020_614pm_5eed38bfd5224.pdf | programa de estudio | derechos de su titular; sin licencia abierta declarada que el proyecto haya verificado | no | solo estructura, títulos breves de unidad, referencias y paráfrasis propia | no verificado | citado como fuente | PDF en sitio de la institución religiosa |
| rel-eva-2017 | Programa de Religión Evangélica, Enseñanza Básica | CONAEV e Iglesia para la Doctrina Cristiana | https://conaevbiobio.cl/wp-content/uploads/2020/03/Programa-de-ense%C3%B1anza-b%C3%A1sica.pdf | programa de estudio | derechos de su titular; sin licencia abierta declarada que el proyecto haya verificado | no | solo estructura, títulos breves de unidad, temas resumidos, referencias y paráfrasis propia | no verificado | citado como fuente | PDF en sitio de una institución religiosa regional |

## Texto bíblico de las clases de Religión

| id | title | author_or_owner | source_url | resource_type | license | redistributed | modified | commercial_allowed | status | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| bib-rv1909 | Santa Biblia, Reina-Valera 1909 (spaRV1909) | Cipriano de Valera y Casiodoro de Reina; edición de 1909 | https://ebible.org/spaRV1909/ | traducción bíblica | dominio público (eBible.org: «Public Domain / Dominio Público», Redistributable: True; consultado el 2026-12-01) | sí, solo los versículos citados por las clases | solo recorte por versículo y limpieza de marcas de formato | sí | verificado | `sources/biblia/reina-valera-1909.json`; ver `sources/biblia/README.md` |
| bib-ta1884 | La Sagrada Biblia, trad. Torres Amat, edición de 1883-1884 | Félix Torres Amat (1772-1847); Montaner y Simón; transcripción Emendatio | https://emendatio.reverdin.eu/bibles/es-torres-amat-1884/ | traducción bíblica | dominio público; transcripción CC0 1.0 (consultado el 2026-12-08) | sí, solo los versículos citados por las clases católicas | correcciones cotejadas con la imagen | sí | verificado | `sources/biblia/torres-amat-1884.json`; ver `sources/biblia/README.md` |

Solo se copia texto bíblico de dominio público. No se copian las traducciones modernas de uso común
(Reina-Valera 1960, Biblia de Jerusalén, Latinoamericana, NVI, DHH, etc.), el Catecismo de la Iglesia
Católica, los documentos del magisterio traducidos ni los escritos bahá'ís: tienen titular y se citan sin copiarlos.

## Textos escolares

No asumir reutilización porque sean gratuitos o distribuidos por una institución pública.
Verificar licencia por recurso; si no está clara, usar metadatos/referencias y mantener el
contenido fuera del corpus redistribuible.

## Diccionarios de lenguas originarias

Los archivos `docs/diccionarios/<nivel>/{mapuzugun,aymara,quechua,rapa-nui,kunza,kawesqar,yagan}.md` y `scripts/dict_data_originarias.json` copian repertorios lingüísticos de programas de estudio del Ministerio de Educación de Chile. **No se rigen por la licencia general del proyecto:** los de 1.º a 6.º básico conservan CC BY-NC-SA (versión no indicada en la ficha) y los de 7.º y 8.º provienen de programas marcados como Dominio público. Detalle en [docs/LENGUAS_ORIGINARIAS_FUENTES.md](docs/LENGUAS_ORIGINARIAS_FUENTES.md).

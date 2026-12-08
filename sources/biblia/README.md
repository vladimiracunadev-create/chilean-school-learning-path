# Texto bíblico de las clases de Religión

Hay dos textos, ambos de dominio público y con **solo los versículos que citan las clases de Religión**, no la Biblia completa:

- **Clases católicas:** `torres-amat-1884.json` (1.009 versículos de 35 libros, incluido Sabiduría).
- **Clases evangélicas y ortodoxas:** `reina-valera-1909.json`.

## Torres Amat (clases católicas)

| Dato | Valor |
|---|---|
| Traducción | Félix Torres Amat (1772-1847), de la Vulgata latina; canon católico |
| Edición cotejada | Barcelona, Montaner y Simón, 1883-1884 (4 tomos); reimpresión de la 2.ª edición de Madrid, 1832-1835 |
| Licencia | **Dominio público** (traductor fallecido en 1847; escaneos marcados como dominio público; la transcripción digital se dedica a CC0 1.0) |
| Transcripción | Emendatio · https://emendatio.reverdin.eu/bibles/es-torres-amat-1884/ (método: https://emendatio.reverdin.eu/en/metodo/) |
| Escaneos | Internet Archive AI156 a AI159, Biblioteca de la Universidad de Sevilla |
| Fecha de consulta | 2026-12-08 |

**Segunda lectura propia.** Cada versículo publicado se comparó de nuevo con la imagen de la página (lectores que son instancias de IA; **no hubo revisión humana ni de autoridad religiosa**). Se corrigieron 6 diferencias de tilde o puntuación y la errata de imprenta «coarzones» de Marcos 2,8 se publica como «corazones»; otras dos erratas del impreso se conservan. El registro completo, con una prueba de control (13 errores sembrados, 13 detectados), está en `torres-amat-cotejo.json`. La transcripción de partida declara 0,54 errores por cada 1.000 palabras: puede quedar alguno.

**No se modernizó la ortografía** («á», «dia», «Jesus»). Los números son los de la Vulgata: cuando no coinciden con la referencia de la clase (salmos, Marcos 9, Hechos 14, Oseas 2, Sabiduría 11) la página lo avisa.

Regenerar: `python scripts/build_catholic_bank.py --json es-torres-amat-1884.json` (archivo publicado en la descarga de Emendatio).

## Reina-Valera 1909 (clases evangélicas y ortodoxas)

| Dato | Valor |
|---|---|
| Traducción | Santa Biblia, Reina-Valera 1909 (castellano de 1909; ortografía antigua: «fué», «á») |
| Licencia | **Dominio público** |
| Fuente | eBible.org, traducción `spaRV1909` · https://ebible.org/spaRV1909/ |
| Descarga | https://ebible.org/Scriptures/spaRV1909_usfm.zip (sha256 en el campo `meta.sha256_zip`) |
| Evidencia de la licencia | La página de derechos del texto (`copr.htm` dentro del zip) dice «Public Domain / Dominio Público», y el catálogo `translations.csv` de eBible.org marca `Copyright: public domain` y `Redistributable: True` |
| Fecha de consulta | 2026-12-01 |
| Vacío de la fuente | Hechos 19:41 viene vacío en la fuente; se deja sin texto, no se inventa |

## Qué se incluye y qué no

- **Incluido:** pasajes bíblicos de las religiones católica, evangélica y ortodoxa (1.585 referencias distintas).
- **No incluido, con su razón:**
  - Traducciones modernas (Reina-Valera 1960, Biblia de Jerusalén, Latinoamericana, NVI, DHH…): protegidas por derechos.
  - Libros deuterocanónicos en las clases no católicas: la Reina-Valera 1909 no los trae.
  - Catecismo de la Iglesia Católica, Compendio de la Doctrina Social, encíclicas y documentos conciliares traducidos: con derechos (Libreria Editrice Vaticana y conferencias episcopales).
  - Escritos bahá'ís (Bahá'u'lláh, 'Abdu'l-Bahá, Casa Universal de Justicia): traducciones oficiales con derechos; las clases bahá'ís no citan Biblia.
  - Declaración Universal de Derechos Humanos, Constitución, Platón y Agustín: se citan; no se copian en esta etapa.

## Numeración

La Reina-Valera numera los versículos como las Biblias protestantes. Las referencias escritas con coma (forma católica) se ajustan: los salmos con título se muestran **completos** (la numeración cambia entre Biblias) y Oseas 2,21-22 pasa a 2:19-20.

## Regenerar

```powershell
python scripts/build_bible_bank.py --zip spaRV1909_usfm.zip
python scripts/generate_school_program.py
python -m unittest discover -s tests -p "test_religion_bible.py"
```

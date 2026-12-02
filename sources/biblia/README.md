# Texto bíblico de las clases de Religión

`reina-valera-1909.json` contiene **solo los versículos que citan las clases de Religión** (5.356 versículos de 61 libros), no la Biblia completa.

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
  - Libros deuterocanónicos (p. ej. Sabiduría): la Reina-Valera 1909 no los trae.
  - Catecismo de la Iglesia Católica, Compendio de la Doctrina Social, encíclicas y documentos conciliares traducidos: con derechos (Libreria Editrice Vaticana y conferencias episcopales).
  - Escritos bahá'ís (Bahá'u'lláh, 'Abdu'l-Bahá, Casa Universal de Justicia): traducciones oficiales con derechos; las clases bahá'ís no citan Biblia.
  - Declaración Universal de Derechos Humanos, Constitución, Platón y Agustín: se citan; no se copian en esta etapa.
- **Límite de la tradición católica:** no se halló un texto digital fiable de Torres Amat (1825) ni de Scío; solo hay escaneos con reconocimiento de texto. Las clases católicas muestran la Reina-Valera 1909 con un aviso de que no es la Biblia católica de uso litúrgico. Camino propuesto: transcribir y revisar los versículos citados desde los escaneos de Torres Amat en Wikisource/Internet Archive, con revisión humana.

## Numeración

La Reina-Valera numera los versículos como las Biblias protestantes. Las referencias escritas con coma (forma católica) se ajustan: los salmos con título se muestran **completos** (la numeración cambia entre Biblias) y Oseas 2,21-22 pasa a 2:19-20.

## Regenerar

```powershell
python scripts/build_bible_bank.py --zip spaRV1909_usfm.zip
python scripts/generate_school_program.py
python -m unittest discover -s tests -p "test_religion_bible.py"
```

"""Cuaderno, 8.º básico, Lengua Indígena. OF I: investigación responsable de la tradición oral en distintos tipos de textos.

No se reproduce ningún relato ni saber de un pueblo real: los materiales son relatos escolares y cotidianos inventados.
"""
from __future__ import annotations

from li_common import L, T, W, M, ex, arith, cita

OA = "LI08 OF I"
MAT = "Lápiz y hojas. Los materiales para investigar son inventados y están escritos aquí."

CARPETA = ("Carpeta inventada «El puente de Villa Estero». Documento 1: transcripción de lo que contó Berta Salinas, vecina, a un grupo escolar, con permiso para trabajar en clases. "
           "Documento 2: noticia de un boletín sobre la reparación del puente. Documento 3: cartel de la junta de vecinos que invita a una caminata por el puente. Documento 4: mensaje anónimo reenviado que dice que el puente «tiene mil años».")

# ---------------------------------------------------------------- 1
L(
    OA, 1, materials=MAT,
    use="Aprenderé a plantear una investigación sobre algo transmitido oralmente: qué quiero saber, de quién viene, en qué textos aparece y qué no me corresponde indagar.",
    prior=["Sé reconocer distintos tipos de texto.", "Sé que una fuente tiene autoría y permiso."],
    explain=[
        "Se llama tradición oral a lo que una comunidad transmite hablando, a lo largo del tiempo: relatos, consejos, cantos, historias de lugares y otras formas, que cada pueblo nombra y cuida a su manera. Puede aparecer después en textos: transcripciones, libros, audios, afiches o notas. Aquí no se enseñan contenidos de ningún pueblo: practicamos cómo investigar con un caso escolar inventado.",
        "Investigar con responsabilidad comienza con una pregunta acotada y respetuosa, como «¿qué cuentan algunos vecinos sobre el puente?». Luego se identifican fuentes, tipos de texto, responsables y condiciones de uso.",
        "No todo está disponible para investigar. Una persona o una comunidad puede decidir que algo no se comparta fuera de ciertos espacios. Que algo exista no da derecho a grabarlo, copiarlo o publicarlo. Por eso se pregunta antes y se acepta que la respuesta sea no, sin insistir ni buscar por otro lado lo que se negó.",
    ],
    vocab=[("tradición oral", "lo que se transmite hablando a través del tiempo"), ("pregunta de investigación", "lo que se quiere averiguar, bien delimitado"), ("fuente", "persona o documento que aporta información"), ("información reservada", "lo que sus responsables deciden no compartir")],
    worked=[
        W("Clasificar la carpeta", CARPETA, ["Documento 1: relato oral puesto por escrito, con permiso.", "Documentos 2 y 3: noticia y cartel.", "Documento 4: mensaje sin autor."], "Hay cuatro tipos de texto; solo el 1 recoge lo que alguien contó y el 4 no tiene responsable."),
        W("Afinar la pregunta", "Mejora la pregunta «¿Cuál es la verdad del puente?».", ["Es demasiado amplia y supone una sola versión.", "Se delimita a quiénes y qué.", "Se formula de modo abierto."], "¿Qué recuerdan algunos vecinos sobre cómo se usaba el puente de Villa Estero?"),
    ],
    mistakes=[
        M("Pensar que investigar permite preguntar cualquier cosa.", "Puede haber temas que las personas prefieran reservar.", "Pregunta qué se puede contar y respeta el no."),
        M("Creer que la tradición oral solo existe en el pasado.", "La gente sigue contando y transmitiendo hoy.", "Anota cuándo y a quién se lo escuchó."),
    ],
    R=[
        ex("¿Quién contó lo que recoge el documento 1?", "Berta Salinas", "La carpeta la nombra como vecina."),
        ex("¿Qué documento no tiene autor? Escribe su número.", "4", "Es un mensaje anónimo reenviado."),
        ex("El documento 3 es: A) una noticia B) un cartel C) una transcripción", "B", "Invita a una caminata."),
    ],
    C=[
        ex("¿Qué es tradición oral? A) todo lo que se publica en un boletín B) lo que se transmite hablando en el tiempo C) cualquier mensaje que se reenvía", "B", "Su rasgo es la transmisión hablada."),
        ex("¿Cuál es una pregunta bien delimitada? A) ¿Cómo es la cultura de las personas? B) ¿Qué cuentan dos vecinos del puente? C) ¿Qué ha pasado siempre en el lugar?", "B", "Precisa quiénes y sobre qué."),
        ex("Verdadero o falso: una transcripción es un texto escrito a partir de algo dicho.", "Verdadero", "Pone por escrito el habla."),
    ],
    A=[
        ex("Quieres saber cuándo es la caminata. ¿Qué documento de la carpeta consultas?", "El 3, el cartel", "Es el único documento que anuncia la caminata."),
        ex("Una persona dice: «Esa historia no la cuento fuera de mi casa». ¿Qué haces?", "Lo respeto y no insisto ni la busco por otros medios", "La persona fijó un límite."),
        ex("¿Qué pregunta conviene hacer antes de grabar a Berta? A) ¿Podría hablar lento y sin hacer pausas? B) ¿Puedo grabar, para qué y quién oirá? C) ¿Podría agregar detalles para alargarlo?", "B", "El permiso incluye uso y público."),
    ],
    Z=[
        ex("¿Por qué el documento 4 no debe tratarse como tradición oral comprobada?", "No tiene autor ni se sabe quién lo transmite", "Reenviar no es una fuente responsable."),
        ex("¿Qué diferencia hay entre «los vecinos cuentan» y «Berta Salinas cuenta»?", "La primera generaliza; la segunda atribuye a una persona", "Solo hay un testimonio."),
    ],
    D=[
        ex("¿Qué pregunta sobre la feria de un barrio admite que haya varias versiones? A) ¿Cuál es la historia verdadera de la feria? B) ¿Cómo recuerdan distintas personas su comienzo? C) ¿Quién se equivoca al contar cómo comenzó?", "B", "No supone que exista un solo relato."),
        ex("Un afiche del grupo copia " + cita(8, "aymara", "Suma ist'asinsa") + " y agrega: «consejo de nuestra entrevistada». La carpeta no dice que Berta lo haya dicho. ¿Qué corriges?", "Quitar la atribución a Berta y dejar la fuente de la fila", "La cita proviene del diccionario, no del testimonio."),
    ],
    context=[ex("Tu grupo quiere investigar «las historias reservadas» de una comunidad porque suena interesante. ¿Qué propones? A) buscarlas en internet, donde seguramente alguien ya las habrá publicado B) cambiar a un tema que quieran compartir C) grabarlas sin avisar y no decir quién las contó para proteger a la persona", "B", "La curiosidad no autoriza el acceso.")],
    selfcheck=[
        ex("¿Qué dos cosas precisa una pregunta delimitada como la del puente?", "A quiénes se consulta y sobre qué", "Permite responderla con fuentes."),
        ex("¿Todo saber puede publicarse?", "No", "Sus responsables pueden reservarlo."),
        ex("¿Practicar con el puente enseña relatos de un pueblo?", "No", "Es un caso escolar inventado."),
    ],
    task=T("Diseña el inicio de una investigación sobre uno de estos temas inventados: (a) cómo comenzó la radio del liceo Puente Largo; (b) qué se cuenta de la antigua biblioteca de Villa Norte. Escribe pregunta, dos fuentes posibles de tipo distinto, permiso que pedirás y un tema que dejarás fuera.", "(a) ¿Qué recuerdan dos ex locutores sobre los primeros programas? Fuentes: entrevista y boletines; fuera: asuntos privados.", ["Pregunta acotada.", "Dos tipos de fuente.", "Permiso y límite."], "Ficha de investigación.", "Suponer que existe una sola versión.", "Pedir que compruebe si la pregunta puede responderse con esas fuentes."),
    reinforce="Une cada documento de la carpeta con su tipo de texto.",
    extend="Formula cómo explicarías tu investigación a quien vas a entrevistar, en tres oraciones.",
)

# ---------------------------------------------------------------- 2
BERTA = ("Documento 1 (inventado), transcripción autorizada para clases: «Yo cruzaba el puente para ir a la escuela. Mi papá decía que antes había balsa, pero yo no la vi. "
         "Cuando llovía mucho, creo que dos veces, no pudimos pasar. [risas] Eso es lo que me acuerdo.»")

L(
    OA, 2, materials=MAT,
    use="Aprenderé a leer una transcripción distinguiendo lo que la persona vio, lo que le contaron, lo que duda y las marcas de la oralidad.",
    prior=["Sé qué es una fuente oral.", "Sé distinguir dato e inferencia."],
    explain=[
        "Una transcripción conserva rasgos del habla que un texto pulido borraría: dudas («creo que»), repeticiones, risas anotadas entre corchetes y frases de cierre. Esas marcas ayudan a saber con cuánta seguridad habla la persona.",
        "Dentro de un mismo testimonio hay distintos grados de cercanía. Lo vivido: «yo cruzaba». Lo oído a otro: «mi papá decía». Lo recordado con duda: «creo que dos veces». Quien investiga no los mezcla, porque no tienen el mismo respaldo.",
        "Leer con límites significa no «arreglar» el testimonio. No se cambia «creo que dos veces» por «dos veces», ni se afirma que existió una balsa como hecho comprobado. Tampoco significa desconfiar de la persona: la memoria es valiosa y se presenta tal como fue contada.",
    ],
    vocab=[("transcripción", "paso por escrito de lo dicho"), ("testimonio directo", "lo que la persona vivió o vio"), ("referencia de oídas", "lo que alguien le contó"), ("marca de oralidad", "rasgo propio del habla, como dudas o risas")],
    worked=[
        W("Grados de cercanía", BERTA, ["Vivido: cruzaba el puente para ir a la escuela.", "Oído: antes había balsa.", "Con duda: dos veces no pudieron pasar."], "Berta vivió el cruce, oyó lo de la balsa y recuerda con duda las veces que no pasaron."),
        W("No arreglar", "Un resumen dice: «Antes del puente hubo una balsa y dos inundaciones impidieron pasar». Corrígelo.", ["La balsa es algo que le contaron.", "El número tiene un «creo».", "No se habla de inundaciones, sino de lluvia."], "Berta cuenta que su padre hablaba de una balsa que ella no vio, y cree que dos veces la lluvia les impidió pasar."),
    ],
    mistakes=[
        M("Eliminar el «creo que» para que suene seguro.", "Cambia el grado de certeza de la fuente.", "Conserva la duda en tu resumen."),
        M("Interpretar las risas como burla.", "El corchete no explica por qué se ríe.", "Anota que hubo risas sin atribuirles intención."),
    ],
    R=[
        ex("¿Para qué cruzaba Berta el puente?", "Para ir a la escuela", "Es la primera oración."),
        ex("¿Quién le habló de la balsa?", "Su papá", "Ella aclara que no la vio."),
        ex("¿Qué indican los corchetes con «risas»?", "Que hubo risas durante el relato", "Anotan algo que se oyó."),
    ],
    C=[
        ex("«Mi papá decía que antes había balsa» es: A) testimonio directo de la balsa B) referencia de oídas C) una noticia", "B", "Repite lo que otro le contó."),
        ex("¿Qué expresión muestra duda?", "«creo que dos veces»", "El verbo creer baja la seguridad."),
        ex("Verdadero o falso: Berta afirma haber visto la balsa.", "Falso", "Dice expresamente que no la vio."),
    ],
    A=[
        ex("Clasifica en VIVIDO u OÍDO: a) «yo vendía pan en la esquina» b) «dicen que ahí hubo un teatro».", "a vivido, b oído", "La primera es experiencia propia."),
        ex("Transcripción inventada: «Fue en invierno... no, en otoño, sí, otoño». ¿Qué muestra la corrección?", "Que la persona revisó su recuerdo y se quedó con otoño", "Es una marca de oralidad."),
        ex("¿Cómo citarías el número de veces?", "Berta cree que fueron dos", "Mantiene la incertidumbre."),
    ],
    Z=[
        ex("¿Qué necesitarías para tratar la existencia de la balsa como un hecho respaldado?", "Otra fuente independiente, como un documento o testimonio directo", "Una referencia de oídas no basta."),
        ex("¿Por qué «Eso es lo que me acuerdo» es información útil?", "Declara que su relato se limita a su memoria", "Marca el alcance del testimonio."),
    ],
    D=[
        ex("¿Qué resumen respeta lo vivido, lo dudoso y lo oído? A) Berta cruzaba para ir a la escuela, dos veces la lluvia lo impidió y antes hubo una balsa. B) Berta cruzaba para ir a la escuela y cree que dos veces la lluvia lo impidió; de la balsa solo oyó a su padre. C) Berta cree que cruzaba para ir a la escuela y recuerda haber visto la balsa de la que hablaba su padre.", "B", "Separa cada grado de cercanía."),
        ex("¿Cuál es una pregunta de seguimiento abierta sobre los días en que no se podía cruzar? A) ¿Verdad que esos días se asustaban mucho? B) ¿Qué hacían los días en que no se podía cruzar? C) Fueron dos veces exactas, ¿cierto?", "B", "Invita a contar sin sugerir la respuesta."),
    ],
    context=[ex("Al transcribir, un compañero quiere reemplazar las frases de Berta por otras «más elegantes». ¿Qué le dices? A) que puede hacerlo si no cambia los datos principales ni le avisa a ella B) que la transcripción conserva sus palabras C) que borre solo las dudas, porque confunden a quien lee la transcripción", "B", "Una versión resumida se rotula como resumen.")],
    selfcheck=[
        ex("«Me contaron que fue una bodega»: ¿es algo vivido u oído?", "Oído", "La persona lo sabe por otros."),
        ex("¿Conservo las dudas de la fuente?", "Sí", "Son parte del testimonio."),
        ex("¿Dudar de un dato es faltar el respeto?", "No", "Es señalar su grado de certeza."),
    ],
    task=T("Analiza esta transcripción inventada y autorizada de Rubén Mella sobre la biblioteca: «Yo iba los miércoles. Una señora, creo que se llamaba Luisa, prestaba revistas. Me contaron que antes fue una bodega.» Marca vivido, oído y dudoso, y escribe un resumen fiel. Alternativa: usa la de Berta.", "Vivido: iba los miércoles; dudoso: el nombre Luisa; oído: fue bodega.", ["Clasifica las tres partes.", "El resumen conserva las dudas.", "No agrega datos."], "Texto marcado y resumen.", "Convertir lo oído en hecho.", "Pedir que señale la palabra que delata cada grado."),
    reinforce="Subraya con un color lo que Berta vivió y con otro lo que le contaron.",
    extend="Transcribe una frase tuya diciéndola en voz alta y compara cómo cambia al escribirla «limpia».",
)

# ---------------------------------------------------------------- 3
NOTICIAP = ("Documento 2 (inventado), boletín El Estero, firmado por Carla Núñez, año de ejemplo 2019: «Reabre el puente tras ocho semanas de reparación. Según el municipio, el puente de madera fue reemplazado por uno de hormigón en 1985.»")

L(
    OA, 3, materials=MAT,
    use="Aprenderé a relacionar lo que dicen distintos tipos de textos sobre un mismo asunto: qué aporta cada uno, dónde coinciden y dónde no.",
    prior=["Sé leer una transcripción.", "Sé situar una noticia."],
    explain=[
        "Cada tipo de texto aporta algo distinto. Un testimonio acerca la experiencia: cómo se vivía algo. Una noticia entrega hechos fechados y voces oficiales. Un cartel muestra qué se organiza hoy. Un mensaje anónimo muestra un rumor que circula, pero no respalda lo que afirma.",
        "Relacionar es cruzarlos con preguntas: ¿hablan de lo mismo?, ¿del mismo momento?, ¿coinciden?, ¿se complementan?, ¿se contradicen? Que un documento no mencione algo no significa que lo niegue.",
        "En la tradición oral, lo escrito no es automáticamente más verdadero que lo contado, ni al revés. Cada fuente se evalúa por quién la entrega, qué pudo conocer, cuándo y con qué propósito. Un cuadro de doble entrada, con fuentes en las filas y preguntas en las columnas, permite verlo de una mirada.",
    ],
    vocab=[("complementar", "agregar información que la otra no tiene"), ("contradecir", "afirmar algo incompatible con otra fuente"), ("silencio", "tema que un documento no menciona"), ("cuadro de doble entrada", "tabla que cruza dos clases de datos")],
    worked=[
        W("Cruzar testimonio y noticia", NOTICIAP + " Compáralo con Berta, que cuenta que cruzaba el puente para ir a la escuela y cree que dos veces la lluvia lo impidió.", ["Ambos hablan del puente.", "La noticia aporta el cambio de material en 1985 y la reapertura.", "Berta aporta cómo se usaba y qué pasaba con lluvia."], "Se complementan; la noticia no confirma ni niega lo que Berta vivió."),
        W("Silencio no es negación", "La noticia no menciona ninguna balsa. ¿Eso prueba que no existió?", ["La noticia trata de la reparación.", "No tenía por qué hablar de balsas.", "Su silencio no decide."], "No. Solo indica que ese documento no sirve para confirmarla."),
    ],
    mistakes=[
        M("Decir que la noticia vale y el testimonio es «solo un cuento».", "Cada una sabe cosas distintas.", "Pregunta qué pudo conocer cada fuente."),
        M("Tomar el silencio de un documento como un desmentido.", "No mencionar no es negar.", "Busca afirmaciones incompatibles antes de hablar de contradicción."),
    ],
    R=[
        ex("¿Quién firma la noticia de El Estero?", "Carla Núñez", "El documento la nombra."),
        ex("Según el municipio, ¿en qué año se puso hormigón?", "En 1985", "La noticia lo atribuye al municipio."),
        ex("La reparación duró: A) ocho días B) ocho semanas C) ocho meses", "B", "El titular indica semanas."),
    ],
    C=[
        ex("¿Qué aporta sobre todo el testimonio de Berta? A) la experiencia de cruzar B) el presupuesto C) la fecha de reapertura", "A", "Cuenta cómo lo vivía."),
        ex("Dos documentos se contradicen cuando: A) uno es bastante más largo que el otro B) afirman cosas incompatibles entre sí C) uno no menciona lo que el otro cuenta", "B", "Se requiere incompatibilidad, no silencio."),
        ex("¿Qué aporta el cartel de una caminata?", "Muestra una actividad que se organiza en torno al puente", "Habla del uso presente."),
    ],
    A=[
        ex("El mensaje anónimo dice que el puente tiene mil años; la noticia habla de uno de madera reemplazado en 1985. ¿Cuál tiene respaldo identificable?", "La noticia", "Tiene firma y atribuye a una institución."),
        arith("La noticia es del año 2019. ¿Cuántos años habían pasado desde el reemplazo de 1985?", "2019-1985", "Se resta el año del cambio al de publicación."),
        ex("Clasifica la relación: Berta dice «cruzaba el puente» y la noticia «reabre el puente». A) contradicción B) complemento C) copia", "B", "Aportan momentos distintos del mismo asunto."),
    ],
    Z=[
        ex("Si Berta cruzó un puente antes de 1985, ¿de qué material podría haber sido según la noticia? Indica la condición.", "De madera, si cruzaba antes del reemplazo", "Depende de saber cuándo fue escolar."),
        ex("¿Qué dato falta en el testimonio para unirlo con seguridad a esa fecha?", "En qué años Berta iba a la escuela", "Sin ello no se sabe qué puente cruzó."),
    ],
    D=[
        ex("¿Qué oración integra dos fuentes con sus atribuciones correctas? A) Según Carla Núñez, Berta cruzaba un puente de hormigón construido en 1985. B) Berta recuerda cruzar el puente; según el municipio, citado por Carla Núñez, el de hormigón es de 1985. C) Berta recuerda que en 1985 se puso el hormigón, y el municipio dice que ella cruzaba.", "B", "Cada dato queda con su origen."),
        ex("¿Qué cuarta fuente daría respaldo directo sobre la balsa? A) otro mensaje anónimo que repita lo mismo B) el testimonio de alguien que la haya usado C) la opinión de alguien que nunca la conoció", "B", "Sería un conocimiento directo e identificable."),
    ],
    context=[ex("Para el mural del puente, un grupo quiere mostrar solo la noticia «porque está impresa». ¿Qué propones? A) mostrar solo el testimonio, porque lo vivido siempre vale más que lo impreso B) mostrar ambos, con autoría y lo que aporta cada uno C) fundir noticia y testimonio en un solo relato sin firmas para que se lea mejor", "B", "Lo impreso no reemplaza la experiencia.")],
    selfcheck=[
        ex("¿Qué pregunto a cada fuente?", "Quién la entrega, qué pudo conocer, cuándo y para qué", "Con esas respuestas se evalúa."),
        ex("¿Lo escrito es siempre más verdadero que lo oral?", "No", "Depende de la fuente y el dato."),
        ex("¿No mencionar algo equivale a negarlo?", "No", "El silencio no decide."),
    ],
    task=T("Haz un cuadro de doble entrada (filas: fuentes; columnas: quién, cuándo, qué aporta, qué no dice) con estas tres sobre la radio del liceo (inventadas): ex locutor Iván Soto: «empezamos con un solo micrófono»; acta del centro de estudiantes de 2012: «se aprueba comprar una consola»; afiche actual: «escucha la radio los viernes». Escribe una conclusión. Alternativa: usa los documentos del puente.", "Iván aporta cómo comenzó; el acta, una compra aprobada en 2012; el afiche, el horario actual. No sabemos el año de inicio.", ["Cuadro completo.", "Distingue aporte y silencio.", "Conclusión sin forzar."], "Cuadro y conclusión.", "Deducir que la radio empezó en 2012.", "Preguntar qué frase exacta probaría el año de inicio."),
    reinforce="Escribe una cosa que solo diga el testimonio y otra que solo diga la noticia.",
    extend="Agrega a tu cuadro una columna «propósito» y complétala.",
)

# ---------------------------------------------------------------- 4
HALLAZGOS = ("Hallazgos inventados sobre la radio del liceo Puente Largo. A: Iván Soto, ex locutor (autoriza citarlo): «Empezamos con un solo micrófono». B: Acta del centro de estudiantes, 2012: «Se aprueba comprar una consola». "
             "C: Paola Díaz, ex locutora (autoriza citarla): «Yo recuerdo que había dos micrófonos». D: Afiche actual: programas los viernes.")

L(
    OA, 4, materials=MAT,
    use="Aprenderé a redactar un informe breve que responda mi pregunta, atribuya cada hallazgo, muestre las diferencias y reconozca lo que falta.",
    prior=["Sé cruzar fuentes.", "Sé atribuir citas y paráfrasis."],
    explain=[
        "Un informe de investigación escolar puede tener cinco partes: pregunta, fuentes consultadas, hallazgos, conclusión y pendientes. Quien lee debe poder seguir el camino desde cada afirmación hasta su fuente.",
        "Los hallazgos se escriben atribuidos y en pasado o presente según corresponda: «Iván Soto recuerda que...», «El acta de 2012 registra que...». La conclusión responde la pregunta solo hasta donde los hallazgos alcanzan.",
        "Cuando dos personas recuerdan distinto, ambas versiones se presentan. No se promedian, no se elige la del que habla con más seguridad ni se inventa una explicación para que calcen. Se puede decir qué fuente permitiría aclarar el punto. En la tradición oral es normal que existan versiones distintas de un mismo asunto.",
    ],
    vocab=[("hallazgo", "dato encontrado en una fuente"), ("conclusión", "respuesta a la pregunta según los hallazgos"), ("versión", "manera en que alguien cuenta algo"), ("pendiente", "lo que falta averiguar")],
    worked=[
        W("Presentar versiones", HALLAZGOS + " ¿Cómo informar cuántos micrófonos había al comienzo?", ["Iván dice uno.", "Paola recuerda dos.", "Ninguna otra fuente lo aclara."], "Las versiones difieren: Iván Soto recuerda un micrófono y Paola Díaz, dos."),
        W("Conclusión con alcance", "Pregunta: ¿cómo comenzó la radio? Redacta la conclusión.", ["Reunir lo coincidente: hubo micrófonos y locutores.", "Declarar la diferencia.", "Señalar lo pendiente."], "Según dos ex locutores, comenzó con equipo muy simple, aunque difieren en el número de micrófonos; no consta el año de inicio."),
    ],
    mistakes=[
        M("Escribir «había uno o dos micrófonos, o sea, uno y medio».", "Promediar recuerdos crea un dato que nadie dijo.", "Presenta cada versión con su autor."),
        M("Concluir que la radio nació en 2012 por el acta.", "El acta registra la compra de una consola, no el comienzo.", "Lee exactamente qué aprueba el documento."),
    ],
    R=[
        ex("¿Cuántos micrófonos recuerda Paola Díaz?", "Dos", "Es lo que declara en el hallazgo C."),
        ex("¿Qué aprueba el acta de 2012?", "Comprar una consola", "El hallazgo B lo dice."),
        ex("El afiche actual informa que hay programas los: A) lunes B) viernes C) domingos", "B", "Está en el hallazgo D."),
    ],
    C=[
        ex("¿Cuál es un hallazgo bien atribuido? A) Está claro que al comienzo había un micrófono B) Iván Soto recuerda que había un micrófono C) Todos saben que al comienzo había un micrófono", "B", "Dice quién lo recuerda."),
        ex("Una conclusión debe: A) completar con suposiciones lo que las fuentes no dicen B) responder hasta donde alcanzan los datos C) copiar de nuevo cada fuente sin responder la pregunta", "B", "Su límite son los hallazgos."),
        ex("¿Qué parte del informe recoge lo que falta averiguar?", "Los pendientes", "Allí van las preguntas abiertas."),
    ],
    A=[
        ex("Ordena las partes: (1) conclusión (2) hallazgos (3) pregunta (4) pendientes (5) fuentes. Escribe los números.", "3, 5, 2, 1, 4", "Va de la pregunta a lo que queda abierto."),
        ex("¿Qué redacción atribuye bien el hallazgo del acta? A) El acta de 2012 registra que la radio comenzó con una consola B) El acta de 2012 registra que se aprobó comprar una consola C) Se sabe que en 2012 los estudiantes ya usaban una consola", "B", "Identifica documento y año sin ir más allá."),
        ex("¿Cuál es un pendiente real a la luz de los hallazgos A a D? A) qué día se emiten hoy los programas B) en qué año comenzó la radio C) qué aprobó comprar el acta de 2012", "B", "Ninguna fuente entrega el año de inicio."),
    ],
    Z=[
        ex("Paola habla con mucha seguridad e Iván dice «me parece». ¿Basta para elegir la versión de Paola?", "No; la seguridad al hablar no prueba el dato", "Hace falta otro respaldo."),
        ex("¿Qué fuente podría aclarar el número de micrófonos? A) el afiche actual de los programas B) una foto fechada de la época C) la opinión de un oyente de hoy", "B", "Registraría el equipo de entonces."),
    ],
    D=[
        ex("¿Cuál corrige «La radio comenzó en 2012 con un micrófono, como todos cuentan»? A) La radio comenzó en 2012 con uno o dos micrófonos, según los ex locutores. B) Iván Soto recuerda un micrófono y Paola Díaz dos; el acta de 2012 solo registra la compra de una consola. C) La radio comenzó antes de 2012 con dos micrófonos, como demuestra Paola Díaz.", "B", "Quita la fecha de inicio y la generalización."),
        ex(f"En la portada del informe alguien pone {cita(8, 'quechua', 'Tapuy')} y escribe: «así se dice preguntar en las lenguas originarias». ¿Qué corriges?", "La fila es de quechua; no vale para las otras lenguas", "Hay varias lenguas distintas."),
    ],
    context=[ex("Tu grupo no logra acordar qué versión de los micrófonos poner en el informe. ¿Qué regla propones? A) poner la de quien habló con más seguridad y dejar la otra en el cuaderno B) poner ambas con su autor y lo que falta C) escribir una cifra intermedia para que ninguna persona se sienta dejada de lado", "B", "No corresponde borrar ni promediar versiones.")],
    selfcheck=[
        ex("En un informe, ¿puede ir un hallazgo sin decir de qué fuente salió?", "No", "El lector debe poder seguir el camino."),
        ex("¿Mi conclusión dice más que los hallazgos?", "No debe hacerlo", "Agregaría algo no investigado."),
        ex("¿Mostré las versiones distintas?", "Sí", "Ocultarlas falsea la investigación."),
    ],
    task=T("Escribe un informe de cinco partes (100 a 140 palabras) con los hallazgos de la radio o con estos, inventados y autorizados, sobre la biblioteca: Rubén Mella: «iba los miércoles; me contaron que antes fue bodega»; Elena Cruz: «yo la conocí ya como biblioteca; nunca oí lo de la bodega»; aviso actual: abre de lunes a viernes.", "Pendiente: confirmar el uso anterior con un documento del edificio.", ["Cinco partes presentes.", "Hallazgos atribuidos.", "Versiones y pendientes declarados."], "Informe breve.", "Fundir las versiones en una.", "Pedir que trace una línea desde cada frase de la conclusión a un hallazgo."),
    reinforce="Escribe tres hallazgos empezando con «Según...».",
    extend="Agrega una nota sobre cómo obtuviste los permisos y para qué uso valen.",
)

# ---------------------------------------------------------------- 5
VERSIONES = ("Dos relatos inventados sobre la primera feria del barrio El Mirador, contados con permiso. Nora: «La armamos para vender lo que sobraba de los huertos; empezamos cinco puestos». "
             "Sergio: «Para mí empezó como una venta para juntar plata para la plaza; había música».")

L(
    OA, 5, materials=MAT,
    use="Aprenderé a contrastar versiones de un mismo asunto sin elegir una «oficial» ni tratar a nadie como mentiroso.",
    prior=["Sé presentar versiones distintas.", "Sé usar criterios iguales para comparar."],
    explain=[
        "En lo que se transmite oralmente es común que haya varias versiones. Cambian según quién cuenta, qué vivió, a quién escuchó, qué le importa y en qué ocasión habla. Una diferencia no demuestra que alguien mienta.",
        "Contrastar consiste en comparar punto por punto: motivo, momento, personas, lugar, detalles. Algunos puntos coinciden, otros difieren y otros aparecen solo en una versión. Dos explicaciones pueden incluso ser ciertas a la vez, como vender productos y juntar dinero.",
        "No jerarquizar no quiere decir que todo afirme lo mismo ni que no se pueda revisar un dato. Si hace falta saber una fecha o una cantidad, se busca respaldo y se informa. Lo que no se hace es presentar una versión como la única legítima, o descartar la otra porque quien la cuenta es más joven, vive en otro lugar o habla de otro modo.",
    ],
    vocab=[("coincidencia", "punto en que las versiones concuerdan"), ("diferencia", "punto en que cuentan cosas distintas"), ("perspectiva", "lugar o experiencia desde donde se cuenta"), ("legítima", "que merece ser considerada")],
    worked=[
        W("Comparar punto por punto", VERSIONES, ["Coinciden: hubo ventas al comienzo.", "Motivo: sobrantes de huertos según Nora; plaza según Sergio.", "Solo una: cinco puestos (Nora), música (Sergio)."], "Una coincidencia, una diferencia de motivo y un detalle propio de cada uno."),
        W("¿Se excluyen?", "¿Es imposible que ambos motivos sean ciertos?", ["Unos podían vender sobrantes.", "Parte del dinero podía ir a la plaza.", "Ningún relato niega el otro."], "No son incompatibles; con estos datos no se puede saber cuál pesó más."),
    ],
    mistakes=[
        M("Decir que uno de los dos «se equivocó».", "No hay prueba y sus perspectivas pueden ser distintas.", "Describe la diferencia sin juzgar a la persona."),
        M("Mezclar ambos relatos en uno solo sin decirlo.", "El lector cree que existe una versión única.", "Mantén visibles los nombres."),
    ],
    R=[
        ex("¿Con cuántos puestos empezó la feria según Nora?", "Cinco", "Lo menciona en su relato."),
        ex("¿Quién recuerda que había música?", "Sergio", "Es un detalle de su versión."),
        ex("Para Sergio, el dinero era para: A) la plaza B) los huertos C) la radio", "A", "Dice que fue para juntar plata para ella."),
    ],
    C=[
        ex("¿Cuál es la coincidencia? A) ambos mencionan cinco puestos B) ambos hablan de ventas C) ambos recuerdan que hubo música", "B", "Los dos describen ventas al comienzo."),
        ex("«Había música» es un detalle: A) contradicho por Nora B) presente solo en una versión C) comprobado por un documento", "B", "Nora no lo menciona ni lo niega."),
        ex("Verdadero o falso: dos versiones distintas pueden ser ambas honestas.", "Verdadero", "Nacen de experiencias diferentes."),
    ],
    A=[
        ex("¿Qué oración presenta los dos motivos sin elegir? A) Aunque Sergio habla de la plaza, Nora recuerda que el motivo fueron los huertos B) Nora recuerda los sobrantes de huertos; Sergio, el dinero para la plaza C) La feria nació para juntar dinero para la plaza, vendiendo además algo de huertos", "B", "Cada motivo queda atribuido y en paralelo."),
        ex("¿Qué fuente ayudaría a saber la cantidad inicial de puestos? A) un registro de la junta de la época B) la opinión de quien no estuvo C) un sorteo", "A", "Habría anotado el dato entonces."),
        ex("¿Cuál reformula bien «La versión verdadera es la de Nora porque es mayor»? A) La versión de Nora es más confiable porque da una cantidad B) Nora aporta la cantidad de puestos; su edad no decide C) Ninguna versión sirve porque no coinciden en el motivo", "B", "Evalúa aportes, no jerarquías."),
    ],
    Z=[
        ex("Un registro de la época anota ocho puestos. ¿Qué escribirías sobre Nora?", "Que ella recuerda cinco y el registro anota ocho", "Se informa la diferencia sin llamarla mentirosa."),
        ex("¿Por qué la ocasión en que se cuenta puede cambiar un relato? A) porque quien cuenta en público casi siempre inventa lo que dice B) porque se destaca lo que importa en ese momento C) porque lo ocurrido en el pasado cambia cada vez que se nombra", "B", "Se seleccionan detalles según la situación."),
    ],
    D=[
        ex("¿Qué título de mural reconoce que hay más de una memoria? A) La verdadera historia de la feria B) Dos recuerdos de la primera feria C) Así comenzó la feria, según todos", "B", "Anuncia la pluralidad."),
        ex("¿Qué pregunta harías a Nora y a Sergio sin enfrentarlos? A) ¿Por qué cree que la otra persona lo recuerda mal? B) ¿Qué es lo que más recuerda de ese comienzo? C) ¿Puede demostrar que su versión es la correcta?", "B", "No pide desmentir a nadie."),
    ],
    context=[ex("En la junta quieren escribir «la historia oficial» de la feria borrando la versión de Sergio. ¿Qué sugieres? A) dejar solo la de Nora, porque trae una cifra y eso la vuelve la correcta B) registrar ambas con autoría y lo comprobado C) mezclar las dos en un relato sin nombres para que nadie pueda discutirlo", "B", "Conserva la diversidad sin falsear.")],
    selfcheck=[
        ex("Nombra el punto en que coinciden Nora y Sergio.", "Hubo ventas al comienzo", "Es lo que ambos relatan."),
        ex("¿Una diferencia prueba una mentira?", "No", "Puede venir de otra perspectiva."),
        ex("¿Puedo comprobar un dato sin descartar a la persona?", "Sí", "Se revisa el dato, no su valor."),
    ],
    task=T("Contrasta en una tabla estos dos relatos inventados y autorizados sobre el huerto escolar: Gloria: «Partió porque sobraba un patio de tierra; plantamos lechugas». Julián: «Yo me acuerdo que fue idea de un curso de ciencias y que había una manguera rota». Escribe un párrafo que los presente juntos. Alternativa: usa los relatos de la feria.", "Ambas cosas pueden haber ocurrido: sobraba un patio y un curso propuso usarlo; ninguno lo niega.", ["Tabla con coincidencias y diferencias.", "Párrafo atribuido.", "Sin ganador."], "Tabla y párrafo.", "Inventar un acuerdo que nadie dijo.", "Preguntar si cada autor aceptaría cómo quedó contado lo suyo."),
    reinforce="Anota un punto igual y uno distinto entre Nora y Sergio.",
    extend="Explica con un ejemplo de tu curso cómo dos personas recuerdan distinto un mismo acto.",
)

# ---------------------------------------------------------------- 6
EXPO = ("Plan inventado de exposición sobre el puente: mostrar el audio completo de Berta, la noticia de Carla Núñez, una foto de Berta y subir todo a internet. "
        "Permisos: Berta autorizó usar su transcripción en clases; no autorizó audio público, foto ni internet.")

L(
    OA, 6, materials=MAT,
    use="Aprenderé a comunicar los resultados de una investigación oral con permiso, atribución, validación de quienes aportaron y devolución a ellos.",
    prior=["Sé redactar un informe atribuido.", "Sé que un permiso depende del uso."],
    explain=[
        "Comunicar los resultados es la última etapa y no la menos delicada. Antes se revisa que cada material pueda mostrarse en ese lugar y de esa forma: leer una transcripción en clase, exhibirla en una muestra abierta y subirla a internet son usos distintos.",
        "La validación consiste en mostrar a quienes aportaron cómo quedaron sus palabras. Pueden corregir, retirar algo o pedir no ser nombrados. Si el trabajo toca lengua o saberes de un pueblo, además se consulta a la educadora o el educador tradicional o a la comunidad; el curso no puede darse la aprobación a sí mismo.",
        "También es responsable devolver: entregar una copia, invitar a la exposición, agradecer. Investigar no es sacar información y desaparecer. Y al presentar se dice qué se sabe, qué está en duda y qué se dejó fuera por respeto, sin revelar su contenido.",
    ],
    vocab=[("difusión", "acción de hacer circular algo"), ("validación", "revisión por quienes corresponde antes de difundir"), ("devolución", "entrega de los resultados a quienes aportaron"), ("anonimizar", "quitar datos que permiten identificar a alguien")],
    worked=[
        W("Ajustar el plan", EXPO, ["Audio público: sin permiso, se quita.", "Foto e internet: sin permiso, se quitan.", "Transcripción: autorizada para clases."], "Se expone en clases la transcripción y la noticia atribuida; nada de Berta va a internet ni a una muestra abierta sin nuevo permiso."),
        W("Presentar con honestidad", "Redacta el cierre de la exposición.", ["Decir lo respaldado.", "Decir lo pendiente.", "Agradecer."], "Sabemos que Berta cruzaba el puente para ir a la escuela; no pudimos confirmar la balsa. Agradecemos a Berta Salinas su tiempo."),
    ],
    mistakes=[
        M("Suponer que quitar el nombre permite publicar cualquier audio.", "La voz identifica y el permiso sigue faltando.", "Pide autorización para ese uso o no lo difundas."),
        M("Terminar la investigación sin avisar a quien colaboró.", "La persona no sabe cómo se usaron sus palabras.", "Muestra el resultado y entrega una copia."),
    ],
    R=[
        ex("¿Para qué uso autorizó Berta su transcripción?", "Para clases", "La nota de permisos lo limita."),
        ex("Según la nota de permisos, ¿autorizó Berta subir material a internet?", "No", "La nota excluye internet."),
        ex("Devolver los resultados significa: A) borrar todo al terminar B) entregarlos a quienes aportaron C) guardarlos solo en el curso", "B", "Es compartir con las fuentes."),
    ],
    C=[
        ex("¿Leer en clase y subir a internet son el mismo uso?", "No", "Cambian el público y las posibilidades de copia."),
        ex("¿Quién no puede ser la única validación de un contenido cultural de un pueblo? A) la comunidad B) el propio curso C) la educadora tradicional", "B", "No puede aprobarse a sí mismo."),
        ex("¿Qué puede pedir Berta al revisar?", "Corregir, retirar algo o no ser nombrada", "Son sus palabras."),
    ],
    A=[
        ex("Berta responde: «Pueden exponer en el colegio, sin mi nombre». ¿Cómo la atribuyes?", "Una vecina de Villa Estero", "Cumple la condición y conserva el origen."),
        ex("Una fuente retira una frase después de revisar. ¿Qué haces?", "La elimino de todo lo que se va a difundir", "Su permiso ya no la incluye."),
        ex("¿Qué pie corresponde a la transcripción que se muestra en la sala? A) Testimonio recogido en el barrio, de libre uso B) Berta Salinas; autorizado solo para clases C) Berta Salinas; autorizado para clases e internet", "B", "Indica autoría y condición real."),
    ],
    Z=[
        ex("¿Se puede decir en la exposición que hubo una parte reservada? Explica cómo.", "Sí, informando que algo se dejó fuera por respeto, sin revelar qué dice", "Es transparente sin romper el límite."),
        ex("¿Por qué quitar solo el nombre puede no anonimizar en un barrio pequeño?", "Otros detalles permiten reconocer a la persona", "El contexto también identifica."),
    ],
    D=[
        ex("¿Qué pregunta pide bien un permiso nuevo para una muestra abierta? A) Como ya autorizó su relato en clases, lo pondremos en la muestra, ¿está bien? B) ¿Autoriza exhibir su relato en la muestra abierta, con o sin nombre? Puede decir que no. C) ¿Nos autoriza a usar su relato como queramos de ahora en adelante?", "B", "Precisa uso, lugar y libertad de negarse."),
        arith("La exposición dura 12 minutos y se reservan 3 para preguntas. El resto se reparte en partes iguales entre 3 expositores. ¿Cuántos minutos tiene cada uno?", "(12-3)//3", "Se restan las preguntas y se divide entre tres."),
    ],
    context=[ex("El día de la muestra, un visitante graba la transcripción exhibida para publicarla. ¿Qué dice tu grupo? A) que puede publicarla siempre que mencione a Berta y a nuestro curso B) que no está autorizado y le piden no grabar C) que lo decida él, porque lo exhibido en la muestra ya es de todos", "B", "El permiso de la fuente no cubre esa difusión.")],
    selfcheck=[
        ex("¿Se revisa el permiso material por material o basta uno para todo?", "Material por material", "Los permisos son específicos."),
        ex("¿Mostré a las fuentes cómo quedaron?", "Antes de difundir", "Pueden corregir o retirar."),
        ex("¿Planifiqué una devolución?", "Sí, copia o invitación y agradecimiento", "Investigar incluye retribuir."),
    ],
    task=T("Prepara el plan de comunicación de tu investigación (o de esta, inventada: la radio del liceo, con Iván Soto y Paola Díaz, que autorizaron citas en clases): formato, qué se muestra, permiso de cada material, validación, devolución y una frase sobre lo que no se sabe. Incluye qué harás si una persona retira su aporte.", "Panel en la sala con dos citas atribuidas; se muestra antes a Iván y Paola; se les entrega una copia; no sabemos el año de inicio.", ["Cada material con su permiso.", "Validación y devolución.", "Declara dudas y plan si retiran algo."], "Plan de comunicación.", "Difundir más allá de lo autorizado.", "Preguntar quién podrá ver el trabajo y si la fuente lo sabe."),
    reinforce="Haz una tabla con material, permiso y lugar donde sí puede mostrarse.",
    extend="Escribe la tarjeta de agradecimiento a quienes colaboraron, contando qué aprendiste.",
)

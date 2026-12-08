"""Lenguaje y Comunicación EPJA Nivel 3 básico, módulo 3: OAD-10, interrogativas directas e indirectas en entrevistas.
Textos y personas inventados."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = (
    "Lápiz, goma y cuaderno. Los textos están escritos en cada ejercicio y son inventados: no necesitas audio ni internet. "
    "Si quieres, léelos en voz alta para oír la entonación de las preguntas. No escribas datos personales reales."
)

build = make_build(MATERIALS)
O = "EPJA-LECO-NB3-OAD-10"

F1 = ("Entrevista de ejemplo (inventada) a Pedro, repartidor. P: ¿Dónde comienza su recorrido? R: En la bodega del sector norte. "
      "P: Cuéntenos cómo ordena los paquetes. R: Por calle. P: ¿Cuántas entregas hace al día? R: Cerca de cuarenta.")
F2 = ("Entrevista de ejemplo (inventada) a Clara, auxiliar de párvulos. P: Quisiera saber qué es lo que más le gusta de su trabajo. "
      "R: Ver cómo aprenden. P: ¿Quién le enseñó el oficio? R: Una colega antigua. P: Dígame cuándo empezó. R: Hace cinco años.")
F3 = ("Notas de ejemplo (inventadas) para una entrevista a un mecánico, aún sin corregir: 1) cuando abrio el taller "
      "2) Me gustaría saber cuál es la falla más común 3) como aprendio 4) Explíquenos por qué recomienda la revisión.")
F4 = ("Texto de ejemplo (inventado) de una periodista barrial: «Le pregunté a don Ramiro por qué sigue reparando radios. Me respondió que le gusta "
      "escuchar cuando vuelven a sonar. ¿Qué haría si cerrara el taller?, quise saber. No sé dónde pondría tantas piezas, dijo entre risas, porque "
      "las guardo desde joven».")
F5 = ("Correo de ejemplo (inventado) para preparar una entrevista: «Estimada señora Fuentes: Le escribo para saber cuando podría recibirnos. "
      "También quisiera preguntarle donde funciona la olla común. Y como se organizan las cocineras. ¿Cuantas raciones preparan. Saludos, Iván».")
F6 = ("Entrevista de ejemplo (inventada) a Berta, cuidadora. P: ¿Cómo es una mañana suya? R: Preparo el desayuno y reviso la lista de tareas. "
      "P: Me interesa saber quién la reemplaza cuando descansa. R: La hija del señor que cuido. P: ¿Por qué eligió este trabajo? "
      "R: Porque cuidé a mi abuelo y aprendí a tener paciencia.")

# 1
build(
    O, 1, F1,
    use="Hoy escucho y miro las preguntas que uso a diario para descubrir que no todas llevan signos de interrogación.",
    prior=["Hago preguntas todos los días.", "He visto los signos ¿ ?.", "Sé qué es una entrevista."],
    explain=[
        "Una oración interrogativa pide información. Puede hacerse de dos maneras. La interrogativa directa pregunta de frente y se escribe entre signos de interrogación: «¿Dónde trabaja?». En español se usan dos signos, el que abre (¿) y el que cierra (?).",
        "La interrogativa indirecta va dentro de otra oración que la presenta, y no lleva signos: «Cuéntenos dónde trabaja», «Quiero saber dónde trabaja». Sigue preguntando algo, aunque suene como pedido o comentario.",
        "En ambas, palabras como qué, quién, dónde, cómo, cuándo y cuánto llevan tilde porque preguntan. Ya las usas al hablar; ahora aprenderás a escribirlas.",
    ],
    vocab=[("interrogativa directa", "pregunta de frente, con signos ¿ ?"), ("interrogativa indirecta", "pregunta incluida en otra oración, sin signos"), ("tilde", "rayita que se escribe sobre una vocal"), ("signos de interrogación", "¿ al comienzo y ? al final")],
    worked=[
        ("Pasar de directa a indirecta", "Pregunta de ejemplo: «¿Dónde queda la sede?»", ["Agrego una frase de apertura: «Quiero saber».", "Quito los signos y mantengo la tilde en «dónde»."], "Quiero saber dónde queda la sede."),
        ("Reconocer el tipo", "Frase: «Dígame cuánto cuesta el pasaje.»", ["No tiene signos de interrogación.", "«Dígame» introduce algo que se quiere averiguar."], "Es una interrogativa indirecta"),
    ],
    mistakes=[("Escribir solo el signo final.", "El español usa signo de apertura y de cierre.", "Pon ¿ donde empieza la pregunta."),
              ("Creer que sin signos no hay pregunta.", "La indirecta pregunta sin signos.", "Busca si la oración pide saber algo.")],
    T=[
        ("ab", "{F} ¿Cuál es una interrogativa directa?", "¿Dónde comienza su recorrido?", "Cuéntenos cómo ordena los paquetes.", "La primera pregunta de frente y usa signos."),
        ("{F} Copia la palabra que pregunta en «Cuéntenos cómo ordena los paquetes».", "cómo", "Cómo pregunta por la manera y por eso lleva tilde."),
        ("abc", "¿Qué signos usa una interrogativa directa en español?", "Uno de apertura y otro de cierre", "Solo uno al final", "Ninguno", "Se escriben los dos: ¿ y ?."),
        ("abc", "{F} «Cuéntenos cómo ordena los paquetes» es:", "una interrogativa indirecta", "una interrogativa directa", "una despedida", "Pide saber algo dentro de otra oración, sin signos."),
        ("ab", "¿Cuál está bien escrita?", "¿Cuántas entregas hace?", "Cuántas entregas hace?", "La correcta abre y cierra la pregunta."),
        ("{F} ¿Cuántas preguntas directas hay en la entrevista? Escribe el número.", "dos", "Son la de dónde comienza y la de cuántas entregas."),
        ("abc", "¿Cuál es la indirecta de «¿Qué reparte?»?", "Quiero saber qué reparte.", "¿Quiero saber qué reparte.", "Quiero saber que reparte?", "No lleva signos y qué mantiene la tilde."),
        ("ab", "«Me pregunto quién recibe el paquete». ¿Lleva signos de interrogación?", "No, porque es indirecta", "Sí, porque dice «me pregunto»", "El verbo preguntar introduce la duda, pero la oración es afirmativa en su forma."),
        ("abc", "Convierte a directa: «Dígame cuándo termina».", "¿Cuándo termina?", "Cuando termina.", "Dígame cuándo termina?", "La directa pregunta de frente, con signos y tilde."),
        ("abc", "¿Por qué «dónde» lleva tilde en «No sé dónde dejó la caja»?", "Porque pregunta de forma indirecta", "Porque está al medio", "Porque la oración es larga", "Dónde expresa lo que se ignora, es decir, una pregunta indirecta."),
        ("ab", "Una persona escribe: «¿Cuéntenos cómo trabaja?». ¿Qué conviene?", "Quitar los signos, porque es un pedido con pregunta indirecta", "Dejarla igual", "«Cuéntenos» es una petición; la pregunta va incluida y no usa signos."),
        ("abc", "¿Qué oración NO pregunta nada?", "La bodega está en el sector norte.", "Quiero saber dónde está la bodega.", "¿Dónde está la bodega?", "Solo informa; las otras piden un dato."),
        ("ab", "¿Cuál suena más cortés para pedir un dato a un desconocido?", "Quisiera saber a qué hora cierra.", "¿Hora de cierre?", "La indirecta con «quisiera saber» es una forma amable de preguntar."),
    ],
    ctx=("abc", "Dejas un recado escrito en una oficina de ejemplo para saber el horario. ¿Cuál está bien escrito?", "Quisiera saber a qué hora atienden.", "Quisiera saber a que hora atienden?", "A que hora atienden.", "Es indirecta, sin signos y con tilde en qué."),
    sc=[("¿Qué signos tiene una pregunta directa?", "¿ al inicio y ? al final", "Los dos son obligatorios en español."),
        ("En Lenguaje: ¿qué es una interrogativa indirecta?", "Una pregunta incluida en otra oración, sin signos", "Pregunta, aunque no lo parezca por los signos."),
        ("¿Lleva tilde «quién» en «No sé quién llamó»?", "Sí, porque pregunta indirectamente", "La tilde no depende de los signos.")],
    op=("Escribe tres preguntas para un repartidor de ejemplo: dos directas y una indirecta.",
        "¿Cuándo descansa? ¿Qué calle es difícil? Cuéntenos cómo evita errores.",
        ["dos con ambos signos", "una sin signos", "tildes en las palabras que preguntan"],
        ["tres oraciones en el cuaderno"],
        ["olvidar el signo de apertura", "poner signos a la indirecta"],
        "Revisa cada oración: ¿pregunta de frente o dentro de otra?"),
    reinforce="Copia dos preguntas que hayas oído hoy, sin nombres reales, y ponles signos y tildes.",
    extend="Reescribe las dos preguntas directas de Pedro como indirectas y compara el tono.",
)

# 2
build(
    O, 2, F2,
    use="Hoy conozco las palabras interrogativas y su tilde, y las distingo de sus parecidas sin tilde.",
    prior=["Reconozco preguntas directas e indirectas.", "Sé poner los signos.", "Leo oraciones breves."],
    explain=[
        "Las palabras interrogativas son qué, quién, cuál, cómo, dónde, cuándo y cuánto, con sus plurales o femeninos (quiénes, cuáles, cuántas). Algunas son pronombres porque reemplazan un nombre: «¿Quién vino?».",
        "Llevan tilde cuando preguntan, directa o indirectamente. Es la tilde diacrítica: distingue palabras que se escriben igual pero cumplen otra función.",
        "Sin tilde, esas palabras unen o relacionan ideas: «La señora que atiende», «Cuando llego, saludo», «Lo hago como me enseñaron». Para decidir, pregúntate si hay algo que se quiere averiguar. En una entrevista, esa decisión cambia lo que el lector entiende.",
    ],
    vocab=[("pronombre", "palabra que reemplaza un nombre"), ("tilde diacrítica", "tilde que distingue palabras iguales con distinta función"), ("palabra interrogativa", "la que sirve para preguntar"), ("función", "trabajo que cumple una palabra")],
    worked=[
        ("Con y sin tilde: que", "Frases: «¿Qué enseña?» y «La colega que me enseñó».", ["En la primera se pregunta por algo.", "En la segunda «que» une «colega» con lo que hizo."], "Qué lleva tilde solo en la primera"),
        ("Con y sin tilde: cuando", "Frases: «Dígame cuándo empezó» y «Cuando empezó, aprendió rápido».", ["La primera pide una fecha.", "La segunda solo ubica en el tiempo."], "Cuándo (pregunta) y cuando (sin preguntar)"),
    ],
    mistakes=[("Poner tilde a todo «que».", "Solo lleva tilde si pregunta o exclama.", "Busca si se quiere averiguar algo."),
              ("Quitar la tilde en la indirecta.", "La indirecta también pregunta.", "Mantén qué, cómo o dónde con tilde.")],
    T=[
        ("ab", "{F} En «Quisiera saber qué es lo que más le gusta», ¿cuál lleva tilde?", "el primer «que»", "el segundo «que»", "El primero pregunta; el segundo solo une «lo» con «más le gusta»."),
        ("{F} ¿Qué palabra pregunta por una persona? Escríbela.", "quién", "La palabra quién sirve para preguntar por personas."),
        ("abc", "¿Qué palabra pregunta por un lugar?", "dónde", "cuándo", "cuánto", "La palabra dónde pide que se indique un lugar."),
        ("abc", "{F} «Dígame cuándo empezó» pide:", "un momento en el tiempo", "un lugar", "una cantidad", "La palabra cuándo pregunta por un momento del tiempo."),
        ("ab", "Elige: «La colega ___ me enseñó se jubiló».", "que", "qué", "No se pregunta nada: «que» une la oración."),
        ("{F} ¿Cuántos años hace que Clara empezó? Escribe el número.", "cinco", "La última respuesta dice hace cinco años."),
        ("abc", "Elige: «No sé ___ vendrá a cuidar hoy».", "quién", "quien", "quíen", "Pregunta indirecta por una persona, con tilde en la é."),
        ("ab", "Elige: «___ llego temprano, preparo la sala».", "Cuando", "Cuándo", "Solo ubica en el tiempo, no pregunta."),
        ("abc", "¿Cuál está bien escrita?", "¿Cuántas salas hay?", "¿Cuantas salas hay?", "¿Cuantás salas hay?", "Cuántas pregunta por cantidad y lleva tilde en la a."),
        ("abc", "Elige: «Lo hago ___ me explicaron, pero no sé ___ resultará».", "como / cómo", "cómo / como", "como / como", "El primero compara la manera sin preguntar; el segundo es pregunta indirecta."),
        ("ab", "¿Cuál es correcta?", "Explíqueme cuál es su horario.", "Explíqueme cual es su horario.", "Cuál pregunta de modo indirecto y lleva tilde."),
        ("abc", "En «Pregunte por la señora que atiende», ¿por qué «que» no lleva tilde?", "Porque no pregunta: identifica a la señora", "Porque está al final", "Porque la frase es una orden", "Une el nombre con su descripción."),
        ("ab", "Escriben «Dime que quieres» y «Dime qué quieres». ¿Cuál pide saber el deseo?", "Dime qué quieres", "Dime que quieres", "Solo con tilde qué pregunta por lo que se desea; sin tilde pide decir que se quiere."),
    ],
    ctx=("abc", "En un formulario de ejemplo debes anotar una duda para la encargada. ¿Cuál está bien escrita?", "Necesito saber dónde entrego los documentos.", "Necesito saber donde entrego los documentos.", "Necesito saber dónde entrego los documentos?", "Es indirecta: tilde sí, signos no."),
    sc=[("Nombra tres palabras interrogativas con tilde.", "Qué, quién y dónde (o cómo, cuándo, cuánto, cuál)", "Todas ellas sirven para pedir un dato que falta."),
        ("En Lenguaje: ¿qué es un pronombre?", "Una palabra que reemplaza un nombre", "Quién reemplaza a la persona que se busca."),
        ("¿Lleva tilde «cuando» en «Cuando puedo, estudio»?", "No, porque no pregunta", "No pregunta nada, solo indica en qué momento.")],
    op=("Escribe cuatro oraciones con «donde» o «dónde» y «como» o «cómo»: una de cada forma.",
        "¿Dónde vive el cuidador? La casa donde trabajo es grande. No sé cómo llegar. Trabajo como me enseñaron.",
        ["usa las cuatro formas", "la tilde coincide con la función", "los signos van solo en la directa"],
        ["cuatro oraciones"],
        ["tildar sin que haya pregunta", "olvidar la tilde en la indirecta"],
        "Para cada oración, di qué quieres averiguar; si nada, no lleva tilde."),
    reinforce="Haz una lista de las siete palabras interrogativas y escribe qué dato pide cada una.",
    extend="Busca en las preguntas de Clara cuáles son directas y transforma una indirecta en directa.",
)

# 3
build(
    O, 3, F3,
    use="Hoy sigo un método de tres pasos para corregir preguntas: identificar el tipo, poner signos y poner tildes.",
    prior=["Conozco las palabras interrogativas.", "Distingo directa de indirecta.", "Sé usar la tilde que pregunta."],
    explain=[
        "Paso 1: lee la oración y decide si pregunta de frente o dentro de otra. Frases como «quiero saber», «explíquenos» o «me gustaría saber» anuncian una indirecta.",
        "Paso 2: si es directa, pon ¿ donde empieza la pregunta y ? donde termina. Si hay un nombre o una frase antes, el signo se abre justo donde nace la pregunta: «Y usted, ¿cómo aprendió?».",
        "Paso 3: marca la tilde en la palabra que pregunta y revisa otras tildes, como las de verbos en pasado: abrió, aprendió. Además, después de signo de cierre no se escribe punto.",
    ],
    vocab=[("identificar", "reconocer qué es algo"), ("frase introductoria", "la que presenta una pregunta indirecta"), ("signo de cierre", "el signo ? que termina la pregunta"), ("verbo en pasado", "acción ya ocurrida, como abrió")],
    worked=[
        ("Corregir una directa", "Original: «desde cuando atiende»", ["Es de frente: es directa.", "Pongo mayúscula y signos.", "Cuándo lleva tilde."], "¿Desde cuándo atiende?"),
        ("Abrir el signo en el lugar correcto", "Original: «Don Luis, que repara más»", ["El nombre va fuera de la pregunta.", "Qué pregunta y lleva tilde."], "Don Luis, ¿qué repara más?"),
    ],
    mistakes=[("Abrir el signo antes del nombre.", "El vocativo (a quien se llama) queda fuera.", "Abre ¿ justo donde empieza la pregunta."),
              ("Poner punto después de ?.", "El signo de cierre ya termina la oración.", "Escribe ? y sigue con mayúscula.")],
    T=[
        ("ab", "{F} La nota 1 es:", "una pregunta directa sin corregir", "una indirecta bien escrita", "No tiene frase introductoria: pregunta de frente."),
        ("{F} ¿Qué frase introduce la pregunta en la nota 2? Cópiala.", "Me gustaría saber", "Esa frase anuncia que la pregunta es indirecta."),
        ("abc", "{F} ¿Cómo queda la nota 1?", "¿Cuándo abrió el taller?", "¿Cuando abrio el taller?", "Cuándo abrió el taller.", "Lleva signos, mayúscula y tildes en cuándo y abrió."),
        ("abc", "{F} ¿Cómo queda la nota 3?", "¿Cómo aprendió?", "¿Como aprendió?", "Cómo aprendió?", "Es directa, por eso lleva ambos signos y tildes."),
        ("ab", "{F} La nota 2, ¿necesita signos?", "No", "Sí", "Es indirecta y termina en punto."),
        ("{F} En la nota 4, ¿qué expresión pregunta por la razón? Escríbela.", "por qué", "Por qué, separado y con tilde, pregunta la causa."),
        ("abc", "¿Cuál abre bien el signo?", "Señora Ana, ¿cómo está?", "¿Señora Ana, cómo está", "Señora Ana ¿, cómo está?", "El signo se abre donde empieza la pregunta y se cierra al final."),
        ("ab", "¿Cuál está correcta?", "¿Quién ayuda? Mi hijo.", "¿Quién ayuda?. Mi hijo.", "Después de ? no va punto."),
        ("abc", "Corrige: «explíquenos como cobra».", "Explíquenos cómo cobra.", "¿Explíquenos como cobra?", "Explíquenos como cobra.", "Indirecta: sin signos, con tilde en cómo."),
        ("abc", "«Llego temprano porque hay fila». ¿Cómo se escribe «porque»?", "Junto y sin tilde, porque da la causa", "Separado y con tilde", "Junto y con tilde", "No está preguntando, sino explicando el motivo de algo."),
        ("ab", "¿Cuál es correcta?", "No entiendo por qué falló el freno.", "No entiendo porque falló el freno.", "Se pregunta indirectamente la causa: por qué."),
        ("abc", "¿Cuál tiene todo correcto?", "Y usted, ¿dónde estudió?", "Y usted, ¿donde estudio?", "¿Y usted, dónde estudió.", "Tiene signos bien puestos y tildes en dónde y estudió."),
        ("ab", "¿Por qué importa la tilde de «estudio» y «estudió»?", "Cambia quién actúa y cuándo", "No cambia nada", "«Estudio» es yo ahora; «estudió» es otra persona en el pasado."),
    ],
    ctx=("abc", "Preparas por escrito una pregunta para el mecánico de ejemplo sobre un presupuesto. ¿Cuál está correcta?", "¿Cuánto costaría cambiar la pieza?", "Cuanto costaría cambiar la pieza?", "¿Cuánto costaría cambiar la pieza.", "Ambos signos y tilde en cuánto."),
    sc=[("¿Cuál es el primer paso para corregir una pregunta?", "Decidir si es directa o indirecta", "De eso depende poner signos o no."),
        ("¿Se pone punto después de ?", "No", "El signo de cierre ya termina la oración."),
        ("¿Cómo se escribe «porque» al explicar una causa?", "Junto y sin tilde", "Separado y con tilde pregunta la razón.")],
    op=("{F}\nCorrige las cuatro notas aplicando los tres pasos.",
        "1) ¿Cuándo abrió el taller? 2) Me gustaría saber cuál es la falla más común. 3) ¿Cómo aprendió? 4) Explíquenos por qué recomienda la revisión.",
        ["clasifica cada nota", "signos solo en las directas", "tildes correctas"],
        ["cuatro oraciones corregidas"],
        ["poner signos en la 2 o la 4", "olvidar tilde en abrió"],
        "Compara tus cuatro oraciones y revisa un paso a la vez."),
    reinforce="Corrige: «cuando cierra», «quien atiende» y «donde queda», como preguntas directas.",
    extend="Escribe dos preguntas más para el mecánico, una de cada tipo, usando por qué.",
)

# 4
build(
    O, 4, F4,
    use="Hoy practico reconociendo preguntas dentro de un relato, donde se mezclan con otras palabras parecidas.",
    prior=["Aplico los tres pasos.", "Distingo por qué y porque.", "Sé qué es una indirecta."],
    explain=[
        "Un relato sobre una entrevista puede contar las preguntas en forma indirecta: «Le pregunté por qué sigue». Eso se llama estilo indirecto, porque no copia las palabras exactas.",
        "También puede citar la pregunta tal como se dijo, en estilo directo, con sus signos: «¿Qué haría?, quise saber».",
        "Hay cuatro formas que se confunden. Por qué (pregunta la causa), porque (explica la causa), el porqué (significa el motivo y va con artículo) y por que (equivale a «por el cual»). Fíjate en lo que quiere decir la oración antes de escribirla.",
    ],
    vocab=[("estilo directo", "copiar las palabras tal como se dijeron"), ("estilo indirecto", "contar con otras palabras lo que se dijo"), ("porqué", "sustantivo que significa motivo"), ("causa", "razón por la que ocurre algo")],
    worked=[
        ("De directo a indirecto", "Ejemplo: «¿Dónde guarda las piezas?», le pregunté.", ["Quito los signos.", "Uno con «Le pregunté».", "Cambio «guarda» según quien cuenta."], "Le pregunté dónde guarda las piezas."),
        ("Elegir porqué", "Oración: «No explicó el ___ de su decisión».", ["Antes hay un artículo: «el».", "Se puede reemplazar por «motivo»."], "porqué"),
    ],
    mistakes=[("Escribir «porque» al preguntar la causa.", "Junto se usa para responder.", "En preguntas usa por qué."),
              ("Dejar signos al pasar a estilo indirecto.", "El indirecto no pregunta de frente.", "Quita ¿ ? y cierra con punto.")],
    T=[
        ("ab", "{F} «Le pregunté a don Ramiro por qué sigue reparando radios» está en estilo:", "indirecto", "directo", "Cuenta la pregunta sin copiarla con signos."),
        ("{F} Copia la pregunta que aparece con signos.", "¿Qué haría si cerrara el taller?", "Es la única citada en estilo directo."),
        ("abc", "{F} ¿Qué le gusta a don Ramiro?", "Escuchar cuando las radios vuelven a sonar", "Cerrar el taller", "Vender piezas nuevas", "Don Ramiro lo explica en su primera respuesta."),
        ("abc", "{F} En «porque las guardo desde joven», «porque»:", "explica una causa", "pregunta una causa", "significa motivo con artículo", "Da la razón de que tenga tantas piezas."),
        ("ab", "{F} «No sé dónde pondría tantas piezas» contiene:", "una interrogativa indirecta", "una interrogativa directa", "Dónde pregunta dentro de la frase «No sé»."),
        ("{F} En «cuando vuelven a sonar», ¿lleva tilde «cuando»? Responde sí o no.", "no", "No pregunta nada; solo indica el momento en que ocurre."),
        ("abc", "Pasa a indirecto: «¿Cuánto cobra?», preguntó la clienta.", "La clienta preguntó cuánto cobra.", "La clienta preguntó ¿cuánto cobra?", "La clienta preguntó cuanto cobra.", "Sin signos y con tilde en cuánto."),
        ("ab", "Elige: «¿___ cerró temprano?»", "Por qué", "Porque", "Se pregunta la causa, así que va separado y tildado."),
        ("abc", "Elige: «Quiero entender el ___ del cambio de horario».", "porqué", "por qué", "porque", "Va con artículo y significa motivo."),
        ("abc", "Pasa a directo: «Le pregunté quién le enseñó».", "¿Quién le enseñó?", "¿Quien le enseñó.", "Quién le enseñó.", "Pregunta de frente con signos y tilde."),
        ("ab", "¿Cuál es correcta?", "No fui porque llovía.", "No fui por qué llovía.", "Explica la causa de no ir."),
        ("abc", "¿Qué oración tiene un error?", "Quiero saber cuando abren.", "Cuando abrimos, hay fila.", "¿Cuándo abrimos?", "Es pregunta indirecta y falta la tilde en cuándo."),
        ("ab", "Una persona dice que una nota periodística siempre debe usar estilo directo. ¿Es cierto?", "No: puede combinar ambos según lo que quiera destacar", "Sí: el indirecto está mal escrito", "El relato de ejemplo mezcla los dos y se entiende bien."),
    ],
    ctx=("abc", "Anotas lo que te dijo una funcionaria de ejemplo para contarlo en casa. ¿Cuál está bien?", "Le pregunté qué documentos faltaban.", "Le pregunté ¿que documentos faltaban?", "Le pregunté que documentos faltaban.", "Indirecta: sin signos y con tilde en qué."),
    sc=[("Al relatar una entrevista, ¿en qué consiste el estilo indirecto?", "Contar con otras palabras lo que se dijo o preguntó", "No reproduce los signos de la pregunta."),
        ("¿Cuál se usa para preguntar la causa: por qué o porque?", "por qué", "La forma junta, porque, sirve para dar la respuesta."),
        ("En Lenguaje: ¿qué significa «el porqué»?", "El motivo", "Es un sustantivo y va con artículo.")],
    op=("{F}\nReescribe en estilo indirecto la pregunta citada y en estilo directo la primera pregunta indirecta.",
        "Quise saber qué haría si cerrara el taller. ¿Por qué sigue reparando radios?",
        ["una indirecta sin signos", "una directa con signos", "tildes correctas"],
        ["dos oraciones"],
        ["conservar signos en la indirecta", "escribir porque en la pregunta"],
        "Lee en voz alta cada una y comprueba que la entonación coincida con los signos."),
    reinforce="Completa en tu cuaderno una oración con por qué, otra con porque y otra con el porqué.",
    extend="Escribe un párrafo de cuatro líneas que cuente una entrevista inventada usando ambos estilos.",
)

# 5
build(
    O, 5, F5,
    use="Hoy aplico lo aprendido corrigiendo un correo para pedir una entrevista en la comunidad.",
    prior=["Corrijo preguntas en tres pasos.", "Distingo estilos directo e indirecto.", "Conozco las partes de un correo."],
    explain=[
        "En un correo formal conviene preguntar con cortesía, y las indirectas ayudan: «Quisiera saber cuándo podría recibirnos». Se mantienen las tildes y no se usan signos.",
        "Si se hace una pregunta de frente, deben abrirse y cerrarse los signos: «¿Cuántas raciones preparan?».",
        "Un texto con preguntas bien escritas se entiende a la primera y muestra respeto por quien lo lee. Revisar antes de enviar es parte del trabajo: lee oración por oración, busca cada palabra que pregunta y decide si lleva tilde y signos. Evita juntar varias preguntas en una sola oración.",
    ],
    vocab=[("correo formal", "mensaje respetuoso a una persona o institución"), ("cortesía", "trato amable y respetuoso"), ("revisar", "leer para encontrar y corregir errores"), ("destinatario", "quien recibe el mensaje")],
    worked=[
        ("Suavizar una pregunta", "Ejemplo: «¿Cuándo nos atiende?» en un correo formal.", ["Uso «Quisiera saber».", "Paso a indirecta."], "Quisiera saber cuándo podría atendernos."),
        ("Revisar una línea", "Línea: «Digame donde firmo?»", ["Es un pedido con pregunta indirecta: sin signo.", "Digo «Dígame», con tilde."], "Dígame dónde firmo."),
    ],
    mistakes=[("Usar signo final en una indirecta.", "Se mezclan las dos formas.", "Decide una y escríbela completa."),
              ("Olvidar la tilde porque el mensaje es informal o rápido.", "La tilde cambia la función de la palabra.", "Revisa antes de enviar.")],
    T=[
        ("ab", "{F} ¿Para qué escribe Iván?", "Para preparar una entrevista", "Para vender raciones", "Pide cuándo recibirlos y datos sobre la olla común."),
        ("{F} ¿A quién se dirige? Escribe el apellido.", "Fuentes", "El saludo inicial del correo nombra a la señora Fuentes."),
        ("abc", "{F} ¿Qué falta en «saber cuando podría recibirnos»?", "La tilde en cuándo", "Los signos de interrogación", "Una coma después de saber", "Es una pregunta indirecta, así que cuándo lleva tilde."),
        ("abc", "{F} Corrige «preguntarle donde funciona la olla común».", "preguntarle dónde funciona la olla común", "preguntarle ¿donde funciona la olla común?", "preguntarle donde funciona la olla común?", "Indirecta con tilde y sin signos."),
        ("ab", "{F} «Y como se organizan las cocineras» necesita:", "tilde en cómo", "signo final solamente", "Se pregunta la manera de organizarse."),
        ("{F} Escribe correctamente la pregunta sobre las raciones.", "¿Cuántas raciones preparan?", "Es directa: tilde en cuántas y ambos signos."),
        ("abc", "¿Cuál es la forma más cortés?", "Quisiera saber a qué hora podemos ir.", "¿A qué hora, pues?", "Hora de la visita.", "Usa una fórmula amable y es clara."),
        ("ab", "¿Cuál está correcta?", "¿Podemos llevar una grabadora?", "¿Podemos llevar una grabadora.", "La directa se cierra con ?."),
        ("abc", "¿Cuál pregunta pide permiso para publicar?", "Quisiera saber si podemos publicar sus respuestas.", "Quisiera saber cuántas ollas hay.", "Quisiera saber dónde queda.", "Solo la primera pregunta por publicar."),
        ("abc", "En «Quisiera saber si puede el lunes», ¿lleva tilde «si»?", "No: introduce una pregunta de sí o no", "Sí, siempre en preguntas", "Sí, porque va después de saber", "El «si» que introduce una duda no lleva tilde."),
        ("ab", "¿Cuál es correcta?", "Si puede, avísenos. Sí, podemos esperar.", "Sí puede, avísenos. Si, podemos esperar.", "«Si» sin tilde pone una condición; «sí» con tilde afirma."),
        ("abc", "¿Qué mejora más el correo de Iván?", "Tildar las palabras que preguntan y cerrar bien los signos", "Escribir todo en mayúsculas", "Quitar el saludo", "Así se lee claro y respetuoso."),
        ("ab", "Antes de publicar respuestas de una persona, lo respetuoso es:", "preguntarle si autoriza", "publicar sin avisar", "La persona decide sobre lo que se difunde de ella."),
    ],
    ctx=("abc", "Escribirás a la junta de vecinos de ejemplo para pedir la sede. ¿Qué oración usarías?", "Quisiera saber cuándo está disponible la sede.", "Quisiera saber cuando esta disponible la sede?", "¿Quisiera saber cuando está la sede.", "Indirecta bien tildada y sin signos."),
    sc=[("¿Qué forma de preguntar es útil para ser cortés?", "La interrogativa indirecta", "Suaviza el pedido con una frase introductoria."),
        ("¿Lleva tilde el «si» de «no sé si vendrá»?", "No", "Introduce una duda y no afirma."),
        ("¿Cuándo usas ambos signos?", "En la interrogativa directa", "Se abre y se cierra la pregunta.")],
    op=("{F}\nReescribe el correo completo, corregido, y agrega una pregunta indirecta sobre permiso para publicar.",
        "Estimada señora Fuentes: Le escribo para saber cuándo podría recibirnos. Quisiera preguntarle dónde funciona la olla común y cómo se organizan las cocineras. ¿Cuántas raciones preparan? Quisiera saber si podemos publicar sus respuestas. Saludos, Iván.",
        ["tildes correctas", "signos solo en la directa", "mantiene trato formal"],
        ["correo reescrito"],
        ["dejar signos sin pareja", "tratar de tú a la destinataria"],
        "Marca cada palabra que pregunta y revísala una por una."),
    reinforce="Escribe tres formas corteses de preguntar el horario.",
    extend="Prepara cinco preguntas para la señora Fuentes, mezclando directas e indirectas.",
)

# 6
build(
    O, 6, F6,
    use="Hoy reviso mis logros: reconozco, escribo y corrijo preguntas directas e indirectas en una entrevista.",
    prior=["Corrijo signos y tildes.", "Uso por qué y porque.", "Reconozco el tipo de pregunta."],
    explain=[
        "Para revisar, haz una lista de control: ¿la oración pregunta de frente o dentro de otra?, ¿están los dos signos si es directa?, ¿la palabra que pregunta tiene tilde?, ¿usé por qué para preguntar y porque para responder?",
        "Una lista de control es una serie de puntos que se marcan al cumplirse. Sirve para revisar sin depender de la memoria.",
        "La coherencia también importa: cada respuesta debe contestar lo que se preguntó. Si preguntan quién, se espera una persona; si preguntan por qué, una razón. Al terminar, anota qué punto de la lista te cuesta más y practícalo.",
    ],
    vocab=[("lista de control", "puntos que se marcan al revisar"), ("coherencia", "relación lógica entre pregunta y respuesta"), ("razón", "motivo que explica algo"), ("autoevaluación", "revisión del propio avance")],
    worked=[
        ("Aplicar la lista", "Oración: «Porque cambió de turno?»", ["Falta el signo de apertura.", "Pregunta la causa: debe ser por qué."], "¿Por qué cambió de turno?"),
        ("Revisar coherencia", "Pregunta: «¿Quién llegó?». Respuesta: «A las diez».", ["Quién pide una persona.", "La respuesta da una hora."], "La respuesta no es coherente; debería nombrar a alguien"),
    ],
    mistakes=[("Revisar todo a la vez.", "Se escapan errores.", "Revisa un punto de la lista en cada lectura."),
              ("Creer que si suena bien, está bien escrito.", "La tilde y los signos no siempre se oyen.", "Comprueba con la lista.")],
    T=[
        ("ab", "{F} ¿Cuál es una interrogativa indirecta?", "Me interesa saber quién la reemplaza cuando descansa.", "¿Cómo es una mañana suya?", "No lleva signos y va dentro de «Me interesa saber»."),
        ("{F} ¿Quién reemplaza a Berta? Responde en pocas palabras.", "la hija del señor que cuida", "La segunda respuesta de Berta nombra a esa persona."),
        ("abc", "{F} ¿Qué respuesta contesta un «por qué»?", "Porque cuidé a mi abuelo", "La hija del señor", "Preparo el desayuno", "Entrega la razón de haber elegido el trabajo."),
        ("abc", "{F} En «cuando descansa», ¿por qué «cuando» no lleva tilde?", "Porque no pregunta, indica el momento", "Porque va al final", "Porque la pregunta es indirecta", "Lo que se pregunta es quién, no cuándo."),
        ("ab", "{F} En «quién la reemplaza», «quién» lleva tilde porque:", "pregunta de forma indirecta", "es un nombre propio", "Es la duda que se quiere resolver."),
        ("{F} ¿Cuántas preguntas directas tiene? Escribe el número.", "dos", "La de la mañana y la de por qué eligió."),
        ("abc", "Corrige: «donde aprendió usted?»", "¿Dónde aprendió usted?", "¿Donde aprendió usted?", "Dónde aprendió usted?", "La pregunta directa necesita ambos signos y la tilde."),
        ("ab", "¿Cuál es correcta?", "Quiero saber cuántas horas trabaja.", "Quiero saber cuantas horas trabaja?", "Es indirecta, así que lleva tilde pero no signos."),
        ("abc", "Pasa a directa: «Me interesa saber quién la reemplaza».", "¿Quién la reemplaza?", "¿Quien la reemplaza?", "Quién la reemplaza.", "La forma directa pregunta de frente, con signos y tilde."),
        ("abc", "A «¿Cuándo descansa?», ¿qué respuesta es coherente?", "Los domingos", "En la cocina", "Mi hija", "La palabra cuándo pide como respuesta un tiempo."),
        ("ab", "¿Cuál usa bien «porque»?", "Descanso porque lo necesito.", "¿Porque descansa?", "Junto y sin tilde explica la causa."),
        ("abc", "Un texto dice: «No sé como ayudarlo ni cuando llamar». ¿Qué corriges?", "Tilde en cómo y en cuándo", "Agregar signos de interrogación", "Nada", "Hay dos preguntas indirectas y ambas necesitan tilde."),
        ("ab", "¿Qué conviene si te equivocas varias veces en la tilde de «qué»?", "Preguntarte cada vez si se quiere averiguar algo", "Poner tilde a todos los «que»", "La función de la palabra decide la tilde."),
    ],
    ctx=("abc", "Antes de enviar un mensaje con dudas a tu jefatura de ejemplo, ¿qué revisas?", "Signos, tildes de las palabras que preguntan y claridad", "Solo la cantidad de líneas", "Que no tenga ningún punto", "Así la pregunta se entiende a la primera."),
    sc=[("¿Qué es una lista de control?", "Puntos que se marcan al revisar un texto", "Ayuda a no olvidar ningún criterio."),
        ("¿Qué respuesta pide «quién»?", "Una persona", "Es lo que mantiene la coherencia."),
        ("¿Llevan tilde las interrogativas indirectas?", "Sí, en la palabra que pregunta", "La tilde no depende de los signos.")],
    op=("Escribe una entrevista de ejemplo con tres preguntas (al menos una indirecta) y respuestas coherentes. Revísala con la lista de control y anota qué te cuesta más.",
        "¿Qué hace usted? Soy panadero. Cuéntenos cuándo empieza. A las cuatro. ¿Por qué tan temprano? Porque la gente compra al salir. Me cuesta: porqué.",
        ["signos y tildes correctos", "respuestas coherentes", "anota un punto por repasar"],
        ["entrevista y autoevaluación"],
        ["responder algo que no se preguntó", "signos en la indirecta"],
        "Pasa la lista punto por punto antes de dar por terminado."),
    reinforce="Repite la lista de control con dos preguntas de Berta.",
    extend="Reescribe la entrevista de Berta como un relato en estilo indirecto.",
)

"""Lenguaje y Comunicación EPJA Nivel 3 básico, módulo 2: OAD-06, temas e ideas principales. Textos originales con datos inventados."""
from __future__ import annotations

from hc_common import make_build

build = make_build(
    "Lápiz, goma y cuaderno. Los textos están escritos aquí y son inventados para este cuaderno: no necesitas libros, audio ni internet. "
    "Puedes subrayar, anotar al margen o pedir a otra persona que lea en voz alta."
)
O = "EPJA-LECO-NB3-OAD-06"

F1 = ("Texto de ejemplo: «Guardar bien las boletas y garantías evita problemas. Si un artefacto falla, el comprobante muestra cuándo y dónde se compró. "
      "También ayuda a ordenar los gastos del mes. Una carpeta o un sobre basta para tenerlas juntas.»")

build(
    O, 1, F1,
    use="Hoy descubro de qué trata un texto y qué es lo más importante que dice sobre eso.",
    prior=["Cuando me preguntan de qué trataba algo, respondo en pocas palabras.", "He guardado boletas, recibos o certificados.", "Sé que en un mensaje hay datos más importantes que otros."],
    explain=[
        "El tema es aquello de lo que trata un texto. Se dice en pocas palabras y responde a la pregunta «¿de qué habla?». En el texto de ejemplo, el tema es guardar boletas y garantías.",
        "La idea principal es lo más importante que el texto afirma sobre el tema. Se dice con una oración completa y responde a «¿qué dice sobre eso?». Aquí: guardar los comprobantes evita problemas.",
        "Las ideas secundarias explican, dan ejemplos o agregan detalles que apoyan la principal: que el comprobante muestra la fecha, que ayuda con los gastos, que basta un sobre. Para encontrar la principal, prueba quitar una oración: si lo demás pierde su sentido, esa oración era importante.",
    ],
    vocab=[("tema", "asunto del que trata un texto"), ("idea principal", "lo más importante que se dice sobre el tema"), ("idea secundaria", "detalle o ejemplo que apoya la principal"), ("comprobante", "papel que demuestra que se hizo un pago")],
    worked=[
        ("Hallar el tema", "«Lavarse las manos antes de cocinar cuida a la familia. El jabón arrastra la suciedad».", ["Pregunto de qué habla: de lavarse las manos al cocinar.", "Lo digo en pocas palabras, sin explicar."], "Tema: el lavado de manos antes de cocinar."),
        ("Hallar la idea principal", "El mismo texto sobre las manos.", ["Pregunto qué afirma sobre el tema.", "La segunda oración explica cómo; la primera dice lo importante."], "Idea principal: lavarse las manos antes de cocinar cuida a la familia."),
    ],
    mistakes=[
        ("Dar como tema una sola palabra demasiado amplia, como «papeles».", "No permite saber qué trata este texto en particular.", "Precisa: qué papeles y qué se hace con ellos."),
        ("Elegir como idea principal un ejemplo llamativo.", "El ejemplo apoya, pero no resume todo.", "Busca la oración que las demás explican."),
    ],
    T=[
        ("abc", "{F} ¿Cuál es el tema?", "Guardar boletas y garantías", "Los artefactos que fallan", "Los sobres de papel", "Todas las oraciones hablan de conservar los comprobantes."),
        ("abc", "{F} ¿Cuál es la idea principal?", "Guardar los comprobantes evita problemas", "Basta con un sobre para juntarlos", "El comprobante tiene una fecha", "Las otras oraciones explican o completan esta afirmación."),
        ("ab", "{F} «Una carpeta o un sobre basta» es:", "una idea secundaria", "la idea principal", "Es un detalle práctico que apoya la recomendación central."),
        ("ab", "El tema se escribe habitualmente como:", "una frase breve que nombra el asunto", "un párrafo que repite los detalles", "El tema solo nombra de qué se habla."),
        ("abc", "{F} ¿Qué muestra el comprobante según el texto?", "Cuándo y dónde se compró", "Quién fabricó el artefacto", "Cuánto durará el artefacto", "La segunda oración menciona la fecha y el lugar de compra."),
        ("abc", "{F} ¿Cuál es otra ventaja de guardarlos?", "Ayuda a ordenar los gastos del mes", "Hace que nada se rompa", "Baja el precio de las compras", "La tercera oración agrega este beneficio."),
        ("¿Cuántas oraciones tiene el texto de las boletas? «Guardar bien las boletas y garantías evita problemas. Si un artefacto falla, el comprobante muestra cuándo y dónde se compró. También ayuda a ordenar los gastos del mes. Una carpeta o un sobre basta para tenerlas juntas.»", "Cuatro", "Cada oración termina en un punto y hay cuatro puntos."),
        ("ab", "{F} La palabra «También» indica que la oración:", "agrega otra razón", "contradice lo anterior", "Suma un beneficio a los ya mencionados."),
        ("abc", "{F} ¿Qué título resume mejor el texto?", "Por qué conviene guardar los comprobantes", "Cómo reparar un artefacto", "Historia de las boletas", "El título reúne el tema y la idea que se defiende."),
        ("ab", "Si se quita la oración sobre el sobre, el texto:", "mantiene su idea central", "pierde por completo su sentido", "Era un detalle y la recomendación sigue clara."),
        ("Escribe el tema de: «Dormir poco afecta la atención. Una persona cansada olvida datos y reacciona más lento».", "El efecto de dormir poco en la atención.", "Nombra el asunto del que hablan las dos oraciones."),
        ("«La plaza se llena los fines de semana. Hay familias, adultos mayores y vendedores.» Escribe la idea principal.", "La plaza recibe mucho público los fines de semana.", "La segunda oración solo detalla quiénes la llenan."),
        ("abc", "«El mercado abre temprano. Vende pan, fruta y pescado. Muchos trabajadores compran antes de entrar a su turno.» ¿Qué tema cubre todo?", "Las compras en el mercado temprano", "El pescado fresco", "Los turnos de noche", "Los tres datos se relacionan con comprar temprano en el mercado."),
    ],
    ctx=("{F} Alguien pregunta de qué trata el texto, y tienes poco tiempo. ¿Qué le dices en una oración?", "Que conviene guardar las boletas y garantías porque evita problemas.", "La oración une el tema con la idea principal."),
    sc=[
        ("¿A qué pregunta responde el tema?", "¿De qué habla el texto?", "El tema nombra el asunto del texto."),
        ("¿La idea principal es una palabra o una oración?", "Una oración", "Debe afirmar algo completo sobre el tema."),
        ("¿Qué hacen las ideas secundarias?", "Apoyan la principal", "Aportan ejemplos, razones o detalles a la idea central."),
    ],
    op=("{F} Escribe el tema, la idea principal y dos ideas secundarias del texto con tus palabras.",
        "«Tema: guardar comprobantes. Principal: conservarlos evita problemas. Secundarias: muestran la compra; ayudan a ordenar gastos.»",
        ["El tema es breve.", "La principal es una oración.", "Las secundarias salen del texto."],
        "Cuatro anotaciones rotuladas.",
        ["Copiar el texto completo.", "Confundir tema con idea principal."],
        "Comprueba que el tema se pueda decir en pocas palabras y la principal diga algo sobre él."),
    reinforce="Cuenta a alguien un mensaje que recibiste, primero con el tema y luego con la idea principal.",
    extend="Escribe un párrafo de tres oraciones y pide a otra persona hallar su idea principal.",
)

F2 = ("Texto de ejemplo en dos párrafos. Párrafo 1: «Muchas personas compran más comida de la que consumen. Parte de ella termina en la basura, y con ella el dinero gastado.» "
      "Párrafo 2: «Planificar ayuda a evitarlo. Revisar la despensa, anotar lo que falta y usar primero lo que vence antes son pasos sencillos.»")

build(
    O, 2, F2,
    use="Hoy aprendo las palabras para analizar un texto por párrafos: oración clave, apoyo, palabras que se repiten.",
    prior=["Distingo tema de idea principal.", "Sé que un texto se divide en párrafos.", "He hecho una lista antes de comprar."],
    explain=[
        "Un párrafo es un grupo de oraciones sobre una misma parte del tema; empieza en una línea nueva. Cada párrafo suele tener su propia idea principal.",
        "La oración clave es la que concentra esa idea. Puede estar al inicio, al medio o al final. Las otras oraciones dan apoyo: causas, consecuencias, ejemplos o pasos.",
        "Dos pistas ayudan a hallar el tema. Las palabras clave son las que se repiten o se relacionan entre sí, como «comida», «despensa» y «vence». Los pronombres y palabras como «ella» o «lo» recuperan algo ya dicho. Después, junta las ideas de cada párrafo para formular la idea del texto completo.",
    ],
    vocab=[("párrafo", "grupo de oraciones que desarrolla una parte del tema"), ("oración clave", "la que concentra la idea del párrafo"), ("palabra clave", "palabra que señala el asunto central"), ("despensa", "lugar donde se guardan los alimentos")],
    worked=[
        ("Buscar la oración clave", "«Hay varias formas de ahorrar luz. Apagar lo que no se usa. Aprovechar el sol».", ["La primera oración anuncia las formas.", "Las otras dos son ejemplos de esas formas."], "La oración clave es la primera."),
        ("Seguir una palabra que recupera", "«La leche venció. La botaron sin abrirla».", ["Busco a qué se refiere «La» y «abrirla».", "Recupera «la leche»."], "El pronombre mantiene el tema sin repetir el nombre."),
    ],
    mistakes=[
        ("Suponer que la oración clave siempre es la primera.", "Puede estar al final como conclusión.", "Revisa qué oración reúne a las demás."),
        ("Tomar solo el primer párrafo como idea del texto.", "El segundo puede aportar la solución o el giro.", "Une las ideas de todos los párrafos."),
    ],
    T=[
        ("abc", "{F} ¿De qué trata el párrafo 1?", "Del desperdicio de comida comprada", "De cómo cocinar rápido", "De los precios de la feria", "Habla de comida que sobra y termina botada."),
        ("abc", "{F} ¿Y el párrafo 2?", "De planificar para no desperdiciar", "De los tipos de basura", "De cómo vencen las deudas", "Presenta la planificación y sus pasos."),
        ("ab", "{F} La oración clave del párrafo 2 es:", "«Planificar ayuda a evitarlo.»", "«Revisar la despensa...»", "La segunda oración detalla cómo planificar."),
        ("abc", "{F} En «con ella el dinero gastado», ¿qué es «ella»?", "La parte de comida botada", "La basura de la calle", "La persona que compra", "Recupera la parte de la comida que se pierde."),
        ("ab", "{F} En «ayuda a evitarlo», «lo» se refiere a:", "el desperdicio de comida y dinero", "la lista de compras", "Retoma el problema descrito en el primer párrafo."),
        ("abc", "{F} ¿Cuál es la idea principal de todo el texto?", "Planificar evita desperdiciar comida y dinero", "La despensa debe estar siempre llena", "La basura es un problema de la calle", "Une el problema del primer párrafo con la solución del segundo."),
        ("abc", "{F} ¿Cuál de estas acciones es un paso que propone el texto?", "Usar primero lo que vence antes", "Comprar en grandes cantidades", "Guardar al fondo lo que vence antes", "El segundo párrafo nombra ese paso entre los sencillos."),
        ("¿Qué relación hay entre el párrafo 1 y el 2? Elige: problema y solución, o dos ejemplos del mismo problema.", "Problema y solución", "El primero plantea el desperdicio y el segundo cómo evitarlo."),
        ("ab", "{F} ¿Cuál es una palabra clave del tema?", "comida", "sencillos", "«Comida» concentra el asunto que ambos párrafos desarrollan."),
        ("abc", "{F} ¿Qué se pierde junto con la comida?", "El dinero gastado en ella", "El tiempo de la fila", "El gusto por cocinar", "La última frase del primer párrafo lo dice."),
        ("ab", "Un párrafo da tres ejemplos y termina con «Por eso, caminar es saludable». La oración clave:", "está al final, como conclusión", "no existe porque no está al inicio", "La conclusión reúne los ejemplos anteriores."),
        ("{F} Escribe un título de hasta seis palabras para el texto de la comida.", "Por ejemplo: Planificar para no botar comida", "Recoge el tema y la propuesta en pocas palabras."),
        ("abc", "{F} ¿Dónde cabe mejor la oración «También sirve guardar las sobras en recipientes cerrados»?", "En el párrafo 2, con las soluciones", "Antes del párrafo 1, como título", "En el párrafo 1, como problema", "Es otra medida para evitar pérdidas."),
    ],
    ctx=("{F} Debes explicar el texto a otra persona. ¿Qué dos ideas mencionas?", "Que se bota comida y dinero, y que planificar ayuda a evitarlo.", "Cada idea corresponde a un párrafo."),
    sc=[
        ("En Lenguaje y Comunicación: ¿Qué es un párrafo?", "Un grupo de oraciones sobre una parte del tema", "Cada párrafo desarrolla un aspecto distinto."),
        ("¿La oración clave puede estar al final?", "Sí", "A veces funciona como conclusión del párrafo."),
        ("¿Qué muestran las palabras que se repiten o relacionan?", "El tema", "Son pistas del asunto central del texto."),
    ],
    op=("{F} Anota la idea de cada párrafo y luego únelas en una sola oración.",
        "«P1: se desperdicia comida y dinero. P2: planificar lo evita. Unidas: planificar las compras evita perder comida y plata.»",
        ["Una idea por párrafo.", "La unión incluye problema y solución.", "Usa palabras propias."],
        "Dos ideas y una oración integradora.",
        ["Copiar oraciones completas.", "Olvidar uno de los párrafos."],
        "Revisa si tu oración final menciona qué pasa y qué se propone."),
    reinforce="Rodea en un texto propio las palabras que se repiten y nombra el tema.",
    extend="Agrega un tercer párrafo al texto con su oración clave.",
)

F3 = ("Texto de ejemplo: «Las ciudades ruidosas afectan el descanso. El tránsito, las obras y la música fuerte interrumpen el sueño. "
      "Quien duerme mal rinde menos al día siguiente. Por eso, algunas comunas fijan horarios para las obras. Los vecinos también pueden conversar y acordar horas de silencio.»")

build(
    O, 3, F3,
    use="Hoy sigo una estrategia en cuatro pasos para analizar un texto: mirar, preguntar, subrayar y reconstruir.",
    prior=["Distingo oración clave y apoyo.", "He vivido o conocido molestias por ruido.", "Sé que «por eso» introduce una consecuencia."],
    explain=[
        "Paso 1, antes de leer: mira el título o la primera línea y anticipa de qué tratará. Paso 2, al leer: detente después de cada una o dos oraciones y pregunta «¿qué me dijo?».",
        "Paso 3: subraya solo lo indispensable, unas pocas palabras por oración, y anota al margen si es causa, consecuencia o solución. Si subrayas todo, nada resalta.",
        "Paso 4: sin mirar, reconstruye el texto con tus palabras: problema, razones y salida. Luego formula tema e idea principal. Si no logras reconstruirlo, vuelve al lugar donde te perdiste y busca las palabras desconocidas por su contexto, es decir, por las palabras que las rodean.",
    ],
    vocab=[("anticipar", "suponer de qué tratará algo antes de leerlo"), ("contexto", "palabras cercanas que ayudan a entender otra"), ("subrayar", "marcar con una línea lo importante"), ("rendir", "lograr hacer bien las tareas")],
    worked=[
        ("Subrayar lo indispensable", "«El tránsito, las obras y la música fuerte interrumpen el sueño».", ["Marco «interrumpen el sueño».", "Anoto al margen: causas del ruido."], "Quedan marcadas pocas palabras y su función."),
        ("Descubrir una palabra por contexto", "«El ruido era incesante: no paró en toda la noche».", ["Después de los dos puntos viene la explicación.", "«No paró» aclara la palabra."], "«Incesante» significa que no se detiene."),
    ],
    mistakes=[
        ("Subrayar párrafos enteros.", "No se distingue lo importante de lo secundario.", "Marca después de leer la oración completa y solo lo central."),
        ("Detenerse ante cada palabra nueva y abandonar.", "Muchas se entienden por las palabras cercanas.", "Sigue la oración y usa el contexto."),
    ],
    T=[
        ("ab", "{F} ¿Cuál es el tema?", "El ruido en la ciudad y el descanso", "La música que prefieren los vecinos", "Todo el texto habla del ruido y su efecto en el sueño."),
        ("abc", "{F} ¿Qué causas de ruido nombra?", "Tránsito, obras y música fuerte", "Lluvia, viento y truenos", "Ferias, colegios y estadios", "La segunda oración enumera esas tres fuentes."),
        ("abc", "{F} ¿Qué consecuencia tiene dormir mal?", "Rendir menos al día siguiente", "Hacer más ruido", "Cambiar de comuna", "La tercera oración señala ese efecto."),
        ("ab", "{F} «Por eso» introduce:", "una medida que responde al problema", "una causa más del ruido", "Los horarios de obras son consecuencia de lo anterior."),
        ("abc", "{F} ¿Cuál es la idea principal?", "El ruido afecta el descanso y hay formas de reducirlo", "Las comunas deben prohibir la música", "Las obras son la única causa del ruido", "Integra el problema, su efecto y las salidas."),
        ("¿Qué paso se hace antes de leer?", "Anticipar de qué tratará el texto", "Mirar el inicio prepara la comprensión."),
        ("ab", "{F} ¿Qué conviene subrayar en la última oración?", "«acordar horas de silencio»", "«Los vecinos también pueden»", "Esas palabras contienen la propuesta que hace la oración."),
        ("En «El ruido era ensordecedor: nadie podía oír al otro», ¿qué significa «ensordecedor»?", "Tan fuerte que no deja oír", "La explicación tras los dos puntos aclara el significado."),
        ("abc", "{F} ¿Cuántas soluciones propone?", "Dos: horarios de obras y acuerdos entre vecinos", "Una: prohibir los autos", "Tres: mudarse, callar y reclamar", "Aparecen en las dos últimas oraciones."),
        ("ab", "Si al reconstruir olvidas las soluciones, conviene:", "releer las dos últimas oraciones", "inventar soluciones nuevas", "Se vuelve al lugar donde se perdió la información."),
        ("abc", "{F} ¿Qué anotación al margen sirve para «Quien duerme mal rinde menos»?", "Consecuencia", "Causa del ruido", "Solución", "Es un efecto del sueño interrumpido."),
        ("Reconstruye en tres palabras o grupos el orden del texto: primero..., luego..., al final...", "Problema, consecuencia y soluciones", "El texto avanza desde el ruido hacia sus efectos y salidas."),
        ("ab", "Una persona resume el texto como «las comunas ponen horarios». Ese resumen:", "toma un detalle y deja fuera el problema", "incluye todo lo importante", "Omite el ruido y el descanso, que son el centro."),
    ],
    ctx=("{F} Un vecino hace arreglos de noche. ¿Qué propuesta del texto podrías plantearle?", "Conversar y acordar horas de silencio.", "El texto propone el diálogo entre vecinos como salida."),
    sc=[
        ("¿Qué se hace después de leer, sin mirar?", "Reconstruir el texto con palabras propias", "Al contarlo sin mirar se comprueba lo comprendido."),
        ("¿Conviene subrayar todo?", "No", "Solo lo indispensable para que resalte."),
        ("¿Qué ayuda a entender una palabra nueva?", "El contexto", "Las palabras cercanas suelen explicar su sentido."),
    ],
    op=("{F} Aplica los cuatro pasos: anota tu anticipación, tres subrayados, tu reconstrucción y la idea principal.",
        "«Anticipo: hablará del ruido. Subrayo: afectan el descanso; rinde menos; horas de silencio. Reconstruyo: el ruido quita sueño y se puede acordar. Idea: reducir el ruido cuida el descanso.»",
        ["Muestra los cuatro pasos.", "Subraya poco y relevante.", "La idea coincide con el texto."],
        "Registro de los cuatro pasos.",
        ["Subrayar oraciones completas.", "Reconstruir mirando y copiando."],
        "Tapa el texto y cuéntalo en voz alta antes de escribir."),
    reinforce="Aplica los pasos 3 y 4 a un aviso de ejemplo que escribas.",
    extend="Explica con un ejemplo cómo descubriste una palabra por contexto.",
)

F4 = ("Texto de ejemplo: «Reciclar en la oficina no requiere grandes cambios. Un contenedor junto a la impresora recibe las hojas usadas por un lado, que sirven de borrador. "
      "Las que ya están escritas por ambos lados van a otra caja. Cada viernes, una persona del turno las lleva al punto limpio. El equipo redujo de 10 a 6 las resmas compradas al mes.»")

build(
    O, 4, F4,
    use="Hoy practico con apoyo: separo idea principal, detalles y datos, y descarto resúmenes tramposos.",
    prior=["Aplico preguntas y subrayado.", "Conozco algún lugar de trabajo o sede con papeles.", "Sé restar cantidades pequeñas."],
    explain=[
        "Practicar con apoyo significa usar preguntas guía. ¿De qué trata? ¿Qué afirma sobre eso? ¿Qué detalles lo demuestran? ¿Qué dato podría quitar sin perder lo central?",
        "Hay tres errores típicos en un resumen. Quedarse corto: nombrar solo el tema. Quedarse con un detalle: presentar un ejemplo como si fuera todo. Agregar: decir algo que el texto no dice, aunque parezca razonable.",
        "Para comprobar una idea principal, léela y pregunta si las demás oraciones la apoyan. En el texto de la oficina, el contenedor, la caja, el viernes y las resmas muestran cómo y con qué resultado se recicla. Todos apuntan a la primera oración.",
    ],
    vocab=[("resma", "paquete de hojas de papel"), ("punto limpio", "lugar donde se entregan materiales para reciclar"), ("detalle", "dato particular que completa una idea"), ("contenedor", "recipiente para juntar cosas")],
    worked=[
        ("Poner a prueba una idea principal", "Candidata: «El viernes se llevan hojas».", ["Reviso si la apoyan las demás oraciones.", "El contenedor y las resmas no explican el viernes."], "Es un detalle, no la idea principal."),
        ("Detectar un agregado", "Resumen: «Reciclar en la oficina ahorra mucho dinero».", ["El texto informa menos resmas compradas.", "No da montos ni dice «mucho dinero»."], "El resumen agrega información que no está."),
    ],
    mistakes=[
        ("Escribir como idea principal solo «El reciclaje».", "Eso es el tema; no afirma nada.", "Completa la oración: ¿qué pasa con el reciclaje?"),
        ("Agregar una opinión propia al resumen.", "El resumen debe representar el texto.", "Deja tus juicios para un comentario aparte."),
    ],
    T=[
        ("abc", "{F} ¿Cuál es el tema?", "El reciclaje de papel en la oficina", "El uso de la impresora", "Los turnos del viernes", "Todas las oraciones tratan del papel que se recicla."),
        ("abc", "{F} ¿Cuál es la idea principal?", "Reciclar en la oficina se logra con cambios simples", "La oficina compra resmas cada mes", "Hay un contenedor junto a la impresora", "Los demás datos muestran esos cambios simples y su resultado."),
        ("ab", "{F} ¿Dónde van las hojas escritas por ambos lados?", "a otra caja", "al contenedor de borradores", "La tercera oración las separa de las reutilizables."),
        ("=", "{F} ¿Cuántas resmas menos se compran al mes?", "10-6", "Antes eran 10 y ahora son 6.", " resmas"),
        ("=", "{F} Con 6 resmas al mes, ¿cuántas resmas se compran en 3 meses?", "6*3", "Seis resmas por cada uno de los tres meses.", " resmas"),
        ("ab", "{F} El dato de las resmas sirve para:", "mostrar un resultado del reciclaje", "cambiar el tema del texto", "Evidencia que la práctica tuvo efecto."),
        ("abc", "{F} ¿Qué resumen se queda corto?", "Habla de reciclaje.", "Cambios simples permiten reciclar papel y comprar menos.", "La oficina reutiliza y recicla el papel con un sistema sencillo.", "Solo nombra el asunto sin decir nada de él."),
        ("abc", "{F} ¿Qué resumen agrega algo que no está?", "El reciclaje hizo felices a todos los trabajadores", "El papel se separa en dos grupos", "Se compran menos resmas que antes", "El texto no habla de cómo se sienten las personas."),
        ("{F} ¿Quién lleva el papel al punto limpio y cuándo?", "Una persona del turno, cada viernes", "La cuarta oración entrega ambos datos."),
        ("ab", "{F} «Las hojas usadas por un lado sirven de borrador» es:", "un detalle que explica cómo se recicla", "la idea que resume todo", "Describe solo una parte del sistema de reciclaje."),
        ("abc", "{F} ¿Cuál dato se puede omitir en un resumen breve sin perder lo central?", "Que la caja se vacía los viernes", "Que se recicla papel", "Que los cambios son sencillos", "El día es un detalle operativo."),
        ("Escribe la idea principal en una oración propia de menos de quince palabras.", "Por ejemplo: con medidas simples, la oficina reutiliza papel y compra menos.", "Reúne tema, afirmación y resultado de forma breve."),
        ("ab", "Un resumen dice: «La oficina dejó de comprar papel». Este resumen:", "contradice el texto, que habla de 6 resmas", "respeta el texto porque se compra menos", "Comprar menos no es lo mismo que no comprar."),
    ],
    ctx=("{F} Quieres proponer esto en un lugar de trabajo o una sede. ¿Qué dos acciones del texto mencionarías?", "Poner un contenedor para borradores y llevar el resto al punto limpio.", "Son las acciones concretas que el texto describe."),
    sc=[
        ("Nombra un error típico al resumir.", "Quedarse con un detalle (también quedarse corto o agregar)", "Ese error deja fuera la idea que organiza."),
        ("¿El resumen debe incluir tu opinión?", "No", "Representa lo que dice el texto."),
        ("¿Qué deben hacer las demás oraciones con la idea principal?", "Apoyarla", "Si la apoyan, la idea fue bien elegida."),
    ],
    op=("{F} Escribe un resumen de dos oraciones y explica por qué dejaste fuera un detalle.",
        "«La oficina recicla papel con cambios sencillos. Así redujo las resmas de 10 a 6 al mes. Omití el viernes porque solo dice cuándo se entrega.»",
        ["Incluye la idea principal.", "No agrega información.", "Justifica una omisión."],
        "Resumen de dos oraciones con justificación.",
        ["Copiar todo el texto.", "Escribir solo el tema."],
        "Cuenta tus oraciones y revisa que cada una venga del texto."),
    reinforce="Clasifica tres resúmenes tuyos como corto, completo o con agregados.",
    extend="Escribe un texto de cuatro oraciones sobre una mejora en una sede y señala su idea principal.",
)

F5 = ("Guion de una charla de seguridad de ejemplo: «Hoy hablaremos de las caídas al mismo nivel. Ocurren al resbalar o tropezar en pisos mojados, con cables o con cajas en el paso. "
      "Para prevenirlas: limpiar derrames de inmediato, señalizar el piso húmedo, ordenar los pasillos y usar calzado adecuado. Si ven un riesgo, avisen a la persona encargada.»")

build(
    O, 5, F5,
    use="Hoy aplico el análisis a una charla del trabajo: escucho, registro el tema, la idea y las acciones.",
    prior=["Identifico tema e idea principal.", "He recibido instrucciones habladas.", "He visto un piso mojado o cosas en el paso."],
    explain=[
        "Al escuchar, las primeras palabras suelen anunciar el tema: «Hoy hablaremos de...». Presta atención a las palabras que ordenan, como «para prevenirlas», porque avisan que viene lo que se debe hacer.",
        "Anota con palabras sueltas, no oraciones completas: «caídas / resbalar, tropezar / limpiar, señalizar, ordenar, calzado / avisar». Después, completa tu nota mientras recuerdas.",
        "La idea principal de una charla preventiva une el problema con lo que se puede hacer. Si no entendiste algo, pregunta: «¿Puede repetir las medidas?». Confirmar es parte de comprender. Las instrucciones reales de seguridad de cada trabajo las entrega la persona responsable; este guion es solo un ejemplo.",
    ],
    vocab=[("caída al mismo nivel", "caerse sin que haya altura, por resbalar o tropezar"), ("prevenir", "actuar antes para que algo malo no ocurra"), ("señalizar", "poner un aviso visible"), ("derrame", "líquido que se cae y se esparce")],
    worked=[
        ("Registrar con palabras sueltas", "Escuchas: «Antes de salir, apaguen las máquinas y cierren las llaves».", ["Anoto: salir / apagar máquinas / cerrar llaves.", "Reviso que estén las dos acciones."], "La nota breve conserva las acciones."),
        ("Formular la idea principal", "Charla: «El calor cansa. Tomen agua y hagan pausas».", ["Problema: el calor cansa.", "Medidas: agua y pausas."], "Idea principal: tomar agua y pausar ayuda a enfrentar el calor."),
    ],
    mistakes=[
        ("Intentar anotar cada palabra.", "Se pierde lo que viene mientras se escribe.", "Anota palabras clave y completa después."),
        ("Quedarse con dudas por vergüenza.", "Una instrucción mal entendida puede causar un problema.", "Pide que repitan o di con tus palabras lo que entendiste."),
    ],
    T=[
        ("abc", "{F} ¿Cuál es el tema de la charla?", "Las caídas al mismo nivel", "El uso de escaleras altas", "La limpieza de ventanas", "La primera oración anuncia de qué se hablará."),
        ("abc", "{F} ¿Qué puede causar una caída según el guion?", "Un piso mojado, cables o cajas", "El ruido de las máquinas", "La falta de luz del sol", "La segunda oración enumera esas causas."),
        ("ab", "{F} ¿Qué se hace primero ante un derrame?", "limpiarlo de inmediato", "esperar al final del turno", "La charla pide limpiar los derrames enseguida."),
        ("=", "{F} ¿Cuántas medidas de prevención enumera después de «Para prevenirlas»?", "1+1+1+1", "Limpiar, señalizar, ordenar y usar calzado suman cuatro.", " medidas"),
        ("ab", "{F} «Para prevenirlas», «las» se refiere a:", "las caídas", "las cajas", "El pronombre recupera el tema de la charla."),
        ("abc", "{F} ¿Cuál es la idea principal?", "Las caídas se previenen con orden, limpieza y avisos", "Los cables deben ser negros", "La persona encargada limpia todo", "Une el problema con las medidas."),
        ("abc", "{F} ¿Qué nota breve registra mejor las medidas?", "limpiar / señalizar / ordenar / calzado / avisar", "hoy hablaremos / ocurren / si ven", "piso / piso / piso", "Contiene todas las acciones en pocas palabras."),
        ("{F} ¿A quién se debe avisar si se ve un riesgo?", "A la persona encargada", "Lo indica la última oración del guion."),
        ("ab", "No escuchaste la tercera medida. Lo adecuado es:", "pedir que repitan las medidas", "suponerla y seguir trabajando", "Confirmar evita actuar con información incompleta."),
        ("abc", "{F} Hay una caja en el pasillo. ¿Qué medida corresponde?", "Ordenar los pasillos", "Señalizar el piso húmedo", "Cambiar de calzado", "La caja es un obstáculo que se retira al ordenar."),
        ("ab", "{F} Una persona resume: «Hay que usar calzado adecuado». Ese resumen:", "deja fuera la mayoría de las medidas", "contiene toda la charla", "El calzado es solo una de las medidas."),
        ("Reformula en tus palabras «señalizar el piso húmedo».", "Poner un aviso donde el piso está mojado.", "Mantiene el sentido con palabras de uso común."),
        ("abc", "{F} ¿Qué escucharía primero para saber el tema de otra charla?", "El anuncio inicial, como «hoy hablaremos de»", "La despedida final", "Una conversación aparte", "El inicio suele presentar el asunto."),
    ],
    ctx=("{F} Al comenzar un turno, ves agua en el piso cerca de la entrada. Según el guion, ¿qué haces?", "Limpiar o señalizar y avisar a la persona encargada.", "Aplica las medidas del ejemplo a la situación."),
    sc=[
        ("¿Cómo se anota mientras se escucha?", "Con palabras clave", "Permite seguir atento a lo que viene."),
        ("{F} ¿Qué frase del guion anuncia las medidas?", "Para prevenirlas", "Introduce lo que se debe hacer."),
        ("¿Preguntar para confirmar es parte de comprender?", "Sí", "Ayuda a corregir lo que se entendió mal."),
    ],
    op=("{F} Escribe la nota que harías al escuchar y, con ella, explica la charla a alguien nuevo en dos oraciones.",
        "«Nota: caídas / mojado, cables, cajas / limpiar, señalizar, ordenar, calzado, avisar. Explicación: puedes caer por obstáculos o piso mojado. Limpia, ordena, señaliza, usa buen calzado y avisa.»",
        ["La nota es breve.", "La explicación incluye causas y medidas.", "No inventa reglas."],
        "Nota y explicación de dos oraciones.",
        ["Escribir el guion completo.", "Omitir el aviso a la persona encargada."],
        "Compara tu explicación con tu nota: cada palabra clave debe aparecer."),
    reinforce="Pide a alguien que lea el guion una vez y anota sin mirar.",
    extend="Prepara un guion de cuatro líneas sobre otro cuidado común y marca su idea principal.",
)

F6 = ("Texto de ejemplo: «La biblioteca comunal de Villa Alerce no solo presta libros. Ofrece computadores para hacer trámites, una sala para estudiar y talleres de lectura. "
      "En un año de ejemplo recibió 900 visitas, y 300 fueron para usar computadores. Para muchas personas es un apoyo cercano y gratuito.»")

build(
    O, 6, F6,
    use="Hoy reviso mi análisis completo: tema, idea principal, apoyos y resumen, y decido qué mejorar.",
    prior=["He usado palabras clave y párrafos.", "Reconozco resúmenes cortos o con agregados.", "Sé buscar la oración que reúne a las demás."],
    explain=[
        "Una buena revisión usa una pauta. Tema: ¿lo dije en pocas palabras y precisas? Idea principal: ¿es una oración completa que las demás apoyan? Apoyos: ¿elegí datos del texto? Resumen: ¿no agregué ni cambié nada?",
        "A veces la idea principal no está escrita en una sola oración. Entonces se infiere: se juntan varias pistas y se formula con palabras propias. En el texto de la biblioteca, ofrecer libros, computadores, sala y talleres lleva a decir que la biblioteca presta varios servicios útiles a la comunidad.",
        "Evaluarte no es ponerte una nota personal. Es mirar qué paso ya haces solo y cuál todavía necesita apoyo, para practicar justo ese.",
    ],
    vocab=[("inferir", "sacar una idea a partir de pistas del texto"), ("pauta", "lista de criterios para revisar"), ("servicio", "ayuda que una institución ofrece"), ("gratuito", "que no se paga")],
    worked=[
        ("Inferir una idea principal", "«El mercado vende frutas. También afila cuchillos y arregla zapatos».", ["Junto las pistas: venta y arreglos.", "Formulo una idea que cubra todo."], "El mercado ofrece productos y servicios variados."),
        ("Corregir un resumen", "Resumen: «La biblioteca vende libros».", ["El texto dice «presta», no «vende».", "Además, omite los otros servicios."], "«La biblioteca presta libros y ofrece otros servicios»."),
    ],
    mistakes=[
        ("Buscar la idea principal solo en una oración copiable.", "Algunas veces hay que formularla uniendo pistas.", "Pregunta qué tienen en común las oraciones."),
        ("Cambiar una palabra por otra de distinto sentido.", "«Prestar» y «vender» no significan lo mismo.", "Verifica cada verbo contra el texto."),
    ],
    T=[
        ("ab", "{F} ¿Cuál es el tema?", "Los servicios de la biblioteca comunal", "Los libros más leídos del año", "El texto enumera lo que la biblioteca ofrece."),
        ("abc", "{F} ¿Cuál es la idea principal inferida?", "La biblioteca apoya a la comunidad con varios servicios", "La biblioteca solo sirve para hacer trámites", "Los talleres son la única actividad gratuita", "Reúne los distintos servicios y la frase final."),
        ("abc", "{F} ¿Qué servicio NO aparece?", "Venta de libros", "Talleres de lectura", "Sala para estudiar", "El texto habla de préstamo y no de venta."),
        ("=", "{F} ¿Cuántas visitas NO fueron para usar computadores?", "900-300", "Al total de visitas se le restan las 300 de computadores.", " visitas"),
        ("=", "{F} Si las 900 visitas se repartieran por igual en 12 meses, ¿cuántas habría cada mes?", "900/12", "Se divide el total anual de visitas entre los doce meses.", " visitas"),
        ("ab", "{F} «no solo presta libros» anticipa que:", "vendrán otras cosas que ofrece", "dejó de prestar libros", "La expresión abre la lista de otros servicios."),
        ("abc", "{F} ¿Qué dato apoya que muchos usan los computadores?", "300 visitas fueron para usarlos", "La biblioteca está en Villa Alerce", "Existe una sala de estudio", "La cifra respalda el uso de ese servicio."),
        ("ab", "{F} Un resumen dice: «La biblioteca recibió 300 visitas». Está:", "equivocado: el total fue 900", "correcto: 300 es el total", "Las 300 visitas son solo las de computadores."),
        ("{F} ¿Qué palabra de la última oración indica que no hay que pagar?", "gratuito", "Se refiere a un apoyo sin costo."),
        ("abc", "{F} ¿Qué título es más fiel?", "Una biblioteca que sirve para mucho más que leer", "Cómo comprar un computador", "La biblioteca cierra sus puertas", "Refleja la variedad de servicios del texto."),
        ("ab", "Si el texto agregara que también presta herramientas, la idea principal:", "se mantendría, con un servicio más", "tendría que cambiar por completo", "Sigue hablando de varios servicios útiles."),
        ("Completa: «Tema es __; idea principal es __» para «El ejercicio al aire libre reúne a vecinos. Caminan, conversan y se conocen».", "Tema: el ejercicio al aire libre; idea principal: reúne y acerca a los vecinos.", "Separa el asunto de lo que se afirma sobre él."),
        ("abc", "¿Qué paso de la pauta falló en «Idea principal: Bibliotecas»?", "No es una oración que afirme algo", "Agregó un dato inventado", "Es demasiado larga", "Una sola palabra nombra el tema y no una idea."),
    ],
    ctx=("{F} Alguien necesita imprimir un formulario y no tiene computador. ¿Qué dato del texto le sirve?", "Que la biblioteca ofrece computadores para hacer trámites, aunque habría que preguntar por impresión.", "El texto menciona computadores pero no asegura impresoras."),
    sc=[
        ("¿Qué significa inferir?", "Sacar una idea a partir de pistas", "Se usa cuando la idea no está escrita literalmente."),
        ("¿La idea principal puede no aparecer escrita?", "Sí", "A veces el lector la formula uniendo las partes."),
        ("¿Qué se revisa al final en un resumen?", "Que no agregue ni cambie información", "Debe ser fiel al texto original."),
    ],
    op=("{F} Escribe el tema, la idea principal y un resumen de tres líneas. Luego revísalo con la pauta y anota una mejora.",
        "«Tema: servicios de la biblioteca. Idea: apoya a la comunidad. Resumen: presta libros, computadores y sala, hace talleres y recibió 900 visitas. Mejora: decir que es gratuito.»",
        ["Distingue tema e idea.", "Resumen fiel.", "Identifica una mejora concreta."],
        "Análisis completo con autorrevisión.",
        ["Dar una mejora vaga como «mejorar todo».", "Agregar horarios que no aparecen."],
        "Elige el criterio de la pauta que más te costó y reescribe solo esa parte."),
    reinforce="Vuelve a un texto de una clase anterior y revísalo con la pauta.",
    extend="Compara dos resúmenes tuyos y explica cuál es más fiel y por qué.",
)

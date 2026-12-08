"""Lenguaje y Comunicación EPJA Nivel 3 básico, módulo 3: OAD-12, escribir una entrevista por etapas.
Personas y respuestas inventadas."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = (
    "Lápiz, goma y cuaderno. Las fichas y borradores están escritos en cada ejercicio y son inventados. No necesitas entrevistar a nadie: "
    "puedes usar las respuestas de ejemplo. Si más adelante entrevistas a alguien real, pide su permiso y no anotes datos privados."
)

build = make_build(MATERIALS)
O = "EPJA-LECO-NB3-OAD-12"

F1 = ("Idea de ejemplo (inventada): Norma quiere entrevistar a don Aníbal, zapatero del barrio, para el diario mural del centro de adultos. "
      "Quiere que sus compañeros conozcan un oficio que se está perdiendo. Tiene media página de espacio.")
F2 = ("Ficha de planificación de ejemplo: Tema: el trabajo de una panadera nocturna. Entrevistada: Susana. Propósito: mostrar cómo es trabajar de noche. "
      "Destinatario: vecinos que leen el boletín. Preguntas: 1) ¿Cómo es su noche? 2) ¿Qué es lo más difícil? 3) ¿Le gusta el pan? 4) ¿Cómo descansa?")
F3 = ("Apuntes de ejemplo de una conversación con Raúl, recolector de reciclaje: «parto a las 7»; «el vidrio pesa harto»; «hay gente que separa re bien, "
      "se agradece»; «ojalá enjuaguen los envases».")
F4 = ("Borrador de ejemplo (inventado): «Entrevista. Marta cose. P: usted como empezo R: mirando a mi mamá. P: que le encargan mas R: bastas y cierres. "
      "R: los cierres son mas dificiles. fin».")
F5 = ("Versión revisada de ejemplo: «Hilo y paciencia. Marta Vera arregla ropa en su casa desde hace quince años. P: ¿Cómo empezó? R: Mirando a mi mamá. "
      "P: ¿Qué le encargan más? R: Bastas y cierres. Los cierres son más difíciles. P: ¿Qué hace cuando un arreglo no resulta? R: Lo descoso y lo hago de nuevo».")
F6 = ("Entrevista de ejemplo lista para editar: «manos que cuidan plazas. Luis Paredes es jardinero municipal. P: ¿Qué plantas resisten el verano? "
      "R: La lavanda y el romero resisten bien. P: ¿Qué pide a los vecinos? R: Que no pisen los brotes nuevos. Gracias, Luis».")

# 1
build(
    O, 1, F1,
    use="Hoy preparo el comienzo de mi entrevista: pienso para qué la escribo, quién la leerá y a quién preguntar.",
    prior=["Sé las partes de una entrevista.", "Escribo preguntas con signos.", "Conozco oficios de mi entorno."],
    explain=[
        "Escribir una entrevista se hace por etapas: planificar, escribir, revisar, reescribir y editar. No hay que lograrlo todo al primer intento.",
        "La planificación comienza con tres decisiones. El propósito: para qué escribes. El destinatario: quién va a leer. El entrevistado: quién sabe sobre el tema.",
        "Esas decisiones guían las preguntas, el lenguaje y el largo del texto. Si los lectores son compañeros que no conocen el oficio, conviene explicar los términos. Antes de entrevistar a una persona real se le explica para qué es y se le pide permiso. Ella puede decir que no a una pregunta.",
    ],
    vocab=[("planificar", "decidir antes de escribir qué, para quién y cómo"), ("destinatario", "quien leerá el texto"), ("propósito", "para qué se escribe"), ("consentimiento", "permiso que da una persona")],
    worked=[
        ("Definir las tres decisiones", "Idea de ejemplo: entrevistar a una enfermera para un afiche del barrio sobre turnos.", ["Propósito: dar a conocer sus turnos.", "Destinatario: vecinos.", "Entrevistada: la enfermera."], "Propósito, destinatario y entrevistada quedan definidos antes de preguntar"),
        ("Pedir permiso", "Frase de ejemplo para comenzar.", ["Explico para qué es.", "Pregunto si autoriza publicar."], "«Es para el diario mural; ¿me autoriza a publicar sus respuestas?»"),
    ],
    mistakes=[("Escribir preguntas sin saber para qué.", "Salen preguntas sueltas.", "Escribe primero el propósito."),
              ("Publicar sin permiso.", "La persona decide sobre sus palabras.", "Pide autorización antes de entrevistar.")],
    T=[
        ("ab", "{F} ¿Cuál es el propósito de Norma?", "Que sus compañeros conozcan un oficio que se pierde", "Vender zapatos nuevos", "Ella lo declara al explicar para qué quiere la entrevista."),
        ("{F} ¿Quién es el entrevistado? Escribe su nombre.", "don Aníbal", "Es el zapatero que ella quiere entrevistar."),
        ("abc", "{F} ¿Quiénes son los destinatarios?", "Compañeros del centro de adultos", "Clientes de una fábrica", "Solo don Aníbal", "El diario mural lo leen en el centro de adultos."),
        ("abc", "¿Cuál es la primera etapa?", "Planificar", "Editar", "Reescribir", "Antes de escribir se decide qué, para quién y cómo."),
        ("ab", "{F} Con media página, ¿qué conviene?", "Pocas preguntas bien elegidas", "Veinte preguntas", "El espacio limita el largo y obliga a seleccionar."),
        ("{F} ¿Dónde se publicará? Responde en pocas palabras.", "en el diario mural", "La idea indica que irá en el diario mural."),
        ("abc", "{F} ¿Qué pregunta sirve más al propósito?", "¿Qué se necesita saber para arreglar un zapato?", "¿Cuál es su programa favorito?", "¿Qué opina del clima?", "Da a conocer el oficio, que es lo que Norma busca."),
        ("ab", "¿Qué se hace antes de entrevistar a una persona real?", "Explicarle el fin y pedir permiso", "Grabarla sin avisar", "La persona debe saber y aceptar que se use lo que dice."),
        ("abc", "{F} Si los lectores no conocen la palabra «horma», ¿qué conviene?", "Explicarla con palabras simples", "Usarla muchas veces sin explicar", "Quitar toda la respuesta", "El destinatario determina que se aclaren los términos."),
        ("abc", "¿Qué orden de etapas es correcto?", "Planificar, escribir, revisar, reescribir, editar", "Editar, planificar, escribir", "Escribir, editar, planificar", "Cada etapa se apoya en la anterior."),
        ("ab", "Don Aníbal no quiere decir cuánto gana. ¿Qué haces?", "Respetar y pasar a otra pregunta", "Insistir hasta que responda", "El entrevistado puede negarse a responder lo privado."),
        ("abc", "Si el propósito cambiara a enseñar a cuidar zapatos, ¿qué preguntarías?", "¿Cómo se alarga la vida de un par de zapatos?", "¿En qué año nació?", "¿Tiene vacaciones?", "Las preguntas deben seguir el nuevo propósito."),
        ("ab", "¿Es un buen propósito «escribir algo»?", "No: no dice qué se quiere lograr", "Sí: es suficiente", "Un propósito claro guía qué preguntar y qué dejar fuera."),
    ],
    ctx=("abc", "Quieres entrevistar a una vecina de ejemplo sobre su huerta para otros vecinos. ¿Qué decides primero?", "Para qué y para quién escribes", "El color del papel", "La firma final", "Esas decisiones orientan todo lo demás del texto."),
    sc=[("Nombra las cinco etapas de escritura.", "Planificar, escribir, revisar, reescribir y editar", "Son los pasos del proceso en orden."),
        ("Al planificar una entrevista, ¿quién es el destinatario?", "Quien leerá el texto", "Determina el lenguaje y las explicaciones."),
        ("¿Qué se pide antes de publicar lo que alguien dijo?", "Su permiso", "La persona decide sobre el uso de sus palabras.")],
    op=("Planifica tu entrevista a un personaje de ejemplo con un oficio: escribe propósito, destinatario, entrevistado y la frase para pedir permiso.",
        "Propósito: conocer el trabajo de un cerrajero. Destinatario: compañeros. Entrevistado: don Raúl (inventado). «¿Me autoriza a publicar sus respuestas?»",
        ["propósito claro", "destinatario definido", "pide permiso"],
        ["ficha de planificación"],
        ["propósito vago", "olvidar el permiso"],
        "Lee tu propósito y pregunta si indica qué quieres lograr."),
    reinforce="Escribe tres oficios de ejemplo y un propósito para cada entrevista.",
    extend="Cambia el destinatario a personas de otra comuna y anota qué tendrías que explicar.",
)

# 2
build(
    O, 2, F2,
    use="Hoy conozco la ficha de planificación y el vocabulario para ordenar preguntas.",
    prior=["Tengo propósito y destinatario.", "Distingo preguntas abiertas y cerradas.", "Reconozco una pregunta fuera de tema."],
    explain=[
        "Una ficha de planificación reúne tema, entrevistado, propósito, destinatario y preguntas. Sirve de guía mientras escribes.",
        "El guion de preguntas se ordena de lo general a lo particular: primero cómo es el trabajo, luego las dificultades y al final una proyección o consejo.",
        "Conviene que las preguntas sean abiertas y pertinentes, es decir, relacionadas con el tema. Cada pregunta debe pedir una sola cosa; «¿Cuándo empezó y por qué y dónde?» confunde. Se pueden preparar repreguntas, como «¿Podría darme un ejemplo?», para profundizar en lo que responda la persona. Anótalas al margen.",
    ],
    vocab=[("ficha de planificación", "hoja con las decisiones previas"), ("guion de preguntas", "lista ordenada de preguntas"), ("pertinente", "relacionado con el tema"), ("repregunta", "pregunta que profundiza una respuesta")],
    worked=[
        ("Separar una pregunta doble", "Ejemplo: «¿Cuándo empezó y qué le cuesta?»", ["Pide dos cosas distintas.", "Las separo en dos preguntas."], "¿Cuándo empezó? ¿Qué es lo que más le cuesta?"),
        ("Abrir una pregunta cerrada", "Ejemplo: «¿Es cansador?»", ["Se responde sí o no.", "La cambio para pedir explicación."], "¿Qué parte del trabajo le cansa más y por qué?"),
    ],
    mistakes=[("Meter varias preguntas en una.", "La persona responde solo una parte.", "Una idea por pregunta."),
              ("Ordenar al azar.", "El lector pierde el hilo.", "Ve de lo general a lo particular.")],
    T=[
        ("ab", "{F} ¿Cuál es el propósito?", "Mostrar cómo es trabajar de noche", "Vender pan", "La ficha lo anota en el campo del propósito."),
        ("{F} ¿Quién es la entrevistada? Escribe su nombre.", "Susana", "La ficha la nombra como entrevistada."),
        ("abc", "{F} ¿Qué pregunta conviene eliminar?", "¿Le gusta el pan?", "¿Cómo es su noche?", "¿Cómo descansa?", "No ayuda a mostrar cómo es trabajar de noche."),
        ("abc", "{F} ¿Cuál es la pregunta más general?", "¿Cómo es su noche?", "¿Qué es lo más difícil?", "¿Cómo descansa?", "Abre el tema completo y por eso va primero."),
        ("ab", "¿Cuál es una buena repregunta?", "¿Podría darme un ejemplo?", "¿Qué hora es en otro país?", "Pide profundizar en lo que la persona acaba de decir."),
        ("{F} ¿Quiénes son los destinatarios? Responde en pocas palabras.", "vecinos que leen el boletín", "Figuran en el campo destinatario de la ficha."),
        ("abc", "¿Cuál pregunta pide una sola cosa?", "¿Cómo se prepara antes del turno?", "¿Cuándo entra y dónde vive y qué come?", "¿Duerme o trabaja y por qué y cuándo?", "Solo la primera consulta un único asunto."),
        ("ab", "¿Cuál es abierta?", "¿Cómo organiza su descanso?", "¿Duerme bien?", "La primera pide una explicación con detalles."),
        ("abc", "Mejora «¿Es difícil?»", "¿Qué dificultades tiene al trabajar de noche?", "¿Difícil o no?", "¿Es muy difícil, cierto?", "Es abierta y no sugiere la respuesta."),
        ("abc", "¿Qué tiene de malo «Es terrible trabajar de noche, ¿verdad?»?", "Empuja a la persona a responder lo que uno piensa", "No tiene signo", "Es demasiado abierta", "Incluye la opinión de quien pregunta y sesga la respuesta."),
        ("ab", "{F} Si el propósito es mostrar el trabajo nocturno, ¿qué agregarías?", "¿Cómo se coordina con su familia de día?", "¿Qué equipo de fútbol sigue?", "La coordinación diaria es parte de trabajar de noche."),
        ("abc", "{F} ¿Qué orden es más lógico?", "1, 2, 4", "4, 3, 1", "3, 1, 2", "Va de la noche en general a la dificultad y el descanso."),
        ("ab", "Si Susana cuenta algo inesperado e interesante, ¿qué haces?", "Hacer una repregunta antes de seguir", "Ignorarlo y leer la lista", "El guion guía, pero se puede profundizar en lo que surge."),
    ],
    ctx=("abc", "Tienes que entrevistar a un guardia de ejemplo y dispones de poco tiempo. ¿Qué haces con tus preguntas?", "Elegir las más pertinentes y ordenarlas", "Hacer todas sin orden", "Improvisar sin ficha", "El tiempo limitado pide priorizar y ordenar."),
    sc=[("¿Qué reúne una ficha de planificación?", "Tema, entrevistado, propósito, destinatario y preguntas", "Es la guía antes de escribir."),
        ("¿Cómo se ordena un guion de preguntas?", "De lo general a lo particular", "Así el lector sigue el hilo."),
        ("¿Qué es una pregunta que sesga?", "La que empuja una respuesta", "Incluye la opinión de quien pregunta.")],
    op=("Completa una ficha de planificación para un oficio de ejemplo con cuatro preguntas ordenadas y una repregunta.",
        "Tema: oficio de cartero. Propósito: conocerlo. Destinatario: compañeros. Preguntas: ¿cómo es su día?, ¿qué le cuesta?, ¿cómo lo resuelve?, ¿qué recomienda? Repregunta: ¿podría dar un ejemplo?",
        ["ficha completa", "preguntas abiertas y pertinentes", "orden lógico"],
        ["ficha en el cuaderno"],
        ["preguntas dobles", "preguntas que sesgan"],
        "Lee las preguntas seguidas y comprueba que avancen sin saltos."),
    reinforce="Convierte en abiertas: «¿Trabaja mucho?» y «¿Le gusta?».",
    extend="Ensaya tu guion con otra persona que haga de entrevistada e inventa una repregunta según su respuesta.",
)

# 3
build(
    O, 3, F3,
    use="Hoy veo cómo se pasa de apuntes sueltos a un primer borrador de entrevista.",
    prior=["Tengo un guion de preguntas.", "Conozco las partes de la entrevista.", "Escribo preguntas directas."],
    explain=[
        "Escribir el borrador es armar la primera versión. No tiene que ser perfecta.",
        "Paso 1: escribe un título provisorio. Paso 2: presenta al entrevistado en dos oraciones. Paso 3: transforma cada apunte en una pregunta y una respuesta completa. Paso 4: cierra.",
        "Al pasar del habla a lo escrito se puede ordenar y quitar muletillas, pero sin cambiar lo que la persona quiso decir. Expresiones muy informales pueden adaptarse: «re bien» pasa a «muy bien». Si dudas del sentido, se vuelve a preguntar; no se inventan respuestas. Así el texto sigue siendo confiable.",
    ],
    vocab=[("borrador", "primera versión que se puede mejorar"), ("apuntes", "notas breves tomadas al escuchar"), ("muletilla", "palabra repetida sin aportar, como «eh»"), ("fidelidad", "respetar lo que la persona quiso decir")],
    worked=[
        ("De apunte a respuesta", "Apunte: «parto a las 7».", ["Invento la pregunta que lo provoca: la hora de inicio.", "Escribo la respuesta completa."], "P: ¿A qué hora comienza? R: Comienzo a las siete."),
        ("Presentar al entrevistado", "Datos: Raúl, recolector de reciclaje.", ["Digo quién es.", "Digo por qué lo entrevisto."], "Raúl recoge material reciclable. Conversamos con él sobre su labor."),
    ],
    mistakes=[("Copiar los apuntes tal cual.", "El lector no entiende frases sueltas.", "Escribe oraciones completas."),
              ("Agregar frases que la persona no dijo.", "Se falsea su opinión.", "Mantén solo lo que está en los apuntes.")],
    T=[
        ("ab", "{F} ¿Qué pregunta corresponde a «parto a las 7»?", "¿A qué hora comienza su recorrido?", "¿Dónde vive usted?", "La respuesta entrega una hora de inicio."),
        ("{F} Según los apuntes, ¿qué material pesa harto? Escríbelo.", "el vidrio", "El segundo apunte lo dice claramente."),
        ("abc", "{F} ¿Cómo se escribe «hay gente que separa re bien» en forma cuidada?", "Hay personas que separan muy bien", "Re bien separan po", "Nadie separa", "Mantiene el sentido y usa un registro adecuado."),
        ("abc", "{F} ¿Qué pide Raúl?", "Que enjuaguen los envases", "Que no reciclen vidrio", "Que le paguen más", "El último apunte expresa ese deseo."),
        ("ab", "¿Qué es un borrador?", "Una primera versión que se puede mejorar", "La versión que ya no se toca", "Sirve para avanzar y luego revisar y corregir."),
        ("{F} ¿Cuál es el oficio de Raúl? Responde en pocas palabras.", "recolector de reciclaje", "Está indicado al presentar los apuntes."),
        ("abc", "{F} ¿Cuál es un buen título provisorio?", "Lo que el reciclaje nos enseña", "Apuntes", "Pregunta uno", "Anticipa el tema de la conversación."),
        ("ab", "¿Cuál presentación es mejor?", "Raúl recoge material reciclable en el sector.", "Raúl. Reciclaje. 7.", "La primera es una oración completa y clara."),
        ("abc", "¿Qué cambio es fiel al apunte «el vidrio pesa harto»?", "El vidrio pesa mucho", "El vidrio es peligrosísimo y nadie lo quiere", "No me gusta el vidrio", "Solo cambia el registro, sin agregar ideas."),
        ("abc", "¿Qué pregunta conviene para «ojalá enjuaguen los envases»?", "¿Qué pediría a los vecinos?", "¿A qué hora parte?", "¿Cuánto pesa su carro?", "La respuesta expresa un pedido a otras personas."),
        ("ab", "No entiendes un apunte. ¿Qué haces?", "Preguntar de nuevo a la persona", "Inventar lo que parece lógico", "Inventar traiciona lo que la persona dijo."),
        ("abc", "{F} ¿Qué orden de preguntas resulta lógico?", "Inicio del día, dificultades, pedido a vecinos", "Pedido, despedida, inicio", "Dificultades, título, hora", "Sigue de lo general al consejo final."),
        ("ab", "¿Es correcto poner como respuesta «Amo mi trabajo» si no está en los apuntes?", "No: Raúl no lo dijo", "Sí: queda más bonito", "Se publica solo lo que la persona expresó."),
    ],
    ctx=("abc", "En un trabajo de ejemplo alguien anotó «entra turno 8, falta guantes». ¿Cómo lo escribes en una entrevista?", "Mi turno comienza a las ocho y faltan guantes.", "Turno ocho guantes no.", "Los guantes sobran en mi turno.", "Es una oración completa que respeta los apuntes."),
    sc=[("¿Qué es la fidelidad al escribir una entrevista?", "Respetar lo que la persona quiso decir", "Se ordena el habla sin cambiar el sentido."),
        ("Nombra los pasos del borrador.", "Título, presentación, preguntas y respuestas, cierre", "Siguen la estructura de la entrevista."),
        ("Al pasar una respuesta a lo escrito, ¿qué es una muletilla?", "Una palabra repetida que no aporta", "Se puede quitar sin alterar la idea.")],
    op=("{F}\nEscribe el borrador de la entrevista a Raúl con título, presentación, tres preguntas con respuesta y cierre.",
        "Título: Reciclar con cuidado. Raúl recoge material. P: ¿Cuándo comienza? R: A las siete. P: ¿Qué le cuesta? R: El vidrio pesa mucho. P: ¿Qué pide? R: Que enjuaguen los envases. Gracias, Raúl.",
        ["cuatro partes", "respuestas fieles a los apuntes", "preguntas con signos"],
        ["borrador completo"],
        ["inventar respuestas", "copiar apuntes sin oración"],
        "Compara cada respuesta con su apunte."),
    reinforce="Convierte dos apuntes inventados en preguntas y respuestas.",
    extend="Agrega una repregunta posible sobre los envases e indica que su respuesta tendrías que preguntarla.",
)

# 4
build(
    O, 4, F4,
    use="Hoy practico la revisión: busco qué mejorar en un borrador antes de reescribirlo.",
    prior=["Escribí un borrador.", "Conozco tildes interrogativas.", "Reconozco las partes."],
    explain=[
        "Revisar es leer con una pauta para detectar problemas. Se revisa primero lo grande y después lo pequeño.",
        "Lo grande: ¿hay título, presentación y cierre?, ¿se entiende el propósito?, ¿cada respuesta tiene su pregunta? Lo pequeño: signos, tildes, mayúsculas y puntos.",
        "La ortografía acentual se refiere a las tildes; la puntual, a puntos, comas y signos; la literal, a las letras correctas. Revisar no es criticarte: es la etapa donde el texto mejora. Pedir a otra persona que lea ayuda a descubrir lo que uno ya no ve al releer.",
    ],
    vocab=[("revisar", "leer para detectar problemas"), ("ortografía acentual", "uso correcto de las tildes"), ("ortografía puntual", "uso de puntos, comas y signos"), ("ortografía literal", "uso correcto de las letras")],
    worked=[
        ("Primero lo grande", "Borrador de ejemplo sin presentación.", ["Miro las partes.", "No se sabe quién responde."], "Hay que agregar una presentación"),
        ("Luego lo pequeño", "Línea: «usted que cose»", ["Falta mayúscula y signos.", "«Qué» pregunta y lleva tilde."], "¿Usted qué cose?"),
    ],
    mistakes=[("Corregir solo las tildes.", "El texto puede seguir incompleto.", "Revisa primero estructura y sentido."),
              ("Borrar todo y empezar de nuevo.", "Se pierde lo que ya sirve.", "Marca solo lo que hay que cambiar.")],
    T=[
        ("ab", "{F} ¿Qué falta al comienzo?", "Un título que anticipe y una presentación clara", "Los precios", "«Entrevista» y «Marta cose» casi no informan."),
        ("{F} ¿Qué respuesta no tiene pregunta antes? Cópiala.", "los cierres son mas dificiles", "Aparece una R sin su pregunta correspondiente."),
        ("abc", "{F} ¿Cómo se corrige «usted como empezo»?", "¿Cómo empezó usted?", "¿Como empezó usted?", "Usted cómo empezo.", "Lleva signos y tildes en cómo y empezó."),
        ("abc", "{F} ¿Cómo se corrige «que le encargan mas»?", "¿Qué le encargan más?", "¿Que le encargan más?", "¿Qué le encargan mas?", "Tildan la palabra que pregunta y «más» de cantidad."),
        ("ab", "{F} «dificiles» debe escribirse:", "difíciles", "dificíles", "La sílaba fuerte es «fí» y lleva tilde."),
        ("{F} ¿Con qué palabra termina el borrador? Escríbela.", "fin", "Esa palabra reemplaza pobremente a un cierre."),
        ("abc", "{F} ¿Qué cierre es mejor que «fin»?", "Gracias, Marta, por compartir su oficio.", "Fin del fin.", "Marta cose.", "Agradece y da término a la conversación."),
        ("ab", "Poner ¿ y ? es un asunto de ortografía:", "puntual", "literal", "Los signos pertenecen a la puntuación."),
        ("abc", "Escribir «cose» con s y no «coce» (cocinar) es ortografía:", "literal", "puntual", "acentual", "Se trata de elegir la letra correcta."),
        ("abc", "¿Qué se revisa primero?", "Que estén las partes y se entienda", "Una coma de la última línea", "El tamaño de la letra", "Lo grande puede obligar a cambiar oraciones enteras."),
        ("ab", "«Mi mamá» y «mi mama» ¿dan igual?", "No: la tilde cambia la palabra", "Sí: se entiende igual", "Sin tilde, mama es otra palabra distinta."),
        ("abc", "¿Qué comentario de un lector es más útil?", "No sé quién es Marta; agrega una presentación", "No me gustó", "Está bien todo", "Señala un problema concreto y cómo resolverlo."),
        ("ab", "{F} ¿Qué pregunta podría ir antes de la respuesta suelta?", "¿Cuál arreglo le resulta más difícil?", "¿Dónde compró la máquina?", "La respuesta habla de la dificultad de los cierres."),
    ],
    ctx=("abc", "Antes de entregar un informe de ejemplo en el trabajo, ¿cuál es la mejor práctica de revisión?", "Releer con una pauta y pedir otra mirada", "Enviarlo sin leer", "Cambiar solo el tipo de letra", "La pauta y otra persona detectan errores que se pasan."),
    sc=[("¿Qué es la ortografía acentual?", "El uso correcto de las tildes", "Distingue palabras como mamá y mama."),
        ("¿Qué se revisa primero: estructura o comas?", "La estructura", "Lo grande puede cambiar muchas oraciones."),
        ("¿Para qué sirve que otra persona lea?", "Para descubrir lo que uno no ve", "Una mirada externa detecta los vacíos del texto.")],
    op=("{F}\nHaz una lista de al menos cinco problemas del borrador, separados en «grandes» y «pequeños».",
        "Grandes: título pobre, falta presentación, respuesta sin pregunta, sin cierre. Pequeños: signos, tilde en cómo, empezó, qué, más, difíciles.",
        ["cinco problemas", "separa grandes de pequeños", "propone cómo arreglar uno"],
        ["lista de revisión"],
        ["señalar sin explicar", "inventar datos al corregir"],
        "Recorre el borrador dos veces: una para sentido y otra para ortografía."),
    reinforce="Corrige: «cuando aprendio a coser» como pregunta directa.",
    extend="Intercambia tu propio borrador con otra persona y anoten una fortaleza y una mejora.",
)

# 5
build(
    O, 5, F5,
    use="Hoy aplico la reescritura: mejoro un texto revisado para que sea claro, variado y unido.",
    prior=["Revisé un borrador.", "Conozco pronombres y sinónimos.", "Uso conectores."],
    explain=[
        "Reescribir es volver a escribir aplicando lo que se encontró en la revisión. Además de corregir errores, se mejora la cohesión y el vocabulario.",
        "Puedes evitar repeticiones con pronombres, sinónimos o hiperónimos: en lugar de repetir «ropa», usar «prendas». Una locución o comparación puede dar claridad, como «paso a paso» o «preciso como un reloj».",
        "Al agregar una pregunta nueva, necesitas la respuesta de la persona. No puedes inventarla en una entrevista real. En este cuaderno trabajamos con respuestas de ejemplo ya escritas. Léelas siempre completas antes de cambiar algo.",
    ],
    vocab=[("reescribir", "volver a escribir aplicando las correcciones"), ("sinónimo", "palabra de significado parecido"), ("hiperónimo", "palabra general que incluye a otras"), ("variedad", "uso de distintas palabras y formas")],
    worked=[
        ("Variar palabras", "Ejemplo: «Arreglo ropa. La ropa llega rota.»", ["Se repite «ropa».", "Uso un sinónimo."], "Arreglo ropa. Las prendas llegan rotas."),
        ("Unir respuestas", "Ejemplo: «Me gusta coser. Me cansa la vista.»", ["Las ideas contrastan.", "Las uno con «aunque»."], "Me gusta coser, aunque me cansa la vista."),
    ],
    mistakes=[("Cambiar el sentido al variar palabras.", "Un sinónimo mal elegido altera lo dicho.", "Relee la respuesta completa."),
              ("Creer que reescribir es copiar en limpio.", "También se mejora orden y cohesión.", "Aplica lo hallado en la revisión.")],
    T=[
        ("ab", "{F} ¿Qué título tiene ahora?", "«Hilo y paciencia»", "«Entrevista»", "Es el título nuevo que anticipa el oficio."),
        ("{F} ¿Hace cuántos años arregla ropa Marta? Escribe el número.", "quince", "La presentación indica que lo hace desde hace quince años."),
        ("abc", "{F} ¿Qué mejora aporta la presentación?", "Dice quién es Marta y su experiencia", "Agrega un precio", "Quita las preguntas", "Ayuda a entender por qué se la entrevista."),
        ("abc", "{F} ¿Qué palabra podría reemplazar a «ropa»?", "prendas", "máquinas", "agujas", "Prendas es un sinónimo en este contexto."),
        ("ab", "{F} «Los cierres son más difíciles» tiene ahora:", "una pregunta que la introduce junto con las bastas", "ninguna relación con la pregunta", "Responde a lo que le encargan y agrega la dificultad."),
        ("{F} ¿Qué hace cuando un arreglo no resulta? Responde en pocas palabras.", "lo descose y lo hace de nuevo", "Es la última respuesta de la entrevista."),
        ("abc", "{F} ¿Qué falta aún para completar la estructura?", "Un cierre", "Un título", "Una presentación", "Termina en una respuesta sin despedida."),
        ("ab", "¿Cuál usa un hiperónimo?", "Bastas, cierres y otros arreglos", "Bastas bastas y bastas", "Arreglos es la palabra general que incluye los casos."),
        ("abc", "Une sin repetir: «Coso de día. De noche no coso».", "Coso de día, pero no de noche.", "Coso de día coso noche.", "Coso, porque de noche.", "Marca contraste y omite el verbo repetido."),
        ("abc", "¿Qué comparación da claridad sin exagerar?", "Medir es como trazar un mapa antes de salir.", "Medir es como un cierre.", "Medir como medir.", "Acerca la idea de preparar antes de actuar."),
        ("ab", "¿Puedes escribir una respuesta de Marta que ella no dio en una entrevista real?", "No: hay que preguntarle", "Sí: si suena bien", "Las respuestas pertenecen a quien las dice."),
        ("abc", "{F} ¿Qué pregunta sería una buena repregunta a la última respuesta?", "¿Qué aprende cuando debe repetir un arreglo?", "¿Le gusta el verano?", "¿Dónde vive su mamá?", "Profundiza en lo que acaba de contar."),
        ("ab", "¿Qué versión es mejor: «Lo descoso» o «Descoso eso de eso»?", "Lo descoso", "Descoso eso de eso", "El pronombre lo remite con claridad al arreglo."),
    ],
    ctx=("abc", "Reescribes un mensaje de ejemplo: «El pedido está listo. El pedido se entrega hoy». ¿Cuál eliges?", "El pedido está listo y se entrega hoy.", "El pedido. Hoy.", "Está listo el pedido pedido.", "Une las ideas y evita repetir sin perder datos."),
    sc=[("¿Qué es reescribir?", "Volver a escribir aplicando las correcciones", "Incluye mejorar el orden, la cohesión y el vocabulario."),
        ("¿Qué recurso evita repetir una palabra?", "Un pronombre o un sinónimo", "Remiten a lo mismo con otra forma."),
        ("¿Se inventan respuestas en una entrevista real?", "No, se preguntan a la persona", "La fidelidad es parte del trabajo.")],
    op=("{F}\nReescribe la entrevista agregando un cierre, un sinónimo y un conector, sin inventar respuestas nuevas.",
        "Hilo y paciencia. Marta Vera arregla prendas desde hace quince años. [preguntas] R: Bastas y cierres, aunque los segundos son más difíciles. Gracias, Marta, por contarnos su oficio.",
        ["agrega cierre", "usa sinónimo y conector", "no agrega datos"],
        ["texto reescrito"],
        ["cambiar lo que dijo Marta", "olvidar signos"],
        "Compara las dos versiones y marca cada mejora."),
    reinforce="Reescribe dos oraciones repetitivas de un texto tuyo.",
    extend="Reescribe la entrevista para otro destinatario y explica qué cambiaste.",
)

# 6
build(
    O, 6, F6,
    use="Hoy edito mi entrevista para publicarla y reviso todo el proceso que seguí.",
    prior=["Planifiqué, escribí, revisé y reescribí.", "Conozco la estructura.", "Uso signos y tildes."],
    explain=[
        "Editar es preparar la versión final para que otras personas la lean. Se cuida la presentación: título destacado y con mayúscula inicial, presentación separada, preguntas marcadas con P o en otro tipo de letra, respuestas con R y espacios claros.",
        "También se hace una última lectura de ortografía y se confirma con la persona entrevistada que sus palabras están bien.",
        "Una buena edición no cambia el contenido: facilita encontrarlo. Al terminar, evalúa tu proceso: qué etapa te resultó más fácil, cuál te costó y qué harías distinto en la próxima entrevista.",
    ],
    vocab=[("editar", "preparar la versión final para publicar"), ("formato", "forma en que se organiza el texto en la página"), ("destacar", "hacer que algo resalte"), ("versión final", "texto listo para los lectores")],
    worked=[
        ("Dar formato", "Texto de ejemplo en un solo bloque: título, preguntas y respuestas juntos.", ["Separo el título.", "Pongo cada pregunta en una línea.", "Marco P y R."], "El lector encuentra cada parte de un vistazo"),
        ("Última lectura", "Título: «el pan de la noche».", ["Un título comienza con mayúscula.", "No lleva punto final."], "El pan de la noche"),
    ],
    mistakes=[("Cambiar respuestas al editar.", "Editar ajusta la forma, no lo dicho.", "Confirma con la persona cualquier cambio."),
              ("Dejar punto en el título.", "Los títulos no llevan punto final.", "Revísalo antes de publicar.")],
    T=[
        ("ab", "{F} ¿Qué error tiene el título?", "Comienza con minúscula", "Tiene demasiados signos", "Un título debe empezar con letra mayúscula."),
        ("{F} ¿Qué plantas resisten el verano según Luis? Nombra una.", "lavanda o romero", "Las dos aparecen en su primera respuesta."),
        ("abc", "{F} ¿Cuál es el título corregido?", "Manos que cuidan plazas", "manos que cuidan plazas.", "Manos Que Cuidan Plazas.", "Mayúscula solo al inicio y sin punto final."),
        ("abc", "{F} ¿Qué parte es «Luis Paredes es jardinero municipal»?", "La presentación", "El cierre", "El título", "Dice quién es la persona entrevistada."),
        ("ab", "¿Qué ayuda a leer preguntas y respuestas?", "Marcarlas con P y R en líneas separadas", "Escribirlas todas juntas", "La separación permite reconocer quién habla."),
        ("{F} ¿Qué pide Luis a los vecinos? Responde en pocas palabras.", "que no pisen los brotes nuevos", "Es su respuesta a la segunda pregunta."),
        ("abc", "¿Qué es editar?", "Preparar la versión final", "Decidir el propósito", "Tomar apuntes", "Es la última etapa antes de publicar."),
        ("ab", "¿Se puede cambiar «no pisen» por «cierren la plaza» al editar?", "No: cambia lo que dijo Luis", "Sí: es un detalle de formato", "Editar no autoriza a modificar el contenido."),
        ("abc", "{F} ¿Cuál destacado ayuda sin distraer?", "El título en letra más grande", "Cada palabra en un color distinto", "Todo en mayúsculas", "Una sola jerarquía clara guía la lectura."),
        ("abc", "¿Qué se hace en la última lectura?", "Revisar ortografía y confirmar los datos", "Cambiar el propósito", "Quitar las preguntas", "Se asegura que el texto esté correcto antes de publicarlo."),
        ("ab", "¿Qué etapa se usó si decidiste el destinatario antes de escribir?", "Planificación", "Edición", "Esa decisión pertenece al comienzo del proceso."),
        ("abc", "Si al editar descubres que una respuesta no se entiende, ¿qué haces?", "Volver a revisar y consultar a la persona", "Inventar otra respuesta", "Publicarla sin avisar", "Se puede regresar a etapas anteriores cuando hace falta."),
        ("ab", "¿Las etapas de escritura se pueden repetir?", "Sí: se puede volver a revisar y reescribir", "No: cada una se hace una sola vez", "El proceso es flexible y mejora con cada vuelta."),
    ],
    ctx=("abc", "Pondrás tu entrevista de ejemplo en un diario mural que se lee de pie. ¿Qué edición conviene?", "Título grande, párrafos breves y buen espacio", "Letra muy pequeña para que quepa todo", "Sin título ni separación", "Quien lee de pie necesita encontrar rápido la información."),
    sc=[("¿Cuál es la última etapa de escritura?", "La edición", "Prepara la versión que leerá el público."),
        ("¿Editar cambia lo que dijo la persona?", "No, solo la forma en que se presenta", "El contenido de las respuestas se respeta siempre."),
        ("¿Qué se confirma antes de publicar una entrevista real?", "Que la persona esté de acuerdo con sus palabras", "Así se respeta su permiso y su voz.")],
    op=("{F}\nEscribe la versión final editada y comenta tu proceso: una etapa fácil, una difícil y un cambio para la próxima vez.",
        "Manos que cuidan plazas / Luis Paredes es jardinero municipal. / P: ... / R: ... / Gracias, Luis. Fácil: preguntar. Difícil: revisar tildes. Próxima vez: preparar repreguntas.",
        ["formato claro", "ortografía correcta", "reflexión sobre el proceso"],
        ["versión final y comentario"],
        ["cambiar respuestas", "omitir la reflexión"],
        "Lee tu versión como si fueras el destinatario."),
    reinforce="Edita el título y las marcas P y R de uno de tus borradores.",
    extend="Prepara tu propia entrevista completa siguiendo las cinco etapas con un personaje de ejemplo.",
)

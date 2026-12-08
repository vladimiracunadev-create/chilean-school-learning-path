"""Lengua y Literatura EPJA Media Nivel 2, módulo 2: OAD-06, comunicar y fundamentar interpretaciones en un círculo lector sobre un cuento. Cuentos originales."""
from __future__ import annotations

from epja_leli_nm2_b_common import build

O = "EPJA-LELI-NM2-OAD-06"

# ============================================================ clase 1
F = ("Cuento (original), «Dos asientos»: «Hernán toma el mismo bus de las seis. Una mujer se sienta a su lado y, sin saludar, abre un termo. "
     "Un lunes le ofrece café; él acepta mirando la ventana. Pasan meses sin que se digan el nombre. El día que ella no sube, Hernán deja el bolso en el asiento y no deja que nadie lo ocupe.»")
build(
    O, 1, F,
    use="Hoy preparo mi primera conversación sobre un cuento: lo leo, marco lo importante y anoto una pregunta.",
    prior=["He comentado una historia en el trabajo o en la casa.", "Distingo lo que el texto dice de lo que interpreto.", "Sé escuchar mientras otra persona habla."],
    explain=[
        "Un círculo lector es una conversación en que varias personas leen el mismo texto y comparten cómo lo entienden. No es un examen: se trata de pensar entre todos.",
        "Antes de conversar conviene subrayar o anotar cinco cosas: el título, los personajes, el lugar, la acción de quiebre, que es el momento en que la historia cambia de rumbo, y los cambios de estado de ánimo.",
        "Después anota una pregunta que el cuento no responda de forma directa. Las preguntas abiertas, como «¿por qué actúa así?», invitan a conversar más que las que se contestan con un dato.",
    ],
    vocab=[("círculo lector", "reunión para compartir y discutir la lectura de un mismo texto"), ("acción de quiebre", "momento en que la historia cambia de rumbo"), ("pregunta abierta", "pregunta que admite varias respuestas fundamentadas")],
    worked=[
        ("Hallar el quiebre", "Relato (inventado): «Cada tarde regaba el patio. Una tarde llegó una carta y dejó la manguera abierta».", ["Primero hay una rutina: regar.", "La carta interrumpe esa rutina."], "El quiebre es la llegada de la carta"),
        ("Formular una pregunta abierta", "Relato (inventado): «Vendió todo menos la radio».", ["Una pregunta cerrada sería: ¿qué no vendió?", "Una abierta busca sentido."], "¿Por qué la radio no podía venderse?"),
    ],
    mistakes=[("Llegar al círculo sin ninguna nota.", "Se confía en que la memoria bastará.", "Anota al menos una frase del cuento y una pregunta."),
              ("Preguntar solo datos que están a la vista.", "Esas preguntas se responden en una palabra y cierran la charla.", "Comienza con «por qué» o «qué cambia cuando».")],
    T=[
        ("{F} ¿Qué abre la mujer al sentarse?", "un termo", "La segunda oración dice que abre un termo."),
        ("abc", "{F} ¿Qué le ofrece un lunes?", "Café", "Pan", "Un diario", "El cuento narra que le ofrece café."),
        ("abc", "{F} ¿Dónde ocurre la mayor parte de la historia?", "En un bus de la mañana", "En una oficina del centro", "En la casa de Hernán", "Hernán toma siempre el bus de las seis."),
        ("abc", "{F} ¿Cuál es la acción de quiebre?", "El día en que ella no sube", "El momento en que abre el termo", "El horario en que sale el bus", "Esa ausencia interrumpe la rutina compartida."),
        ("abc", "{F} ¿Qué cambio muestra Hernán desde el comienzo hasta el final?", "Pasa de recibir sin mirar a cuidar el lugar de ella", "Pasa de conversar mucho a no querer subir al bus", "Pasa de saludar a todos a pelear con el chofer", "Al final protege el asiento que antes compartía en silencio."),
        ("{F} ¿Los personajes llegan a decirse el nombre durante esos meses? Responde sí o no.", "no", "El cuento afirma que pasan meses sin decirse el nombre."),
        ("ab", "{F} ¿Cuál es una pregunta abierta sobre este cuento?", "¿Por qué Hernán no deja que nadie ocupe el asiento?", "¿A qué hora sale el bus que toma Hernán cada mañana?", "La primera exige interpretar; la otra se responde con un dato."),
        ("abc", "{F} ¿Qué respuesta a «¿por qué guarda el asiento?» se apoya mejor?", "Porque ese silencio compartido ya era un vínculo para él", "Porque quiere vender el lugar a otro pasajero que vaya de pie", "Porque el chofer le ordenó que lo reservara", "El cuidado del asiento muestra que la espera."),
        ("abc", "{F} ¿Qué detalle anotarías como evidencia de un vínculo sin palabras?", "El café compartido durante meses", "El número de la hora del bus", "La existencia de una ventana", "Ofrecer y aceptar café es un gesto repetido de cercanía."),
        ("abc", "{F} Quien dice «él se enamoró» tiene una lectura posible. ¿Qué debe reconocer?", "Que el cuento no lo declara y que podría ser amistad o costumbre", "Que el cuento lo escribe con todas sus letras en el final del relato", "Que nadie más puede opinar después de escuchar esa idea", "El texto muestra gestos, no nombra el sentimiento."),
        ("=", "En el círculo hay 6 personas y cada una habla 2 minutos. ¿Cuántos minutos dura la ronda?", "6*2", "Seis turnos de dos minutos se multiplican.", " minutos"),
        ("abc", "{F} ¿Qué título propone otro sentido sin traicionar el cuento?", "Lo que se guarda sin nombre", "El chofer que llegó tarde", "Receta del café de la mañana", "Destaca un vínculo que nunca se nombró."),
        ("abc", "{F} Tu nota dice «bonito cuento». ¿Cómo la conviertes en aporte?", "Agrego qué gesto me parece decisivo y por qué", "La repito dos veces para que se escuche bien", "La cambio por el resumen completo del cuento", "Un aporte une una idea con un hecho del texto."),
    ],
    ctx=("abc", "En el casino proponen conversar sobre un cuento corto en la colación. ¿Qué acuerdo ayuda a que funcione?", "Que cada persona traiga una frase marcada y una pregunta", "Que hable solo quien haya leído más libros antes", "Que nadie diga algo distinto de lo que dijo el primero", "Llegar con una nota permite que todos participen."),
    sc=[("¿Cómo se llama el momento en que una historia cambia de rumbo?", "acción de quiebre", "Interrumpe lo que venía ocurriendo en el relato."),
        ("ab", "¿Qué pregunta abre más la conversación de un círculo?", "¿Por qué el personaje calla?", "¿Cómo se llama el personaje?", "La que pregunta por qué admite varias respuestas."),
        ("abc", "¿Para qué sirve subrayar antes del círculo?", "Para volver rápido a la evidencia", "Para que el texto quede decorado", "Para no tener que escuchar a nadie", "Las marcas permiten encontrar lo que apoya una idea.")],
    op=("{F} Lee de nuevo, anota una pregunta abierta y respóndela en voz alta con un detalle del cuento.", "¿Por qué nunca preguntan sus nombres? Quizá temen romper algo. El café basta, y él lo acepta mirando la ventana.",
        ["La pregunta es abierta", "La respuesta usa un detalle", "Se dice con claridad"], "Pregunta y respuesta anotadas", "Preguntar un dato visible", "Cambia el inicio por «por qué»."),
    reinforce="Anota título, personajes, lugar, quiebre y un cambio de ánimo del cuento.",
    extend="Escribe una pregunta que ponga el foco en la mujer y no en Hernán.",
)

# ============================================================ clase 2
F = ("Cuento (original), «La balsa»: «Don Ciro cruzó gente en balsa durante cuarenta años. Cuando inauguraron el puente, siguió amarrado a la orilla, ofreciendo el cruce. "
     "Una niña le preguntó para qué, si ahora se puede caminar. Para los que no quieren llegar tan rápido, contestó. Esa tarde subió la primera pasajera.»")
build(
    O, 2, F,
    use="Hoy distingo tema, motivo y tópico literario para nombrar mejor lo que veo en un cuento.",
    prior=["Marco personajes, lugar y quiebre.", "Formulo preguntas abiertas.", "He oído decir que la vida es un camino."],
    explain=[
        "El tema es el asunto central de un texto, dicho en pocas palabras abstractas: el cambio, la soledad, la memoria. Un cuento puede tener más de uno.",
        "El motivo es un elemento concreto que se repite en muchas obras y carga sentido: un viaje, una carta, un río, un regreso. El tópico es una idea que la tradición ha repetido muchas veces; por ejemplo, la vida como viaje o el paso veloz del tiempo.",
        "Reconocerlos permite relacionar el cuento con otras obras y referentes. En la mitología griega, Caronte es el barquero que cruza a los muertos: es otra historia donde cruzar significa algo más que moverse.",
    ],
    vocab=[("tema", "asunto central de un texto expresado como idea general"), ("motivo literario", "elemento concreto que reaparece en distintas obras con sentido"), ("tópico literario", "idea repetida por la tradición, como la vida vista como viaje")],
    worked=[
        ("Separar tema de motivo", "Relato (inventado): «Volvió al pueblo después de veinte años y nadie reconoció su voz».", ["El elemento concreto es el regreso: motivo.", "La idea general es el paso del tiempo y la identidad: tema."], "Motivo: regreso; tema: el tiempo cambia a las personas y lugares"),
        ("Reconocer un tópico", "Verso (inventado): «La tarde se me va como agua entre los dedos».", ["Habla de algo que se escapa sin poder detenerlo.", "Es una idea muy repetida en la tradición."], "Tópico del tiempo que huye"),
    ],
    mistakes=[("Dar como tema un resumen de la historia.", "Se confunde qué pasa con de qué idea trata.", "Di el tema en pocas palabras: «el cambio», «la espera»."),
              ("Creer que cada obra tiene un solo tema correcto.", "Se busca una respuesta única como en un cálculo.", "Propón el tema y muestra el hecho que lo sostiene.")],
    T=[
        ("{F} ¿Cuántos años cruzó gente don Ciro? Escribe el número.", "40", "El cuento dice que fueron cuarenta años."),
        ("abc", "{F} ¿Qué cambió su oficio?", "La inauguración de un puente", "La crecida repentina del río", "La llegada de otra balsa", "El puente permitió que la gente cruzara caminando."),
        ("abc", "{F} ¿Para quiénes ofrece el cruce, según él?", "Para los que no quieren llegar tan rápido", "Para quienes no saben caminar bien por el puente", "Para los turistas que pagan más", "Es la respuesta que da a la niña."),
        ("abc", "{F} ¿Cuál es un motivo literario presente en el cuento?", "El cruce del río", "La modernidad", "La paciencia", "Es un elemento concreto que aparece en muchas obras."),
        ("abc", "{F} ¿Cuál expresa un tema del cuento y no un resumen?", "El valor de la lentitud frente al progreso", "Un balsero se queda amarrado a la orilla", "Una pasajera sube a la balsa por la tarde", "El tema es una idea general, no una acción."),
        ("ab", "{F} ¿Qué tópico se relaciona con cruzar y avanzar?", "La vida como viaje", "La belleza de la rosa", "El cruce sirve de imagen para recorrer la existencia."),
        ("{F} En la mitología griega, ¿cómo se llama el barquero que cruza a los muertos?", "Caronte", "La explicación nombra a Caronte como ese barquero."),
        ("abc", "{F} Al comparar a don Ciro con Caronte, ¿qué tienen en común?", "Ambos conducen a otros de una orilla a otra", "Ambos construyeron un puente sobre el agua", "Ambos son niños que preguntan para qué sirve", "La semejanza es el oficio de cruzar pasajeros."),
        ("abc", "{F} ¿Y qué diferencia importante hay entre ambos?", "Don Ciro ofrece una pausa a vivos; Caronte lleva a los muertos", "Don Ciro cobra con monedas; Caronte no existe en ningún relato", "Don Ciro odia el agua; Caronte prefiere caminar por el puente", "Una relación intertextual también atiende a las diferencias."),
        ("abc", "{F} ¿Qué efecto produce que el final sea «subió la primera pasajera»?", "Da esperanza: alguien comparte el deseo de ir despacio", "Prueba que el puente se derrumbó durante la tarde", "Confirma que don Ciro dejará pronto su oficio", "La llegada de alguien responde la duda de la niña."),
        ("abc", "{F} Una lectora sostiene que el tema es la terquedad. ¿Qué podría apoyarla?", "Que siga amarrado ofreciendo un cruce ya reemplazado", "Que la niña le haga una pregunta con curiosidad", "Que el río tenga dos orillas conocidas por todos", "Insistir en un oficio superado puede verse como terquedad."),
        ("abc", "{F} Dos lectores proponen «el progreso» y «la dignidad del oficio». ¿Qué corresponde decir?", "Ambos temas pueden sostenerse si muestran evidencia", "Solo vale el primero que se dijo en el círculo", "Ninguno vale porque no son palabras del cuento", "Un cuento puede tener más de un tema fundamentado."),
        ("{F} Una carta, un viaje o un regreso que reaparecen en muchas obras reciben el nombre de ___ literarios.", "motivos", "Son elementos concretos repetidos en la tradición."),
    ],
    ctx=("abc", "Un vecino cuenta que mantiene su almacén aunque abrieron un supermercado. ¿Con qué tema del cuento se conecta?", "El valor de lo que ofrece algo más que rapidez", "La técnica correcta para amarrar una balsa", "El precio de los productos en distintas tiendas", "Ambas situaciones oponen lo veloz a otro tipo de trato."),
    sc=[("¿Cómo se llama el asunto central de un texto dicho como idea general?", "tema", "Se expresa en pocas palabras abstractas."),
        ("ab", "En una obra, «una carta que llega tarde» es...", "un motivo", "un tema", "Es un elemento concreto de la historia."),
        ("abc", "¿Qué hace una relación intertextual?", "Conecta un texto con otro referente", "Copia un texto con letra más grande", "Cambia el final de un relato conocido", "Pone en diálogo dos obras o referentes culturales.")],
    op=("{F} Nombra un tema y un motivo del cuento y relaciónalos en voz alta con una canción, historia o refrán que conozcas.", "Tema: ir despacio. Motivo: el cruce. Me recuerda el refrán «vísteme despacio, que tengo prisa».",
        ["Tema como idea general", "Motivo concreto", "Relación explicada"], "Tema, motivo y relación anotados", "Nombrar el referente sin explicar", "Di en qué se parecen y en qué no."),
    reinforce="Escribe tema y motivo de una historia que conozcas bien.",
    extend="Compara la respuesta de don Ciro con el tópico de la vida como viaje.",
)

# ============================================================ clase 3
F = ("Cuento (original), «Recibo»: «Mi hermana dice que yo exagero. Dice que la vecina solo vino a pedir azúcar. Yo vi cómo miraba las cajas de la mudanza, "
     "cómo preguntó dos veces el día que nos íbamos. Cuando cerramos la puerta, había en el felpudo un paquete de azúcar sin abrir, con nuestro nombre.»")
build(
    O, 3, F,
    use="Hoy veo paso a paso cómo participar en un círculo: atender al narrador, proponer, citar y responder a otros.",
    prior=["Reconozco temas y motivos.", "Formulo preguntas abiertas.", "He visto que dos testigos cuentan distinto lo mismo."],
    explain=[
        "El narrador es la voz que cuenta. Si narra en primera persona, dice «yo vi» y muestra solo lo que sabe o cree. Su mirada es un punto de vista, no toda la verdad.",
        "Para intervenir en un círculo, sigue tres pasos: propone tu idea, muestra la parte del cuento que la apoya y deja una puerta abierta con una pregunta al grupo.",
        "Para responder a otra persona, primero recoge lo que dijo: «entiendo que piensas que...». Luego di si acuerdas, matizas o discrepas, y por qué. Así la conversación construye, en vez de chocar.",
    ],
    vocab=[("narrador", "voz que cuenta la historia"), ("punto de vista", "lugar desde donde se mira y se cuenta"), ("matizar", "aceptar una idea agregando un límite o una precisión")],
    worked=[
        ("Intervención en tres pasos", "Relato (inventado): «Dejó su plato en la mesa y no volvió a sentarse».", ["Idea: algo le molestó.", "Apoyo: no volvió a sentarse. Pregunta: ¿qué creen que pasó?"], "«Creo que se molestó, porque no vuelve a sentarse. ¿Qué piensan?»"),
        ("Matizar", "Compañera: «El personaje es egoísta».", ["Recojo: entiendes que solo piensa en sí.", "Matizo: en el inicio sí, pero luego comparte su comida."], "«Al principio sí, pero cambia cuando comparte»"),
    ],
    mistakes=[("Tomar lo que dice el narrador como hecho seguro.", "Se olvida que habla desde su punto de vista.", "Distingue lo que vio de lo que supone."),
              ("Responder sin recoger lo que dijo la otra persona.", "Se espera el turno sin escuchar.", "Empieza con «tú dices que...».")],
    T=[
        ("{F} ¿Qué vino a pedir la vecina, según la hermana?", "azúcar", "La hermana sostiene que solo pidió azúcar."),
        ("abc", "{F} ¿Quién narra el cuento?", "Una persona de la casa que dice «yo»", "La vecina que pide el azúcar", "Una voz que no participa de nada", "Usa la primera persona y habla de su hermana."),
        ("=", "{F} ¿Cuántas veces preguntó la vecina el día de la partida?", "2", "El texto dice que preguntó dos veces."),
        ("abc", "{F} ¿Qué había en el felpudo al cerrar la puerta?", "Un paquete de azúcar sin abrir", "Una caja olvidada de la mudanza", "Una carta con la nueva dirección", "El final describe el paquete con el nombre."),
        ("abc", "{F} ¿Cuál es algo que el narrador observa, y no una suposición?", "Que la vecina preguntó dos veces por la fecha", "Que la vecina estaba triste por la mudanza", "Que la vecina quería quedarse con las cajas", "Preguntar es un hecho; el sentimiento se supone."),
        ("ab", "{F} ¿Qué sugiere el paquete sin abrir?", "Que el azúcar era un pretexto y quería despedirse o dar algo", "Que la vecina prueba que la hermana tenía toda la razón", "Devuelve lo que decía necesitar, así que buscaba otra cosa."),
        ("abc", "{F} ¿Qué intervención sigue los tres pasos?", "Creo que quería despedirse; dejó el azúcar. ¿Cómo lo ven ustedes?", "Yo opino que sí, que es así, y no tengo nada más que agregar hoy", "¿Alguien quiere hablar? Porque yo todavía no he leído esa parte", "Tiene idea, apoyo en el texto y pregunta al grupo."),
        ("abc", "{F} Un compañero dice que la hermana tiene razón. ¿Qué respuesta matiza?", "Puede que viniera por azúcar, pero el final muestra algo más", "No, tú y tu hermana están completamente equivocados en todo", "Sí, claro, entonces el final del cuento no tiene ninguna importancia", "Acepta una parte y agrega una precisión con evidencia."),
        ("abc", "{F} ¿Qué efecto produce que la historia la cuente alguien acusado de exagerar?", "Nos hace dudar hasta que el final parece darle algo de razón", "Nos impide saber que hubo una mudanza en la casa del narrador", "Nos asegura desde el inicio que todo es verdad", "La duda inicial hace más fuerte el hallazgo final."),
        ("abc", "{F} ¿Qué tema puede proponerse?", "Lo que cuesta decir adiós de frente", "La forma de empacar cajas frágiles", "El precio del azúcar en el barrio", "La vecina rodea la despedida con un pretexto."),
        ("abc", "{F} Se pide narrar desde la vecina. ¿Qué podría cambiar?", "Sabríamos sus motivos, que ahora solo se suponen", "Desaparecería la mudanza que cuenta el relato", "La hermana pasaría a ser quien deja el paquete", "Otro punto de vista da acceso a otra interioridad."),
        ("abc", "{F} ¿Qué principio cuida quien dice «no estoy segura, pero creo que...»?", "Veracidad: no afirma más de lo que puede sostener", "Cantidad: agrega todos los detalles posibles", "Relevancia: cambia a un tema más interesante", "Reconoce el grado de certeza de su afirmación."),
        ("{F} Completa con una palabra: aceptar una idea agregando una precisión es ___ la idea.", "matizar", "Matizar suma un límite sin rechazar todo."),
    ],
    ctx=("abc", "Dos personas del turno cuentan distinto una discusión con un cliente. Antes de opinar, ¿qué conviene?", "Separar lo que cada una vio de lo que cada una supone", "Creer a quien cuente la historia con más volumen", "Elegir la versión de la persona que habló primero", "Cada relato tiene un punto de vista que conviene distinguir."),
    sc=[("¿Cómo se llama la voz que cuenta una historia?", "narrador", "Es quien presenta los hechos al lector."),
        ("ab", "Antes de discrepar en un círculo conviene...", "recoger lo que dijo la otra persona", "cambiar rápidamente de tema en la conversación", "Muestra que escuchaste antes de responder."),
        ("abc", "Un narrador en primera persona...", "cuenta desde su propio punto de vista", "sabe todo lo que piensan los demás", "nunca participa de lo que narra", "Solo accede a lo que vive, ve o supone.")],
    op=("{F} Practica en voz alta una intervención de tres pasos y luego responde a quien diga «solo quería azúcar».", "Creo que quería despedirse, porque devuelve el azúcar. ¿Qué ven ustedes? Tú dices que solo quería azúcar, pero dejó el paquete sin abrir.",
        ["Idea, apoyo y pregunta", "Recoge la postura ajena", "Respeta al discrepar"], "Las dos intervenciones anotadas", "Responder sin evidencia", "Agrega la frase del cuento que te apoya."),
    reinforce="Haz dos columnas: lo que el narrador vio y lo que supuso.",
    extend="Cuenta el final en tres frases desde la vecina y di qué cambia.",
)

# ============================================================ clase 4
F = ("Cuento (original), «El huerto»: «Amanda sembró en el sitio baldío tres melgas de habas. Los vecinos dijeron que ahí nada crece y tiraron escombros encima. "
     "Ella los apartó en carretilla. En primavera brotaron las habas, torcidas. El mismo vecino de los escombros llegó con una manguera y preguntó si podía regar.»")
build(
    O, 4, F,
    use="Hoy practico con apoyo los roles del círculo y uso fórmulas para abrir, sumar, discrepar y cerrar.",
    prior=["Participo con idea, apoyo y pregunta.", "Sé matizar.", "He trabajado en equipo con tareas repartidas."],
    explain=[
        "Un círculo funciona mejor con roles. La persona moderadora da la palabra y cuida el respeto. Quien registra anota ideas y acuerdos. Quien busca evidencias vuelve al texto. Las demás aportan y preguntan.",
        "Cada intervención tiene un propósito y hay fórmulas útiles. Para abrir: «me llamó la atención...». Para sumar: «además de lo que dijiste...». Para discrepar: «lo veo distinto, porque...». Para aclarar: «¿quieres decir que...?». Para cerrar: «en resumen...».",
        "Los recursos literarios también se conversan. Un símbolo es un elemento concreto que representa una idea más amplia; una semilla, por ejemplo, puede representar un comienzo.",
    ],
    vocab=[("moderador o moderadora", "persona que ordena los turnos y cuida las reglas"), ("símbolo", "elemento concreto que representa una idea más amplia"), ("fórmula de intervención", "frase que anuncia para qué se toma la palabra")],
    worked=[
        ("Elegir la fórmula", "Quieres sumar otro ejemplo a lo que dijo Luis (caso de ejemplo).", ["Tu propósito es sumar, no discutir.", "Usas una fórmula que reconoce su aporte."], "«Además de lo que dijo Luis, hay otro ejemplo...»"),
        ("Leer un símbolo", "Relato (inventado): «Nunca apagaba la estufa mientras él no volvía».", ["El elemento concreto es la estufa encendida.", "Puede representar calor y espera."], "La estufa simboliza la acogida que espera"),
    ],
    mistakes=[("Que quien modera responda todas las preguntas.", "Confunde dirigir turnos con dar clase.", "Pregunta al grupo y deja que contesten."),
              ("Llamar símbolo a cualquier objeto mencionado.", "No todo detalle representa una idea mayor.", "Mira si el elemento se destaca o cambia con la historia.")],
    T=[
        ("{F} ¿Qué sembró Amanda?", "habas", "El cuento menciona tres melgas de habas."),
        ("abc", "{F} ¿Qué hicieron los vecinos al comienzo?", "Tirar escombros encima", "Regalarle una manguera", "Ayudar a sembrar", "El texto dice que tiraron escombros sobre la siembra."),
        ("abc", "{F} ¿Cómo brotaron las habas?", "Torcidas", "Secas", "Altísimas", "La cuarta oración las describe torcidas."),
        ("abc", "{F} ¿Quién llega con la manguera?", "El vecino que tiró los escombros", "Una vecina que nunca habló", "El hermano de la propia Amanda", "El cuento precisa que es el mismo vecino."),
        ("abc", "{F} ¿Qué puede simbolizar el brote torcido?", "Una esperanza imperfecta que igual se abre paso", "Una orden de limpiar el sitio cuanto antes", "La falta total de resultados del trabajo", "Brota pese al daño, aunque no sea perfecto."),
        ("ab", "{F} ¿Qué cambio muestra el vecino?", "Pasa de estorbar a querer colaborar", "Pasa de ayudar a arrojar escombros", "Primero ensucia y al final pide permiso para regar."),
        ("{F} En el círculo, ¿qué rol anota las ideas y los acuerdos? Responde con «quien ___».", "quien registra", "La explicación asigna las notas a quien registra."),
        ("abc", "{F} Quieres comprobar que entendiste a Pía. ¿Qué fórmula usas?", "¿Quieres decir que el vecino se arrepiente?", "Lo veo muy distinto a como tú lo dices", "En resumen, ya no queda nada que agregar", "La pregunta de aclaración verifica lo entendido."),
        ("abc", "{F} Pía dice: «El vecino quiere quedarse con las habas». ¿Qué discrepancia está bien hecha?", "Lo veo distinto, porque pide regar y no cosechar", "Eso no tiene sentido y mejor no sigas hablando", "Lo veo distinto, aunque no sé decir por qué", "Anuncia el desacuerdo y da una razón del texto."),
        ("abc", "{F} Dos personas hablan a la vez. ¿Qué hace quien modera?", "Ordena los turnos y da la palabra a una primero", "Escoge cuál opinión es la correcta del cuento", "Da por terminada la actividad de inmediato", "Su función es cuidar el orden del diálogo."),
        ("abc", "{F} ¿Qué relación intertextual es pertinente?", "La parábola del sembrador, donde importa en qué suelo cae la semilla", "El manual de riego, donde se indica la presión de cada manguera", "El horario de recolección de escombros que publica la municipalidad", "Comparte el motivo de sembrar en terreno difícil."),
        ("abc", "{F} ¿Qué cierre recoge dos posturas?", "En resumen, unos ven arrepentimiento y otros interés; ambos notan el cambio", "En resumen, mi idea fue la mejor y las demás no se deben anotar ahora", "En resumen, se habló de habas y después terminó la hora del círculo", "Sintetiza las diferencias y el punto en común."),
        ("=", "{F} Si 5 integrantes tienen 3 minutos cada uno, ¿cuántos minutos suman sus turnos?", "5*3", "Cinco turnos de tres minutos se multiplican.", " minutos"),
    ],
    ctx=("abc", "En la junta de vecinos se conversa sobre un cuento y una persona no ha podido hablar. ¿Qué dice quien modera?", "Todavía no te escuchamos; ¿quieres agregar algo?", "Tienes que hablar ahora mismo aunque no quieras", "Como no hablaste, tu opinión ya no se anota", "Invita sin obligar y abre un espacio respetuoso."),
    sc=[("¿Cómo se llama un elemento concreto que representa una idea más amplia?", "símbolo", "Su sentido va más allá del objeto mismo."),
        ("ab", "«Además de lo que dijiste...» sirve para...", "sumar a un aporte", "oponerse a un aporte", "La fórmula reconoce y agrega información."),
        ("abc", "¿Qué rol vuelve al texto para apoyar las ideas?", "Quien busca evidencias", "Quien da los turnos", "Quien llega al final", "Su tarea es localizar las partes que sirven.")],
    op=("{F} Escribe y di en voz alta cuatro intervenciones sobre el cuento: abrir, sumar, discrepar y cerrar.", "Me llamó la atención la manguera. Además, él pide permiso. Lo veo distinto: no manda, pregunta. En resumen, hay un acercamiento.",
        ["Usa las cuatro fórmulas", "Apoya en el cuento", "Trata con respeto"], "Cuatro intervenciones anotadas", "Repetir la misma idea cuatro veces", "Que cada intervención cumpla su propósito."),
    reinforce="Asocia cada fórmula con su propósito en una lista.",
    extend="Propón un símbolo distinto del cuento y defiéndelo.",
)

# ============================================================ clase 5
F = ("Cuento (original), «Visita»: «En la residencia, doña Olga pide cada domingo que le cierren la ventana porque va a llover. Nunca llueve. Su nieto la cierra, se sienta y espera con ella. "
     "El último domingo cayó un aguacero. Ella miró el vidrio mojado y le dijo: viste, y le soltó la mano para aplaudir.»")
build(
    O, 5, F,
    use="Hoy aplico: preparo una ficha para un círculo en mi comunidad y relaciono el cuento con experiencias y otras obras.",
    prior=["Conozco roles y fórmulas.", "Reconozco temas y símbolos.", "He acompañado o visto acompañar a alguien."],
    explain=[
        "Para llevar un círculo fuera de la sala, prepara una ficha corta: el texto, una interpretación tuya, dos evidencias y dos preguntas abiertas.",
        "Un cuento puede tocar experiencias sensibles, como la vejez o la memoria. Conversa sobre los personajes. Nadie está obligado a contar su vida, y si alguien comparte algo, se escucha sin juzgar.",
        "El efecto estético de un cuento breve suele jugarse en el final: una frase o un gesto cambian la manera de leer todo lo anterior. Pregunta al grupo qué sintió en ese punto y qué palabras lo provocaron.",
    ],
    vocab=[("ficha de círculo", "hoja con la interpretación, las evidencias y las preguntas"), ("empatía", "intento de comprender lo que otra persona vive"), ("desenlace", "parte final donde se resuelve o gira la historia")],
    worked=[
        ("Armar una ficha", "Relato (inventado): «Cada noche dejaba pan en la ventana».", ["Interpretación: cuida a alguien que no ve.", "Evidencias: la repetición y el pan. Preguntas: ¿para quién?, ¿qué pasaría si dejara de hacerlo?"], "Ficha con idea, evidencias y preguntas"),
        ("Cuidar la conversación", "Alguien cuenta algo personal a raíz del cuento (caso de ejemplo).", ["No se le piden más detalles.", "Se agradece y se vuelve al texto cuando la persona termina."], "Escuchar sin presionar ni juzgar"),
    ],
    mistakes=[("Convertir el círculo en consejos médicos sobre un personaje.", "Se deja el texto y se opina de salud sin base.", "Vuelve a lo que el cuento muestra."),
              ("Preparar preguntas que ya traen la respuesta.", "Así el grupo solo puede asentir.", "Quita «¿verdad que...?» y pregunta por qué o cómo.")],
    T=[
        ("{F} ¿Qué día pide doña Olga que cierren la ventana?", "el domingo", "El texto dice que lo pide cada domingo."),
        ("abc", "{F} ¿Quién la cierra y espera con ella?", "Su nieto", "Una enfermera", "Su hija", "El cuento nombra al nieto como acompañante."),
        ("abc", "{F} ¿Qué ocurre el último domingo?", "Cae un aguacero", "Se rompe el vidrio", "El nieto no llega", "La penúltima parte narra la lluvia."),
        ("abc", "{F} ¿Qué muestra que el nieto cierre la ventana aunque nunca llueva?", "Acompaña a su abuela sin discutirle lo que ella espera", "Cree que de verdad lloverá siempre a esa misma hora", "Quiere terminar rápido la visita para irse a su casa", "Se sienta y espera con ella, sin corregirla."),
        ("abc", "{F} ¿Qué efecto estético produce el aguacero?", "Alegra y sorprende: por una vez la espera de Olga se cumple", "Asusta, porque la lluvia inunda toda la residencia", "Aburre, porque repite lo que pasó los otros domingos de visita", "El desenlace transforma la rutina en un triunfo compartido."),
        ("ab", "{F} ¿Qué sugiere «le soltó la mano para aplaudir»?", "Su alegría es tan grande que celebra como quien gana", "Está enojada y quiere que el nieto se vaya pronto", "Aplaudir es una celebración de lo que ella anunció."),
        ("{F} Escribe la palabra que dice Olga al mirar el vidrio mojado.", "viste", "Es la única palabra que el cuento le atribuye entonces."),
        ("abc", "{F} ¿Cuál es la mejor pregunta para la ficha?", "¿Qué le entrega el nieto a Olga cuando cierra la ventana?", "¿Verdad que el nieto es la persona más buena del cuento?", "¿Cuántas ventanas tiene la residencia de la historia?", "Es abierta, está ligada al texto y no impone respuesta."),
        ("abc", "{F} ¿Qué tema reúne la espera y la compañía?", "Cuidar es también creer un rato en el mundo del otro", "Predecir el tiempo exige instrumentos especiales", "Las residencias deben tener ventanas bien selladas", "Resume en una idea general lo que hacen los personajes."),
        ("abc", "{F} Alguien dice: «Ella está enferma y punto». ¿Cómo devolver la conversación al cuento?", "Quizá; el cuento destaca más cómo la acompaña su nieto", "Exacto, así que hablemos de remedios y tratamientos", "Eso está prohibido decirlo, así que sales del círculo", "Reconoce y reorienta hacia lo que el texto muestra."),
        ("abc", "{F} ¿Qué relación intertextual aporta algo?", "Con canciones donde la lluvia trae alivio tras una larga espera", "Con el pronóstico del tiempo que se publica para la semana", "Con el reglamento de visitas que cuelga en un hospital", "Comparten el motivo de la lluvia como cumplimiento."),
        ("abc", "{F} Una participante se emociona y cuenta algo propio. ¿Qué respuesta cuida?", "Gracias por contarlo; cuando quieras, seguimos", "Cuéntanos todos los detalles de lo que pasó", "Eso no está en el cuento, así que no importa", "Escucha sin presionar ni descartar su experiencia."),
        ("=", "{F} Si la ficha pide 2 evidencias y 2 preguntas, ¿cuántos elementos son además de la interpretación?", "2+2", "Dos evidencias y dos preguntas suman cuatro."),
    ],
    ctx=("abc", "Quieres hacer un círculo lector en tu sede con personas que leen a distinto ritmo. ¿Qué medida ayuda?", "Leer el cuento en voz alta antes de conversar", "Entregar el texto y empezar a hablar al instante", "Pedir que solo opinen quienes leen más rápido", "Oír el cuento permite que todas las personas participen."),
    sc=[("¿Cómo se llama la parte final donde la historia gira o se resuelve?", "desenlace", "Es el cierre de la acción narrada."),
        ("ab", "En un círculo, contar algo de la vida propia es...", "voluntario", "obligatorio", "Cada persona decide qué quiere compartir."),
        ("abc", "¿Qué trae una buena ficha de círculo?", "Idea, evidencias y preguntas", "Precio, fecha y firma", "Solo el resumen copiado", "Son los apoyos necesarios para conversar.")],
    op=("{F} Arma tu ficha de círculo (interpretación, dos evidencias, dos preguntas) y presenta la interpretación en voz alta.", "Interpreto que el nieto la cuida creyendo con ella. Evidencias: cierra la ventana y espera. Preguntas: ¿qué gana él?, ¿qué cambia con la lluvia?",
        ["Interpretación clara", "Dos evidencias del cuento", "Dos preguntas abiertas"], "Ficha completa", "Preguntas de sí o no", "Reescríbelas con «cómo» o «por qué»."),
    reinforce="Escribe tres frases amables para invitar a hablar a quien no lo ha hecho.",
    extend="Relaciona el cuento con otra historia sobre la espera y marca una diferencia.",
)

# ============================================================ clase 6
F = ("Cuento (original), «El apodo»: «En la faena le decían el Mudo. Tadeo no corregía a nadie. El día que se jubiló, el jefe leyó su nombre completo y varios miraron alrededor buscando al aludido. "
     "Él se puso de pie y habló veinte minutos.» "
     "Notas de un círculo (de ejemplo): Lia: «Trata de que lo callaron». Omar: «No, él eligió callar». Lia: «Mmm». Fin.")
build(
    O, 6, F,
    use="Hoy evalúo un círculo, mejoro una conversación que quedó a medias y reviso mi propia participación.",
    prior=["Preparo fichas y preguntas.", "Uso fórmulas para intervenir.", "Sé que una buena conversación puede cambiar una idea."],
    explain=[
        "Un círculo logra su propósito cuando las ideas avanzan: alguien agrega una evidencia, otro matiza, se descubre un detalle. Si solo se afirma y se niega, la conversación se estanca.",
        "Para evaluar, observa cuatro cosas: si hubo evidencias, si se escuchó y respondió, si participaron varias personas y si al final se puede decir qué se entendió mejor.",
        "No hace falta llegar a una sola respuesta. Se puede cerrar con acuerdos y desacuerdos claros. Después revisa tu parte: algo que hiciste bien, algo que te costó y una meta concreta.",
    ],
    vocab=[("síntesis", "resumen de las ideas principales de una conversación"), ("estancarse", "dejar de avanzar porque solo se repiten posturas"), ("autoevaluación", "revisión que una persona hace de su propio trabajo")],
    worked=[
        ("Destrabar una conversación", "Diálogo (inventado): «Es triste». «No, es alegre».", ["Pido evidencia a cada postura.", "Busco si ambas pueden tener parte de razón."], "«¿Qué parte les hace sentir eso a cada uno?»"),
        ("Cerrar con síntesis", "Posturas (inventadas): unos ven orgullo, otros miedo en un personaje.", ["Nombro las dos lecturas.", "Digo en qué coinciden."], "«Orgullo o miedo, todos vemos que le cuesta pedir ayuda»"),
    ],
    mistakes=[("Creer que el círculo falló porque no hubo acuerdo.", "Se piensa que debe ganar una sola lectura.", "Anota qué razones tiene cada lectura."),
              ("Evaluarse solo con «bien» o «mal».", "Ese juicio no indica qué hacer después.", "Nombra una conducta concreta.")],
    T=[
        ("{F} ¿Cómo le decían a Tadeo en la faena?", "el Mudo", "La primera oración entrega el apodo."),
        ("abc", "{F} ¿Cuándo lee el jefe su nombre completo?", "El día en que se jubiló", "El día en que llegó", "El día de un reclamo", "El cuento sitúa la lectura en su jubilación."),
        ("=", "{F} ¿Cuántos minutos habló Tadeo?", "20", "El texto dice que habló veinte minutos."),
        ("abc", "{F} ¿Por qué varios miraron alrededor al oír el nombre?", "Porque lo conocían por el apodo y no por su nombre", "Porque había otro trabajador jubilándose ese día", "Porque el jefe pronunció mal todas las palabras", "El nombre les resultó extraño al lado del apodo."),
        ("abc", "{F} ¿Qué evidencia apoya a Lia y a Omar a la vez?", "Tadeo no corregía: pudo ser por imposición o por decisión", "El jefe leyó el nombre en voz alta delante de todos", "La faena tenía muchos trabajadores de distinta edad y oficio", "El hecho admite las dos lecturas sobre su silencio."),
        ("ab", "{F} ¿Qué muestran los veinte minutos finales?", "Que tenía mucho que decir y no era incapaz de hablar", "Que no sabía hablar y por eso se demoró tanto en terminar", "Contradicen lo que el apodo daba a entender."),
        ("abc", "{F} ¿Qué falló en las notas del círculo?", "No pidieron ni dieron evidencias y la charla se detuvo", "Hablaron demasiado de los detalles del cuento leído", "Participaron tantas personas que no hubo turnos", "Solo hay una afirmación, una negación y un silencio."),
        ("abc", "{F} ¿Qué pregunta destraba esas notas?", "¿Qué parte del cuento le hace pensar eso a cada uno?", "¿Quién de los dos tiene definitivamente la razón?", "¿Pasamos mejor a comentar otro cuento distinto?", "Pide razones y devuelve la mirada al texto."),
        ("abc", "{F} ¿Qué tema puede salir de la discusión?", "Un apodo puede esconder a la persona entera", "La jubilación exige varios trámites previos", "En las faenas se trabaja con mucho ruido", "Resume una idea sobre identidad presente en el relato."),
        ("abc", "{F} ¿Qué efecto produce el final?", "Sorpresa, porque obliga a releer el silencio anterior", "Calma, porque confirma lo que todos ya sabían de Tadeo", "Confusión, porque cambia de protagonista", "El discurso largo rompe la imagen construida."),
        ("abc", "{F} ¿Cuál síntesis es justa con ambas posturas?", "Lia ve un silencio impuesto, Omar uno elegido; el final muestra que tenía voz", "Lia tenía razón desde el principio y Omar terminó aceptando sin decir nada", "Se habló de un jubilado y de un jefe, y la reunión acabó sin mucho más", "Recoge las dos lecturas y un punto observable."),
        ("abc", "{F} ¿Qué autoevaluación orienta mejor?", "Di mi idea, pero no cité; la próxima vez leeré la frase", "Estuve más o menos, como suele pasar siempre en estas charlas", "Todo salió perfecto y no cambiaría nada", "Nombra un logro, una falta y una acción."),
        ("=", "{F} En un círculo de 8 personas intervinieron 5. ¿Cuántas faltaron por hablar?", "8-5", "Se restan quienes intervinieron del total."),
    ],
    ctx=("abc", "Tras una reunión de equipo donde solo hubo «sí» y «no», ¿qué propondrías para la próxima?", "Que cada postura venga con un ejemplo concreto", "Que decida siempre quien lleva más años en el equipo", "Que se prohíba cualquier desacuerdo", "Los ejemplos permiten que las ideas avancen."),
    sc=[("¿Cómo se llama el resumen de las ideas principales de una charla?", "síntesis", "Reúne lo central de lo conversado."),
        ("ab", "Un círculo sin acuerdo final...", "puede ser valioso si hubo razones", "siempre significa que fracasó", "Lo importante es que las ideas se desarrollen."),
        ("abc", "Una conversación se estanca cuando...", "solo se repiten posturas sin razones", "alguien trae una evidencia nueva", "se escucha antes de responder", "Sin argumentos nuevos no hay avance.")],
    op=("{F} Continúa las notas del círculo con tres intervenciones que hagan avanzar la charla y cierra con tu autoevaluación.", "¿Qué te hace pensarlo, Lia? Omar, ¿y si al comienzo no eligió? En resumen, el final muestra que tenía voz. Mi meta: citar.",
        ["Pide o da evidencia", "Sintetiza las posturas", "Fija una meta concreta"], "Diálogo continuado y meta", "Agregar solo opiniones", "Une cada intervención a una parte del cuento."),
    reinforce="Aplica las cuatro cosas que se observan a una conversación reciente.",
    extend="Compara a Tadeo con otro personaje de este módulo que casi no habla.",
)

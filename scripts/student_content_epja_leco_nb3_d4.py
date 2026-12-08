"""Lenguaje y Comunicación EPJA Nivel 3, módulo 4: OAD-16, planificar y participar en un debate sobre un conflicto literario. Todo en papel: guiones y textos inventados."""
from __future__ import annotations

from epja_leco_nb2_common import build

O = "EPJA-LECO-NB3-OAD-16"

F1 = "Conversación de ejemplo en un casino. OSCAR: En la obra que leímos, la hija hace mal en irse a trabajar lejos. VILMA: ¿Por qué? OSCAR: Porque sí. VILMA: Yo creo que hace bien: en su pueblo no había trabajo y manda dinero a su madre. OSCAR: No había pensado en eso. Pero su madre queda sola."
F2 = "Relato de ejemplo «El perro de la cuadra»: Un perro sin dueño duerme en la entrada de un pasaje. Doña Sofía le da comida. Don Mario reclama que ladra de noche y no lo deja dormir antes de su turno. Debate de ejemplo, tema: «Doña Sofía hace bien en alimentar al perro». Una persona dice: «Estoy a favor, porque sin comida el animal sufre»."
F3 = "Texto de ejemplo para sintetizar, de una obra inventada: «ELSA decide vender el taller de zapatos de su padre. Dice que ya casi no entran clientes y que las deudas crecen. Su hermano RENÉ se opone: asegura que el taller es el único recuerdo del padre y que, arreglando la vitrina y ofreciendo reparaciones, volverían los vecinos.»"
F4 = "Fragmento de debate de ejemplo, tema: «Elsa debe vender el taller». MODERADORA: Turno del equipo en contra. PAZ: Con reparaciones el taller puede recuperarse. NÉSTOR: (interrumpiendo) ¡Eso es una tontería! MODERADORA: Néstor, espere su turno. NÉSTOR: Perdón. Entiendo que Paz cree que hay clientes posibles; yo pregunto cómo pagarían las deudas mientras tanto."
F5 = "Situación de ejemplo: la junta de vecinos leyó una obra donde un hijo quiere internar a su padre en una residencia y la hija quiere cuidarlo en casa. Se organizará un debate con la afirmación «Es mejor que el padre vaya a una residencia». Hay un moderador, dos equipos y diez minutos por equipo, repartidos en apertura, réplica y cierre."
F6 = "Cierre de un debate de ejemplo. ALBA: Defendimos que el protagonista debió decir la verdad, porque su silencio culpó a otro. BRUNO: Sostuvimos que callar protegía a su familia. ALBA: Reconozco que su miedo era real. BRUNO: Y yo, que otro pagó por él. Quizá debió buscar apoyo y decirlo."

build(
    O, 1, F1,
    use="Hoy descubro que ya discuto ideas a diario y aprendo en qué se diferencia debatir de pelear.",
    prior=["He opinado en conversaciones de trabajo o familia.", "Sé escuchar una opinión distinta.", "Conozco conflictos de obras leídas."],
    explain=[
        "Debatir es discutir un tema con orden: cada parte defiende una postura con razones y escucha a la otra. No se trata de gritar más fuerte ni de humillar. Ya lo haces cuando conversas sobre un precio, un turno o una decisión familiar.",
        "Una opinión dice lo que piensas. Un argumento agrega la razón que la apoya. «Hace bien» es opinión; «hace bien porque no había trabajo en su pueblo» es argumento.",
        "Dialogar de forma constructiva incluye tres hábitos: esperar el turno, escuchar hasta el final y reconocer lo que la otra persona aporta. Cambiar o ajustar tu idea no es perder: es aprender de la conversación.",
    ],
    vocab=[("debate", "discusión ordenada con posturas y razones"), ("postura", "posición que se defiende"), ("argumento", "razón que apoya una opinión"), ("turno", "momento en que a cada quien le toca hablar")],
    worked=[
        ("De opinión a argumento", "Opinión: «La feria debe abrir los lunes».", ["Pregunto: ¿por qué?", "Respuesta: muchas personas descansan ese día."], "«La feria debe abrir los lunes porque muchas personas descansan ese día»"),
        ("Reconocer un aporte", "Otra persona dice: «Los lunes hay menos camiones de verdura».", ["Escucho el dato.", "Lo reconozco antes de responder."], "«Es cierto lo de los camiones; podríamos abrir solo en la tarde»"),
    ],
    mistakes=[("Responder «porque sí».", "No entrega ninguna razón que se pueda conversar.", "Agrega un hecho o una consecuencia."), ("Atacar a la persona.", "No discute la idea y rompe el diálogo.", "Responde a lo que dijo, no a quién es.")],
    T=[
        ("abc", "{F} ¿Sobre qué conversan?", "Sobre la decisión de una hija en una obra", "Sobre el menú del casino", "Sobre un aumento de sueldo", "Oscar menciona la obra que leyeron."),
        ("{F} ¿A quién manda dinero la hija?", "A su madre", "Vilma lo dice en su argumento."),
        ("abc", "{F} ¿Quién responde primero «Porque sí»?", "Oscar", "Vilma", "La madre", "Es su respuesta a la pregunta de Vilma."),
        ("abc", "{F} ¿Cuál es el argumento de Vilma?", "En el pueblo no había trabajo y ella ayuda a su madre", "La obra es muy larga", "Oscar no entiende", "Entrega razones que apoyan su postura."),
        ("ab", "{F} ¿«Porque sí» es un argumento?", "No: no entrega ninguna razón", "Sí: es la razón más fuerte", "No explica nada que se pueda revisar."),
        ("abc", "{F} ¿Qué muestra «No había pensado en eso»?", "Que Oscar escuchó y considera la razón", "Que abandona la conversación", "Que no oyó a Vilma", "Reconoce un aporte de la otra persona."),
        ("abc", "{F} ¿Qué nuevo argumento aporta Oscar al final?", "Que la madre queda sola", "Que el viaje es corto", "Que la hija no sabe trabajar", "Esta vez sí entrega una razón concreta."),
        ("abc", "¿Cuál de estas frases es un argumento?", "«Conviene el horario nuevo porque coincide con los buses»", "«El horario nuevo me carga»", "«Ojalá cambien el horario»", "Incluye una razón unida con «porque»."),
        ("abc", "Alguien dice: «Tú qué vas a saber». ¿Qué problema tiene?", "Ataca a la persona en vez de discutir la idea", "Es demasiado largo", "Usa demasiados datos", "Esa frase no responde a ningún argumento."),
        ("abc", "{F} ¿Qué respuesta de Vilma continúa el diálogo de forma constructiva?", "«Es verdad que queda sola; ¿quién podría acompañarla?»", "«Eso no importa nada»", "«Ya gané la discusión»", "Reconoce la preocupación y abre una búsqueda."),
        ("ab", "{F} ¿Es perder que Oscar ajuste su opinión?", "No: aprende al considerar otra razón", "Sí: en un debate nunca se cambia", "Dialogar permite revisar las propias ideas."),
        ("abc", "{F} ¿Cuál es el conflicto que da tema al debate?", "Trabajar lejos para ayudar frente a acompañar de cerca", "Comer en casa frente a comer fuera", "Leer frente a escribir", "Las dos razones muestran necesidades que chocan."),
        ("abc", "Convertido en afirmación debatible, ¿cuál sirve?", "«La hija hizo bien en irse a trabajar lejos»", "«¿Cómo se llama la hija?»", "«La obra tiene una madre»", "Admite posturas a favor y en contra."),
    ],
    ctx=("abc", "En un equipo de trabajo de ejemplo discuten quién cubrirá las fiestas. Una persona dice su razón y tú no estás de acuerdo. ¿Cómo respondes?", "«Entiendo lo de tu familia; yo propongo turnarnos porque todos tenemos una»", "«Siempre lo mismo contigo»", "«No voy a escuchar más»", "Reconoce su razón y agrega una propuesta argumentada."),
    sc=[("¿Qué diferencia opinión de argumento?", "El argumento agrega una razón", "Tener una razón a la vista permite conversar."), ("En un diálogo: ¿qué hábitos ayudan?", "Esperar turno, escuchar y reconocer aportes", "Son formas de cuidar a la persona interlocutora."), ("¿Qué es debatir?", "Discutir con orden defendiendo posturas con razones", "Debatir es distinto de pelear o gritar.")],
    op=("{F} Elige una postura y escribe dos oraciones: tu argumento y algo que reconoces de la otra postura.", "Creo que hace bien porque allá no había trabajo. Reconozco que su madre puede sentirse sola.", ["incluye una razón", "reconoce la otra postura", "usa un tono respetuoso"], ["dos oraciones en el cuaderno"], ["opinar sin razón", "descalificar"], "Pregunta: «¿Por qué lo piensas y qué tiene de cierto lo otro?»."),
    reinforce="Convierte tres opiniones sobre el barrio en argumentos agregando «porque».",
    extend="Escribe la continuación de la conversación donde ambos proponen una forma de acompañar a la madre.",
)

build(
    O, 2, F2,
    use="Hoy aprendo las partes de un debate y las palabras para participar en él.",
    prior=["Distingo opinión y argumento.", "Sé esperar el turno.", "Reconozco un conflicto en un relato."],
    explain=[
        "Un debate parte de una afirmación o tesis, por ejemplo: «Doña Sofía hace bien». Un equipo la apoya y otro la rechaza. Quien modera da la palabra, controla el tiempo y cuida el respeto.",
        "Cada equipo presenta argumentos, que se apoyan en evidencias: hechos del texto, datos o ejemplos. La réplica es la respuesta a un argumento del otro equipo. El cierre resume lo defendido.",
        "El interlocutor es la persona con quien dialogas. Considerarlo significa mirar su punto, usar palabras que entienda y no interrumpir. También puedes defender una postura que no es la tuya: eso entrena para entender a otros.",
    ],
    vocab=[("tesis", "afirmación que se defiende o rechaza"), ("moderador", "quien da la palabra y cuida el orden"), ("evidencia", "hecho o dato que apoya un argumento"), ("réplica", "respuesta a un argumento contrario")],
    worked=[
        ("Reconocer las partes", "«Tesis: conviene el huerto comunitario. Argumento: baja el gasto en verduras. Evidencia: en el ejemplo, cada familia cosecha acelgas.»", ["La tesis es la afirmación.", "El argumento es la razón.", "La evidencia es el hecho que la apoya."], "Tesis, argumento y evidencia cumplen funciones distintas"),
        ("Una réplica", "Se dijo: «El huerto no sirve porque nadie tiene tiempo».", ["Reconozco el problema.", "Respondo con una propuesta."], "«El tiempo es poco, pero con turnos semanales cada familia iría una vez al mes»"),
    ],
    mistakes=[("Confundir tesis con pregunta.", "La tesis es una afirmación que se puede apoyar o rechazar.", "Escríbela como oración afirmativa."), ("Pensar que el moderador da la razón a un equipo.", "Su tarea es ordenar, no tomar partido.", "Deja que los argumentos se evalúen.")],
    T=[
        ("abc", "{F} ¿Quién alimenta al perro?", "Doña Sofía", "Don Mario", "El moderador", "El relato lo dice en la segunda oración."),
        ("{F} ¿De qué reclama don Mario?", "De los ladridos de noche", "Dice que no lo dejan dormir antes del turno."),
        ("abc", "{F} ¿Cuál es la tesis del debate?", "Doña Sofía hace bien en alimentar al perro", "El perro duerme en la entrada", "Don Mario trabaja de noche", "Es la afirmación que se pone en discusión."),
        ("abc", "{F} «Sin comida el animal sufre» es…", "un argumento a favor", "la tesis contraria", "una intervención del moderador", "Da una razón para apoyar la tesis."),
        ("abc", "{F} ¿Qué argumento en contra sale del relato?", "Los ladridos afectan el descanso de un vecino", "El perro es de color café", "Sofía tiene una casa", "Se apoya en el reclamo de don Mario."),
        ("ab", "¿Qué hace quien modera?", "Da la palabra y controla el tiempo", "Decide la postura de cada equipo según su gusto", "Su función es cuidar el orden del diálogo."),
        ("abc", "¿Qué es una réplica?", "La respuesta a un argumento del otro equipo", "La presentación del moderador", "La lista de participantes", "Contesta lo que la otra parte planteó."),
        ("abc", "En un debate, ¿cuál es una evidencia tomada del relato?", "«Don Mario debe dormir antes de su turno»", "«Los perros son lindos»", "«Yo odio el ruido»", "Es un hecho que el relato entrega."),
        ("abc", "{F} ¿Qué réplica responde al argumento a favor sin burlarse?", "«No queremos que sufra; proponemos buscarle un hogar y no que ladre en el pasaje»", "«Qué argumento tan tonto»", "«Los perros no sienten nada»", "Reconoce la preocupación y ofrece otra salida."),
        ("abc", "Te toca el equipo en contra, pero piensas lo contrario. ¿Qué haces?", "Preparo las mejores razones de esa postura", "Me quedo callado todo el debate", "Hablo a favor igual", "Defender otra postura ayuda a comprenderla."),
        ("ab", "{F} ¿«El perro me cae bien» es una buena evidencia?", "No: es un gusto, no un hecho que apoye la razón", "Sí: todo sentimiento es un dato", "Una evidencia debe poder revisarse por otros."),
        ("abc", "{F} ¿Qué tesis alternativa permitiría buscar acuerdo?", "«El pasaje debe buscar juntos un cuidado responsable para el perro»", "«Don Mario nunca debe dormir»", "«No se puede hablar de animales»", "Incluye el bienestar del animal y el descanso."),
        ("abc", "{F} Considerar al interlocutor aquí significa…", "reconocer que don Mario necesita descansar al responderle", "hablar más rápido que él", "usar palabras difíciles para confundirlo", "Se toma en cuenta su situación y se le respeta."),
    ],
    ctx=("abc", "En una asamblea de ejemplo se discute poner un portón en el pasaje. Quien modera ve que dos hablan a la vez. ¿Qué dice?", "«Primero termina Ana y luego responde Julio»", "«Gana quien hable más fuerte»", "«Yo creo que Julio tiene toda la razón»", "Ordena los turnos sin tomar partido."),
    sc=[("En un debate: ¿qué es la tesis?", "La afirmación que se apoya o rechaza", "Todo el debate gira en torno a ella."), ("¿Qué apoya a un argumento?", "Una evidencia: hecho, dato o ejemplo", "Con ella el argumento se puede comprobar."), ("¿Qué función cumple el moderador?", "Dar la palabra, cuidar tiempo y respeto", "Su tarea es ordenar sin tomar partido.")],
    op=("{F} Escribe un argumento a favor y uno en contra de la tesis, cada uno con evidencia del relato.", "A favor: hace bien porque el perro no tiene dueño y necesita comer. En contra: no, porque los ladridos impiden que don Mario duerma antes de su turno.", ["dos posturas", "cada una con evidencia", "tono respetuoso"], ["dos oraciones argumentadas"], ["usar gustos como prueba", "olvidar una postura"], "Pregunta: «¿Qué hecho del relato lo apoya?»."),
    reinforce="Transforma tres preguntas de barrio en tesis afirmativas.",
    extend="Escribe lo que diría el moderador para abrir y para cerrar este debate.",
)

build(
    O, 3, F3,
    use="Hoy aprendo paso a paso a sintetizar un texto y ordenar la información para debatir.",
    prior=["Conozco tesis, argumento y evidencia.", "Sé leer un texto breve.", "Distingo dos posturas."],
    explain=[
        "Antes de debatir hay que preparar. Sintetizar es decir lo principal con tus palabras, en menos espacio. No es copiar frases sueltas ni agregar opiniones.",
        "Sigue estos pasos: leo todo; marco las ideas de cada personaje; descarto detalles; escribo la síntesis; y ordeno los argumentos en una tabla con dos columnas, a favor y en contra.",
        "Registrar también la fuente permite volver a ella: anota de qué texto sale cada idea. Si usas las palabras exactas, ponlas entre comillas. Si las cambias, mantén el sentido original. Así nadie podrá decir que pusiste en boca de un personaje algo que no dijo.",
    ],
    vocab=[("sintetizar", "decir lo principal en pocas palabras propias"), ("registrar", "anotar para poder usar después"), ("fuente", "de dónde sale la información"), ("parafrasear", "decir lo mismo con otras palabras")],
    worked=[
        ("Sintetizar", "«Rita no quiere cambiar de casa. Le gusta su patio, sus vecinos la ayudan y el consultorio queda cerca.»", ["Idea principal: no quiere mudarse.", "Razones: apoyo y cercanía.", "Junto todo en una oración."], "Rita prefiere quedarse por sus redes de apoyo y la cercanía de servicios"),
        ("Parafrasear", "Frase: «El dinero no alcanza para terminar el mes».", ["Cambio las palabras.", "Mantengo el sentido."], "Los ingresos son insuficientes para cubrir todo el mes"),
    ],
    mistakes=[("Agregar la propia opinión en la síntesis.", "La síntesis informa lo que dice el texto.", "Guarda tu opinión para el argumento."), ("Parafrasear cambiando el sentido.", "Se atribuye al personaje algo que no dijo.", "Compara tu frase con la original.")],
    T=[
        ("abc", "{F} ¿Qué decide Elsa?", "Vender el taller", "Ampliar el taller", "Cerrar la vitrina y viajar", "La primera oración del texto lo establece."),
        ("{F} ¿De qué es el taller?", "De zapatos", "Es el taller de zapatos del padre."),
        ("abc", "{F} ¿Qué razones da Elsa?", "Pocos clientes y deudas que crecen", "Falta de herramientas y de luz", "Un viaje y un premio", "Las dos aparecen en su propia explicación."),
        ("abc", "{F} ¿Qué propone René?", "Arreglar la vitrina y ofrecer reparaciones", "Vender solo la vitrina", "Pedir que cierre el barrio", "Son sus medidas para que vuelvan los vecinos."),
        ("abc", "{F} ¿Cuál es la mejor síntesis?", "Elsa quiere vender por las deudas; René, conservar y renovar el taller", "Elsa dice que casi no entran clientes", "Creo que René tiene toda la razón", "Reúne las dos posturas sin opinar."),
        ("ab", "{F} «Es el único recuerdo del padre» va en la columna…", "en contra de vender", "a favor de vender", "René lo usa para oponerse a la venta."),
        ("abc", "{F} ¿Cuál es una paráfrasis fiel de «las deudas crecen»?", "Cada vez deben más", "Ya pagaron todo", "Las deudas son iguales que siempre", "Mantiene la idea de que la deuda aumenta."),
        ("abc", "¿Qué se debe descartar en una síntesis?", "Los detalles que no cambian la idea principal", "La idea principal", "Las posturas enfrentadas", "La síntesis siempre conserva lo más esencial."),
        ("abc", "{F} ¿Cuál es el primer paso antes de marcar ideas?", "Leer el texto completo", "Escribir la conclusión", "Elegir al ganador", "Antes se necesita la visión total del texto."),
        ("abc", "Un registro dice: «René afirma que seguro ganarán mucho». ¿Qué falla?", "Exagera: él habla de que volverían los vecinos, no de ganar mucho", "Está demasiado corto", "Debió poner a Elsa", "Cambia el sentido de lo dicho."),
        ("ab", "Copias exactas las palabras de Elsa para usarlas en el debate. ¿Qué corresponde?", "Ponerlas entre comillas y anotar la fuente", "Presentarlas como ideas tuyas", "Así se distingue lo citado de lo propio."),
        ("abc", "{F} ¿Qué dato haría más fuerte la propuesta de René?", "Una lista de ejemplo de vecinos que pedirían reparaciones", "El color preferido de René", "La edad de la vitrina", "Respondería con evidencia al problema de la falta de clientes."),
        ("abc", "{F} ¿Qué pregunta ayudaría a buscar un acuerdo?", "«¿Probamos reparaciones por un plazo y luego revisamos las cuentas?»", "«¿Quién quería más al padre?»", "«¿Por qué no te vas?»", "Combina las dos preocupaciones en un paso revisable."),
    ],
    ctx=("abc", "Debes explicar en la reunión del trabajo un instructivo de ejemplo de una página. ¿Qué haces antes?", "Marco lo principal y lo resumo con mis palabras", "Lo leo entero en voz alta sin ordenar", "Agrego mis quejas como si fueran del texto", "Sintetizar facilita informar a otros con fidelidad."),
    sc=[("Al preparar un debate: ¿qué es sintetizar?", "Decir lo principal con palabras propias y en menos espacio", "La síntesis informa sin incluir opinión propia."), ("¿Cuáles son los pasos de preparación?", "Leer, marcar, descartar, sintetizar y ordenar", "Los pasos dejan los argumentos listos para usar."), ("Al preparar un debate: ¿cuándo se usan comillas?", "Cuando se copian palabras exactas", "Separan la cita de lo propio.")],
    op=("{F} Escribe una síntesis de dos oraciones y una tabla con dos argumentos a favor y dos en contra de vender.", "Elsa quiere vender; René quiere conservar. A favor: pocos clientes; deudas. En contra: recuerdo del padre; reparaciones podrían atraer vecinos.", ["síntesis sin opinión", "dos argumentos por columna", "fidelidad al texto"], ["síntesis y tabla"], ["copiar todo", "inventar datos"], "Pregunta: «¿Dónde está en el texto cada argumento?»."),
    reinforce="Parafrasea dos frases del texto sin cambiar su sentido.",
    extend="Anota qué información faltaría averiguar para decidir sobre el taller y dónde la buscarías.",
)

build(
    O, 4, F4,
    use="Hoy practico con apoyo cómo respetar turnos, reformular y responder.",
    prior=["Preparo argumentos en una tabla.", "Conozco el rol del moderador.", "Sé parafrasear."],
    explain=[
        "Reformular es decir con tus palabras lo que entendiste del otro antes de responder: «Si entiendo bien, tú propones…». Así se evitan malentendidos y la otra persona se siente escuchada.",
        "Para replicar usa tres pasos: reformulo, concedo si algo es cierto y respondo con una razón o pregunta. Conceder es reconocer una parte válida sin abandonar toda tu postura.",
        "Algunas frases ayudan: «Entiendo que…», «Estoy de acuerdo en que…, pero…», «¿Podrías explicar cómo…?». Si alguien interrumpe o descalifica, quien modera recuerda las reglas con calma. Practicar estas frases antes ayuda a usarlas cuando la conversación se pone tensa.",
    ],
    vocab=[("reformular", "decir con otras palabras lo que el otro planteó"), ("conceder", "reconocer una parte válida del argumento ajeno"), ("interrumpir", "hablar cuando otra persona tiene el turno"), ("descalificar", "atacar para restar valor a alguien")],
    worked=[
        ("Reformular", "Otra persona dice: «No puedo ir el sábado, cuido a mi nieto».", ["Escucho el motivo.", "Lo digo con mis palabras."], "«Entiendo que el sábado estás a cargo de tu nieto»"),
        ("Replicar en tres pasos", "Argumento: «La venta es la única salida porque hay deudas».", ["Reformulo: dices que las deudas obligan a vender.", "Concedo: son un problema real.", "Respondo: ¿se pueden renegociar?"], "«Las deudas son reales, pero antes de vender conviene averiguar si se pueden renegociar»"),
    ],
    mistakes=[("Reformular exagerando lo que dijo el otro.", "Responde a algo que nadie sostuvo.", "Pregunta: «¿Te entendí bien?»."), ("Creer que conceder es rendirse.", "Se puede aceptar un punto y mantener la postura.", "Usa «es cierto que…, pero…».")],
    T=[
        ("abc", "{F} ¿Quién da la palabra?", "La moderadora", "Paz", "Néstor", "Es ella quien anuncia de quién es el turno."),
        ("{F} ¿Quién interrumpe?", "Néstor", "La acotación dice que habla interrumpiendo."),
        ("abc", "{F} ¿Qué sostiene Paz?", "Que con reparaciones el taller puede recuperarse", "Que hay que vender ya", "Que no hay deudas", "Lo plantea en su única intervención del fragmento."),
        ("abc", "{F} ¿Qué falta comete Néstor primero?", "Interrumpe y descalifica", "Habla muy bajo", "Pide perdón antes de hablar", "Corta el turno y llama tontería a la idea."),
        ("abc", "{F} ¿Qué parte de su segunda intervención reformula?", "«Entiendo que Paz cree que hay clientes posibles»", "«Perdón»", "«Eso es una tontería»", "Dice con sus palabras la idea de ella."),
        ("ab", "{F} ¿Qué efecto tiene su pregunta sobre las deudas?", "Pide resolver un problema concreto de la propuesta", "Insulta otra vez a Paz", "Es una duda sobre el argumento, hecha con respeto."),
        ("abc", "{F} ¿Cómo actúa la moderadora ante la interrupción?", "Pide que espere su turno", "Lo expulsa a gritos", "Le da la razón", "Le recuerda la regla del turno con calma."),
        ("abc", "¿Qué frase concede sin rendirse?", "«Es cierto que faltan clientes, pero se puede probar algo nuevo»", "«Tienes razón en todo, me callo»", "«Nada de lo tuyo vale»", "Acepta un punto y mantiene la postura."),
        ("abc", "Alguien dice: «Me preocupa el ruido de la obra». ¿Cuál reformulación es fiel?", "«Te inquieta que los trabajos hagan mucho ruido»", "«Quieres que se prohíba toda construcción»", "«No te importa el barrio»", "Conserva la idea original sin exagerar nada."),
        ("abc", "{F} ¿Qué respuesta de Paz sería la mejor?", "«Es una buena pregunta: proponemos un plan de pagos mientras llegan clientes»", "«No contesto a quien me interrumpió»", "«Las deudas no existen»", "Responde la objeción con una propuesta."),
        ("ab", "{F} ¿Cambió la calidad de la participación de Néstor?", "Sí: pasó de descalificar a reformular y preguntar", "No: repite el insulto", "Se nota al comparar sus dos intervenciones."),
        ("abc", "{F} ¿Qué acuerdo parcial podría nacer?", "Antes de decidir, revisar juntos cuánto se debe", "Vender y no vender al mismo tiempo", "No volver a conversar", "Las dos posturas necesitan conocer esa información."),
        ("abc", "{F} Si Paz hubiera respondido con otro insulto, ¿qué pasaría?", "El tema se perdería y la discusión sería personal", "Se resolverían las deudas", "Habría más argumentos", "La descalificación desvía la atención del conflicto."),
    ],
    ctx=("abc", "En una junta de vecinos de ejemplo alguien dice que tu propuesta de hacer una feria «no sirve». ¿Qué contestas?", "«¿Qué parte te preocupa? Quiero entender antes de responder»", "«Usted nunca ayuda»", "«Entonces no hago nada»", "Pide precisar la objeción y mantiene el respeto."),
    sc=[("En un debate: ¿qué es reformular?", "Decir con tus palabras lo que entendiste del otro", "Sirve para evitar malentendidos al responder."), ("¿Cuáles son los pasos de la réplica?", "Reformular, conceder y responder", "Esos pasos ordenan la respuesta antes de decirla."), ("¿Qué es conceder?", "Reconocer una parte válida del argumento ajeno", "No obliga a abandonar la postura.")],
    op=("{F} Escribe la réplica de Paz en tres pasos. Si puedes, ensáyala en voz alta con otra persona.", "Entiendo que te preocupan las deudas. Es cierto que no pueden esperar. Por eso propongo pedir un plan de pago y ofrecer reparaciones desde este mes.", ["reformula con fidelidad", "concede un punto", "responde con razón o propuesta"], ["una réplica de tres oraciones"], ["saltar a atacar", "exagerar al otro"], "Pregunta: «¿Néstor reconocería su idea en tu reformulación?»."),
    reinforce="Reformula tres frases de queja del trabajo sin agregar juicios.",
    extend="Escribe un turno completo de dos equipos con moderador, incluyendo una falta y cómo se corrige.",
)

build(
    O, 5, F5,
    use="Hoy aplico lo aprendido y planifico un debate completo sobre un conflicto de una obra.",
    prior=["Sintetizo y ordeno argumentos.", "Reformulo y replico.", "Conozco las partes del debate."],
    explain=[
        "Planificar un debate es decidir antes quién hace qué: tema, afirmación, equipos, moderador, tiempos y reglas. Cada equipo prepara apertura, argumentos con evidencias, posibles réplicas y cierre.",
        "Conviene adelantarse a la otra postura: ¿qué dirán y cómo responderemos? Eso hace más sólido el argumento y evita sorpresas.",
        "Este tema toca el cuidado de personas mayores, que muchas familias viven de distinta manera. Se debate sobre los personajes de la obra, sin exigir historias personales. No hay una única respuesta correcta; importa la calidad de las razones. Un buen plan deja espacio para que todas las personas participen. Conviene revisar también los estereotipos: un personaje estereotipado reduce a alguien a un solo rasgo, y eso no sirve como evidencia.",
    ],
    vocab=[("apertura", "presentación inicial de la postura"), ("cierre", "resumen final de lo defendido"), ("objeción", "razón en contra de un argumento"), ("regla", "acuerdo sobre cómo participar")],
    worked=[
        ("Repartir el tiempo", "Cada equipo tiene 8 minutos: apertura 3, réplica 3 y el resto para cerrar.", ["Sumo apertura y réplica: 3 + 3 = 6.", "Resto de 8: 8 − 6 = 2."], "El cierre dura 2 minutos"),
        ("Anticipar una objeción", "Argumento: «Cuidar en casa mantiene sus costumbres».", ["Objeción posible: la hija trabaja todo el día.", "Respuesta: se necesitan turnos o apoyo."], "El argumento mejora si propone quién cubre las horas"),
    ],
    mistakes=[("Preparar solo los argumentos propios.", "No habrá respuesta ante las objeciones.", "Anota lo que podría decir el otro equipo."), ("Convertir el debate en historias privadas.", "Puede incomodar y desvía del texto.", "Habla de los personajes y de ejemplos generales.")],
    T=[
        ("abc", "{F} ¿Cuál es la afirmación del debate?", "Es mejor que el padre vaya a una residencia", "La hija debe dejar de trabajar", "El padre escribió la obra", "Está entre comillas en la situación."),
        ("=", "{F} ¿Cuántos minutos suman los dos equipos?", "10 * 2", "Cada uno de los dos equipos dispone de diez minutos.", " minutos"),
        ("abc", "{F} ¿En qué tres partes se reparte el tiempo?", "Apertura, réplica y cierre", "Lectura, dictado y copia", "Saludo, colación y despedida", "El texto de la situación las nombra."),
        ("=", "Un equipo usa 4 minutos en la apertura y 4 en la réplica de sus 10. ¿Cuánto queda para el cierre?", "10 - 4 - 4", "Se restan al total los minutos ya usados.", " minutos"),
        ("abc", "{F} ¿Cuál es un argumento a favor de la afirmación?", "En una residencia puede haber atención durante todo el día", "El padre tiene una silla", "La obra es muy conocida", "Da una razón relacionada con el cuidado."),
        ("abc", "{F} ¿Cuál es un argumento en contra?", "En casa el padre conserva sus costumbres y afectos", "La residencia tiene puertas", "El hijo se llama hijo", "Defiende el cuidado en casa con una razón."),
        ("abc", "{F} ¿Qué objeción debe prever el equipo que defiende la casa?", "Quién cuida cuando la hija está trabajando", "Qué color tiene la casa", "Cuántas páginas tiene la obra", "Es el punto débil más probable de esa postura."),
        ("abc", "{F} En otra escena, un personaje estereotipado repite: «Los hombres no saben cuidar». ¿Qué conviene que haga un equipo?", "No usarlo como evidencia y explicar que generaliza", "Presentarlo como un hecho comprobado", "Aplicarlo al hijo sin mirar lo que hace", "Un estereotipo atribuye un rasgo a todo un grupo y no prueba nada sobre este caso."),
        ("abc", "¿Cuál es una buena regla?", "Se responde a las ideas y no se ataca a las personas", "Habla quien primero levante la voz", "Se puede interrumpir si uno sabe más", "Esa regla protege el diálogo entre todos."),
        ("abc", "{F} Una participante no quiere contar nada de su familia. ¿Qué corresponde?", "Respetarlo: se debate sobre los personajes", "Exigirle un testimonio", "Excluirla del equipo", "El tema se trata desde la obra."),
        ("ab", "{F} ¿Existe una respuesta única correcta para la afirmación?", "No: depende de razones y condiciones que se discuten", "Sí: siempre es mejor la residencia", "Es un conflicto con necesidades legítimas en ambos lados."),
        ("abc", "{F} ¿Qué apertura es más clara?", "«Defendemos la residencia por dos razones: atención continua y descanso de la familia»", "«Bueno, no sé, varias cosas»", "«El otro equipo está equivocado en todo»", "Anuncia desde el inicio la postura y razones."),
        ("abc", "{F} ¿Qué propuesta de acuerdo podría surgir?", "Preguntar al padre qué quiere y evaluar apoyos antes de decidir", "Decidir sin consultarle", "Sortear el destino del padre", "Incluye su voz y las condiciones reales."),
    ],
    ctx=("abc", "Tu equipo tiene un integrante que habla poco. ¿Cómo lo incluyen en el plan?", "Le ofrecen una parte breve que pueda preparar, como el cierre", "Le piden que no abra la boca", "Hablan por él sin preguntarle", "Reparte la participación respetando su ritmo."),
    sc=[("¿Qué incluye el plan de un debate?", "Tema, afirmación, equipos, moderador, tiempos y reglas", "El plan define quién hace cada cosa."), ("¿Para qué anticipar objeciones?", "Para responderlas y fortalecer el argumento", "Anticiparlas evita sorpresas durante el debate."), ("¿Qué contiene el cierre?", "Un resumen de lo defendido", "Resume lo dicho sin agregar temas nuevos.")],
    op=("{F} Elige un equipo y escribe tu plan: apertura, dos argumentos, una objeción posible con respuesta y cierre.", "En contra de la residencia. Argumentos: costumbres; afecto. Objeción: la hija trabaja. Respuesta: turnos con el hermano y apoyo. Cierre: en casa, si hay cuidado suficiente.", ["tiene las cuatro partes", "prevé una objeción", "habla de los personajes"], ["un plan escrito"], ["olvidar la respuesta a la objeción", "atacar al otro equipo"], "Pregunta: «¿Qué te contestaría el otro equipo?»."),
    reinforce="Escribe tres reglas para el debate y explica en una línea para qué sirve cada una.",
    extend="Prepara también la apertura del equipo contrario y compara cuál argumento es más difícil de responder.",
)

build(
    O, 6, F6,
    use="Hoy reviso cómo participo: escuchar, sintetizar, buscar acuerdos y decidir qué mejorar.",
    prior=["Planifiqué argumentos.", "Practiqué la réplica.", "Conozco las reglas del debate."],
    explain=[
        "Un debate puede terminar sin que todos piensen igual. Buscar acuerdos es encontrar puntos que ambas partes aceptan y dejar claro en qué siguen difiriendo.",
        "Al final se sintetiza: qué defendió cada equipo, qué se concedió y qué quedó abierto. La síntesis debe ser justa, de modo que ambos equipos reconozcan sus ideas.",
        "Para evaluarte usa una pauta: di argumentos con evidencia, esperé mi turno, reformulé, escuché y busqué acuerdos. Marca lo logrado y elige un paso siguiente. Investigar puede hacerte cambiar una creencia, y eso también es un logro.",
    ],
    vocab=[("acuerdo", "punto que las partes aceptan"), ("desacuerdo", "punto en que siguen pensando distinto"), ("síntesis final", "resumen justo de lo debatido"), ("autoevaluación", "revisión del propio desempeño")],
    worked=[
        ("Hallar el acuerdo", "A: «La feria debe cerrar temprano por el ruido». B: «Debe cerrar tarde por quienes trabajan». Ambos dicen que quieren que la feria siga.", ["Difieren en el horario.", "Coinciden en que siga."], "Acuerdo: la feria sigue. Desacuerdo: a qué hora cierra"),
        ("Síntesis justa", "Mismo caso.", ["Nombro las dos razones.", "Digo el acuerdo y lo pendiente."], "«Se habló de ruido y de horarios laborales; todos quieren la feria y falta fijar la hora»"),
    ],
    mistakes=[("Declarar que hubo acuerdo total cuando no lo hubo.", "Oculta diferencias reales.", "Separa lo acordado de lo pendiente."), ("Evaluarse solo por haber «ganado».", "Importa cómo se argumentó y escuchó.", "Revisa cada punto de la pauta.")],
    T=[
        ("abc", "{F} ¿Qué defendió Alba?", "Que el protagonista debió decir la verdad", "Que debió mudarse", "Que no existía conflicto", "Ella lo resume al comenzar el cierre."),
        ("{F} ¿Quién sostuvo que callar protegía a la familia?", "Bruno", "Lo dice en su primera intervención."),
        ("abc", "{F} ¿Qué razón dio Alba?", "El silencio hizo que culparan a otro", "El protagonista habla mucho", "La obra dura poco", "Es la consecuencia que ella menciona."),
        ("abc", "{F} ¿Qué concede Alba?", "Que el miedo del protagonista era real", "Que callar estuvo perfecto", "Que no hubo culpado", "Reconoce una parte de la otra postura."),
        ("abc", "{F} ¿Qué concede Bruno?", "Que otra persona pagó por el silencio", "Que no había familia", "Que Alba no escuchó", "Admite el daño señalado por Alba."),
        ("ab", "{F} ¿Terminan exactamente igual que como empezaron?", "No: cada uno incorpora algo del otro", "Sí: repiten sin escuchar", "Los dos reconocen un punto de la otra postura."),
        ("abc", "{F} ¿Qué propuesta intermedia aparece?", "Buscar apoyo y decir la verdad", "Callar para siempre", "Culpar a la familia", "Atiende el miedo y la justicia."),
        ("abc", "{F} ¿Cuál es la mejor síntesis final?", "Reconocen miedo y daño, y plantean que debió pedir apoyo para decir la verdad", "Ganó Alba porque habló primero", "No dijeron nada importante", "Recoge ambas posturas y el punto de encuentro."),
        ("abc", "{F} La palabra «Quizá» en Bruno indica que…", "propone con apertura, sin darlo por cerrado", "está completamente seguro", "no quiere hablar", "Es una palabra que expresa solo posibilidad."),
        ("abc", "Al sintetizar, ¿qué garantiza que sea justa?", "Que cada equipo reconozca en ella sus ideas", "Que favorezca a quien resume", "Que omita los desacuerdos", "Respeta lo que cada parte sostuvo."),
        ("ab", "Después de investigar, descubres que un dato tuyo era falso. ¿Qué haces?", "Lo reconozco y corrijo mi argumento", "Lo repito para no perder", "Corregir con honestidad fortalece todo el debate."),
        ("abc", "En tu autoevaluación notas que interrumpiste dos veces. ¿Qué meta sirve?", "Anotar mi respuesta y esperar a que terminen", "Dejar de participar", "Hablar más fuerte", "Es una acción concreta que corrige la falta."),
        ("abc", "{F} ¿Qué pregunta dejaría abierto un diálogo útil?", "«¿Qué apoyo habría necesitado para atreverse?»", "«¿Aceptas que perdiste?»", "«¿Para qué seguir hablando?»", "Explora condiciones de la propuesta común."),
    ],
    ctx=("abc", "En una reunión de trabajo de ejemplo no logran acordar el día de aseo, pero sí que debe ser rotativo. ¿Cómo lo anotas en el acta?", "«Acuerdo: aseo rotativo. Pendiente: definir el día»", "«Acuerdo total sobre todo»", "«No se logró nada»", "Separa con precisión lo acordado de lo que falta."),
    sc=[("¿Qué es buscar acuerdos?", "Hallar puntos aceptados y precisar lo que sigue abierto", "No exige pensar igual en todo."), ("¿Qué incluye la síntesis final?", "Posturas, concesiones y pendientes", "La síntesis debe ser justa con ambos equipos."), ("¿Qué revisa la autoevaluación?", "Evidencia, turnos, reformulación, escucha y acuerdos", "La revisión permite fijar el siguiente paso.")],
    op=("{F} Escribe la síntesis final y evalúa tu participación: un logro y una meta.", "Alba y Bruno reconocen miedo y daño; proponen pedir apoyo y decir la verdad. Logro: di razones con evidencia. Meta: reformular antes de responder.", ["síntesis con ambas posturas", "un logro concreto", "una meta que se puede practicar"], ["síntesis y autoevaluación"], ["declarar un ganador", "meta vaga"], "Pregunta: «¿Qué harás distinto la próxima conversación?»."),
    reinforce="Anota un acuerdo y un desacuerdo posibles sobre el debate del taller de zapatos.",
    extend="Propón tres reglas de turnos para una asamblea de ejemplo y explica para qué sirve cada una.",
)

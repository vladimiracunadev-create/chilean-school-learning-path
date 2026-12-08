"""Lengua y Literatura EPJA Media Nivel 2, módulo 3: OAD-12, escribir un diálogo argumentativo asumiendo una postura elegida. Diálogos inventados."""
from __future__ import annotations

from epja_leli_nm2_c_common import build

O = "EPJA-LELI-NM2-OAD-12"

F1 = ("Dos conversaciones (inventadas) en una cocina de trabajo sobre rotar los turnos de fin de semana. "
      "Conversación A. Pato: «Rotar es una tontera». Mile: «La tontera eres tú». Pato: «Siempre lo mismo contigo». "
      "Conversación B. Pato: «No me convence rotar, porque ya organicé el cuidado de mi papá los sábados». Mile: «Entiendo. A mí me tocan casi todos los domingos. ¿Y si la rotación se avisa con un mes?». Pato: «Con aviso, podría arreglarme».")

F2 = ("Diálogo (inventado) entre dos hermanos sobre vender o arreglar la camioneta familiar: "
      "—Yo la vendería —dijo Nora—. Cada mes aparece una falla nueva. "
      "—Pero sin camioneta no puedo repartir —respondió Iván, serio—. Perdería mis clientes. "
      "—Entonces comparemos —propuso ella— cuánto cuesta arreglarla y cuánto arrendar un vehículo. "
      "—Eso sí me parece justo.")

F3 = ("Situación (inventada): en un condominio se discute permitir mascotas en la plaza interior. Postura de Elsa: permitirlas con correa y recogiendo los desechos. Postura de Bruno: no permitirlas, porque juegan niños pequeños. "
      "Datos de ejemplo: la plaza tiene dos sectores separados por jardineras; hoy no existe reglamento sobre mascotas.")

F4 = ("Tema (inventado) para escribir: ¿debe la sede vecinal cobrar una cuota por usar el salón? Notas a favor de cobrar: el aseo y la luz cuestan; hoy los pagan siempre las mismas tres personas. "
      "Notas en contra: hay familias que no pueden pagar; el salón se usa para velatorios y reuniones de apoyo. Personajes: Maribel (a favor) y Osvaldo (en contra).")

F5 = ("Borrador (inventado) para una obra de la junta de vecinos sobre instalar cámaras en el pasaje. "
      "CARMEN: Quiero cámaras. Han entrado a dos casas. "
      "LUIS: No quiero que graben quién entra a la mía. "
      "CARMEN: Quiero cámaras. "
      "LUIS: Eres una exagerada. "
      "CARMEN: Bueno. "
      "Notas: la cámara podría apuntar solo a la entrada del pasaje; las normas sobre grabaciones se deben consultar a la institución que corresponda.")

F6 = ("Diálogo final (inventado) de un estudiante sobre trabajar desde casa. "
      "—Prefiero el trabajo desde casa —dice Renata—, porque me ahorro dos horas de viaje. "
      "—Yo necesito la oficina —contesta Julio—. En mi casa no tengo un lugar tranquilo. "
      "—No lo había pensado. ¿Qué tal elegir según cada caso, con dos días comunes para coordinarnos? "
      "—Me sirve, si los días se fijan con anticipación.")

build(
    O, 1, F1,
    use="Hoy parto de conversaciones que conozco para distinguir una pelea de un diálogo en que se argumenta.",
    prior=["Converso desacuerdos en casa o en el trabajo.", "Escribo comentarios con postura.", "Reconozco la descalificación."],
    explain=[
        "Seguro has vivido discusiones que no llegan a nada y otras que terminan en un acuerdo. La diferencia suele estar en cómo se habla: si se dan razones, si se escucha y si se responde a lo que la otra persona dijo.",
        "Un diálogo argumentativo es un intercambio en que dos o más personas sostienen posturas, las fundamentan y responden entre sí. No exige terminar de acuerdo; exige razones y respeto.",
        "Al escribirlo, cada intervención es un turno. El nuevo turno debe recoger algo del anterior: aceptar, preguntar, matizar o refutar. Si cada personaje solo repite su idea, hay dos monólogos y no un diálogo.",
    ],
    vocab=[("diálogo argumentativo", "intercambio de posturas con razones"), ("turno", "intervención de un participante"), ("escuchar", "atender y recoger lo que el otro dice"), ("acuerdo", "punto que ambas partes aceptan")],
    worked=[
        ("Cambiar un ataque por una razón", "«Eres flojo» dicho sobre no lavar la loza.", ["Dejo de juzgar a la persona.", "Nombro el hecho y su efecto."], "Si la loza queda sucia, el siguiente turno no puede cocinar"),
        ("Recoger el turno anterior", "«No puedo el jueves por mi control médico».", ["Reconozco la razón.", "Ofrezco algo relacionado."], "Entiendo; ¿te acomoda el viernes?"),
    ],
    mistakes=[("Creer que dialogar es ganar la discusión.", "Se deja de escuchar y se repite lo propio.", "Busca entender la razón del otro antes de responder."),
              ("Escribir turnos que no se responden.", "El texto no avanza.", "Haz que cada turno retome algo del anterior.")],
    T=[
        ("abc", "{F} ¿Qué conversación es un diálogo argumentativo?", "La conversación B", "La conversación A", "Ninguna de las dos", "En B hay razones, escucha y una propuesta."),
        ("{F} ¿A quién cuida Pato los sábados?", "A su papá", "Es la razón que entrega en la conversación B."),
        ("abc", "{F} ¿Qué ocurre en la conversación A?", "Se atacan sin dar razones", "Comparan los costos de rotar", "Acuerdan un calendario", "Los turnos son insultos y reproches."),
        ("abc", "{F} ¿Qué palabra de Mile muestra que escuchó?", "«Entiendo»", "«Tontera»", "«Casi»", "Reconoce la razón antes de exponer la suya."),
        ("abc", "{F} ¿Qué razón da Mile?", "Le tocan casi todos los domingos", "Cuida a su papá los sábados", "No le gusta cocinar en el trabajo", "Es la experiencia que fundamenta su interés en rotar."),
        ("ab", "{F} ¿La conversación B termina con un cambio de posición?", "Sí, Pato acepta si hay aviso", "No, Pato repite lo mismo que al inicio", "La propuesta del aviso le permite considerar la rotación."),
        ("abc", "{F} ¿Qué turno podría reemplazar «La tontera eres tú»?", "«¿Qué te complica de rotar?»", "«No hables más de eso»", "«Siempre has sido así»", "La pregunta abre la puerta a conocer la razón."),
        ("{F} ¿Con cuánta anticipación propone Mile avisar la rotación?", "Un mes", "Pregunta si se podría avisar con un mes."),
        ("abc", "{F} ¿Qué efecto produce «Siempre lo mismo contigo»?", "Generaliza y cierra la conversación", "Aporta un dato sobre los turnos", "Propone una solución nueva", "Juzga a la persona y no deja camino para responder al tema."),
        ("abc", "{F} ¿Qué turno de Pato mantendría el diálogo si el aviso no le bastara?", "«El aviso ayuda, pero necesitaría poder cambiar un sábado al mes»", "«Ya te dije que no me conviene rotar, así que no insistas más con eso»", "«Tú nunca entiendes nada de lo que digo»", "Reconoce lo útil y precisa lo que falta."),
        ("ab", "¿Un diálogo argumentativo tiene que terminar en acuerdo?", "No, basta con razones y respuestas respetuosas", "Sí, porque sin acuerdo final no hubo diálogo", "Se puede discrepar al final habiendo argumentado bien."),
        ("abc", "{F} ¿Qué identidad construye Mile en B?", "La de una compañera que escucha y propone", "La de una jefa que ordena sin explicar", "La de alguien que se burla del otro", "Sus palabras reconocen, informan y ofrecen salida."),
        ("{F} ¿Cómo se llama cada intervención dentro de un diálogo?", "Turno", "Así se nombra cada participación de un hablante."),
    ],
    ctx=("abc", "Con tu familia discuten quién retira un medicamento de ejemplo. ¿Qué intervención hace avanzar el diálogo?", "«Yo salgo tarde el martes; ¿puedes ir tú y voy yo el viernes?»", "«Otra vez me toca a mí, en esta casa nadie se hace cargo de nada»", "«No quiero hablar de eso ahora ni nunca»", "Da una razón concreta y ofrece un reparto."),
    sc=[("En Lengua y Literatura: ¿qué es un diálogo argumentativo?", "Un intercambio de posturas con razones", "Los participantes fundamentan y se responden."),
        ("En Lengua y Literatura: ¿qué debe hacer un turno nuevo?", "Recoger algo del turno anterior", "Así las ideas avanzan en vez de repetirse."),
        ("En Lengua y Literatura: ¿insultar es argumentar?", "No", "El insulto no entrega ninguna razón sobre el tema.")],
    op=("{F} Reescribe la conversación A para que sea un diálogo argumentativo de al menos cuatro turnos.",
        "Pato: «Me cuesta rotar porque cuido a mi papá». Mile: «Lo entiendo, pero casi siempre me toca el domingo». Pato: «¿Y si avisan con tiempo?». Mile: «Con un mes de aviso me parece bien».",
        ["al menos cuatro turnos", "cada parte da una razón", "sin ataques personales"],
        ["diálogo reescrito"], ["repetir la misma frase", "terminar con un insulto"],
        "Lee tus turnos de a dos: ¿el segundo responde de verdad al primero?"),
    reinforce="Cambia tres ataques inventados por oraciones con hecho y razón.",
    extend="Escribe una versión en que no haya acuerdo, pero sí razones y respeto.",
)

build(
    O, 2, F2,
    use="Hoy aprendo cómo se escribe un diálogo (rayas y acotaciones) y qué nombres tienen las partes del argumento.",
    prior=["Reconozco turnos.", "Distingo postura y razón.", "Leo relatos con conversaciones."],
    explain=[
        "En un relato, cada intervención empieza con raya (—). El comentario de quien narra, como «dijo Nora», se llama inciso y va entre rayas, pegado al signo. En un guion teatral, en cambio, se escribe el nombre en mayúsculas, dos puntos y la intervención.",
        "La acotación indica gestos, tono o lugar: «serio», «mirando la hora». No es parte de lo que se dice. Ayuda a imaginar la postura y la relación entre los personajes.",
        "Para argumentar: una premisa es la razón de la que se parte; la conclusión es lo que se defiende; la réplica responde; el contraargumento opone una razón. «Cada mes falla (premisa), así que la vendería (conclusión)».",
    ],
    vocab=[("raya", "signo — que abre cada intervención en un relato"), ("acotación", "indicación de gesto, tono o lugar"), ("premisa", "razón de la que parte un argumento"), ("réplica", "respuesta a lo dicho por otro")],
    worked=[
        ("Puntuar una intervención", "Escribir que Ana dice: Llego a las ocho.", ["Abro con raya.", "Agrego el inciso precedido de raya."], "—Llego a las ocho —dijo Ana."),
        ("Separar premisa y conclusión", "«Llueve mucho; mejor suspendemos la feria».", ["La razón es la lluvia.", "Lo propuesto es suspender."], "Premisa: llueve mucho. Conclusión: conviene suspender la feria"),
    ],
    mistakes=[("Usar comillas y rayas a la vez en la misma intervención.", "Se duplican las marcas y confunde.", "En relato usa raya; en guion, nombre y dos puntos."),
              ("Meter la acotación dentro de lo que dice el personaje.", "Parece que el personaje lo pronuncia.", "Sepárala con rayas o paréntesis.")],
    T=[
        ("abc", "{F} ¿Cuál es la conclusión que Nora propone al inicio?", "Vender la camioneta", "Arrendar la camioneta a otros", "Pintar la camioneta", "Lo dice en su primera intervención."),
        ("{F} ¿Cómo se llama el hermano que reparte?", "Iván", "Responde que sin camioneta no puede repartir."),
        ("abc", "{F} ¿Cuál es la premisa de Nora?", "Cada mes aparece una falla nueva", "Seguir arreglándola cada mes", "Eso sí me parece justo", "Es la razón en que apoya la venta."),
        ("abc", "{F} ¿Qué palabra funciona como acotación sobre Iván?", "«serio»", "«repartir»", "«clientes»", "Describe la actitud que él tiene al responder."),
        ("abc", "{F} ¿Qué hace la segunda intervención?", "Replica con una razón en contra", "Acepta de inmediato la venta", "Cambia de tema", "Opone a la venta su necesidad de repartir."),
        ("ab", "{F} ¿Quién propone comparar costos?", "Nora", "Iván", "El inciso «propuso ella» sigue el turno de la hermana."),
        ("abc", "¿Cuál está bien puntuada como intervención en un relato?", "—No alcanzo a llegar —avisó Rubén.", "\"—No alcanzo a llegar\" avisó Rubén—.", "No alcanzo a llegar: —avisó— Rubén", "Abre con raya y el inciso queda precedido de otra raya."),
        ("abc", "¿Cómo se escribe lo anterior en un guion teatral?", "RUBÉN: No alcanzo a llegar.", "—Rubén dijo que no—.", "«Rubén» —no alcanzo—", "El guion usa el nombre, dos puntos y la frase."),
        ("{F} ¿Qué signo abre cada intervención del diálogo? Escribe su nombre.", "Raya", "La raya marca el cambio de hablante en el relato."),
        ("abc", "{F} ¿Por qué «Perdería mis clientes» refuerza la réplica?", "Muestra la consecuencia concreta de vender", "Describe con detalle cómo es la camioneta que usa", "Repite la premisa de Nora", "Agrega lo que está en juego para él."),
        ("abc", "{F} ¿Qué premisa nueva podría agregar Nora sin atacar a Iván?", "«El último arreglo costó más de lo que presupuestamos»", "«Lo que pasa es que nunca has sabido llevar las cuentas de tu reparto»", "«Porque yo soy la mayor y punto»", "Aporta un hecho relacionado con la decisión."),
        ("ab", "{F} ¿La propuesta de comparar demuestra que Nora abandonó su postura?", "No, busca datos para decidir entre ambos", "Sí, ahora quiere comprar otra camioneta", "Proponer comparar abre la decisión sin renunciar a su preocupación."),
        ("{F} ¿Cómo se llama la respuesta a lo que otro dijo?", "Réplica", "La réplica contesta la intervención anterior."),
    ],
    ctx=("abc", "Vas a transcribir como guion lo que acordaron en una reunión de ejemplo. ¿Qué formato usas?", "Nombre en mayúsculas, dos puntos y cada intervención en línea aparte", "Todo seguido en un solo párrafo, sin nombres, para que sea más breve", "Solo las acotaciones de gestos", "Así se sabe quién dijo cada cosa."),
    sc=[("En Lengua y Literatura: ¿para qué sirve una acotación?", "Para indicar gesto, tono o lugar", "Orienta cómo imaginar la escena sin ser parte del dicho."),
        ("En Lengua y Literatura: ¿qué es una premisa?", "La razón de la que se parte", "Sobre ella se apoya la conclusión."),
        ("En Lengua y Literatura: ¿con qué signo se abre un turno en un relato?", "Con raya", "La raya indica que habla un personaje.")],
    op=("{F} Continúa el diálogo con cuatro intervenciones nuevas, con rayas, una acotación y una premisa subrayada.",
        "—Pedí un presupuesto —dijo Iván, mostrando un papel—. Arreglar el motor sale menos que arrendar por un año. —¿Y si falla otra vez? —Fijemos un límite: si pasa de cierto gasto, la vendemos. —De acuerdo.",
        ["usa rayas correctamente", "incluye una acotación", "las intervenciones se responden con razones"],
        ["continuación escrita"], ["confundir quién habla", "terminar sin ninguna razón"],
        "Revisa que cada raya de apertura corresponda a un cambio de hablante."),
    reinforce="Transforma las dos primeras intervenciones a formato de guion.",
    extend="Escribe la misma discusión como mensajes de teléfono y comenta qué se pierde sin acotaciones.",
)

build(
    O, 3, F3,
    use="Hoy veo paso a paso cómo elegir una postura y construir con ella un diálogo escrito.",
    prior=["Escribo turnos con formato.", "Distingo premisa y conclusión.", "Concedo puntos a la otra parte."],
    explain=[
        "Paso uno: define la pregunta en discusión. Paso dos: elige una postura, aunque no sea la tuya en la vida real; escribir desde otra posición ayuda a comprenderla.",
        "Paso tres: haz una lista de razones para tu personaje y otra para quien discrepa. Paso cuatro: ordena los turnos: apertura, razón, respuesta, nueva razón, intento de acuerdo y cierre.",
        "Paso cinco: revisa que cada personaje tenga una voz coherente con su situación. Un administrador, una madre o un joven no argumentan igual. Su identidad discursiva se nota en sus ejemplos, su vocabulario y su trato.",
    ],
    vocab=[("pregunta en discusión", "asunto concreto que se decide"), ("apertura", "turno que plantea el tema"), ("cierre", "turno final con acuerdo o desacuerdo claro"), ("coherencia", "que las ideas no se contradigan")],
    worked=[
        ("Formular la pregunta", "Tema: la música en el taller.", ["Convierto el tema en una pregunta que admite posturas.", "Evito que ya traiga la respuesta."], "¿Se debe permitir música durante el trabajo en el taller?"),
        ("Listar razones de ambos", "Pregunta: ¿cambiar la hora de colación?", ["A favor: menos fila en el casino.", "En contra: algunos toman medicamentos a una hora fija."], "Una razón para cada personaje antes de escribir"),
    ],
    mistakes=[("Dar razones fuertes a un personaje y absurdas al otro.", "El diálogo queda arreglado de antemano.", "Escribe la mejor versión de ambas posturas."),
              ("Cambiar la postura de un personaje sin motivo.", "Pierde coherencia.", "Muestra qué razón lo hizo moverse.")],
    T=[
        ("abc", "{F} ¿Cuál es la pregunta en discusión?", "¿Se permiten mascotas en la plaza interior?", "¿Quién debe cortar las jardineras?", "¿Cuántos niños viven en el condominio?", "Es el asunto sobre el que discrepan Elsa y Bruno."),
        ("{F} ¿Quién defiende que se permitan con correa?", "Elsa", "La situación le asigna esa postura."),
        ("abc", "{F} ¿Cuál es la razón de Bruno?", "Juegan niños pequeños", "No existe reglamento", "Hay jardineras", "Fundamenta su rechazo en quienes usan la plaza."),
        ("abc", "{F} ¿Qué dato permite proponer un acuerdo?", "La plaza tiene dos sectores separados", "Hoy no existe un reglamento sobre mascotas", "Elsa usa la plaza", "Se podría destinar un sector a cada uso."),
        ("abc", "{F} ¿Qué turno es una buena apertura?", "ELSA: Quisiera conversar sobre las mascotas en la plaza; hoy no hay reglas.", "ELSA: Entonces quedamos en que las mascotas pueden entrar desde mañana, gracias.", "ELSA: Tú siempre te opones a todo.", "Plantea el tema y la situación sin atacar."),
        ("ab", "{F} ¿Qué turno de Bruno responde a Elsa?", "BRUNO: La correa ayuda, pero me preocupan los niños que corren.", "BRUNO: Antes de eso, quiero hablar del portón que sigue sin arreglo.", "Recoge la propuesta y presenta su razón."),
        ("abc", "{F} ¿Qué respuesta de Elsa considera la preocupación?", "ELSA: Podemos usar solo el sector sin juegos para las mascotas.", "ELSA: Los niños tienen que aprender a no acercarse a los perros ajenos.", "ELSA: Mi perro es lindo, eso basta.", "Ofrece una salida que atiende la razón de Bruno."),
        ("{F} ¿Existe hoy un reglamento sobre mascotas? Responde sí o no.", "No", "Los datos de ejemplo dicen que no existe."),
        ("abc", "{F} ¿Qué cierre es coherente tras la propuesta del sector separado?", "BRUNO: Si hay una división clara y se recogen desechos, acepto probarlo.", "BRUNO: En realidad los niños nunca me preocuparon, era el ruido de los perros.", "BRUNO: Mejor hablemos del estacionamiento.", "Muestra qué condiciones lo llevan a aceptar."),
        ("abc", "{F} ¿Qué voz es coherente con un Bruno padre de una niña pequeña?", "«Mi hija se asusta cuando un perro se acerca corriendo»", "«Como veterinario, recomiendo adoptar tres perros»", "«Me da igual quién juegue en la plaza»", "El ejemplo nace de su situación y apoya su postura."),
        ("abc", "{F} ¿Qué orden de turnos es lógico?", "Apertura, objeción, respuesta, propuesta, cierre", "Cierre, apertura, saludo, objeción, título", "Propuesta, despedida, apertura, insulto, razón", "Cada paso prepara lo que viene en el siguiente."),
        ("ab", "{F} Escribes por Bruno aunque tú apoyarías a Elsa. ¿Sirve?", "Sí, ayuda a comprender sus razones", "No, solo se puede escribir lo que uno piensa", "Asumir una postura elegida permite examinarla desde dentro."),
        ("{F} ¿Cómo se llama que las ideas de un personaje no se contradigan?", "Coherencia", "La coherencia mantiene sentido entre lo que dice."),
    ],
    ctx=("abc", "Te toca escribir un diálogo defendiendo el horario continuado, que tú no prefieres. ¿Qué haces?", "Buscar las razones más sólidas de esa postura y escribirlas con seriedad", "Escribir razones débiles a propósito, para que se note que esa postura pierde", "Cambiar el tema por uno que te guste", "La consigna pide asumir la postura elegida de manera honesta."),
    sc=[("En Lengua y Literatura: nombra el primer paso para escribir el diálogo.", "Definir la pregunta en discusión", "Sin pregunta clara los turnos se dispersan."),
        ("En Lengua y Literatura: ¿para qué listar razones de ambos?", "Para escribir un intercambio equilibrado", "Así ningún personaje queda sin fundamento."),
        ("En Lengua y Literatura: ¿en qué se nota la identidad de un personaje?", "En sus ejemplos, vocabulario y trato", "Las palabras muestran desde dónde habla.")],
    op=("{F} Elige a Elsa o a Bruno y escribe un diálogo de seis turnos en formato de guion, con una concesión.",
        "ELSA: Propongo permitir mascotas con correa. BRUNO: Me preocupan los niños. ELSA: Es una preocupación justa; usemos solo un sector. BRUNO: ¿Y los desechos? ELSA: Cada dueño los recoge. BRUNO: Probemos un mes.",
        ["seis turnos ordenados", "razones para ambos", "una concesión explícita"],
        ["diálogo en formato de guion"], ["un personaje sin razones", "cierre que no se relaciona"],
        "Cuenta las razones de cada personaje y equilibra."),
    reinforce="Escribe la lista de razones de ambos antes de volver al diálogo.",
    extend="Agrega una tercera persona (una vecina con perro guía) y cuida que su voz sea distinta.",
)

build(
    O, 4, F4,
    use="Hoy practico con apoyo réplicas, concesiones y preguntas para que el diálogo avance.",
    prior=["Planifico los turnos.", "Escribo en formato de guion.", "Asumo una postura."],
    explain=[
        "Hay varias formas de responder: conceder («tienes razón en que…»), preguntar («¿cómo lo harían quienes no pueden pagar?»), refutar («eso no ocurre, porque…») y proponer («y si…»). Alternarlas evita la repetición.",
        "Refutar es mostrar por qué una razón no basta o deja algo fuera. Se refuta la idea, no a la persona. Un conector ayuda: «aunque», «sin embargo», «en cambio», «por eso».",
        "También cuida la selección de palabras. «Cobrar», «aportar» y «sacar plata» nombran algo parecido con tonos distintos. Quien está a favor dirá «aporte»; quien se opone quizá diga «cobro».",
    ],
    vocab=[("refutar", "mostrar por qué una razón no basta"), ("conceder", "admitir que la otra parte tiene un punto"), ("selección léxica", "elección de palabras según el efecto"), ("propuesta", "idea para resolver el desacuerdo")],
    worked=[
        ("Conceder y responder", "«El bus es lento».", ["Admito lo cierto.", "Agrego lo que cambia la conclusión."], "Es verdad que demora, pero cuesta mucho menos que el taxi"),
        ("Elegir palabras", "Decir que alguien gasta poco.", ["«Tacaño» ofende.", "«Cuidadoso» valora."], "La palabra elegida muestra la postura"),
    ],
    mistakes=[("Responder siempre con «no, porque no».", "No hay razón nueva.", "Concede, pregunta o refuta con un dato."),
              ("Preguntar con burla.", "Cierra la conversación.", "Pregunta para obtener información real.")],
    T=[
        ("abc", "{F} ¿Cuál es una razón a favor de cobrar?", "El aseo y la luz cuestan", "Hay familias que no pueden pagar", "El salón se usa para velatorios", "Esa razón explica por qué se necesitan fondos."),
        ("{F} ¿Quién está en contra de la cuota?", "Osvaldo", "La ficha le asigna la postura contraria."),
        ("abc", "{F} ¿Cuántas personas pagan hoy siempre los gastos?", "Tres", "Dos", "Todas las familias", "Las notas a favor mencionan a las mismas tres personas."),
        ("abc", "{F} ¿Qué turno de Maribel concede y responde?", "«Es cierto que no todos pueden pagar; por eso el aporte podría ser voluntario en velatorios»", "«El que no pone su cuota no usa el salón, sea para lo que sea, y no hay más que hablar»", "«La luz cuesta, la luz cuesta, la luz cuesta»", "Admite la objeción y ajusta su propuesta."),
        ("abc", "{F} ¿Qué turno de Osvaldo es una pregunta útil?", "«¿Cuánto se gasta al mes y quién llevaría las cuentas?»", "«¿Acaso quieres quedarte con la plata del salón de la sede?»", "«¿Por qué eres tan insistente?»", "Pide información para evaluar, sin burlarse."),
        ("ab", "{F} ¿Qué palabra usaría quien quiere presentar la cuota de forma positiva?", "«Aporte»", "«Peaje»", "«Aporte» sugiere colaboración, mientras «peaje» sugiere una traba."),
        ("abc", "{F} ¿Cuál es una refutación a «no se debe cobrar nada»?", "«Si no entra dinero, la sede puede quedarse sin luz para todos»", "«Dices eso porque nunca has querido poner un peso para la sede»", "«No cobrar es una frase de tres palabras»", "Muestra la consecuencia que la razón no considera."),
        ("{F} Las notas en contra mencionan dos usos solidarios del salón. Nombra uno.", "Velatorios", "También sirve «reuniones de apoyo»: ambos usos figuran en la ficha."),
        ("abc", "{F} ¿Qué propuesta recoge ambas posturas?", "Aporte para uso particular y gratuidad para velatorios y apoyo", "Una cuota igual para todo uso, también velatorios y reuniones", "Cerrar el salón hasta nuevo aviso", "Cubre gastos y protege los usos solidarios."),
        ("abc", "{F} Maribel dice: «Pagan siempre los mismos». ¿Qué réplica avanza?", "«No lo sabía; repartirlo es justo, pero veamos qué pasa con quienes no pueden»", "«Ese es problema de esas tres personas, que siempre quisieron hacerse cargo de la sede»", "«Tú también pagas poco en tu casa»", "Reconoce el dato y mantiene su preocupación."),
        ("abc", "{F} ¿Qué conector sirve para introducir una refutación?", "«Sin embargo»", "«Además»", "«Es decir»", "Marca que lo que sigue se opone a lo anterior."),
        ("ab", "{F} ¿Osvaldo debe terminar aceptando la cuota?", "No necesariamente: basta que el cierre sea coherente con lo discutido", "Sí, porque todo diálogo bien escrito termina convenciendo a la otra parte", "El final puede dejar acuerdos parciales o dudas claras."),
        ("{F} ¿Cómo se llama admitir que la otra parte tiene un punto?", "Conceder", "Quien concede reconoce algo antes de responder."),
    ],
    ctx=("abc", "En el trabajo proponen un fondo común para la colación. ¿Qué intervención argumenta bien?", "«Sirve para cumpleaños; aunque pediría que sea voluntario»", "«Qué ganas de complicarse la vida con fondos y cuentas en la pega»", "«Pongan lo que quieran, no me importa»", "Entrega una ventaja y una condición razonada."),
    sc=[("En Lengua y Literatura: nombra dos formas de responder.", "Conceder y refutar", "También se puede preguntar o proponer."),
        ("En Lengua y Literatura: ¿a qué se dirige una refutación?", "A la razón, no a la persona", "Atacar a la persona no debilita su argumento."),
        ("En Lengua y Literatura: ¿qué es la selección léxica?", "La elección de palabras según su efecto", "Cada palabra puede mostrar una postura distinta.")],
    op=("{F} Escribe ocho turnos entre Maribel y Osvaldo que incluyan una concesión, una pregunta, una refutación y una propuesta, marcadas al margen.",
        "MARIBEL: Propongo un aporte. OSVALDO: ¿Cuánto cuesta la luz? (pregunta) ... MARIBEL: Es cierto que no todos pueden (concesión) ... OSVALDO: Sin embargo, un cobro fijo excluye (refutación) ... MARIBEL: Gratis para velatorios (propuesta).",
        ["incluye las cuatro formas de respuesta", "usa conectores con sentido", "sin ataques personales"],
        ["diálogo anotado"], ["repetir la misma razón", "olvidar las marcas"],
        "Marca cada forma de respuesta y verifica que no falte ninguna."),
    reinforce="Escribe una concesión, una pregunta y una refutación para la frase «el horario nuevo es mejor».",
    extend="Reescribe dos turnos cambiando las palabras para que suenen a favor y luego en contra.",
)

build(
    O, 5, F5,
    use="Hoy aplico lo aprendido para mejorar el diálogo de una obra comunitaria sobre un tema sensible.",
    prior=["Replico y concedo.", "Cuido la coherencia.", "Uso formato de guion."],
    explain=[
        "Un diálogo se estanca cuando un personaje repite, insulta o cede sin motivo. «Bueno» no muestra qué lo convenció. Para que haya recorrido, cada cambio de posición necesita una razón visible.",
        "Los temas sensibles, como la seguridad y la privacidad, tienen dos preocupaciones legítimas. Un buen texto las muestra con seriedad y no decide por la audiencia cuál es la única sensata.",
        "Si el diálogo toca normas, no inventes reglas. Un personaje puede decir «consultemos según la norma vigente». Eso es argumentar con responsabilidad: reconocer lo que no se sabe y proponer averiguarlo.",
    ],
    vocab=[("estancamiento", "cuando el diálogo no avanza"), ("privacidad", "derecho a reservar aspectos de la propia vida"), ("recorrido", "cambio de las ideas a lo largo del texto"), ("responsabilidad", "hacerse cargo de lo que se afirma")],
    worked=[
        ("Desatascar un turno", "A: «Quiero cambiar». B: «No». A: «Quiero cambiar».", ["A repite sin responder.", "Hago que pregunte la razón."], "A: ¿Qué te preocupa del cambio?"),
        ("Justificar un cambio de idea", "Un personaje acepta usar una lista de turnos.", ["Debe decir qué lo convenció.", "Uso un porqué."], "Acepto, porque con la lista todos sabemos cuándo nos toca"),
    ],
    mistakes=[("Cerrar con «bueno» sin explicar.", "No se entiende por qué cambió.", "Agrega la razón o condición del acuerdo."),
              ("Inventar una norma para ganar la discusión.", "Engaña a quien lee.", "Haz que el personaje proponga consultar.")],
    T=[
        ("abc", "{F} ¿Cuál es la razón de Carmen?", "Han entrado a dos casas", "Las cámaras son baratas", "Luis tiene un auto nuevo", "Apoya su pedido en esos hechos del relato."),
        ("{F} ¿Qué preocupa a Luis: la privacidad o el precio?", "La privacidad", "No quiere que graben quién entra a su casa."),
        ("abc", "{F} ¿Dónde se estanca el borrador?", "Cuando Carmen repite «Quiero cámaras»", "Cuando Carmen cuenta lo ocurrido", "Cuando Luis dice qué le preocupa", "La repetición no responde a la objeción."),
        ("abc", "{F} ¿Qué turno descalifica?", "«Eres una exagerada»", "«Quiero cámaras»", "«No quiero que graben»", "Juzga a Carmen en vez de responder."),
        ("abc", "{F} ¿Qué turno de Carmen reemplaza la repetición?", "«Entiendo que no quieras ser grabado. ¿Y si apunta solo a la entrada del pasaje?»", "«Quiero cámaras porque sí, y si no te gusta puedes dejar de mirar hacia el pasaje»", "«A ti no te importa nada la seguridad»", "Responde a la privacidad con una propuesta de las notas."),
        ("abc", "{F} ¿Qué turno de Luis reemplaza el insulto?", "«Entiendo el susto; me preocupa quién vería las grabaciones»", "«Siempre andas inventando peligros para salirte con la tuya»", "«No voy a conversar contigo»", "Reconoce a la otra parte y precisa su inquietud."),
        ("ab", "{F} ¿Qué problema tiene el «Bueno» final?", "No explica qué se acepta ni por qué", "Es una palabra demasiado larga", "El cierre queda vacío y no muestra recorrido alguno."),
        ("{F} ¿Cuántas casas sufrieron ingresos?", "Dos", "Carmen señala que entraron a dos casas."),
        ("abc", "{F} ¿Qué pregunta aporta responsabilidad al diálogo?", "«¿Qué exige la norma vigente para guardar imágenes? Consultemos»", "«¿Verdad que la ley permite grabar todo lo que pase en la calle?»", "«¿Quién va a leer normas tan aburridas?»", "Reconoce que hay reglas y propone averiguarlas."),
        ("abc", "{F} ¿Qué cierre muestra recorrido?", "«Apoyo probarlo si apunta a la entrada y acordamos quién accede, tras consultar»", "«Está bien, pongan las cámaras que quieran, ya me cansé de discutir este asunto»", "«Ni una palabra más sobre el tema»", "Indica las condiciones que cambiaron su postura."),
        ("abc", "{F} ¿Qué efecto tendría que solo Carmen tuviera buenas razones?", "La obra decidiría por la audiencia y trataría la privacidad como capricho", "La obra sería más equilibrada, porque el público entendería enseguida quién tiene la razón", "Luis sería el personaje más convincente", "Un diálogo desigual oculta una preocupación legítima."),
        ("ab", "{F} ¿Pueden quedar sin acuerdo?", "Sí, si cada parte explica qué le falta para decidir", "No, porque una obra sin acuerdo final deja el diálogo incompleto", "Un desacuerdo bien razonado también es un final válido."),
        ("{F} ¿Cómo se llama el derecho a reservar aspectos de la propia vida?", "Privacidad", "Es la preocupación que representa el personaje de Luis."),
    ],
    ctx=("abc", "Escribes para el diario mural un diálogo sobre fumar cerca de la entrada del trabajo. ¿Qué cuidas?", "Dar razones reales a ambos y no inventar reglas", "Ridiculizar a una de las dos personas", "Citar una cifra que no conoces para convencer", "Equilibrio y honestidad sostienen un diálogo argumentativo."),
    sc=[("En Lengua y Literatura: ¿cuándo se estanca un diálogo?", "Cuando se repite, se insulta o se cede sin motivo", "En esos casos las ideas no avanzan."),
        ("En Lengua y Literatura: ¿qué necesita un cambio de postura?", "Una razón visible", "Así la audiencia entiende el recorrido."),
        ("En Lengua y Literatura: si no conoces una norma, ¿qué hace tu personaje?", "Propone consultarla", "Evita presentar como cierto algo no verificado.")],
    op=("{F} Reescribe la escena completa en ocho turnos, con al menos una acotación y un cierre justificado.",
        "CARMEN: (preocupada) Entraron a dos casas; pienso en cámaras. LUIS: Entiendo, pero me inquieta que graben mi puerta. CARMEN: Podría apuntar solo a la entrada del pasaje. LUIS: ¿Quién vería las imágenes? ...",
        ["ocho turnos que avanzan", "ambas preocupaciones con razones", "cierre justificado y sin normas inventadas"],
        ["escena reescrita"], ["repetir turnos", "cerrar con un «bueno» vacío"],
        "Lee en voz baja cada personaje por separado: ¿su voz es coherente?"),
    reinforce="Corrige solo los tres turnos problemáticos del borrador y explica cada cambio.",
    extend="Agrega una tercera voz que modere y resuma los acuerdos y dudas.",
)

build(
    O, 6, F6,
    use="Hoy reviso lo logrado con una lista de criterios y decido qué seguir practicando.",
    prior=["Escribo diálogos con postura.", "Reviso mis textos.", "Reconozco concesión y refutación."],
    explain=[
        "Para revisar con calma un diálogo argumentativo que hayas escrito, usa esta lista: pregunta clara; postura de cada personaje; razones relacionadas; turnos que se responden; trato respetuoso; formato correcto; cierre coherente.",
        "También mira la identidad de cada voz. Si borras los nombres y no puedes saber quién habla, quizá ambos suenan igual. Un detalle de su situación ayuda a diferenciarlos.",
        "Revisar es decidir qué conservar y qué cambiar. Reconoce primero lo que funciona. Luego elige uno o dos aspectos para mejorar: es más útil que intentar corregir todo de golpe.",
    ],
    vocab=[("criterio", "rasgo que se revisa para valorar un texto"), ("voz del personaje", "manera propia de hablar y razonar"), ("autoevaluación", "valorar el propio trabajo con criterios"), ("paso siguiente", "mejora concreta que se practicará")],
    worked=[
        ("Aplicar un criterio", "Criterio: los turnos se responden.", ["Leo de a pares.", "Veo si el segundo retoma el primero."], "Se cumple cuando cada respuesta menciona o contesta algo anterior"),
        ("Fijar un paso siguiente", "Mis dos personajes suenan igual.", ["Identifico el problema.", "Propongo un cambio concreto."], "Daré a cada uno un ejemplo propio de su situación"),
    ],
    mistakes=[("Autoevaluarse con «está bien» sin criterios.", "No indica qué se logró ni qué falta.", "Marca criterio por criterio con un ejemplo."),
              ("Creer que un diálogo largo es mejor.", "La extensión no asegura que las ideas avancen.", "Revisa que cada turno aporte.")],
    T=[
        ("abc", "{F} ¿Cuál es la pregunta que discuten?", "Si conviene trabajar desde casa o en la oficina", "Si el transporte debe ser pagado por la empresa", "Quién debe ordenar la oficina", "Las posturas de Renata y Julio giran en torno a eso."),
        ("{F} ¿Cuántas horas de viaje ahorra Renata?", "Dos", "Lo dice al justificar su preferencia."),
        ("abc", "{F} ¿Cuál es la razón de Julio?", "No tiene un lugar tranquilo en su casa", "Le resulta más cómodo viajar en micro", "Su jefe se lo ordenó", "Explica por qué necesita la oficina."),
        ("abc", "{F} ¿Qué frase muestra que Renata escuchó?", "«No lo había pensado»", "«Prefiero el trabajo desde casa»", "«Me ahorro dos horas»", "Reconoce que la razón de Julio es nueva para ella."),
        ("abc", "{F} ¿Qué propuesta aparece?", "Elegir según cada caso con dos días comunes", "Que todos vuelvan a la oficina la semana completa", "Que Julio se mude de casa", "Combina las dos necesidades que ambos habían planteado."),
        ("ab", "{F} ¿El acuerdo de Julio es sin condiciones?", "No, pide que los días se fijen con anticipación", "Sí, acepta la propuesta tal cual, sin agregar nada", "Su respuesta final incluye una condición explícita."),
        ("abc", "{F} ¿Qué rasgo de formato usa el texto?", "Rayas e incisos de relato", "Nombres en mayúsculas de guion", "Viñetas de historieta", "Cada intervención abre con raya y hay incisos."),
        ("{F} ¿Qué verbo del inciso acompaña a Julio?", "Contesta", "El inciso de esa intervención dice «contesta Julio»."),
        ("abc", "{F} ¿Qué criterio cumple claramente?", "Los turnos se responden entre sí", "Hay tres personajes distintos", "Se incluyen cifras de la empresa", "Cada intervención atiende a la anterior."),
        ("abc", "{F} ¿Qué mejora daría más identidad a Julio?", "Agregar un detalle de su situación, como que comparte la mesa con quien estudia", "Hacer que repita su razón en cada turno para que se note que es él quien habla", "Quitarle la razón sobre su casa", "Un detalle propio vuelve su voz reconocible."),
        ("abc", "{F} ¿Qué objeción falta y podría enriquecerlo?", "Cómo se atiende a quien necesita ayuda presencial en días no comunes", "De qué color son los escritorios y cuántas sillas hay en la oficina", "Cuál es el apellido de Renata", "Pone a prueba la propuesta con un problema real."),
        ("ab", "{F} ¿Cuál autoevaluación es útil?", "«Mis personajes dan razones; me falta diferenciar sus voces»", "«Está todo bien logrado, no cambiaría absolutamente nada»", "Señala un logro y una mejora concreta."),
        ("{F} ¿Cómo se llama valorar el propio trabajo con criterios?", "Autoevaluación", "Consiste en revisar lo hecho con rasgos definidos."),
    ],
    ctx=("abc", "Un compañero te muestra un diálogo donde ambos personajes dicen lo mismo. ¿Qué le sugieres?", "Que cada uno tenga una postura distinta y una razón propia", "Que agregue muchas exclamaciones para que parezca una discusión", "Que borre las intervenciones de uno", "Sin posturas distintas no hay nada que argumentar."),
    sc=[("En Lengua y Literatura: nombra dos criterios para revisar un diálogo.", "Razones relacionadas y turnos que se responden", "Son rasgos centrales del diálogo argumentativo."),
        ("En Lengua y Literatura: ¿cómo sabes si las voces se distinguen?", "Se reconoce quién habla aun sin los nombres", "Cada voz tiene detalles y razones propias."),
        ("En Lengua y Literatura: ¿cuántas mejoras conviene fijar?", "Una o dos concretas", "Pocas metas claras se pueden practicar de verdad.")],
    op=("{F} Escribe tu propio diálogo de ocho turnos sobre un tema elegido (transporte, turnos o uso de la sede). Luego autoevalúalo con la lista y define un paso siguiente.",
        "Tema: turnos. Diálogo entre una cuidadora y un compañero que estudia, con razones, una concesión y acuerdo condicionado. Autoevaluación: cumplo turnos y respeto; mejoraré las acotaciones.",
        ["ocho turnos con posturas y razones", "formato correcto y trato respetuoso", "autoevaluación con un paso siguiente"],
        ["diálogo propio y autoevaluación"], ["olvidar el cierre", "evaluar sin criterios"],
        "Marca cada criterio de la lista con sí, en parte o todavía no."),
    reinforce="Revisa el diálogo de Renata y Julio con los siete criterios y justifica dos.",
    extend="Prolonga el diálogo con la objeción de la atención presencial y su respuesta.",
)

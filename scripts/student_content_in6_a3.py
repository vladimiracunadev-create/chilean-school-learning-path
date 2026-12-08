"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 03 (estrategias de comprensión auditiva).

Las «escuchas» las lee un adulto; el guion va escrito en el enunciado y el estudiante lo tapa.
El formato audiovisual se simula con descripciones de imágenes y sonidos. Textos originales.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN06 OA 03"
ADULT = "Un adulto lee en voz alta (tapa el guion): "
MAT = "Las descripciones y guiones escritos en cada ejercicio; un adulto que lea; una hoja para tapar el guion y lápiz."


def E(rows):
    return [r if isinstance(r, dict) else ex(*r) for r in rows]


def lesson(n, materials, use, prior, explain, vocab, worked, mistakes, rec, und, app, rea, cha, context, selfcheck, open_task, reinforce, extend):
    register(
        OA, n, materials=materials, use=use, prior=prior, explain=explain, vocab=vocab,
        worked=[{"title": t, "problem": p, "steps": s, "answer": a} for t, p, s, a in worked],
        mistakes=[{"wrong": w, "why": y, "fix": f} for w, y, f in mistakes],
        tiers={"recovery": E(rec), "understand": E(und), "apply": E(app), "reason": E(rea), "challenge": E(cha)},
        context=E(context), selfcheck=E(selfcheck), open_task=open_task, reinforce=reinforce, extend=extend,
    )


# ---------------------------------------------------------------- clase 1: predecir
VOLC_T = "Título de un video: «How to stay safe near a volcano». Imagen: una montaña con humo y una mochila."
VOLC = "«Keep a bag ready. Put water, a torch and warm clothes in it. Listen to the radio and follow the official instructions.» (bag = mochila, ready = lista, torch = linterna, follow = seguir)"
LUNCH_T = "Título de un audio: «Making a fruit salad». Imagen: un bol, plátanos y naranjas."
LUNCH = "«First, wash your hands. Then peel two bananas and one orange. Mix the fruit in a bowl. Add some yoghurt.» (peel = pela, mix = mezcla, add = agrega)"

lesson(
    1, MAT,
    "Aprenderé a predecir lo que oiré usando el título, la imagen y lo que ya sé. Sirve para llegar preparado a la escucha.",
    ["Conozco water, wash, fruit y radio.", "Sé que el título anuncia el tema."],
    [
        "Predecir (to predict) es adivinar con razones lo que podrías oír antes de escucharlo. Usa el título, la imagen y tu experiencia. Si el título habla de ensalada de fruta, es probable que oigas banana, wash o bowl.",
        "Escribe dos o tres palabras esperadas en inglés. Mientras escuchas, marca las que aparecen. Después revisa: acertar o fallar es normal, porque la predicción solo te ayuda a poner atención.",
        "Una buena predicción tiene relación con el tema. No es una respuesta definitiva: cuando el texto dice otra cosa, manda el texto. Frases útiles: I think I will hear... (creo que oiré) y I was right (acerté) o I was wrong (me equivoqué).",
    ],
    [("predict", "predecir"), ("I think I will hear...", "creo que oiré..."), ("bag / torch", "mochila / linterna"), ("peel / mix", "pelar / mezclar"), ("I was right", "acerté"), ("volcano", "volcán")],
    [
        ("Predecir con el título", "Título de un video: «Planting beans». Imagen: un macetero, tierra y semillas. Escribe dos palabras que esperarías oír.", ["El tema es plantar porotos.", "La imagen muestra tierra y un macetero."], "Por ejemplo soil (tierra) y pot (macetero)"),
        ("Comprobar", ADULT + "«First, put soil in a pot. Then plant three beans.» (soil = tierra, pot = macetero). ¿Se confirmó que oirías soil?", ["Yo esperaba soil por la imagen.", "Oigo put soil in a pot."], "Sí, se confirmó"),
    ],
    [("Predecir cualquier palabra sin mirar el título.", "Se adivina por adivinar.", "Parte del título y la imagen."), ("Aferrarse a la predicción aunque el audio diga otra cosa.", "Se quiere tener razón.", "Corrige con lo escuchado.")],
    [
        (VOLC_T + " ¿Cuál es el tema probable? a) cómo estar seguro cerca de un volcán b) cómo cocinar en la playa", "a) cómo estar seguro cerca de un volcán", "El título habla de stay safe y volcano."),
        (LUNCH_T + " ¿Qué palabra es más probable? a) banana b) volcano", "a) banana", "La imagen muestra plátanos."),
        ("¿Qué significa predict? a) predecir b) repetir", "a) predecir", "Es anticipar con razones."),
    ],
    [
        (VOLC_T + " ¿Qué frase predictiva es razonable? a) I think I will hear water b) I think I will hear birthday cake c) I think I will hear homework", "a) I think I will hear water", "Una mochila de emergencia suele llevar agua."),
        (ADULT + VOLC + " ¿Qué se debe tener lista? a) una mochila b) una bicicleta", "a) una mochila", "El texto dice Keep a bag ready."),
        (ADULT + LUNCH + " ¿Qué se hace con la fruta en el bol? a) se mezcla b) se congela", "a) se mezcla", "Dice Mix the fruit in a bowl."),
    ],
    [
        (ADULT + VOLC + " Escribe en inglés el objeto que da luz.", "torch", "Torch es linterna."),
        (ADULT + LUNCH + " ¿Cuántos plátanos se pelan? Escribe en inglés.", "two", "Se oye two bananas."),
        (ADULT + VOLC + " ¿Qué medio hay que escuchar? a) la radio b) un cuento grabado", "a) la radio", "Listen to the radio."),
    ],
    [
        (LUNCH_T + " Antes de oír, ¿qué pista visual sostiene la palabra bowl? a) hay un bol en la imagen b) hay un volcán", "a) hay un bol en la imagen", "La imagen muestra el recipiente."),
        ("Si predijiste «chocolate» y en la ensalada oyes yoghurt, ¿qué haces? a) corrijo con lo oído b) escribo chocolate igual", "a) corrijo con lo oído", "El texto manda sobre la predicción."),
    ],
    [
        ("Título: «A day at the dentist». ¿Cuál palabra es menos probable? a) goal b) teeth c) mouth", "a) goal", "Goal es de un partido, no del dentista."),
        (ADULT + "«Open wide. I'm going to check your teeth.» (wide = bien grande, check = revisar). El título era «A day at the dentist». ¿Se cumplió la predicción de teeth? Responde sí o no.", "Sí", "Se oye check your teeth."),
    ],
    [("Antes de un video titulado «Recycling at home», con una imagen de botellas, anota en inglés una palabra probable del banco: bottle, bed, goal.", "bottle", "La imagen muestra botellas y el tema es reciclar.")],
    [("¿Qué cosas uso para predecir?", "El título, la imagen y lo que ya sé", "Son las pistas previas."), ("¿Es un error fallar una predicción?", "No", "Solo prepara la atención."), ("¿Qué significa I was right?", "Acerté", "Se usa al comprobar.")],
    task("Lee el título «My trip to the zoo» e imagina la imagen descrita: una jirafa y un mapa. Escribe tres palabras que predices. Luego pide que te lean: «We saw a giraffe. We had a map. We ate sandwiches.» Marca las que acertaste.", "Predigo giraffe, map y animals. Acerté giraffe y map.", ["escribe tres predicciones", "marca tras escuchar", "explica una pista usada"], ["lista marcada", "explicación oral"], ["predecir después de oír", "palabras sin relación"], "Valora las razones de cada predicción, aunque alguna no apareciera."),
    "Con cualquier título que te lea un adulto, di una palabra esperada antes de oír más.",
    "Escribe dos títulos de videos en inglés y para cada uno tres palabras probables.",
)

# ---------------------------------------------------------------- clase 2: claves contextuales
STADIUM = "Sonido descrito: un silbato y mucha gente gritando."
STAD = "«Come on, Sam! Pass the ball! Only two minutes left!» (come on = vamos, pass = pasa, left = que quedan)"
AIRPORT = "Imagen: pantallas con horarios y maletas."
AIR = "«Attention, please. Flight 52 to Iquique is ready for boarding. Please go to gate three.» (flight = vuelo, boarding = embarque, gate = puerta)"

lesson(
    2, MAT,
    "Aprenderé a usar claves de contexto: tema, hablantes, lugar, tiempo e imágenes. Sirve para entender qué ocurre aunque falten palabras.",
    ["Sé predecir con el título.", "Conozco ball, flight y minutes."],
    [
        "El contexto es todo lo que rodea a las palabras. Cinco claves: tema (¿de qué se habla?), hablantes (¿quién habla a quién?), lugar (¿dónde?), tiempo (¿cuándo?) e imágenes o sonidos (¿qué se ve o se oye además de la voz?).",
        "En un partido, un silbato y Pass the ball indican una cancha; Only two minutes left indica que falta poco. En un aeropuerto, Flight, gate y boarding indican que hay que subir a un avión.",
        "Une al menos dos claves antes de decidir. Una sola puede engañar: la palabra ball puede sonar en una tienda o en un patio. Con el silbato y los gritos, la conclusión es más segura.",
    ],
    [("context clue", "clave de contexto"), ("whistle", "silbato"), ("flight / gate", "vuelo / puerta de embarque"), ("boarding", "embarque"), ("speaker", "quien habla"), ("left", "que queda, que falta")],
    [
        ("Descubrir el lugar", "Sonido descrito: olas y gaviotas. " + ADULT + "«Don't swim too far! Put on some sunscreen.» (far = lejos, sunscreen = protector solar). ¿Dónde están?", ["Oigo olas y gaviotas.", "Swim y sunscreen lo confirman."], "En la playa"),
        ("Descubrir quién habla", AIRPORT + " " + ADULT + AIR + " ¿Quién habla y a quién?", ["Attention, please se dice a muchas personas.", "Habla de un vuelo y una puerta."], "Una persona del aeropuerto avisa a los pasajeros"),
    ],
    [("Decidir el lugar con una sola palabra.", "Una palabra sirve en muchos lugares.", "Junta dos pistas."), ("Ignorar la imagen o los sonidos.", "Se escuchan solo las palabras.", "Úsalos como pruebas extra.")],
    [
        (STADIUM + " " + ADULT + STAD + " ¿Qué hacen? a) juegan con una pelota b) duermen", "a) juegan con una pelota", "Piden pasar el balón."),
        (AIRPORT + " " + ADULT + AIR + " ¿A qué ciudad va el vuelo? a) Iquique b) Temuco", "a) Iquique", "Se oye to Iquique."),
        (AIRPORT + " " + ADULT + AIR + " ¿A qué puerta hay que ir? a) tres b) ocho", "a) tres", "Se oye gate three."),
    ],
    [
        (STADIUM + " " + ADULT + STAD + " ¿Cuándo ocurre dentro del partido? a) casi al final b) antes de empezar c) al día siguiente", "a) casi al final", "Quedan solo dos minutos."),
        (AIRPORT + " " + ADULT + AIR + " ¿Qué deben hacer los pasajeros? a) ir a la puerta para subir b) comprar entradas", "a) ir a la puerta para subir", "Boarding y go to gate three."),
        (ADULT + "«Shh. Please speak quietly. Return your books by Friday.» (quietly = en voz baja, return = devolver). ¿Dónde se oye? a) en una biblioteca b) en un gimnasio", "a) en una biblioteca", "Piden silencio y devolver libros."),
    ],
    [
        (ADULT + "«Good night, sweetie. Turn off the lamp.» (sweetie = cariño, lamp = lámpara). ¿En qué momento del día ocurre? Escribe en inglés night o morning.", "night", "Good night se dice al acostarse."),
        (STADIUM + " " + ADULT + STAD + " ¿Cómo se llama el jugador a quien hablan?", "Sam", "Se oye Come on, Sam."),
        (ADULT + "«Table for four? Here is the menu.» ¿Quién habla? a) un mesero b) un profesor", "a) un mesero", "Ofrecer mesa y menú es propio de un restaurante."),
    ],
    [
        ("¿Qué dos claves sostienen que un audio ocurre en una cancha? a) silbato y pass the ball b) la palabra come y la palabra on", "a) silbato y pass the ball", "Un sonido y una frase del juego se refuerzan."),
        (AIRPORT + " " + ADULT + AIR + " ¿Qué palabra descarta que sea un anuncio de bus? a) Flight b) please", "a) Flight", "Flight se refiere a un avión."),
    ],
    [
        (ADULT + "«Hold the rope tight. The wind is strong today.» Imagen: un volantín en el cielo. (rope = cuerda, tight = firme). ¿Qué actividad realizan?", "Elevar un volantín", "La imagen y la cuerda con viento lo indican."),
        (ADULT + "«Doctor, my son has a cough.» (cough = tos). ¿Quién habla? a) un padre o una madre b) un niño que vende pan", "a) un padre o una madre", "Dice my son, mi hijo."),
    ],
    [("Escuchas en un video: «Mind the gap. Doors are closing.» con imagen de un andén. (gap = espacio, closing = cerrando) ¿En qué medio de transporte estás?", "En un tren o metro", "El andén y el aviso de puertas lo indican.")],
    [("Nombra las cinco claves.", "Tema, hablantes, lugar, tiempo e imágenes o sonidos", "Son las pistas del contexto."), ("¿Cuántas claves conviene unir?", "Al menos dos", "Reduce el error."), ("¿Qué significa gate?", "Puerta de embarque", "Se usa en aeropuertos.")],
    task("Un adulto lee dos veces: «Line up here, please. The paintings are on the second floor. Don't touch them.» Imagen descrita: cuadros en una pared. Escribe las cinco claves o marca las que no se pueden saber.", "Tema: ver cuadros. Hablante: alguien del museo. Lugar: museo. Tiempo: no se sabe. Imagen: cuadros.", ["analiza las cinco claves", "reconoce la que falta", "justifica el lugar"], ["ficha de claves", "explicación oral"], ["inventar la hora", "decidir sin pruebas"], "Reconoce que decir «no se sabe» es correcto cuando el texto no lo indica."),
    "Cierra los ojos mientras alguien hace un sonido de la casa y di en inglés el lugar probable.",
    "Escribe un aviso de dos frases para un lugar de tu ciudad dejando dos claves claras.",
)

# ---------------------------------------------------------------- clase 3: palabras clave
CLINIC = "«Receptionist: Your appointment is on Thursday at ten fifteen with Doctor Vega. Please bring your health card.» (appointment = cita, health card = credencial de salud)"
OCEAN = "«Turtles often eat plastic bags because they look like jellyfish. This can make them very sick. We can use cloth bags.» (turtle = tortuga, jellyfish = medusa, cloth = tela)"

lesson(
    3, MAT,
    "Aprenderé a concentrarme en las palabras clave que responden mi pregunta. Sirve para no intentar recordarlo todo.",
    ["Sé usar claves de contexto.", "Conozco los días y las horas."],
    [
        "Focalizar la atención es elegir antes qué vas a buscar. Paso uno: lee la pregunta y subraya su palabra principal, como day, time o why. Paso dos: piensa en qué tipo de palabra la responde. Paso tres: al oírla, escríbela.",
        "Los lectores suelen decir con más fuerza las palabras importantes: nombres, números, días y cosas. Las palabras pequeñas como the, a o is casi no se destacan.",
        "Algunas palabras indican la razón: because (porque). Después de because viene la causa. Si la pregunta es Why, escucha esa palabra y toma nota de lo que sigue.",
    ],
    [("key word", "palabra clave"), ("appointment", "cita médica"), ("because", "porque"), ("why", "por qué"), ("turtle", "tortuga marina o de agua"), ("cloth bag", "bolsa de tela")],
    [
        ("Buscar el día", ADULT + CLINIC + " What day is the appointment?", ["La palabra principal es day.", "Espero un día de la semana.", "Oigo on Thursday."], "Thursday"),
        ("Buscar la razón", ADULT + OCEAN + " ¿Por qué las tortugas comen bolsas?", ["La pregunta pide una razón.", "Espero because.", "Oigo because they look like jellyfish."], "Porque las bolsas se parecen a las medusas"),
    ],
    [("Anotar todo lo que se oye.", "Se teme perder información.", "Escribe solo lo que responde la pregunta."), ("Perder la causa por no oír because.", "Se atiende a las cosas y no a la unión.", "Cuando oigas because, pon atención a lo que sigue.")],
    [
        (ADULT + CLINIC + " ¿Con quién es la cita? a) con la doctora o doctor Vega b) con el profesor Díaz", "a) con la doctora o doctor Vega", "Se oye with Doctor Vega."),
        (ADULT + CLINIC + " ¿Qué hay que llevar? a) la credencial de salud b) un balón", "a) la credencial de salud", "Please bring your health card."),
        (ADULT + OCEAN + " ¿Qué animal se menciona? a) la tortuga b) el caballo", "a) la tortuga", "Turtles es la primera palabra."),
    ],
    [
        ("Pregunta: What time does the shop open? ¿Qué palabra clave esperas? a) una hora b) un color c) un nombre de animal", "a) una hora", "Time pide la hora."),
        (ADULT + CLINIC + " ¿A qué hora es la cita? a) 10:15 b) 10:50", "a) 10:15", "Ten fifteen son las diez y cuarto."),
        (ADULT + OCEAN + " ¿Qué solución se propone? a) usar bolsas de tela b) dar comida a las medusas", "a) usar bolsas de tela", "We can use cloth bags."),
    ],
    [
        (ADULT + "«The next bus to Talca leaves on Wednesday.» (next = próximo). Escribe en inglés el día de salida.", "Wednesday", "El guion dice on Wednesday."),
        (ADULT + OCEAN + " ¿Cómo quedan las tortugas si comen bolsas? Escribe en inglés la última palabra de esa frase.", "sick", "La frase termina con very sick."),
        (ADULT + "«We eat carrots because they are good for our eyes.» ¿Qué parte del cuerpo se nombra? a) los ojos b) las rodillas", "a) los ojos", "Se oye good for our eyes."),
    ],
    [
        ("La pregunta es «Why is Tom happy?». ¿Qué palabra del audio te avisa que viene la respuesta? a) because b) and", "a) because", "Because presenta la razón."),
        (ADULT + OCEAN + " Un alumno anotó «cloth» como la causa del problema. ¿Qué confundió? a) la solución con la causa b) el día con la hora", "a) la solución con la causa", "Las bolsas de tela son la ayuda propuesta."),
    ],
    [
        (ADULT + "«The match is on Saturday, not Friday, at four.» ¿Qué día es el partido?", "El sábado", "Not Friday descarta el viernes."),
        (ADULT + "«I stayed home because I had a fever.» (fever = fiebre). ¿Cuál es la causa? a) tuvo fiebre b) llovía", "a) tuvo fiebre", "Lo que sigue a because es la razón."),
    ],
    [("Por teléfono te dicen: «The pharmacy closes at eight.» Necesitas llegar antes del cierre: ¿cuál es la hora tope?", "Las ocho", "Closes at eight indica el cierre.")],
    [("¿Qué hago primero?", "Leer la pregunta y marcar la palabra principal", "Así sé qué buscar."), ("¿Qué anuncia la palabra because en un audio?", "Una causa o razón", "Because significa porque."), ("¿Qué palabras suelen sonar más fuerte?", "Nombres, números, días y cosas", "Llevan la información.")],
    task("Prepara estas preguntas antes de oír: What day? What time? Why? Un adulto lee dos veces: «Our picnic is on Monday at noon because the weather will be warm.» (warm = templado). Escribe solo palabras clave para cada pregunta.", "Day: Monday. Time: noon. Why: warm weather.", ["responde las tres preguntas", "escribe solo palabras clave", "detecta because"], ["ficha corta", "respuesta oral"], ["copiar la oración completa", "dejar la causa vacía"], "Destaca la brevedad lograda y vuelve a oír solo la parte posterior a because."),
    "Pide que te dicten tres horas en inglés y anota cada una con números.",
    "Inventa una oración con because sobre algo que haces para cuidar la naturaleza.",
)

# ---------------------------------------------------------------- clase 4: visualizar
ROOM = "«In my bedroom there is a bed next to the window. A blue chair is in front of the desk. My guitar is on the wall.» (next to = junto a, in front of = delante de, wall = pared)"
LAKE = "«We are by a lake in the south. The water is still. Two black-necked swans swim near the reeds. Far away there is a white volcano.» (still = quieta, swan = cisne, reeds = juncos, far away = a lo lejos)"

lesson(
    4, MAT + " Hojas en blanco para dibujar.",
    "Aprenderé a imaginar y dibujar lo que oigo. Sirve para recordar posiciones, colores y cantidades.",
    ["Conozco in, on y next to.", "Sé anotar palabras clave."],
    [
        "Visualizar es armar una imagen en la mente mientras escuchas. Puedes dibujar a la vez, con trazos simples. No importa si el dibujo no es bonito: sirve para recordar.",
        "Atiende a tres cosas: las cosas (bed, chair, swans), sus rasgos (blue, white, two) y su posición. Las posiciones más usadas son next to (junto a), in front of (delante de), on (sobre o en), under (debajo de), near (cerca de) y far away (lejos).",
        "Cuando termines, compara tu imagen con el guion: revisa cada objeto, color, número y posición. Si algo no coincide, escucha esa parte otra vez.",
    ],
    [("visualise", "visualizar, imaginar"), ("next to", "junto a"), ("in front of", "delante de"), ("near / far away", "cerca / lejos"), ("swan", "cisne"), ("wall", "pared")],
    [
        ("Dibujar posiciones", ADULT + "«The lamp is on a small table next to the sofa.» (lamp = lámpara). ¿Dónde dibujas la mesita?", ["Oigo table next to the sofa.", "Dibujo el sofá y pongo la mesita a su lado."], "Al lado del sofá"),
        ("Contar y colorear", ADULT + "«Three yellow ducks are under the bridge.» (bridge = puente). ¿Cuántos patos dibujas, de qué color y dónde?", ["Oigo three yellow ducks.", "Under the bridge significa debajo del puente."], "Tres patos amarillos debajo del puente"),
    ],
    [("Dibujar los objetos sin respetar su lugar.", "Se atiende solo a los nombres.", "Dibuja primero la referencia y luego lo demás."), ("Agregar cosas que no se dijeron.", "La imaginación completa la escena.", "Dibuja solo lo oído.")],
    [
        (ADULT + ROOM + " ¿Qué instrumento hay en la habitación? a) una guitarra b) un tambor", "a) una guitarra", "El texto dice My guitar."),
        (ADULT + ROOM + " ¿De qué color es la silla? a) azul b) roja", "a) azul", "A blue chair."),
        (ADULT + LAKE + " ¿Qué hay a lo lejos? a) un volcán blanco b) un puente", "a) un volcán blanco", "Far away there is a white volcano."),
    ],
    [
        (ADULT + ROOM + " ¿Dónde está la guitarra? a) en la pared b) bajo la cama c) en la silla", "a) en la pared", "My guitar is on the wall."),
        (ADULT + ROOM + " ¿Qué hay delante del escritorio? a) la silla b) la ventana", "a) la silla", "A blue chair is in front of the desk."),
        (ADULT + LAKE + " ¿Cómo está el agua? a) quieta b) con grandes olas", "a) quieta", "The water is still."),
    ],
    [
        (ADULT + LAKE + " ¿Cuántos cisnes hay? Escribe el número en inglés.", "two", "Se oye Two black-necked swans."),
        ("Completa con la posición: The cat is under the table significa que el gato está ___ de la mesa.", "debajo", "Under significa debajo."),
        (ADULT + LAKE + " ¿Cerca de qué nadan los cisnes? Escribe la palabra en inglés.", "reeds", "Near the reeds."),
    ],
    [
        ("Un dibujo muestra la cama lejos de la ventana. ¿Qué frase del guion contradice? a) next to the window b) on the wall", "a) next to the window", "La cama debe ir junto a la ventana."),
        (ADULT + LAKE + " ¿Qué objeto se dibuja más pequeño por estar lejos? a) el volcán b) los cisnes", "a) el volcán", "Far away lo pone al fondo."),
    ],
    [
        (ADULT + "«A red ball is under the bench and a dog is behind the tree.» (bench = banca, behind = detrás de). ¿Qué está debajo de la banca?", "Una pelota roja", "Red ball is under the bench."),
        (ADULT + "«Put the cup between the plate and the spoon.» (between = entre). ¿Dónde va la taza? a) entre el plato y la cuchara b) encima del plato", "a) entre el plato y la cuchara", "Between pide el espacio intermedio."),
    ],
    [("Una amiga describe su plaza: «There is a fountain in the middle and a bench on the left.» (fountain = pileta, middle = centro). Al dibujar, ¿qué pones en el centro?", "Una pileta", "In the middle señala el centro.")],
    [("Al escuchar, ¿qué haces cuando visualizas?", "Imaginar lo que se oye", "Puede acompañarse de un dibujo."), ("Si oyes between en una descripción, ¿qué posición dibujas?", "Entre", "Indica un lugar intermedio."), ("¿Qué reviso al comparar mi dibujo?", "Objetos, colores, números y posiciones", "Son los datos de la imagen.")],
    task("Un adulto lee dos veces: «A tall tree is on the right. A girl is sitting under it with a yellow kite. Three birds are in the sky.» (tall = alto, sitting = sentada). Dibuja la escena y rotula en inglés cuatro elementos.", "Árbol a la derecha, niña debajo con volantín amarillo y tres pájaros arriba; rótulos tree, girl, kite, birds.", ["respeta posiciones", "respeta color y cantidad", "rotula cuatro elementos"], ["dibujo rotulado", "descripción oral"], ["poner el árbol a la izquierda", "dibujar dos pájaros"], "Compara con el guion y celebra los datos exactos antes de corregir los demás."),
    "Describe en inglés dónde está tu lápiz usando on o under.",
    "Describe tu rincón favorito con tres posiciones y pide a alguien que lo dibuje.",
)

# ---------------------------------------------------------------- clase 5: apoyo visual e integración
GRAPH = "Cartel visual descrito: tres íconos con números: bicicleta 14, bus 4, caminata 2."
GRAPHT = "«In our class, most students come by bike. Some take the bus. Only a few walk.» (most = la mayoría, a few = unos pocos)"
MAP = "Mapa descrito: la escuela al centro; a la izquierda, una panadería; a la derecha, un parque; arriba, un hospital."
MAPT = "«Hi, I'm new here. The bakery is to the left of the school. The park is on the right. The hospital is behind the school.» (behind = detrás de)"

lesson(
    5, MAT,
    "Aprenderé a combinar un gráfico o un mapa con lo que escucho, usando también predicción y palabras clave. Sirve para seguir presentaciones y videos.",
    ["Sé predecir, usar el contexto, buscar palabras clave y visualizar.", "Puedo leer números hasta 20."],
    [
        "El apoyo visual (visual support) puede ser una imagen, un mapa, una tabla o un gráfico. Míralo antes: te dice el tema, las palabras posibles y los números. Después escucha comparando lo que oyes con lo que ves.",
        "Las palabras de cantidad ayudan a leer gráficos: most (la mayoría), some (algunos), a few (unos pocos), all (todos). Si la bicicleta tiene el número más alto, concuerda con most students.",
        "Tu plan de escucha: predigo con la imagen; reconozco el contexto; busco palabras clave; me imagino los datos; compruebo con el apoyo visual. Elige la estrategia según la pregunta: no hace falta usar todas cada vez.",
    ],
    [("visual support", "apoyo visual"), ("graph / map", "gráfico / mapa"), ("most", "la mayoría"), ("a few", "unos pocos"), ("behind", "detrás de"), ("bakery", "panadería")],
    [
        ("Unir gráfico y voz", GRAPH + " " + ADULT + GRAPHT + " ¿Qué ícono corresponde a most students?", ["Miro los números: 14, 4, 2.", "Oigo most students come by bike."], "La bicicleta, con 14"),
        ("Usar el mapa", MAP + " " + ADULT + MAPT + " Si quiero pan, ¿hacia qué lado voy desde la escuela?", ["Busco bakery.", "Oigo to the left of the school."], "Hacia la izquierda"),
    ],
    [("Responder solo con la imagen sin escuchar.", "La imagen parece suficiente.", "Comprueba con lo que se dice."), ("Confundir most con a few.", "Ambas hablan de cantidad.", "Asocia most con el número mayor.")],
    [
        (GRAPH + " ¿Qué número tiene la caminata? a) 2 b) 14", "a) 2", "El cartel muestra caminata 2."),
        (MAP + " ¿Qué hay a la derecha de la escuela? a) un parque b) un hospital", "a) un parque", "El mapa pone el parque a la derecha."),
        (GRAPH + " " + ADULT + GRAPHT + " ¿Cómo llegan menos estudiantes? a) caminando b) en bicicleta", "a) caminando", "Only a few walk y su número es 2."),
    ],
    [
        (GRAPH + " ¿Cuál es el tema probable del audio? a) cómo llegan a clases b) qué comen c) cuánto duermen", "a) cómo llegan a clases", "Los íconos son medios para trasladarse."),
        (MAP + " " + ADULT + MAPT + " ¿Quién habla? a) alguien nuevo en el barrio b) un chofer de bus", "a) alguien nuevo en el barrio", "Dice I'm new here."),
        (MAP + " " + ADULT + MAPT + " ¿Dónde está el hospital? a) detrás de la escuela b) junto a la panadería", "a) detrás de la escuela", "The hospital is behind the school."),
    ],
    [
        (GRAPH + " ¿Cuántos estudiantes más usan bicicleta que bus? Escribe el número.", "10", "Catorce menos cuatro son diez."),
        (GRAPH + " " + ADULT + GRAPHT + " Escribe en inglés la palabra que significa «algunos» en este audio.", "Some", "Some take the bus."),
        (MAP + " Completa: The park is on the ___. Banco: right, left, top.", "right", "En el mapa el parque está a la derecha."),
    ],
    [
        (GRAPH + " Un alumno dice «All students walk». ¿Por qué es falso? a) porque también hay bus y bicicleta b) porque nadie camina", "a) porque también hay bus y bicicleta", "El gráfico muestra tres medios."),
        (MAP + " " + ADULT + MAPT + " Para saber dónde está el parque, ¿qué estrategia basta? a) mirar el mapa y escuchar la palabra park b) memorizar todo el audio", "a) mirar el mapa y escuchar la palabra park", "Focalizar en la palabra clave es suficiente."),
    ],
    [
        (GRAPH + " ¿Cuántos estudiantes aparecen en total en el cartel?", "20", "Catorce más cuatro más dos son veinte."),
        ("Tabla descrita: lunes sol, martes lluvia, miércoles nubes. " + ADULT + "«Take an umbrella on Tuesday.» ¿Qué dato de la tabla explica el consejo? a) el martes llueve b) el lunes hay sol", "a) el martes llueve", "El paraguas sirve para la lluvia anunciada."),
    ],
    [("Un video muestra el mapa de un parque nacional mientras una guía dice: «Stay on the path.» (path = sendero). ¿Por dónde debes caminar?", "Por el sendero", "El consejo es quedarse en el path.")],
    [("¿Cuándo miro el apoyo visual?", "Antes y durante la escucha", "Prepara y confirma."), ("¿Qué significa most?", "La mayoría", "Indica la mayor parte."), ("¿Uso siempre todas las estrategias?", "No, elijo según la pregunta", "Cada tarea pide una distinta.")],
    task("Dibuja un gráfico simple a partir de este audio, que un adulto lee tres veces: «Six people like apples, three like grapes and one likes kiwi.» Luego escribe qué estrategia usaste.", "Barras: apples 6, grapes 3, kiwi 1. Estrategia: palabras clave de números y frutas.", ["barras con valores correctos", "rótulos en inglés", "nombra una estrategia"], ["gráfico", "explicación oral"], ["invertir los números", "no rotular"], "Reconoce los datos exactos y piensa en una segunda estrategia para la próxima."),
    "Mira cualquier dibujo con números que haga un adulto y di most o a few.",
    "Prepara un mapa de tres lugares y descríbelo en inglés para que alguien lo complete.",
)

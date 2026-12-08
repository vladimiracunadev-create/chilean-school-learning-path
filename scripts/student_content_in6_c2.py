"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 12 (diálogos y funciones del nivel)."""
from __future__ import annotations

from student_content_in6_c import ADULT, lesson, m
from student_content_ma01_b import task

OA = "IN06 OA 12"

# ------------------------------------------------------------------ clase 1: habilidad, contraste, personas, información general
TEAM = "«Vale: Can your brother swim? Hugo: Yes, he can, but he can't dive. He is shy but very friendly. Vale: And you? Hugo: I can't swim. I feel tired today.» (swim = nadar, dive = lanzarse de cabeza, shy = tímido, friendly = amable, tired = cansado)"

lesson(
    OA, 1,
    "Los diálogos escritos, que lee un adulto, y una persona con quien turnarse.",
    "Aprenderé a decir lo que alguien puede o no puede hacer, a contrastar con but, a describir cómo es o cómo está una persona y a dar información general. Sirve para presentar a otros en una conversación.",
    ["Conozco he, she, they y el verbo to be.", "Sé hacer preguntas simples."],
    [
        "Para habilidad usa can y para inhabilidad can't, seguidos del verbo sin s ni to: She can sing. He can't cook. Para preguntar, can va primero: Can you skate? Yes, I can. / No, I can't. But (pero) contrasta: A duck can swim but it can't climb.",
        "Para describir la personalidad usa be más un adjetivo: he is quiet, she is funny, they are friendly. Para el estado de ánimo o cómo te sientes usa I feel o I am: I feel angry, I am tired. También se contrasta lo que hay y lo que no: There is juice but there isn't water.",
        "Para dar información general sobre algo conocido usa is, are, have y verbos en presente: Penguins are birds. They have wings but they can't fly. They eat fish. Con he, she o it el verbo lleva s: The koala eats leaves.",
    ],
    [("can / can't", "puede / no puede"), ("but", "pero"), ("shy", "tímido"), ("friendly", "amable"), ("quiet", "callado"), ("funny", "divertido"), ("I feel", "me siento")],
    [
        ("Preguntar y responder por habilidad", "Quieres saber si tu compañera patina (skate = patinar) y ella responde que no.", ["La pregunta comienza con Can.", "La respuesta corta repite can en negativo."], "Can you skate? No, I can't"),
        ("Contrastar", "Un pez puede nadar y no puede caminar (walk = caminar). Dilo en una oración.", ["Primera parte: A fish can swim.", "Uno con but y niego con can't."], "A fish can swim but it can't walk"),
    ],
    [
        ("Decir «She can sings».", "Se aplica la s de tercera persona.", "Después de can el verbo no cambia: She can sing."),
        ("Responder «Yes, I do» a «Can you cook?».", "Se mezclan las respuestas cortas.", "Responde con el mismo auxiliar: Yes, I can."),
    ],
    [
        m("¿Cuál oración está bien escrita sobre habilidad?", "He can ride a horse", "He can rides a horse", "He cans ride a horse", why="Tras can va el verbo en forma base."),
        m("¿Qué palabra describe a alguien que habla poco?", "quiet", "angry", "funny", why="Quiet significa callado."),
        m("Responde corto y en afirmativo a «Can your sister cook?»", "Yes, she can", "Yes, she is", "Yes, she does", why="La respuesta repite can."),
    ],
    [
        m(ADULT + TEAM + " ¿Qué no puede hacer el hermano de Hugo?", "lanzarse de cabeza", "nadar", "ser amable", why="Dice he can't dive."),
        m(ADULT + TEAM + " ¿Cómo es el hermano?", "tímido pero amable", "enojado y callado", "divertido pero triste", why="Hugo dice shy but very friendly."),
        m(ADULT + TEAM + " ¿Cómo se siente Hugo hoy?", "cansado", "feliz", "enojado", why="Dice I feel tired."),
    ],
    [
        ("Completa con can, can't o but: «My parrot ___ talk, ___ it ___ read.» (parrot = loro; sí habla y no lee)", "can, but, can't", "But une una habilidad con una inhabilidad."),
        ("Completa con is, are o have: «Frogs ___ small animals. They ___ long legs.» (frogs = ranas, legs = patas)", "are, have", "Frogs es plural."),
        ("Contrasta en una oración: en la mesa hay pan (bread) y no hay queso (cheese). Empieza con «There is bread».", "There is bread but there isn't cheese", "But introduce lo que falta."),
    ],
    [
        m("Ema grita y frunce el ceño porque perdió su cuaderno. ¿Qué diría?", "I feel angry", "I feel sleepy", "I am very quiet", why="El gesto y la causa muestran enojo."),
        m("Elige el contraste lógico sobre un pingüino.", "It can swim but it can't fly", "It can swim but it can swim", "It can't fly but it can't fly", why="But necesita dos ideas que se oponen."),
    ],
    [
        ("Corrige: «Can he plays the drums?» (drums = batería)", "Can he play the drums", "Después del sujeto el verbo va en forma base."),
        ("Una persona cuenta chistes y todos ríen. Describe a esa persona (hombre) con He is y un adjetivo de la clase.", "He is funny", "Funny describe a quien hace reír."),
    ],
    [("Para un equipo del colegio preguntas a una niña si sabe saltar alto (jump high). Escribe la pregunta y su respuesta negativa corta.", "Can you jump high? No, I can't", "La pregunta empieza con Can y la respuesta repite can't.")],
    [
        ("¿Qué forma del verbo va después de can?", "La forma base", "No lleva s ni to."),
        ("¿Qué palabra uso para contrastar dos ideas?", "But", "But significa pero."),
        ("¿Cómo digo cómo me siento?", "Con I feel más un adjetivo", "Por ejemplo I feel happy."),
    ],
    task("Con otra persona (o con dos voces), haz un diálogo de seis turnos. Elige a quién presentar: un primo inventado, Max; una vecina inventada, Doña Lila; o un robot, Bip. Incluye una pregunta con Can, un contraste con but, una descripción de personalidad o estado y un dato con is o have.", "A: Can Bip dance? B: Yes, he can, but he can't sing. A: Is he friendly? B: Yes, he is. He has big blue eyes.", ["usa can o can't correctamente", "contrasta con but", "describe con un adjetivo y da un dato"], ["diálogo dicho en voz alta", "notas de las frases usadas"], ["agregar s después de can", "responder sin escuchar la pregunta"], "Destaca la pregunta mejor formada y repite el turno donde faltó el contraste."),
    "Di cinco cosas que puedes y no puedes hacer, uniendo pares con but.",
    "Entrevista a una persona de tu casa con tres preguntas con Can y cuenta las respuestas en tercera persona.",
)

# ------------------------------------------------------------------ clase 2: posición, direcciones, Where, posesión
MAP = "Plano: en Main Street están, de izquierda a derecha, el bank (banco), el café y el museum (museo). El park está frente (in front of) al café. La school está detrás (behind) del museum."
ASK = "«Tourist: Excuse me, where is the library? Girl: Go straight, then turn left at the bank. It's next to the cinema. Tourist: Thank you!» (library = biblioteca, straight = derecho, turn left = dobla a la izquierda, next to = al lado de, cinema = cine)"

lesson(
    OA, 2,
    "El plano y los diálogos escritos en los ejercicios, papel para dibujar el plano y lápiz.",
    "Aprenderé a preguntar y decir dónde está algo, a dar indicaciones en secuencia y a decir de quién es algo. Sirve para orientar a un visitante y para devolver objetos perdidos.",
    ["Conozco nombres de lugares como park y school.", "Sé preguntar con Where."],
    [
        "Las preposiciones de posición dicen dónde está algo: next to (al lado de), in front of (delante o frente a), behind (detrás de), between (entre), on (sobre) y under (debajo). Se pregunta Where is the bank? y se responde It is next to the café.",
        "Para dar direcciones usa órdenes cortas: go straight (sigue derecho), turn left (dobla a la izquierda), turn right (dobla a la derecha). La secuencia se marca con first (primero), then (luego) y finally (al final). First go straight, then turn right.",
        "Para posesión usa my, your, his (de él), her (de ella), our (de nosotros) y their (de ellos) antes del objeto: It is her backpack. Con nombres se agrega 's: This is Tomás's bike, It is Ana's dog. Para preguntar de quién es algo puedes decir Is this your cap?",
    ],
    [("next to", "al lado de"), ("in front of", "frente a"), ("behind", "detrás de"), ("between", "entre"), ("turn left / right", "dobla a la izquierda / derecha"), ("go straight", "sigue derecho"), ("his / her / our", "de él / de ella / de nosotros"), ("'s", "marca de posesión con nombres")],
    [
        ("Describir una posición", MAP + " ¿Dónde está el café?", ["El café está entre el bank y el museum.", "También el park está frente a él."], "The café is between the bank and the museum"),
        ("Decir de quién es", "Una gorra (cap) pertenece a Matías. Dilo con su nombre.", ["Escribo el nombre con 's.", "Luego el objeto."], "It is Matías's cap"),
    ],
    [
        ("Usar his para una niña.", "Se olvida que his es de él.", "Para ella usa her y para él his."),
        ("Decir «Turn to straight».", "Se mezclan dos indicaciones.", "Di Go straight o Turn left."),
    ],
    [
        m("En una indicación de lugar, ¿qué posición señala behind?", "detrás de", "al lado de", "frente a", why="Behind indica la parte de atrás."),
        m("¿Cómo preguntas dónde está el museo?", "Where is the museum", "Who is the museum", "How many museum", why="Where pregunta por el lugar."),
        m("Un libro es de nosotros. ¿Cómo se dice?", "It is our book", "It is their book", "It is his book", why="Our significa nuestro."),
    ],
    [
        m(MAP + " ¿Qué lugar está frente al café?", "the park", "the bank", "the school", why="El plano dice que el park está frente al café."),
        m(MAP + " ¿Dónde está la school?", "behind the museum", "next to the bank", "in front of the café", why="La escuela está detrás del museo."),
        m(ADULT + ASK + " ¿En qué lugar debe doblar el turista?", "en el banco", "en el cine", "en la biblioteca", why="Dice turn left at the bank."),
    ],
    [
        ("Ordena las indicaciones: (1) Finally, you see the stadium. (2) First, go straight. (3) Then turn right. Escribe los números.", "2, 3, 1", "First, then y finally marcan el orden."),
        ("Completa con his o her: «Daniela has a kite. It is ___ kite.» (kite = volantín)", "her", "Daniela es ella."),
        m("En una fila: Ana, Beto, Carla. ¿Qué oración describe a Beto?", "He is between Ana and Carla", "He is under Carla", "He is behind Ana and Carla", why="Está en medio de las dos."),
    ],
    [
        m("Caminas hacia el norte y te dicen «turn right». ¿Hacia dónde sigues?", "hacia el este", "hacia el oeste", "hacia el sur", why="Mirando al norte, la derecha es el este."),
        m("Pedro tiene una tortuga. ¿Cuál oración expresa la posesión?", "This is Pedro's turtle", "This is turtle Pedro", "Pedro is a turtle", why="El nombre con 's indica el dueño."),
    ],
    [
        ("Corrige: «The ball is in front the door.»", "The ball is in front of the door", "La preposición completa es in front of."),
        ("Los niños tienen una pelota que es de ellos. Completa: «It is ___ ball.»", "their", "Their significa de ellos."),
    ],
    [("Con este plano: si caminas por tu calle, la farmacia (pharmacy) queda al lado del supermercado (supermarket). Una señora pregunta «Where is the pharmacy?». Responde con una oración completa.", "It is next to the supermarket", "Se contesta con It is más la preposición y el lugar de referencia.")],
    [
        ("¿Qué palabras ordenan una secuencia de indicaciones?", "First, then y finally", "Muestran qué hacer antes y después."),
        ("¿Cómo marco que algo es de Rosa?", "Rosa's más el objeto", "El apóstrofo y la s indican posesión."),
        ("¿Qué pregunta busca un lugar?", "Where is", "Where significa dónde."),
    ],
    task("Dibuja un plano con cuatro lugares elegidos entre: bakery (panadería), library, park, school, hospital y museum. Con otra persona haz de turista y guía: pregunta Where is...? dos veces, responde con posiciones y da una ruta con First y then. Al final, devuelvan un objeto perdido diciendo de quién es.", "A: Where is the library? B: It is next to the park. First go straight, then turn left. A: Is this your map? B: No, it is Sofía's map.", ["usa al menos dos preposiciones", "da una ruta en orden", "expresa posesión correctamente"], ["plano dibujado", "diálogo oral"], ["confundir left y right", "usar his para una mujer"], "Recorran la ruta con el dedo en el plano y corrijan solo la indicación que lleve a otro lugar."),
    "Pon un objeto sobre, debajo y detrás de una silla y di cada posición en inglés.",
    "Da indicaciones desde tu sala imaginaria hasta el patio usando cuatro pasos y pide a alguien que las dibuje.",
)

# ------------------------------------------------------------------ clase 3: presente continuo, adverbios, hora
CALL = "«Mom: What time is it? Leo: It's seven o'clock. Mom: Is your sister sleeping? Leo: No, she isn't. She is eating very slowly. Mom: Are the dogs playing? Leo: Yes, they are. They are running fast.» (sleeping = durmiendo, slowly = lentamente, fast = rápido)"

lesson(
    OA, 3,
    "El diálogo escrito, que lee un adulto, un reloj dibujado y una persona para practicar.",
    "Aprenderé a preguntar y decir qué está pasando ahora, cómo se hace una acción y qué hora es. Sirve para contar por teléfono lo que ocurre en tu casa.",
    ["Conozco el verbo to be: am, is, are.", "Sé los números del 1 al 50."],
    [
        "Para acciones que ocurren al hablar usa am, is o are más el verbo con -ing: He is reading. They aren't playing. Para preguntar, el verbo to be va primero: Is she cooking? Yes, she is. / No, she isn't. Are they singing? Yes, they are. / No, they aren't.",
        "Para decir cómo se hace algo usa adverbios después del verbo: fast (rápido), slowly (lentamente), quietly (en silencio), loudly (fuerte), well (bien). Very refuerza: He walks very slowly. Muchos terminan en -ly; fast y well son especiales.",
        "Para pedir la hora di What time is it? Responde It's three o'clock (en punto), It's half past three (tres y media) o con números: It's three fifteen, It's seven forty-five. Con o'clock solo se usan horas exactas.",
    ],
    [("What time is it?", "¿qué hora es?"), ("o'clock", "en punto"), ("half past", "y media"), ("slowly", "lentamente"), ("loudly", "fuerte, en voz alta"), ("well", "bien"), ("now", "ahora")],
    [
        ("Pregunta y respuesta en presente continuo", "Quieres saber si Joaquín está estudiando (study). Él no lo está.", ["Pongo is antes del sujeto.", "Agrego -ing al verbo.", "Respondo con isn't."], "Is Joaquín studying? No, he isn't"),
        ("Decir la hora", "El reloj marca 8:30.", ["Son las ocho y media.", "Uso half past con la hora ya cumplida."], "It's half past eight"),
    ],
    [
        ("Decir «She reading».", "Se omite el verbo to be.", "Incluye am, is o are: She is reading."),
        ("Decir «It's three thirty o'clock».", "Se mezclan dos formas.", "O'clock solo va con horas exactas."),
    ],
    [
        m("¿Cuál oración describe algo que pasa ahora?", "He is painting", "He paints on Mondays", "He painted yesterday", why="Is más -ing indica acción en curso."),
        m("¿Qué significa loudly?", "en voz fuerte", "muy despacio", "con cuidado", why="Loudly describe un volumen alto."),
        m("¿Cómo pides la hora?", "What time is it", "How old are you", "What day was it", why="Time se refiere a la hora."),
    ],
    [
        m(ADULT + CALL + " ¿Qué hora es en el diálogo?", "las siete en punto", "las siete y media", "las once en punto", why="Leo dice seven o'clock."),
        m(ADULT + CALL + " ¿Cómo come la hermana?", "muy lentamente", "muy rápido", "en voz alta", why="Dice she is eating very slowly."),
        m(ADULT + CALL + " ¿Están jugando los perros?", "Yes, they are", "No, they aren't", "Yes, she is", why="Leo responde afirmativamente por ellos."),
    ],
    [
        ("Completa con is o are y -ing: «The boys ___ (jump) high.»", "are jumping", "Boys es plural."),
        ("Responde en negativo corto: «Is your dad driving?» (drive = conducir)", "No, he isn't", "La respuesta repite is y niega."),
        ("Escribe en inglés la hora 10:15 con números en palabras.", "It's ten fifteen", "Se dice la hora y luego los minutos."),
    ],
    [
        m("Ana habla tan bajo que nadie la oye. ¿Qué oración la describe?", "She is speaking quietly", "She is speaking loudly", "She is running fast", why="Quietly indica volumen bajo."),
        m("¿Qué hora es si falta un cuarto de hora para las seis?", "It's five forty-five", "It's six fifteen", "It's six forty-five", why="Quince minutos antes de las seis son las 5:45."),
    ],
    [
        ("Corrige: «Are they play football? Yes, they are.»", "Are they playing football", "El presente continuo pide -ing."),
        ("Cambia a pregunta: «The baby is crying.»", "Is the baby crying", "Is pasa al comienzo."),
    ],
    [("Llamas a un amigo a las 4:30 y ves que su gata duerme (sleep). Escribe la hora con half past y después la acción empezando con The cat.", "It's half past four. The cat is sleeping", "Se usa half past y is sleeping.")],
    [
        ("¿Qué dos partes tiene el presente continuo?", "Am, is o are más verbo con -ing", "Ambas son necesarias."),
        ("¿Dónde va el adverbio de modo en He sings well?", "Después del verbo", "Well explica cómo canta."),
        ("¿Qué respondo a Are they dancing? si no bailan?", "No, they aren't", "Se niega con aren't."),
    ],
    task("Juega al teléfono con otra persona. Elige una escena: una cocina a las 12:00, un patio a las 5:30 o una sala a las 9:15. Pregunten la hora, hagan dos preguntas con Is o Are y -ing, respondan corto y describan cómo se hace una acción.", "A: What time is it? B: It's half past five. A: Are the children playing? B: Yes, they are. They are running very fast.", ["dice la hora de la escena", "pregunta y responde en presente continuo", "usa un adverbio de modo"], ["diálogo oral", "nota con la escena elegida"], ["omitir is o are", "responder Yes, I do"], "Marca una pregunta correcta y repite despacio la respuesta que no coincidió con el sujeto."),
    "Representa acciones con mímica y que otra persona pregunte Are you ...ing?",
    "Describe lo que ocurre ahora en un dibujo tuyo con cinco oraciones y dos adverbios.",
)

# ------------------------------------------------------------------ clase 4: cantidad, plurales, necesidad, preguntas
PICNIC = "«Ani: How many sandwiches do we have? Teo: There are twenty-four sandwiches. Ani: How much juice is there? Teo: There is a lot of juice, but there aren't many cups. Ani: Who can bring cups? Teo: Marta can. I have to carry the fruit.» (bring = traer, cups = vasos, carry = llevar)"

lesson(
    OA, 4,
    "El diálogo escrito, que lee un adulto, papel y lápiz.",
    "Aprenderé a hablar de cantidades y números hasta 50, a decir lo que tengo que hacer y a preguntar con Who, How much, How many, Can y Where. Sirve para organizar un paseo con otros.",
    ["Sé contar en inglés hasta 20.", "Conozco there is y there are."],
    [
        "Los números hasta 50 se forman con thirty (30), forty (40) y fifty (50) más la unidad: thirty-two, forty-five. Usa there is con uno o con algo que no se cuenta (there is juice) y there are con varios (there are 30 chairs). Many acompaña a lo que se cuenta, much a lo que no, y a lot of sirve para ambos.",
        "Algunos plurales no llevan s: child → children (niños), man → men, woman → women, foot → feet (pies), tooth → teeth (dientes), mouse → mice (ratones), fish → fish. Para necesidad u obligación usa have to más verbo, y con he o she has to: I have to study. She has to go.",
        "Las preguntas empiezan según lo que quieres saber: Who...? (quién), Where...? (dónde), How many...? (cuántos, contables), How much...? (cuánto, no contables o precio) y Can...? (puede). La respuesta debe corresponder a la pregunta.",
    ],
    [("How many / How much", "cuántos / cuánto"), ("a lot of", "mucho, muchos"), ("have to / has to", "tener que"), ("thirty, forty, fifty", "treinta, cuarenta, cincuenta"), ("children", "niños"), ("feet", "pies"), ("Who", "quién")],
    [
        ("Cantidad con plural irregular", "En la sala hay 32 niños. Dilo con there is o there are.", ["Son varios: there are.", "El plural de child es children.", "32 es thirty-two."], "There are thirty-two children"),
        ("Expresar necesidad", "Tu primo debe lavar su bicicleta (wash his bike).", ["El sujeto es he.", "Uso has to más el verbo base."], "He has to wash his bike"),
    ],
    [
        ("Decir «childs» o «childrens».", "Se aplica la regla de la s a un plural irregular.", "El plural es children, sin s."),
        ("Decir «She has to goes».", "Se agrega s dos veces.", "Después de has to va el verbo base: has to go."),
    ],
    [
        m("¿Cómo se dice 47?", "forty-seven", "fourteen-seven", "seventy-four", why="Forty es cuarenta y seven es siete."),
        m("¿Cuál es el plural de tooth?", "teeth", "tooths", "toothes", why="Es un plural irregular."),
        m("¿Qué pregunta busca a una persona?", "Who", "Where", "How much", why="Who significa quién."),
    ],
    [
        m(ADULT + PICNIC + " ¿Cuántos sándwiches hay?", "24", "42", "14", why="Teo dice twenty-four."),
        m(ADULT + PICNIC + " ¿Qué falta en el paseo?", "vasos suficientes", "jugo", "fruta", why="Dice there aren't many cups."),
        m(ADULT + PICNIC + " ¿Qué tiene que hacer Teo?", "llevar la fruta", "traer los vasos", "preparar el pan", why="Dice I have to carry the fruit."),
    ],
    [
        ("Completa con many o much: «How ___ apples are there? How ___ water is there?»", "many, much", "Apples se cuentan y water no."),
        ("Completa con there is o there are: «___ five mice in the box.» (box = caja)", "There are", "Cinco ratones son plural."),
        ("Escribe en inglés el resultado de 20 más 18 con palabras.", "thirty-eight", "Veinte más dieciocho son treinta y ocho."),
    ],
    [
        m("Alguien responde «Under the table». ¿Cuál fue la pregunta?", "Where is the bag", "Who is the bag", "How many bags are there", why="La respuesta indica un lugar."),
        m("Hay 15 mujeres y 1 hombre en el coro. ¿Qué oración es verdadera?", "There are many women and one man", "There are many men and one woman", "There is one women", why="Women es el plural y man el singular."),
    ],
    [
        ("Corrige: «There is a lot of childrens in the park.»", "There are a lot of children in the park", "Children es plural y no lleva s."),
        ("Escribe la pregunta para la respuesta «Yes, I can» sobre cocinar (cook).", "Can you cook", "La respuesta corta con can contesta una pregunta con Can."),
    ],
    [("Para el paseo hay 50 galletas (cookies) y se reparten 10. Escribe con palabras el número que queda: «There are ___ cookies.»", "forty", "50 menos 10 es 40, que se dice forty.")],
    [
        ("¿Con qué tipo de cosas uso How many?", "Cosas que se pueden contar", "Por ejemplo sillas o niños."),
        ("¿Cómo expreso que ella debe estudiar?", "She has to study", "Has to va con she."),
        ("¿Cuál es el plural de woman?", "Women", "No agrega s: cambia la vocal."),
    ],
    task("Organiza con otra persona una de estas actividades: un paseo al cerro, una once con compañeros o una feria de juguetes usados. Hagan cuatro preguntas (How many, How much, Who, Where o Can), respondan con there is o there are y números hasta 50, y digan qué tiene que hacer cada uno.", "A: How many chairs do we need? B: We need thirty-five. A: Who can bring bread? B: I can. A: What do you have to do? B: I have to clean the table.", ["usa al menos tres tipos de pregunta", "usa números hasta 50", "expresa una necesidad con have to"], ["lista de acuerdos", "diálogo oral"], ["usar much con cosas contables", "decir childs"], "Reconozcan una pregunta que obtuvo la información buscada y rehagan la que no coincidió con su respuesta."),
    "Cuenta de 5 en 5 hasta 50 en inglés.",
    "Cuenta objetos de tu casa y haz que otra persona adivine cuántos hay con How many.",
)

# ------------------------------------------------------------------ clase 5: pasado y recontar
TALE = "Cuento con tres dibujos. Dibujo 1: «Yesterday a little fox was hungry.» Dibujo 2: «He saw a basket under a tree and opened it.» Dibujo 3: «There were six red apples. He felt happy and made a big smile.» (fox = zorro, hungry = con hambre, basket = canasta, saw = vio, smile = sonrisa)"
WEEK = "«Rosa: What did you do on Saturday? Beni: I made a cake with my uncle. Then we went to the square. Rosa: Were you tired? Beni: Yes, I was, but I felt very good.» (uncle = tío, square = plaza, went = fuimos)"

lesson(
    OA, 5,
    "El cuento y el diálogo escritos, tres cuadros dibujados por ti y una persona que escuche.",
    "Aprenderé a hablar de acciones pasadas y a volver a contar un cuento con ayuda de ilustraciones. Sirve para contar tu fin de semana o una historia a otros.",
    ["Sé describir acciones del presente.", "Conozco yesterday y there is."],
    [
        "Para el pasado de to be se usa was con I, he, she, it y were con you, we, they: I was sick. They were at home. Muchos verbos agregan -ed: play → played, open → opened. Otros cambian: make → made, do → did, go → went, see → saw, feel → felt, have → had, eat → ate.",
        "Para preguntar por el pasado usa What did you do? y se responde con el verbo en pasado: I made a card. Para el estado usa Were you happy? Yes, I was. Palabras como yesterday (ayer), last Sunday (el domingo pasado) y then (luego) ordenan el relato.",
        "Para recontar un cuento mira los dibujos uno por uno. Di quién hay (there was, there were), qué hizo (ran, played, opened) y cómo terminó. No necesitas repetir cada palabra: conserva los hechos y su orden.",
    ],
    [("was / were", "era, estaba / eran, estaban"), ("made", "hizo (fabricó)"), ("did", "hizo"), ("went", "fue"), ("felt", "se sintió"), ("saw", "vio"), ("there was / there were", "había")],
    [
        ("Cambiar a pasado", "Di en pasado: «I make a card and I feel happy.»", ["El pasado de make es made.", "El pasado de feel es felt."], "I made a card and I felt happy"),
        ("Recontar un dibujo", TALE + " Recuenta el dibujo 3 con tus palabras.", ["Hay seis manzanas: there were.", "El zorro se sintió feliz: felt."], "There were six apples and the fox felt happy"),
    ],
    [
        ("Decir «I maked» o «I goed».", "Se aplica -ed a verbos irregulares.", "Aprende made y went."),
        ("Usar was con they.", "No se distingue singular y plural.", "Con they, we y you usa were."),
    ],
    [
        m("Vas a contar lo de ayer: ¿qué forma toma do?", "did", "doed", "done", why="Do es irregular y su pasado es did."),
        m("¿Qué palabra indica que algo ocurrió antes de hoy?", "yesterday", "tomorrow", "now", why="Yesterday significa ayer."),
        m("Completa: «We ___ at the beach.»", "were", "was", "are being", why="Con we el pasado de to be es were."),
    ],
    [
        m(ADULT + WEEK + " ¿Qué preparó Beni?", "un queque", "una sopa", "una tarjeta", why="Dice I made a cake."),
        m(ADULT + TALE + " ¿Cómo estaba el zorro al comienzo?", "con hambre", "con sueño", "enojado", why="El primer dibujo dice hungry."),
        m(ADULT + TALE + " ¿Dónde estaba la canasta?", "bajo un árbol", "sobre una mesa", "junto al río", why="Dice under a tree."),
    ],
    [
        ("Ordena el relato: (1) The fox felt happy. (2) The fox was hungry. (3) The fox opened the basket. Escribe los números.", "2, 3, 1", "El hambre ocurre antes de abrir y la alegría al final."),
        ("Completa con went o felt: «I ___ to the doctor because I ___ sick.» (sick = enfermo)", "went, felt", "Went es ir y felt es sentirse."),
        ("Completa con there was o there were: «___ a cat and ___ two birds.»", "There was, there were", "Uno es singular y dos plural."),
    ],
    [
        m("Beni dijo «I was tired, but I felt very good». ¿Qué muestra but?", "que estar cansado no le impidió sentirse bien", "que no hizo nada el sábado", "que Rosa estaba cansada", why="But contrasta cansancio y bienestar."),
        m("Al recontar, Sol cambia el orden y dice que el zorro abrió la canasta antes de verla. ¿Qué falla?", "la secuencia de los hechos", "el color de las manzanas", "el saludo inicial", why="El relato debe respetar el orden de los dibujos."),
    ],
    [
        ("Corrige: «Yesterday they play and was happy.»", "Yesterday they played and were happy", "Ambos verbos van en pasado y they pide were."),
        ("Escribe en pasado: «She does her homework.» (homework = tarea)", "She did her homework", "El pasado de does es did."),
    ],
    [("Tu primo pregunta «What did you do on Sunday?». Responde con una oración en pasado que use made y a drawing (un dibujo).", "I made a drawing", "Made es el pasado de make.")],
    [
        ("¿Con qué sujetos uso was?", "I, he, she, it", "Con estos sujetos, am e is pasan a was."),
        ("Al contar cómo te sentiste ayer, ¿qué forma de feel usas?", "Felt", "Es un verbo irregular."),
        ("¿Qué me ayuda a recontar un cuento?", "Mirar los dibujos en orden", "Cada dibujo recuerda un hecho."),
    ],
    task("Elige una historia en tres dibujos y dibújala: (a) un perro perdió su pelota, la buscó bajo la cama y la encontró; (b) una niña hizo un barco de papel, lo puso en una fuente y se sintió orgullosa; (c) dos amigos fueron a la plaza, jugaron y estaban cansados. Cuéntala en inglés señalando los dibujos. Apoyo: lost (perdió), found (encontró), put (puso), proud (orgullosa).", "(b) There was a girl. She made a paper boat. Then she put it in the water. She felt proud.", ["cuenta tres hechos en orden", "usa al menos tres verbos en pasado", "señala cada dibujo al contarlo"], ["tres dibujos", "relato oral"], ["usar presente en todo el relato", "saltarse un dibujo"], "Celebra el orden logrado y vuelve a decir solo los verbos que quedaron en presente."),
    "Cuenta a un adulto tres cosas que hiciste ayer.",
    "Cambia el final del cuento del zorro y cuéntalo de nuevo con dos verbos distintos.",
)

"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 05 (lectura de textos no literarios y funciones del año).

Textos originales; el apoyo visual se describe entre corchetes junto a cada texto.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 05"


def E(rows):
    return [ex(*r) for r in rows]


def lesson(oa, n, materials, use, prior, explain, vocab, worked, mistakes, rec, und, app, rea, cha, context, selfcheck, open_task, reinforce, extend):
    register(
        oa, n, materials=materials, use=use, prior=prior, explain=explain, vocab=vocab,
        worked=[{"title": t, "problem": p, "steps": s, "answer": a} for t, p, s, a in worked],
        mistakes=[{"wrong": w, "why": y, "fix": f} for w, y, f in mistakes],
        tiers={"recovery": E(rec), "understand": E(und), "apply": E(app), "reason": E(rea), "challenge": E(cha)},
        context=E(context), selfcheck=E(selfcheck), open_task=open_task, reinforce=reinforce, extend=extend,
    )


def R(text):
    return "Lee: " + text + " "


# ------------------------------------------------------------------ clase 1: saludar, despedirse, agradecer, disculparse, permiso
NOTE = R("[dibujo de una flor] «Hi, Mrs. Lagos! Thank you for the book. I love it. Goodbye, see you on Monday. From Isa.»")
SORRY = R("[dibujo de un lápiz roto] «Dear Nico, I am sorry. I broke your pencil. Here is a new one. Your friend, Teo.» (broke = rompí)")
CHAT = R("[dos niños en la puerta de la sala] «Ema: Good afternoon, sir. May I come in? Teacher: Yes, you may. Ema: Thank you.» (sir = señor, may I = ¿puedo?)")

lesson(
    OA, 1,
    "Los textos escritos en cada ejercicio, con su dibujo descrito, y lápiz.",
    "Aprenderé a reconocer en notas y diálogos escritos cuándo alguien saluda, se despide, agradece, se disculpa o pide permiso.",
    ["Conozco hello y bye.", "Sé que las notas tienen un destinatario y una firma."],
    [
        "Antes de leer, mira el apoyo visual y pregúntate quién escribe, para quién y para qué. En una nota, el comienzo saluda al destinatario (Hi, Dear) y el final despide y firma (Goodbye, See you, From, Your friend). Dear significa «querido» o «estimado».",
        "Cada función tiene sus expresiones. Para saludar: Hello, Hi, Good morning (en la mañana), Good afternoon (en la tarde). Para despedirse: Goodbye, Bye, See you, Good night (al irse a dormir). Para agradecer: Thank you o Thanks, y se responde You're welcome. Para disculparse: I am sorry.",
        "Para pedir permiso se pregunta con Can I o, de manera más formal, May I: May I go to the bathroom? Se contesta Yes, you may o Sorry, not now. Agregar please hace la petición más amable. Reconocer la expresión te dice cuál es el propósito del texto.",
    ],
    [("Dear", "querido, estimado"), ("Good afternoon", "buenas tardes"), ("Thank you", "gracias"), ("I am sorry", "lo siento"), ("May I…?", "¿puedo…? (pedir permiso)"), ("You're welcome", "de nada")],
    [
        ("Descubrir el propósito", NOTE + "¿Para qué escribe Isa?", ["Miro el comienzo: saluda a Mrs. Lagos.", "Veo Thank you for the book.", "Termina con una despedida."], "Para agradecer el libro"),
        ("Reconocer un permiso", CHAT + "¿Qué pide Ema?", ["Busco May I, que pide permiso.", "Sigue come in, entrar."], "Permiso para entrar"),
    ],
    [
        ("Usar Good night para saludar al llegar en la tarde.", "En español «buenas noches» sirve para saludar y despedirse.", "En inglés Good night se usa para despedirse."),
        ("Pedir permiso diciendo solo I go to the bathroom.", "Eso informa, pero no pregunta.", "Empieza con May I o Can I y termina con please."),
    ],
    [
        (SORRY + "¿Para qué escribe Teo? a) para disculparse b) para invitar a una fiesta c) para pedir un libro", "a) para disculparse", "Escribe I am sorry."),
        (NOTE + "¿Cómo se despide Isa? a) Hi, Mrs. Lagos b) Goodbye, see you on Monday c) Thank you", "b) Goodbye, see you on Monday", "Es la frase de cierre."),
        (CHAT + "¿Cómo saluda Ema? a) Good night b) Goodbye c) Good afternoon", "c) Good afternoon", "Así comienza el diálogo."),
    ],
    [
        (SORRY + "¿Por qué pide disculpas? a) porque perdió un libro b) porque rompió un lápiz c) porque llegó tarde", "b) porque rompió un lápiz", "Dice I broke your pencil."),
        (NOTE + "¿Quién recibe la nota? a) Isa b) Monday c) Mrs. Lagos", "c) Mrs. Lagos", "El saludo nombra a quien la recibe."),
        (CHAT + "¿Qué responde el profesor? a) que sí puede b) que no puede c) que espere hasta el lunes", "a) que sí puede", "Contesta Yes, you may."),
    ],
    [
        ("Quieres abrir la ventana en clases. ¿Qué escribes en tu papelito? a) You open the window b) I am sorry, window c) May I open the window, please", "c) May I open the window, please", "Pide permiso de forma amable."),
        ("Tu abuela te regala una bufanda. ¿Qué escribes? a) Thank you for the scarf b) I am sorry for the scarf c) May I scarf", "a) Thank you for the scarf", "Agradece el regalo."),
        ("Alguien escribe «Thanks for your help!». ¿Qué respuesta corresponde? a) I am sorry b) You're welcome c) Good night", "b) You're welcome", "Es la respuesta a un agradecimiento."),
    ],
    [
        (SORRY + "¿Qué muestra que Teo quiere arreglar la situación? a) ofrece un lápiz nuevo b) usa la palabra Dear c) firma su nombre", "a) ofrece un lápiz nuevo", "Here is a new one repara el daño."),
        ("Un mensaje dice «Good night, Mum. See you tomorrow.» ¿Cuándo se escribió probablemente? a) al llegar del colegio b) antes de dormir c) en el desayuno", "b) antes de dormir", "Good night es despedida nocturna."),
    ],
    [
        (R("[cartel junto a un computador] «Please ask before you use the computer.»") + "¿Qué debes escribir o decir primero? a) Thank you for the computer b) Goodbye, computer c) Can I use the computer, please", "c) Can I use the computer, please", "El cartel exige pedir permiso."),
        (R("[tarjeta con globos] «Dear Sol, thank you for coming to my party. I am sorry the cake was small. Bye! Lu»") + "¿Cuántas de estas funciones aparecen: agradecer, disculparse, despedirse? a) solo una b) las tres c) solo dos", "b) las tres", "Están thank you, I am sorry y Bye."),
    ],
    [(R("[correo corto] «Hello, Coach. I am sorry, I can't come today. I am sick. See you on Friday. Rafa» (coach = entrenador, sick = enfermo)") + "Eres el entrenador. ¿Qué entiendes? a) Rafa irá hoy y faltará el viernes b) Rafa pide permiso para irse antes c) Rafa no irá hoy y volverá el viernes", "c) Rafa no irá hoy y volverá el viernes", "Dice can't come today y See you on Friday.")],
    [
        ("¿Qué expresión pide permiso? a) May I b) Thank you c) Goodbye", "a) May I", "Introduce una petición."),
        ("¿Qué significa «I am sorry»? a) de nada b) con permiso para comer c) lo siento", "c) lo siento", "Sirve para disculparse."),
        ("¿Con qué se puede cerrar una nota? a) See you b) Dear c) Good morning", "a) See you", "Es una despedida."),
    ],
    task("Elige una situación y escribe una nota de 3 o 4 líneas con saludo, mensaje y despedida: (1) agradecer a la bibliotecaria, Mrs. Díaz, por un cuento; (2) disculparte con Martín por olvidar su pelota; (3) pedir permiso a tu papá para ir al parque. Decórala con un dibujo.",
         "Dear Martín, I am sorry. I forgot your ball at home. I can bring it on Tuesday. See you!",
         ["Tiene saludo y despedida.", "La expresión central corresponde a la situación elegida.", "Se entiende para quién es."],
         "La nota escrita y decorada.",
         ["Usar thank you cuando había que disculparse.", "Olvidar la firma o el destinatario."],
         "Lean la nota como si fueran quien la recibe y digan qué quiere."),
    "Señala en las notas de la clase el saludo y la despedida.",
    "Deja un mensaje amable escrito en inglés a una persona de tu casa.",
)

# ------------------------------------------------------------------ clase 2: información personal y familiar, posesiones
CARD = R("[tarjeta de socio con una foto] «Name: Amanda Pinto. Age: 11. City: Temuco. Favourite sport: basketball. Pet: a parrot.» (parrot = loro)")
FAMILY = R("[dibujo de una familia] «This is my family. My father's name is Hugo. My mother is a driver. I have one brother. His name is Joel. Our cat is Luna.» (driver = conductora)")
BOXES = R("[tres mochilas con nombres] «This green bag is Ana's. Leo is here: the black bag is his. The pink bag is mine.» (mine = mía, his = de él, here = aquí)")

lesson(
    OA, 2,
    "Las fichas y textos de los ejercicios, y lápiz.",
    "Aprenderé a pedir y entregar información personal y de la familia leyendo fichas y textos, y a reconocer de quién es cada cosa.",
    ["Reconozco saludos y despedidas escritos.", "Conozco palabras como mother, father, brother y sister."],
    [
        "Las fichas ordenan datos con etiquetas: Name (nombre), Age (edad), City (ciudad), Favourite sport (deporte favorito). Primero lee la etiqueta y luego el dato que está al lado. Las preguntas que piden esos datos son What's your name?, How old are you? y Where do you live?",
        "Para responder: My name is…, I am eleven, I live in… Para hablar de otra persona cambia la forma: His name is (el nombre de él), Her name is (el de ella), He is, She lives. Con la familia se usa mucho have: I have one brother; ella tiene se dice she has.",
        "Las posesiones se expresan de varias maneras. Con apóstrofo y s: Ana's bag es la mochila de Ana. Con palabras antes del nombre: my, your, his, her, our (mi, tu, de él, de ella, nuestro). Y con palabras que van solas: mine (mío) y yours (tuyo). Para preguntar de quién es algo: Whose bag is this?",
    ],
    [("age", "edad"), ("How old are you?", "¿cuántos años tienes?"), ("his / her", "de él / de ella"), ("our", "nuestro"), ("mine", "mío, mía"), ("Whose…?", "¿de quién…?"), ("has", "tiene (él o ella)")],
    [
        ("Leer una ficha", CARD + "¿Cuántos años tiene Amanda y dónde vive?", ["Busco la etiqueta Age: 11.", "Busco City: Temuco."], "Tiene 11 años y vive en Temuco"),
        ("Saber de quién es", BOXES + "¿De quién es la mochila verde?", ["Busco green bag.", "Dice Ana's: es de Ana."], "De Ana"),
    ],
    [
        ("Usar his para una niña.", "En español «su» sirve para todos.", "Usa her para ella y his para él."),
        ("Responder How old are you con I have eleven years.", "Se traduce desde el español.", "En inglés la edad va con am: I am eleven."),
    ],
    [
        (CARD + "¿Cuál es la mascota de Amanda? a) un gato b) un loro c) un perro", "b) un loro", "La ficha dice Pet: a parrot."),
        (FAMILY + "¿Cómo se llama el papá? a) Hugo b) Joel c) Luna", "a) Hugo", "Se lee My father's name is Hugo."),
        (BOXES + "¿De qué color es la mochila de quien escribe? a) verde b) rosada c) negra", "b) rosada", "Mine indica que es suya."),
    ],
    [
        (FAMILY + "¿En qué trabaja la mamá? a) es doctora b) es profesora c) es conductora", "c) es conductora", "Dice My mother is a driver."),
        (CARD + "¿Qué pregunta se responde con «Temuco»? a) How old are you b) Where do you live c) What's your name", "b) Where do you live", "Temuco es un lugar."),
        (FAMILY + "¿Qué significa «Our cat is Luna»? a) tu gata mira la luna b) mi gata está bajo la luna c) nuestra gata se llama Luna", "c) nuestra gata se llama Luna", "Our es nuestro o nuestra."),
    ],
    [
        (CARD + "Completa: «___ favourite sport is basketball» al hablar de Amanda. a) Her b) His c) My", "a) Her", "Se habla de ella."),
        ("Completa: «My sister ___ a blue bike». a) have b) is c) has", "c) has", "Con she se usa has."),
        ("¿Cómo preguntas de quién es un cuaderno? a) Whose notebook is this b) Who is notebook this c) Where is this notebook", "a) Whose notebook is this", "Whose pregunta por el dueño."),
    ],
    [
        (BOXES + "Otro niño toma por error la mochila rosada. ¿Qué le diría quien escribió el texto? a) That is yours b) That is mine c) That is Ana's", "b) That is mine", "La rosada pertenece a quien escribe."),
        (FAMILY + "¿Cuántas personas se nombran o mencionan además de quien escribe? a) tres b) dos c) cinco", "a) tres", "Padre, madre y hermano; Luna es una gata."),
    ],
    [
        ("Corrige: «I have twelve years». a) I has twelve b) I am twelve c) I am have twelve", "b) I am twelve", "La edad se dice con am."),
        (R("[etiqueta en una lonchera] «This lunch box belongs to Bruno. He is in class 5 B.» (belongs to = es de)") + "¿Qué frase dice lo mismo que la primera? a) Bruno has no lunch box b) It is her lunch box c) It is Bruno's lunch box", "c) It is Bruno's lunch box", "El apóstrofo con s marca al dueño."),
    ],
    [(R("[formulario del taller de pintura] «Name: ___ . Age: ___ . Adult's phone number: ___ .» (phone number = número de teléfono)") + "Completas el formulario de un personaje, Tomi, de 10 años. ¿Qué va en Age? a) Tomi b) 10 c) painting", "b) 10", "Age pide la edad.")],
    [
        ("¿Qué significa «How old are you?» a) pregunta cómo estás b) pregunta de dónde eres c) pregunta cuántos años tienes", "c) pregunta cuántos años tienes", "Old se refiere a la edad."),
        ("¿Qué palabra usas para «de él»? a) his b) her c) our", "a) his", "His es el posesivo masculino."),
        ("«It is mine» significa… a) es tuyo b) es de ella c) es mío", "c) es mío", "Mine reemplaza a my más la cosa."),
    ],
    task("Crea la ficha de un personaje inventado (no uses datos reales tuyos). Elige: Rocco, un astronauta; Lila, una veterinaria; o Max, un chef. Escribe Name, Age, City, Pet y Favourite sport, dibújalo y agrega dos frases: una con His o Her y otra con has.",
         "Name: Lila. Age: 30. City: Iquique. Pet: a turtle. Favourite sport: swimming. Her pet is slow. She has a green bag.",
         ["Completa las cinco etiquetas.", "Usa his o her según el personaje.", "Usa has correctamente."],
         "La ficha con dibujo y dos frases.",
         ["Escribir datos personales reales.", "Usar have con she o he."],
         "Intercambien fichas y respondan How old y Where sobre el personaje."),
    "Di de quién son tres objetos de la mesa con apóstrofo y s.",
    "Presenta a un familiar inventado con cuatro frases.",
)

# ------------------------------------------------------------------ clase 3: instrucciones
MASK = R("[cuatro dibujos numerados] «How to make a paper mask: 1. Draw a face on cardboard. 2. Cut it with safety scissors. Ask an adult to help. 3. Paint it. 4. Tie a string.» (cardboard = cartón, scissors = tijeras, tie = amarra, string = cordel)")
RULES = R("[cartel de biblioteca con íconos] «Library rules: Be quiet. Don't eat here. Return the books on time. Don't run.» (return = devuelve, on time = a tiempo)")
SEED = R("[dibujo de un vaso plástico con tierra] «Put soil in a cup. Make a small hole. Put a bean in the hole. Cover it. Water it a little every two days.» (soil = tierra, hole = hoyo, cover = tapa)")

lesson(
    OA, 3,
    "Los instructivos y carteles de los ejercicios y lápiz.",
    "Aprenderé a leer instrucciones para seguirlas en orden y a dar instrucciones sencillas.",
    ["Puedo leer fichas y notas cortas.", "Conozco verbos como draw, paint y put."],
    [
        "Una instrucción dice qué hacer. En inglés empieza normalmente con el verbo, sin sujeto: Draw a face, Paint it, Put soil in a cup. Para prohibir se pone Don't delante: Don't run, Don't eat here. Agregar please la hace más amable: Open your book, please.",
        "El orden importa. Los números muestran la secuencia y también las palabras first (primero), then (después), next (luego) y finally (al final). Antes de hacer algo, lee todos los pasos y mira los dibujos: así sabes qué materiales necesitas.",
        "La palabra it reemplaza algo ya nombrado. En Cut it, it es el cartón con la cara; en Cover it, es el hoyo con el poroto. Para entender it, vuelve a la frase anterior. Cuando des instrucciones, usa una acción por frase y comprueba que otra persona pueda seguirlas.",
    ],
    [("draw", "dibuja"), ("cut", "corta (aquí, con tijeras de punta redonda)"), ("put", "pon"), ("don't", "no (para prohibir)"), ("first / then", "primero / después"), ("finally", "al final")],
    [
        ("Seguir el orden", MASK + "¿Qué se hace justo antes de pintar?", ["Busco Paint it: es el paso 3.", "Miro el paso 2, que está antes."], "Cortar la máscara con ayuda de un adulto"),
        ("Dar una instrucción", "Quieres pedir a alguien que cierre la puerta con amabilidad.", ["Empiezo con el verbo: Close.", "Agrego the door y please."], "Close the door, please"),
    ],
    [
        ("Leer solo el primer paso y empezar.", "Se quiere terminar pronto.", "Lee todos los pasos antes de comenzar."),
        ("Escribir You to open para dar una orden.", "Se busca un sujeto como en otras frases.", "Empieza directamente con el verbo: Open."),
    ],
    [
        (MASK + "¿Cuál es el primer paso? a) dibujar una cara en cartón b) pintarla c) amarrar un cordel", "a) dibujar una cara en cartón", "El número 1 dice Draw a face."),
        (RULES + "¿Qué está prohibido? a) devolver libros b) comer allí c) estar en silencio", "b) comer allí", "El cartel dice Don't eat here."),
        (SEED + "¿Qué se pone dentro del hoyo? a) un poroto b) una piedra c) un lápiz", "a) un poroto", "Se lee Put a bean in the hole."),
    ],
    [
        (SEED + "¿Cada cuánto se riega? a) dos veces al día b) cada dos días c) una vez al mes", "b) cada dos días", "Every two days significa cada dos días."),
        (MASK + "¿En qué paso se pide ayuda de un adulto? a) al dibujar b) al pintar c) al cortar", "c) al cortar", "La petición acompaña al paso 2."),
        (SEED + "En «Cover it», ¿a qué se refiere «it»? a) al agua b) al hoyo con el poroto c) a la mesa", "b) al hoyo con el poroto", "Es lo nombrado justo antes."),
    ],
    [
        ("Completa: «___ your name at the top of the page». a) Writes b) Writing c) Write", "c) Write", "La instrucción usa el verbo base."),
        (RULES + "Un niño corre entre los estantes. ¿Qué instrucción le recuerdas? a) Don't run b) Be quiet c) Return the books", "a) Don't run", "Es la regla sobre correr."),
        ("Ordena: 1 Finally, dry your hands. 2 First, wet your hands. 3 Then, use soap. a) 1, 2, 3 b) 2, 3, 1 c) 3, 2, 1", "b) 2, 3, 1", "First, then y finally fijan la secuencia."),
    ],
    [
        (SEED + "¿Qué pasaría si riegas antes de poner la tierra? a) la planta crecería el doble b) no cambiaría ningún paso c) no se estarían siguiendo los pasos en orden", "c) no se estarían siguiendo los pasos en orden", "El riego es el último paso."),
        (MASK + "¿Qué material NO aparece en las instrucciones? a) pegamento b) cartón c) cordel", "a) pegamento", "Se nombran cartón, tijeras, pintura y cordel."),
    ],
    [
        ("Corrige: «Don't to touch the wet paint». a) Don't touching the wet paint b) Don't touch the wet paint c) Not touch the wet paint", "b) Don't touch the wet paint", "Después de Don't va el verbo base."),
        (R("[plano con flechas] «Go straight. Turn left at the tree. The bench is next to the fountain.» (straight = derecho, fountain = pileta)") + "Al llegar al árbol, ¿qué haces? a) doblar a la izquierda b) doblar a la derecha c) volver atrás", "a) doblar a la izquierda", "Turn left significa dobla a la izquierda."),
    ],
    [(RULES + "Terminaste tu libro prestado y ya es la fecha. Según el cartel, ¿qué haces? a) lo guardas en tu casa b) lo devuelves c) lo regalas a un amigo", "b) lo devuelves", "El cartel pide Return the books on time.")],
    [
        ("¿Con qué palabra suele empezar una instrucción? a) con un color b) con un nombre propio c) con un verbo", "c) con un verbo", "Por ejemplo draw, put u open."),
        ("¿Qué significa «finally»? a) primero b) al final c) nunca", "b) al final", "Señala el último paso."),
        ("¿Cómo se prohíbe correr? a) No running you b) Run not c) Don't run", "c) Don't run", "Don't va antes del verbo."),
    ],
    task("Escribe un instructivo de tres o cuatro pasos para una de estas tareas: ordenar tu mochila, preparar la mesa con platos plásticos o plegar un barco de papel. Usa first, then y finally, incluye una prohibición con Don't y dibuja cada paso.",
         "First, take everything out of your bag. Then, put the books in. Next, put the pencil case in the small pocket. Finally, close the bag. Don't put food with the books.",
         ["Cada paso empieza con un verbo.", "El orden es lógico y usa palabras de secuencia.", "Incluye una prohibición."],
         "El instructivo ilustrado.",
         ["Juntar varias acciones en un paso.", "Saltarse un paso necesario."],
         "Pidan a alguien que siga el instructivo tal como está escrito."),
    "Un adulto lee una instrucción de la clase y tú la actúas.",
    "Escribe dos reglas de tu pieza, una afirmativa y una con Don't.",
)

# ------------------------------------------------------------------ clase 4: describir personas, objetos, posición, lugares
ROOM = R("[dibujo de una sala de estar] «There is a sofa next to the window. A small table is in front of the sofa. There are two books on the table. The cat is under the table.»")
LOST = R("[cartel con foto de un perro] «LOST DOG. His name is Coco. He is small and brown. He has long ears and a white tail. He is wearing a red collar.» (lost = perdido, ears = orejas, collar = collar)")
SQUARE = R("[mapa de una plaza] «Our square is beautiful. The church is behind the square. The bakery is on the left of the school. The school is across from the square.» (church = iglesia, bakery = panadería, across from = al frente de)")

lesson(
    OA, 4,
    "Los textos y planos de los ejercicios, papel y lápices de colores.",
    "Aprenderé a leer y escribir descripciones de personas, animales, objetos, posiciones y lugares.",
    ["Sé reconocer colores y tamaños.", "Puedo seguir instrucciones escritas."],
    [
        "Para describir cómo es alguien o algo se usa is con adjetivos: He is small and brown; y has para sus partes: He has long ears. El adjetivo va antes del nombre: a white tail. En las personas se puede decir She is tall, She has short hair (pelo corto) o He is wearing glasses (usa lentes).",
        "Para decir qué hay en un lugar se usa there is con una cosa y there are con dos o más: There is a sofa, There are two books. Para ubicar se usan on (sobre), in (dentro), under (debajo), next to (al lado), in front of (delante), behind (detrás), between (entre) y across from (al frente).",
        "Al leer una descripción, dibuja mentalmente y fíjate en los detalles que distinguen: si hay dos perros café, el collar rojo puede ser la clave. Los carteles combinan foto y texto; usa ambos, pero responde con lo que está escrito.",
    ],
    [("there is / there are", "hay (uno / varios)"), ("tail", "cola"), ("ears", "orejas"), ("next to", "al lado de"), ("across from", "al frente de"), ("tall / short", "alto / bajo o corto"), ("glasses", "lentes")],
    [
        ("Reunir rasgos", LOST + "Describe cómo es Coco.", ["Tamaño y color: small and brown.", "Partes: long ears, white tail.", "Accesorio: red collar."], "Pequeño, café, orejas largas, cola blanca y collar rojo"),
        ("Ubicar", ROOM + "¿Dónde están los libros?", ["Busco books en el texto.", "Dice on the table."], "Sobre la mesa"),
    ],
    [
        ("Escribir There is two books.", "Se usa la misma forma para uno y varios.", "Con dos o más escribe there are."),
        ("Poner el color después del nombre: a tail white.", "Se sigue el orden del español.", "En inglés el adjetivo va antes: a white tail."),
    ],
    [
        (LOST + "¿De qué color es la cola? a) blanca b) café c) roja", "a) blanca", "Se lee a white tail."),
        (ROOM + "¿Dónde está el gato? a) sobre el sofá b) junto a la ventana c) debajo de la mesa", "c) debajo de la mesa", "Under significa debajo."),
        (SQUARE + "¿Qué está detrás de la plaza? a) la iglesia b) la escuela c) la panadería", "a) la iglesia", "The church is behind the square."),
    ],
    [
        (LOST + "¿Qué lleva puesto Coco? a) un chaleco blanco b) un collar rojo c) un gorro café", "b) un collar rojo", "Dice He is wearing a red collar."),
        (ROOM + "¿Qué está al lado de la ventana? a) el sofá b) el gato c) los libros", "a) el sofá", "La primera frase usa next to."),
        (SQUARE + "¿Qué está al frente de la plaza? a) la iglesia b) la escuela c) un hospital", "b) la escuela", "Across from indica al frente."),
    ],
    [
        ("Completa: «___ three chairs in the kitchen». a) There is b) It is c) There are", "c) There are", "Tres sillas son varias."),
        (R("[dos niñas dibujadas] «Mara is tall and has curly hair. Lili is short and wears glasses.» (curly = crespo)") + "¿Cuál niña usa lentes? a) Mara b) Lili c) las dos", "b) Lili", "La segunda frase habla de glasses."),
        ("Corrige: «She has a bag blue». a) She has blue a bag b) She is a bag blue c) She has a blue bag", "c) She has a blue bag", "El color va antes del nombre."),
    ],
    [
        (LOST + "Ves un perro pequeño, café, con collar azul y orejas cortas. ¿Es Coco según el cartel? a) no, no coinciden las orejas ni el collar b) sí, porque es café c) sí, porque es pequeño", "a) no, no coinciden las orejas ni el collar", "Hay que comparar todos los rasgos."),
        (SQUARE + "¿Qué dato muestra el texto sobre la panadería? a) está dentro de la iglesia b) está lejos del pueblo c) está a la izquierda de la escuela", "c) está a la izquierda de la escuela", "Se lee on the left of the school."),
    ],
    [
        (ROOM + "Si el gato salta encima de la mesa, ¿cuál frase es correcta ahora? a) The cat is on the table b) The cat is under the table c) The cat is in front of the window", "a) The cat is on the table", "Encima se expresa con on."),
        (R("[aviso de objetos perdidos] «A round green lunch box with a yellow star. It is on the second shelf.» (round = redonda, shelf = repisa)") + "¿Cuál es la caja descrita? a) cuadrada, verde, con estrella amarilla b) redonda, verde, con estrella amarilla c) redonda, amarilla, con estrella verde", "b) redonda, verde, con estrella amarilla", "Coinciden forma, color y adorno."),
    ],
    [(SQUARE + "Un visitante quiere comprar pan. Está frente a la escuela. ¿Hacia qué lado de la escuela debe ir? a) a la izquierda b) a la derecha c) detrás de la plaza", "a) a la izquierda", "La panadería está on the left of the school.")],
    [
        ("¿Cuándo se usa «there is»? a) para varias cosas b) para una sola cosa c) para una persona que habla", "b) para una sola cosa", "Es la forma singular de hay."),
        ("¿Qué significa «behind»? a) delante de b) entre c) detrás de", "c) detrás de", "Indica la parte de atrás."),
        ("¿Cuál está bien escrita? a) He have long ears b) He has long ears c) He has ears long", "b) He has long ears", "Con he va has y el adjetivo antes."),
    ],
    task("Dibuja un lugar (tu pieza ideal, una plaza o una sala) y escribe cuatro frases: una con there is, una con there are y dos con posiciones distintas. Luego describe a un personaje del dibujo con is y has.",
         "There is a blue bed. There are two lamps. The ball is under the bed. The desk is next to the door. The boy is tall and he has black hair.",
         ["Usa there is y there are correctamente.", "Dos posiciones coinciden con el dibujo.", "Describe al personaje con is y has."],
         "El dibujo y sus frases.",
         ["Usar posiciones que el dibujo no muestra.", "Poner el color después del nombre."],
         "Otra persona dibuja a partir de sus frases y comparan."),
    "Esconde un objeto y di dónde está con under, on o behind.",
    "Escribe un cartel de un juguete perdido con tres rasgos.",
)

# ------------------------------------------------------------------ clase 5: acciones cotidianas, clima, gustos y cantidades
BLOG = R("[página con foto de un niño y un reloj] «Hi! I am Gael. I get up at seven. I have breakfast and walk to school. In the afternoon I do my homework. I like drawing, but I prefer playing chess.» (chess = ajedrez)")
WEATHER = R("[tabla con íconos] «Arica: sunny, 24 degrees. Santiago: cloudy, 15 degrees. Puerto Montt: rainy, 10 degrees.» (degrees = grados)")
LIST = R("[lista de compras para un picnic] «We need six bread rolls, two bottles of juice, some cherries and a lot of napkins. We don't need any plates.» (cherries = cerezas, bread rolls = panes, napkins = servilletas, plates = platos)")

lesson(
    OA, 5,
    "Las páginas, tablas y listas de los ejercicios, y lápiz.",
    "Leeré con autonomía textos sobre acciones cotidianas, clima, gustos y cantidades, y usaré lo aprendido en las demás funciones.",
    ["Sé reconocer saludos, datos personales, instrucciones y descripciones.", "Conozco palabras del clima."],
    [
        "Las acciones de todos los días se cuentan en presente: I get up, I have breakfast, I walk to school. Con he o she el verbo lleva s: Gael gets up. Las palabras de tiempo ordenan el día: in the morning, in the afternoon, at night, at seven.",
        "El clima se describe con It is sunny, cloudy, rainy o cold, y la temperatura con degrees (grados). En una tabla, lee primero el nombre de la ciudad y después sus datos en la misma línea. Los gustos se expresan con like, love, prefer y don't like, seguidos de un nombre o de una acción con -ing.",
        "Para cantidades se usan números, some (algunos o algo de), a lot of (muchos) y any en negaciones y preguntas: We don't need any plates significa que no necesitamos ningún plato. How many pregunta cuántos. Antes de leer, mira el formato: una página personal, una tabla o una lista; así sabes dónde buscar.",
    ],
    [("get up", "levantarse"), ("homework", "tareas"), ("degrees", "grados"), ("some", "algunos, algo de"), ("a lot of", "muchos, mucho"), ("any", "ningún (en negación)"), ("How many?", "¿cuántos?")],
    [
        ("Leer una tabla de clima", WEATHER + "¿En qué ciudad llueve?", ["Busco la palabra rainy.", "Está en la línea de Puerto Montt."], "En Puerto Montt"),
        ("Contar de otra persona", BLOG + "Escribe qué hace Gael a las siete usando he.", ["La frase original es I get up at seven.", "Con he se agrega s a get."], "He gets up at seven"),
    ],
    [
        ("Entender any como «algunos» en una frase negativa.", "Se confunde con some.", "Con don't, any indica que no hace falta ninguno."),
        ("Olvidar la s al hablar de he o she.", "Se copia la frase escrita con I.", "Cambia get por gets, walk por walks."),
    ],
    [
        (BLOG + "¿Cómo va Gael a la escuela? a) en bus b) en bicicleta c) caminando", "c) caminando", "Escribe walk to school."),
        (WEATHER + "¿Cuántos grados hay en Santiago? a) 15 b) 24 c) 10", "a) 15", "Está en la línea de Santiago."),
        (LIST + "¿Cuántas botellas de jugo necesitan? a) seis b) ninguna c) dos", "c) dos", "Se lee two bottles of juice."),
    ],
    [
        (BLOG + "¿Qué prefiere Gael? a) jugar ajedrez b) dibujar c) hacer tareas", "a) jugar ajedrez", "But I prefer muestra la actividad que elige."),
        (LIST + "¿Qué NO necesitan? a) servilletas b) platos c) cerezas", "b) platos", "Dice We don't need any plates."),
        (BLOG + "¿Cuándo hace las tareas? a) en la tarde b) en la mañana c) antes del desayuno", "a) en la tarde", "Se lee In the afternoon."),
    ],
    [
        (WEATHER + "Alguien viaja a la ciudad más calurosa de la tabla. ¿A cuál va? a) Santiago b) Arica c) Puerto Montt", "b) Arica", "Tiene la temperatura más alta, 24 grados."),
        ("Completa: «My sister ___ her teeth at night» (brush her teeth = lavarse los dientes). a) brush b) brushing c) brushes", "c) brushes", "Con she el verbo lleva terminación."),
        ("Completa: «___ apples are there? There are five.» a) How much b) How many c) How old", "b) How many", "Se pregunta por cosas que se cuentan."),
    ],
    [
        (WEATHER + "¿Qué diferencia de temperatura hay entre Arica y Puerto Montt? a) 9 grados b) 34 grados c) 14 grados", "c) 14 grados", "A 24 grados se le restan 10."),
        (LIST + "¿Por qué no sirve escribir «We need any plates»? a) porque any necesita aquí una negación b) porque plates es singular c) porque need es un color", "a) porque any necesita aquí una negación", "La frase correcta es We don't need any plates."),
    ],
    [
        ("Corrige: «He like play football». a) He like playing football b) He likes plays football c) He likes playing football", "c) He likes playing football", "He pide likes y después va la forma con -ing."),
        (R("[mensaje con foto de nubes] «It is cold and rainy here. I am not going to the park. I am reading at home and I love it. Bye! Vale»") + "¿Qué frase resume bien el mensaje? a) hace mal tiempo y ella disfruta leyendo en casa b) hace calor y ella lee en el parque c) llueve y ella está aburrida en la escuela", "a) hace mal tiempo y ella disfruta leyendo en casa", "Une el clima, el lugar y el gusto."),
    ],
    [(WEATHER + "Preparas la maleta para Puerto Montt según la tabla. ¿Qué es lo más útil? a) un traje de baño b) un impermeable c) un quitasol", "b) un impermeable", "La tabla indica lluvia.")],
    [
        ("¿Qué pregunta «How many?» a) cuántos b) cuándo c) de quién", "a) cuántos", "Pide una cantidad."),
        ("¿Qué significa «a lot of»? a) pocos b) muchos c) ninguno", "b) muchos", "Indica gran cantidad."),
        ("¿Cuál es una acción cotidiana? a) cloudy b) Santiago c) have breakfast", "c) have breakfast", "Es algo que se hace cada día."),
    ],
    task("Escribe la página personal de un personaje inventado: saludo, dos acciones del día con hora, el clima de hoy en su ciudad, un gusto, una preferencia, una cantidad de algo que posee y una despedida. Agrega dibujos.",
         "Hello! I am Nora. I get up at eight and I have lunch at one. It is windy in my town. I like music, but I prefer dancing. I have three hats. Bye!",
         ["Incluye saludo y despedida.", "Cuenta dos acciones con hora y el clima.", "Expresa gusto, preferencia y cantidad."],
         "La página escrita e ilustrada.",
         ["Escribir datos personales reales.", "Copiar el ejemplo sin cambiar nada."],
         "Subrayen cada función con un color distinto y revisen cuál falta."),
    "Relee un texto de la clase y rodea las palabras de tiempo.",
    "Haz una lista de compras en inglés con números, some y a lot of.",
)

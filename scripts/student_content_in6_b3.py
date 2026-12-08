"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 08 (reaccionar a textos: opiniones, sentimientos, conexiones)."""
from __future__ import annotations

from student_content_in6_b import A, C, L, task

OA = "IN06 OA 08"
MAT = "Los textos escritos en este cuaderno, lápiz y una hoja. Para la parte oral, una persona de tu casa que escuche."

# ------------------------------------------------------------------ clase 1
CLUB = "«Our school has a new chess club. It meets on Wednesdays after class. Beginners can learn the rules, and older students help them. Many children say it is quiet and fun.» (chess = ajedrez, beginners = principiantes, quiet = tranquilo)"
ROBOT = "«Rita built a small robot with boxes and bottle caps. It could not walk, but it had big shiny eyes. Her little brother named it Chispa and put it next to his bed.» (built = construyó, caps = tapas, shiny = brillantes, named = llamó)"

L(OA, 1, MAT,
  "Aprenderé a dar una opinión sobre un texto leído y a justificarla con una razón tomada del texto. Sirve para decir qué te pareció algo sin quedarte solo en «me gusta».",
  ["Conozco like y don't like.", "Sé leer un texto breve y encontrar datos."],
  ["Una opinión dice lo que piensas. No es un dato: dos personas pueden opinar distinto del mismo texto. En inglés se anuncia con I think... (creo que), In my opinion... (en mi opinión) o I like / I don't like...",
   "Una buena opinión lleva razón con because (porque): I like the story because Rita is creative. La razón debe apoyarse en algo que el texto dice, para que otra persona la pueda comprobar.",
   "Para opinar usa adjetivos: interesting (interesante), funny (gracioso), boring (aburrido), useful (útil), clever (ingenioso). Distingue entre hecho (fact), que está en el texto, como The club meets on Wednesdays, y opinión, como I think chess is fun."],
  [("opinion", "opinión"), ("fact", "hecho"), ("I think", "yo creo que"), ("because", "porque"), ("interesting", "interesante"), ("clever", "ingenioso"), ("useful", "útil")],
  [("Hecho u opinión", CLUB + " ¿«I think the club is great» es hecho u opinión?", ["La frase empieza con I think.", "Expresa lo que alguien piensa."], "Opinión"),
   ("Opinar con razón", ROBOT + " Da una opinión sobre Rita con una razón.", ["Elijo un adjetivo: clever.", "Busco una acción del texto: built a robot with boxes."], "I think Rita is clever because she built a robot with boxes")],
  [("Decir solo «I like it» sin razón.", "Nadie sabe qué te gustó ni por qué.", "Agrega because y un detalle del texto."),
   ("Escribir I am think.", "think es un verbo y no necesita am.", "Escribe I think.")],
  [C(CLUB + " ¿Cuál es un hecho del texto?", "El texto afirma el día de reunión.", "The club meets on Wednesdays", "I think chess is boring", "In my opinion, Mondays are better"),
   C("¿Qué expresión anuncia una opinión?", "In my opinion introduce lo que se piensa.", "In my opinion", "On Wednesdays", "After class"),
   C("¿Qué significa useful?", "Useful describe algo que sirve.", "útil", "ruidoso", "aburrido")],
  [C(ROBOT + " ¿Cuál opinión está apoyada por el texto?", "El texto muestra que usó cajas y tapas.", "I think Rita is creative because she used boxes and caps", "I think Rita is creative because she can fly", "I think Rita is creative because she owns a shop"),
   C(CLUB + " ¿Qué razón del texto apoya que el club sirve a principiantes?", "Los mayores ayudan a quienes comienzan.", "older students help them", "it meets after class", "it is on Wednesdays"),
   C(ROBOT + " Ana dice «I don't like the robot because it can't walk». ¿Qué parte es la razón?", "Lo que sigue a because explica la opinión.", "it can't walk", "I don't like", "the robot")],
  [A("Completa con because o but: I like the club ___ it is quiet.", "because", "Se entrega la razón del gusto."),
   A("Ordena las palabras para formar una opinión: think / is / I / story / the / funny.", "I think the story is funny.", "El orden es sujeto, verbo y luego la idea."),
   A("Corrige el error: «I am think the robot is cute.» (cute = tierno)", "I think the robot is cute.", "think no lleva am delante.")],
  [C("Pedro opina que el club es aburrido y Sol que es divertido. ¿Qué es cierto?", "Las opiniones pueden diferir y cada una necesita razón.", "ambos pueden opinar así si dan razones", "uno de los dos miente", "el texto prohíbe dar opiniones sobre el club"),
   C(CLUB + " ¿Cuál es una razón débil porque no aparece en el texto?", "El texto no habla de comida.", "because they give free pizza", "because older students help", "because beginners can learn the rules")],
  [A(ROBOT + " Responde en inglés con una oración: In your opinion, is Chispa a good toy? Empieza con Yes o No y usa because con un dato del texto: big shiny eyes o could not walk.", "Yes, because it has big shiny eyes. (o No, because it could not walk.)", "La razón debe venir del texto."),
   C("¿Cuál oración opina y además da razón?", "Incluye opinión y because con motivo.", "I think the book is useful because it teaches rules", "The book has twenty pages and a blue cover with a title", "I think the book")],
  [C("En la biblioteca piden una opinión de un libro para recomendarlo. ¿Cuál ayuda más a otro lector?", "Explica qué ofrece el libro.", "I like it because the jokes are funny", "I like it", "It is a book that is on the second shelf")],
  [A("En Inglés: ¿qué palabra une tu opinión sobre un texto con la razón?", "because", "Introduce el motivo."),
   A("¿Un hecho depende de lo que tú pienses?", "No", "El hecho se puede comprobar en el texto."),
   A("Escribe una forma de empezar una opinión en inglés.", "I think (o In my opinion)", "Anuncian el punto de vista.")],
  task("Lee: «A boy planted a lemon tree in a pot and measured it every month.» (pot = macetero, measured = midió). Di en voz alta y luego escribe dos oraciones con tu opinión sobre el niño usando I think y because.", "I think the boy is patient because he measured the tree every month.", ["usa I think o In my opinion", "da una razón con because", "la razón sale del texto"], ["dos oraciones", "lectura oral a una persona de tu casa"], ["opinar sin razón", "inventar datos"], "Pregunta a quien te escuche si entendió por qué piensas así y mejora la razón."),
  "Clasifica en hecho u opinión tres frases que digas sobre tu cuarto.",
  "Escribe una opinión distinta a la tuya sobre el club de ajedrez, también con razón.")

# ------------------------------------------------------------------ clase 2
GRAN = "«When Tomás moved to a new city, he did not know anyone. On the first day, he sat alone. Then a girl invited him to play ball. At the end of the day, he smiled all the way home.» (moved = se mudó, anyone = nadie, alone = solo, invited = invitó)"
CAT = "«Our old cat Moño was missing for two days. We searched the street. At last we found him asleep inside the laundry basket!» (missing = desaparecido, searched = buscamos, laundry basket = canasto de ropa)"

L(OA, 2, MAT,
  "Aprenderé a expresar los sentimientos que me provoca un texto y a encontrar las pistas que los explican. Sirve para decir cómo te sentiste y entender lo que sienten los personajes.",
  ["Sé dar una opinión con because."],
  ["Los sentimientos (feelings) se expresan con I feel... (me siento), It makes me feel... (me hace sentir) o I was... Algunas palabras: happy (feliz), sad (triste), worried (preocupado), surprised (sorprendido), relieved (aliviado), lonely (solitario).",
   "Los personajes no siempre dicen lo que sienten. Las acciones son pistas: sentarse solo sugiere soledad y sonreír sugiere alegría. Buscar a una mascota sugiere preocupación.",
   "Tu sentimiento y el del personaje pueden ser distintos. Escribe The character feels... para él o ella y The story makes me feel... para ti. Después explica con because y un momento del texto."],
  [("feeling", "sentimiento"), ("worried", "preocupado"), ("surprised", "sorprendido"), ("relieved", "aliviado"), ("lonely", "solitario, que se siente solo"), ("It makes me feel", "me hace sentir")],
  [("Pista de un sentimiento", GRAN + " ¿Cómo se sentía Tomás el primer día al comienzo?", ["No conocía a nadie y estaba solo.", "Eso sugiere soledad."], "Lonely (solo)"),
   ("Mi reacción", CAT + " ¿Cómo expresar tu alivio?", ["El final muestra que lo encontraron.", "Uso It makes me feel y relieved."], "The ending makes me feel relieved because they found Moño")],
  [("Decir «It makes me feel happiness».", "Después de feel va un adjetivo, no un sustantivo.", "Escribe It makes me feel happy."),
   ("Confundir lo que siente el personaje con lo que sientes tú.", "Son dos puntos de vista.", "Usa he feels o I feel según corresponda.")],
  [C("¿Qué palabra significa preocupado?", "worried nombra la inquietud.", "worried", "surprised", "proud"),
   C(GRAN + " ¿Quién invitó a Tomás a jugar?", "El texto dice a girl invited him.", "una niña", "su abuelo", "un profesor"),
   C("¿Cuál frase expresa un sentimiento propio?", "Empieza con I feel.", "I feel surprised", "The cat is old", "We searched the street")],
  [C(CAT + " ¿Cómo se sentía probablemente la familia mientras lo buscaba?", "Buscar a la mascota perdida muestra inquietud.", "worried", "bored", "sleepy"),
   C(GRAN + " ¿Qué pista muestra que al final Tomás estaba feliz?", "Sonreír camino a casa es señal de alegría.", "he smiled all the way home", "he sat alone", "he did not know anyone"),
   C(CAT + " ¿Por qué el final puede sorprender?", "El gato dormía en un canasto de ropa.", "porque dormía en el canasto de ropa", "porque se llamaba Moño", "porque lo buscaron por toda la calle")],
  [A("Completa con happy o happiness: The ending makes me feel ___ .", "happy", "Después de feel va el adjetivo."),
   A("Corrige: «It make me feel sad.»", "It makes me feel sad.", "Con it el verbo lleva s."),
   A(CAT + " Completa en inglés con lonely o relieved: When they found Moño, they felt ___ .", "relieved", "Encontrar lo perdido produce alivio.")],
  [C(GRAN + " Una lectora dice «The story makes me feel hopeful». (hopeful = esperanzado). ¿Qué momento lo explica mejor?", "La invitación muestra que las cosas mejoran.", "when the girl invites him", "when he moves", "when he sits alone"),
   C("¿Cuál respuesta separa bien lo del personaje y lo del lector?", "Nombra por separado a Tomás y a quien lee.", "Tomás feels happy, and I feel calm", "Tomás I feel happy", "I am Tomás feel")],
  [C(CAT + " Un compañero responde «I feel angry because Moño was found». ¿Qué falla?", "Encontrarlo es algo bueno, así que la razón no explica el enojo.", "la razón no calza con el sentimiento", "falta el nombre del gato", "angry no es una palabra inglesa"),
   A(GRAN + " Escribe en inglés cómo se sintió Tomás al final y su pista, usando: happy / smiled.", "He felt happy because he smiled all the way home.", "El adjetivo se apoya en una acción del texto.")],
  [C("Tu amiga lee un cuento donde un perro espera a su dueño en la puerta y al final llega. Quiere contar que se puso contenta. ¿Qué dice?", "Combina sentimiento y razón del texto.", "The ending makes me feel happy because the owner came home", "The dog is brown and it is sitting next to the front door", "I feel a door")],
  [A("¿Qué expresión significa «me hace sentir»?", "It makes me feel", "Introduce la reacción ante algo."),
   A("¿Qué pistas muestran lo que siente un personaje?", "Sus acciones y palabras", "Lo que hace revela su ánimo."),
   A("¿Cómo se dice aliviado en inglés?", "relieved", "Expresa que pasó una preocupación.")],
  task("Lee: «Nora practiced the song all week. On the day of the show, her voice shook, but she finished and everyone clapped.» (practiced = practicó, shook = tembló, clapped = aplaudieron). Escribe o graba dos oraciones: cómo se sintió Nora y cómo te hace sentir a ti.", "Nora felt nervous because her voice shook. The ending makes me feel proud because she finished.", ["una oración sobre el personaje", "una sobre ti", "ambas con razón del texto"], ["dos oraciones", "lectura en voz alta"], ["usar un sustantivo tras feel", "no dar razón"], "Revisa que cada sentimiento tenga una pista concreta."),
  "Haz caras de happy, sad, worried y surprised y que otra persona adivine la palabra.",
  "Escribe cómo cambia el sentimiento de Tomás en tres momentos.")

# ------------------------------------------------------------------ clase 3
MARKET = "«Every Saturday, Julia goes to the street market with her father. She chooses the tomatoes and he carries the bags. The sellers know her name and sometimes give her a peach to taste.» (market = feria, chooses = elige, sellers = vendedores, taste = probar)"
SWIM = "«Martín was afraid of the water. His teacher said: Start by blowing bubbles. After a month, he could swim across the small pool.» (afraid = con miedo, blowing bubbles = haciendo burbujas, across = de un lado a otro)"

L(OA, 3, MAT,
  "Aprenderé a conectar lo que leo con mis propias experiencias, con una estrategia en tres pasos. Sirve para comprender mejor un texto al compararlo con tu vida.",
  ["Sé opinar y nombrar sentimientos."],
  ["Una conexión (connection) une el texto con algo que viviste. Frases útiles: It reminds me of... (me recuerda a), I also... (yo también), Like Julia, I... (como Julia, yo...) y I have never... (nunca he...).",
   "La estrategia tiene tres pasos: 1) elige un momento del texto; 2) piensa en algo parecido que te haya pasado o que conozcas; 3) di en qué se parecen (similar) o en qué se diferencian (different).",
   "No tienes que haber vivido lo mismo. Sirve decir I have never done that, but I... Si el recuerdo es privado, puedes inventar un ejemplo o hablar de algo general: tú decides qué compartir."],
  [("connection", "conexión"), ("It reminds me of", "me recuerda a"), ("I also", "yo también"), ("similar", "parecido"), ("different", "distinto"), ("I have never", "nunca he")],
  [("Conexión por semejanza", MARKET + " Conecta con una compra que hagas.", ["Elijo el momento: Julia elige tomates.", "Pienso en cuando elijo fruta."], "It reminds me of my family because I also choose fruit"),
   ("Conexión por diferencia", SWIM + " ¿Cómo responder si no sabes nadar o no tienes piscina?", ["Elijo el miedo de Martín.", "Comparo con otro miedo o aprendizaje."], "I have never swum in a pool, but I was afraid of riding a bike")],
  [("Contar una historia larga sin relación con el texto.", "La conexión debe unir un momento del texto con tu experiencia.", "Empieza nombrando el momento elegido."),
   ("Escribir «I reminds me».", "La frase es It reminds me, porque lo que recuerda es el texto.", "Usa It reminds me of...")],
  [C("¿Qué expresión significa «me recuerda a»?", "Es la frase para anunciar un recuerdo.", "It reminds me of", "I think that", "Let's go to"),
   C(MARKET + " ¿Qué hace el padre de Julia?", "El texto dice he carries the bags.", "lleva las bolsas", "vende duraznos", "elige los tomates"),
   C("¿Qué significa I also?", "Muestra que a ti te pasa igual.", "yo también", "yo nunca", "yo antes")],
  [C(MARKET + " ¿Cuál es una conexión relacionada con el texto?", "Compara la compra de Julia con una compra propia.", "I also buy fruit with my aunt", "I have a blue pencil in my bag", "The moon is far"),
   C(SWIM + " ¿Cuál muestra una diferencia?", "Contrasta su miedo con la propia confianza.", "Martín was afraid, but I love the water", "I was also afraid of water", "Like Martín, I blow bubbles"),
   C(SWIM + " ¿Qué consejo recibió Martín?", "La profesora dijo que empezara haciendo burbujas.", "empezar haciendo burbujas", "saltar desde lo alto", "no entrar nunca")],
  [A("Completa con of o to: It reminds me ___ my first day at school.", "of", "La expresión es reminds me of."),
   A("Completa con also o never: Julia likes the market. I ___ like it, so we are similar.", "also", "Se afirma una semejanza."),
   A("Ordena: reminds / my / it / me / of / grandma.", "It reminds me of my grandma.", "Sujeto it, verbo, persona y of.")],
  [C(SWIM + " Sofía dice «Like Martín, I learned slowly to cook». ¿Qué conecta?", "Ambos casos son aprender de a poco.", "la idea de aprender paso a paso", "el color de la piscina", "el nombre de la profesora de natación"),
   C("¿Cuál de estas respuestas no es una conexión?", "Solo repite un dato del texto sin relacionarlo con alguien.", "Julia chooses the tomatoes", "I also choose tomatoes", "It reminds me of my street")],
  [A("Responde con una conexión por diferencia al texto de Julia ordenando estos trozos: but I go to a shop / I have never been / to a market.", "I have never been to a market, but I go to a shop.", "Muestra la diferencia con never y luego but."),
   C(MARKET + " ¿Qué parte se conecta mejor con «Mi vecino siempre me saluda por mi nombre»?", "Los vendedores conocen el nombre de Julia.", "The sellers know her name", "he carries the bags", "She chooses the tomatoes")],
  [C("Lees un cuento sobre una niña que cuida una planta. Tú cuidas un pez. ¿Cuál es una buena conexión?", "Une el cuidado de ambos seres.", "It reminds me of my fish because I also feed it every day", "Fish can be red", "I don't know the girl in the story, and I have never met her")],
  [A("¿Cuáles son los tres pasos para conectar?", "Elegir un momento, pensar en algo propio y comparar", "Ordenan la respuesta."),
   A("¿Es obligatorio contar algo privado para conectar?", "No", "Tú decides qué compartir o puedes usar un ejemplo general."),
   A("¿Qué palabra usas para decir distinto?", "different", "Sirve para marcar un contraste.")],
  task("Elige el texto de Julia o el de Martín. Di en voz alta y escribe dos oraciones: una conexión por semejanza o diferencia y otra con tu opinión o sentimiento. Banco: It reminds me of, I also, but, I think, I feel.", "It reminds me of my uncle because I also help him carry bags. I feel happy when I help.", ["nombra o alude un momento del texto", "compara con una experiencia", "agrega opinión o sentimiento"], ["dos oraciones", "relato oral breve"], ["hablar de algo sin relación", "escribir I reminds me"], "Quien escucha dice qué parte del texto reconoció en tu conexión."),
  "Marca en cada texto un momento que se parezca a algo de tu semana.",
  "Escribe una conexión entre el texto de Julia y el de Martín.")

# ------------------------------------------------------------------ clase 4
LIB = "«The town library has a reading corner with cushions. Children can borrow three books for two weeks. Last month, a boy returned a book with a thank-you note inside. The librarian keeps the note on her desk.» (cushions = cojines, borrow = pedir prestado, returned = devolvió, librarian = bibliotecaria)"
CHAT = "«Ema: I think the note is the best part. Leo: I agree. It shows the boy liked the book. Ema: But I don't like reading on cushions. Leo: Really? I disagree. They are comfortable.» (agree = estoy de acuerdo, disagree = no estoy de acuerdo, comfortable = cómodos)"

L(OA, 4, MAT,
  "Aprenderé a conversar sobre un texto y a escribir una reseña breve con apoyo, opinando, sintiendo y conectando. Sirve para compartir lecturas y escuchar otras ideas con respeto.",
  ["Sé opinar, expresar sentimientos y hacer conexiones."],
  ["En una conversación se reacciona a lo que dice la otra persona: I agree (estoy de acuerdo), I disagree (no estoy de acuerdo), Me too (yo también), What do you think? (¿qué opinas?). Después de disagree conviene decir por qué, sin burlarse.",
   "Una reseña (review) breve tiene cuatro partes: el título o tema del texto, tu opinión con razón, un sentimiento o conexión y una recomendación como You should read it (deberías leerlo).",
   "Al escribir usa un modelo: The text is about... I think... because... It makes me feel... It reminds me of... Al hablar, mira a quien te escucha y deja que termine antes de responder."],
  [("I agree", "estoy de acuerdo"), ("I disagree", "no estoy de acuerdo"), ("Me too", "yo también"), ("What do you think?", "¿qué opinas?"), ("review", "reseña"), ("You should", "deberías")],
  [("Responder a otra persona", CHAT + " ¿Cómo responde Leo a la primera opinión de Ema?", ["Busco la frase después de Ema.", "Leo dice I agree y agrega una razón."], "Está de acuerdo y explica que la nota muestra que al niño le gustó el libro"),
   ("Armar una reseña", LIB + " Escribe las dos primeras partes de una reseña.", ["Primero el tema: la biblioteca del pueblo.", "Luego opinión con razón."], "The text is about a town library. I think it is nice because it has a reading corner")],
  [("Responder «I am agree».", "agree es un verbo y no lleva am.", "Di I agree."),
   ("Decir I disagree y quedarse callado.", "Sin razón la conversación se detiene.", "Agrega because o explica tu idea.")],
  [C(CHAT + " ¿Sobre qué no está de acuerdo Leo?", "Dice I disagree cuando Ema critica los cojines.", "sobre los cojines", "sobre la nota", "sobre el libro prestado"),
   C("¿Qué frase pregunta la opinión de otro?", "Invita a la otra persona a hablar.", "What do you think", "Me too", "I agree"),
   C(LIB + " ¿Cuántos libros se pueden pedir?", "El texto dice borrow three books.", "tres", "dos", "uno")],
  [C(CHAT + " ¿Qué muestra la conversación?", "Coinciden en algo y discrepan en otra cosa.", "que se puede coincidir y discrepar", "que siempre piensan igual", "que ninguno de los dos leyó el texto"),
   C(LIB + " ¿Qué hizo el niño al devolver el libro?", "Dejó una nota de agradecimiento dentro.", "dejó una nota de gracias", "rompió una página", "pidió cojines"),
   C("Alguien dice «I love funny stories» y a ti también. ¿Qué respondes?", "Me too comparte el mismo gusto.", "Me too", "I disagree", "What time is it")],
  [A("En la conversación sobre la biblioteca alguien escribe «I am agree about the note». Corrige la oración.", "I agree about the note.", "agree no necesita am."),
   A("Completa con should o does: You ___ read it.", "should", "Así se recomienda."),
   A("Ordena las partes de una reseña: (1) You should read it. (2) The text is about a library. (3) I think it is nice because it is quiet. Escribe los números.", "2, 3, 1", "Primero el tema, luego la opinión y al final la recomendación.")],
  [C(LIB + " ¿Cuál es la mejor respuesta a «I think the librarian is kind»? (kind = amable)", "Acepta y apoya la idea con un dato del texto.", "I agree, because she keeps the note", "I agree, because cushions are green", "Yes, two weeks"),
   C("¿Cuál es una forma respetuosa de discrepar?", "Expresa desacuerdo con razón y sin ofender.", "I disagree because I like quiet places", "Your idea is silly", "Stop talking")],
  [A(CHAT + " Forma la respuesta de Ema a «They are comfortable» ordenando estos trozos: but I prefer a chair / they are soft, / I think. (soft = blandos, prefer = prefiero)", "I think they are soft, but I prefer a chair.", "Primero reconoce algo y luego, con but, da su preferencia."),
   C(LIB + " ¿Cuál frase de reseña es una conexión?", "Relaciona el texto con la vida del lector.", "It reminds me of my school library", "The library has cushions", "Children borrow books")],
  [C("Tu grupo comenta un poema. Una compañera dice que es triste y tú piensas que no. ¿Qué haces?", "Escuchar y explicar permite conversar.", "esperar que termine y explicar tu razón", "interrumpirla para decir que está equivocada", "reírte de ella")],
  [A("¿Cómo se dice «no estoy de acuerdo»?", "I disagree", "Marca una opinión distinta."),
   A("¿Qué parte de la reseña invita a leer?", "La recomendación (You should read it)", "Cierra el texto aconsejando."),
   A("¿Qué agregas después de disagree?", "La razón", "Ayuda a entender tu punto de vista.")],
  task("Escribe una reseña de 4 oraciones sobre el texto de la biblioteca usando el modelo: The text is about... I think... because... It makes me feel... You should... Luego léela y pregunta What do you think? a una persona de tu casa.", "The text is about a town library. I think it is nice because it has cushions. It makes me feel calm. You should visit it.", ["las cuatro partes", "una razón con because", "hace la pregunta final"], ["reseña escrita", "conversación breve"], ["olvidar la razón", "no escuchar la respuesta"], "Anota si la persona estuvo de acuerdo y responde con I agree o I disagree."),
  "Representa el diálogo de Ema y Leo cambiando de papel.",
  "Agrega a tu reseña una conexión con It reminds me of.")

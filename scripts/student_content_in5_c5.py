"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 15 (escribir para las funciones cotidianas).

La demanda es ESCRITA (ortografía, orden, puntuación), distinta de los diálogos de OA 12. Cantidades hasta el 12.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 15"


def E(rows):
    return [ex(*r) for r in rows]


def lesson(n, materials, use, prior, explain, vocab, worked, mistakes, rec, und, app, rea, cha, context, selfcheck, open_task, reinforce, extend):
    register(
        OA, n, materials=materials, use=use, prior=prior, explain=explain, vocab=vocab,
        worked=[{"title": t, "problem": p, "steps": s, "answer": a} for t, p, s, a in worked],
        mistakes=[{"wrong": w, "why": y, "fix": f} for w, y, f in mistakes],
        tiers={"recovery": E(rec), "understand": E(und), "apply": E(app), "reason": E(rea), "challenge": E(cha)},
        context=E(context), selfcheck=E(selfcheck), open_task=open_task, reinforce=reinforce, extend=extend,
    )


lesson(
    1,
    "Cuaderno y lápiz.",
    "Escribiré oraciones sobre lo que hago cada día y sobre lo que me gusta o no me gusta.",
    ["Sé decir I run e I sleep.", "Conozco I like."],
    [
        "Una oración escrita empieza con mayúscula y termina con punto. Para acciones cotidianas escribe I + verbo: I wake up. I brush my teeth. I read. I run. I sleep. Puedes agregar cuándo: in the morning, in the afternoon, at night.",
        "Para gustos escribe I like + cosa o acción: I like oranges. I like drawing. Para lo contrario, I don't like + cosa: I don't like noise. En don't el apóstrofo (') reemplaza la o de do not. Con las cosas que se cuentan, el gusto general va en plural: I like dogs.",
        "Las acciones con -ing se escriben así: draw–drawing, read–reading; si el verbo termina en e, se quita: dance–dancing; algunos duplican la última letra: swim–swimming, run–running. Una oración tiene un sujeto (I) y un verbo: no omitas la I, aunque en español no se diga yo.",
    ],
    [("wake up", "despertar"), ("brush my teeth", "lavarme los dientes"), ("at night", "en la noche"), ("noise", "ruido"), ("drawing", "dibujar"), ("swimming", "nadar"), ("don't", "no (forma corta de do not)")],
    [
        ("Ordenar y puntuar", "Escribe bien: read / i / night / at", ["El sujeto I va con mayúscula.", "Sigue el verbo read.", "Cierro con at night y punto."], "I read at night."),
        ("Gusto con acción", "Te gusta bailar (dance).", ["Parto con I like.", "Dance termina en e: la quito.", "Agrego ing."], "I like dancing."),
    ],
    [
        ("Escribir Like apples.", "Falta el sujeto de la oración.", "Escribe I like apples."),
        ("Escribir I dont like.", "A don't le falta el apóstrofo.", "Escribe I don't like."),
    ],
    [
        ("¿Cuál está bien escrita? a) I run in the park. b) i run in the park c) Run I in the park.", "a) I run in the park.", "Tiene mayúscula, orden correcto y punto."),
        ("¿Cómo se escribe la forma -ing de swim (nadar)? a) swimming b) swiming c) swimeing", "a) swimming", "Se duplica la m."),
        ("¿Qué oración expresa disgusto? a) I don't like onions. b) I like onions.", "a) I don't like onions.", "Don't niega el gusto."),
    ],
    [
        ("«I wake up. I wash my face. I eat bread.» (wash = lavar) ¿Qué momento del día describe probablemente? a) la mañana b) la medianoche", "a) la mañana", "Despertar y desayunar son de la mañana."),
        ("«I like cats. I don't like spiders.» ¿Qué animal le desagrada? a) las arañas b) los gatos", "a) las arañas", "La negación va con spiders."),
        ("«At night I brush my teeth and I sleep.» ¿Cuántas acciones hay? Escribe el número en inglés.", "two", "Son brush my teeth y sleep."),
    ],
    [
        ("Completa con el banco (brush, sleep, read): «I ___ a comic.»", "read", "Un cómic se lee."),
        ("Escribe la forma -ing de run.", "running", "Run duplica la n antes de ing."),
        ("Completa: «I ___ like cold milk; I prefer it warm.» (banco: don't, do, am)", "don't", "Preferirla tibia indica que fría no le gusta."),
    ],
    [
        ("Un dibujo muestra a un niño que tapa sus oídos ante un tambor. ¿Qué escribe? a) I don't like noise. b) I like noise.", "a) I don't like noise.", "El gesto muestra rechazo."),
        ("¿Por qué «Play football» no sirve para contar tu rutina? a) falta I y parece una instrucción b) football no se puede escribir", "a) falta I y parece una instrucción", "Sin sujeto se entiende como orden."),
    ],
    [
        ("Corrige las mayúsculas y pon el punto: «i study english»", "I study English.", "I e English llevan mayúscula y la oración cierra con punto."),
        ("Escribe en inglés: Me gusta dibujar.", "I like drawing.", "I like va seguido del verbo con ing. También vale I like to draw."),
    ],
    [
        ("Completa tu ficha para un club: te encanta leer y no te gusta correr. a) I like reading. I don't like running. b) I don't like reading. I like running.", "a) I like reading. I don't like running.", "Respeta qué agrada y qué no."),
    ],
    [
        ("¿Con qué empieza una oración escrita? a) con mayúscula b) con punto", "a) con mayúscula", "El punto va al final."),
        ("En don't, ¿qué letra de do not reemplaza el apóstrofo? a) la vocal de not b) la consonante final", "a) la vocal de not", "Viene de do not."),
        ("¿Cómo se escribe la forma -ing de ride (andar en bicicleta)? a) riding b) rideing", "a) riding", "Se quita la e antes de ing."),
    ],
    task(
        "Escribe cinco oraciones sobre un personaje inventado que habla de sí mismo: tres acciones del día (con in the morning o at night), un I like y un I don't like. Opciones de personaje: (A) un astronauta, (B) una jardinera, (C) un chef.",
        "«I wake up in the morning. I water the plants. I sleep at night. I like flowers. I don't like snails.»",
        ["Cinco oraciones con I.", "Mayúsculas y puntos.", "Un gusto y un disgusto con apóstrofo correcto."],
        "Las cinco oraciones escritas.",
        ["Omitir I.", "Escribir dont sin apóstrofo."],
        "Subraya el verbo de cada oración y revisa que no falte ninguno.",
    ),
    "Escribe cada noche dos acciones que hiciste, en presente como rutina.",
    "Agrega a cada acción un lugar con in o at.",
)

lesson(
    2,
    "Cuaderno, lápiz y doce objetos pequeños no peligrosos como tapas grandes o lápices.",
    "Escribiré cuántas cosas hay (hasta doce) con there is y there are, y las identificaré con it is a o an.",
    ["Sé contar hasta doce en voz alta.", "Conozco a y an."],
    [
        "Los números escritos hasta el doce son: one, two, three, four, five, six, seven, eight, nine, ten, eleven, twelve. Fíjate en las difíciles: three, four, eight, eleven y twelve.",
        "Para una cosa escribe There is a..., There is an... o There is one...: There is an umbrella. Para dos o más: There are + número + plural: There are eight crayons. Para identificar: It is a kite. It is an ant. An va ante sonido de vocal (apple, egg, ice cream, orange, umbrella).",
        "Si necesitas decir dos cantidades, escribe There is o There are según lo primero que nombras: There is one ball and two bats. En un conteo escrito, mira el dibujo, cuenta dos veces, escribe el número con letras y revisa la s del plural.",
    ],
    [("eight", "ocho"), ("eleven", "once"), ("twelve", "doce"), ("crayon", "crayón"), ("kite", "volantín"), ("ant", "hormiga"), ("umbrella", "paraguas")],
    [
        ("Contar y escribir", "Un dibujo muestra IIIIIIII velas (candles): ocho.", ["Cuento ocho marcas.", "Escribo eight.", "Candle pasa a plural."], "There are eight candles."),
        ("Identificar", "El dibujo muestra una hormiga.", ["Ant empieza con vocal.", "Uso an.", "Escribo It is."], "It is an ant."),
    ],
    [
        ("Escribir eigth o twelv.", "Faltan o se cambian letras.", "Escribe eight y twelve mirando la lista."),
        ("Escribir There are an egg.", "Are es para plural y an egg es uno.", "Escribe There is an egg."),
    ],
    [
        ("¿Cómo se escribe 11? a) eleven b) elevn c) twelve", "a) eleven", "Once es eleven."),
        ("¿Qué artículo va en «It is ___ orange»? a) an b) a", "a) an", "Orange comienza con sonido vocal."),
        ("Escribe con letras el número 3.", "three", "Se escribe con th y doble e."),
    ],
    [
        ("«There are five ducks and there is one swan.» (swan = cisne) ¿Cuántas aves hay en total? Escribe el número en inglés.", "six", "Cinco patos más un cisne son seis."),
        ("«It is a drum. It is red.» ¿Qué objeto es? a) un tambor b) una trompeta", "a) un tambor", "Drum es tambor."),
        ("Dibujo descrito: IIIIIIIIIIII lápices (12). ¿Qué oración corresponde? a) There are twelve pencils. b) There are twenty pencils. c) There are two pencils.", "a) There are twelve pencils.", "Hay doce marcas."),
    ],
    [
        ("Completa con is o are: «There ___ nine stars on the flag in my drawing.»", "are", "Nine stars es plural."),
        ("Completa con a o an: «There is ___ umbrella by the door.»", "an", "Umbrella suena con vocal al inicio."),
        ("Escribe la oración para siete gatos (cat).", "There are seven cats.", "Siete es seven y cat suma s."),
    ],
    [
        ("Había diez globos y se reventaron cuatro. ¿Qué escribes ahora? a) There are six balloons. b) There are fourteen balloons.", "a) There are six balloons.", "Diez menos cuatro son seis."),
        ("«There is one shoe» junto a un dibujo de un par de zapatos. ¿Qué corrección corresponde? a) There are two shoes. b) There is two shoe.", "a) There are two shoes.", "Un par son dos."),
    ],
    [
        ("Corrige las dos faltas: «There are fore apple.»", "There are four apples.", "El número es four y el plural suma s."),
        ("Ordena: a / is / There / and / two cups / jug", "There is a jug and two cups", "El verbo concuerda con lo primero nombrado."),
    ],
    [
        ("Haces el inventario de la sala: hay once sillas y un reloj. a) There are eleven chairs and there is a clock. b) There is eleven chair and there are a clock.", "a) There are eleven chairs and there is a clock.", "Cada verbo concuerda con su cantidad."),
    ],
    [
        ("¿Qué número es eight? a) 8 b) 18", "a) 8", "Eight es ocho."),
        ("¿Cuándo escribes There are? a) con dos o más cosas b) con una sola", "a) con dos o más cosas", "Are acompaña al plural."),
        ("¿Cómo identificas un huevo? a) It is an egg. b) It is a egg.", "a) It is an egg.", "Egg pide an."),
    ],
    task(
        "Arma una escena con objetos o dibújala: entre cuatro y doce cosas de tres tipos. Escribe cinco oraciones: tres con There is o There are y números en letras, y dos con It is a o an.",
        "«There are six crayons. There is one eraser. There are three clips. It is an eraser. It is a clip.»",
        ["Los conteos coinciden con la escena.", "Números escritos correctamente.", "Concordancia de is y are.", "a y an bien usados."],
        "La escena y las cinco oraciones.",
        ["Olvidar el plural.", "Escribir cifras en vez de palabras."],
        "Otra persona cuenta los objetos y compara con tus oraciones.",
    ),
    "Escribe los números del uno al doce de memoria y revisa.",
    "Quita o agrega objetos y reescribe las oraciones que cambian.",
)

lesson(
    3,
    "Cuaderno, lápices de colores y tres objetos propios.",
    "Escribiré cómo son objetos, personas y lugares, uniré cualidades con and y diré de quién es cada cosa.",
    ["Sé escribir It is.", "Conozco colores y tamaños."],
    [
        "Para describir apariencia escribe The + cosa + is + adjetivo y, si quieres, otra oración con It is: The truck is big. It is red. Para agregar información une las cualidades con and: It is big and red. En inglés el adjetivo no tiene plural: red apples, The apples are red.",
        "El adjetivo va antes del nombre: a black dog, no a dog black. Para personas y lugares: My teacher is tall. The square is quiet and green (square = plaza). Evita describir el cuerpo de otras personas de forma que moleste.",
        "Posesiones: This is my backpack. This is your ruler. I have a new notebook. They have a small boat. Para él o ella se usa has. My y your van antes del nombre y no cambian en plural: my shoes.",
    ],
    [("truck", "camión"), ("square", "plaza"), ("quiet", "tranquilo"), ("backpack", "mochila"), ("boat", "bote"), ("soft", "suave"), ("round", "redondo")],
    [
        ("Unir dos cualidades", "«The pillow is soft. It is white.» Escribe It is con ambas.", ["Parto con It is.", "Pongo la primera cualidad.", "Uno con and la segunda."], "It is soft and white."),
        ("Orden del adjetivo", "Escribe: una casa azul.", ["El artículo va primero.", "Luego el color.", "Al final el nombre."], "a blue house"),
    ],
    [
        ("Escribir The balls are reds.", "Los adjetivos no llevan s en inglés.", "Escribe The balls are red."),
        ("Escribir a table round.", "El adjetivo se puso después del nombre.", "Escribe a round table."),
    ],
    [
        ("¿Cuál está en buen orden? a) a yellow flower b) a flower yellow c) yellow a flower", "a) a yellow flower", "Artículo, adjetivo y nombre."),
        ("¿Qué significa round? a) redondo b) rojo c) ruidoso", "a) redondo", "Describe una forma."),
        ("¿Qué oración expresa posesión? a) I have a skateboard. b) It is windy.", "a) I have a skateboard.", "Have indica que algo es tuyo."),
    ],
    [
        ("«The box is small and heavy.» (heavy = pesado) ¿Cómo es la caja? a) pequeña y pesada b) grande y liviana", "a) pequeña y pesada", "Small y heavy dan las dos cualidades."),
        ("«This is your cup. It is green.» ¿De quién es la taza? a) de quien lee el mensaje b) de quien lo escribió", "a) de quien lee el mensaje", "Your significa tu."),
        ("«They have a boat. It is old and blue.» ¿Qué tienen? a) un bote viejo y azul b) un auto nuevo", "a) un bote viejo y azul", "El texto dice boat, old y blue."),
    ],
    [
        ("Completa con has o have: «My cousin ___ a drum.»", "has", "My cousin es una sola persona."),
        ("Completa con el banco (and, but, is): «The rabbit is white ___ fluffy.» (fluffy = peludo)", "and", "Suma una segunda cualidad."),
        ("Tienes un lápiz en tu mano. a) This is my pencil. b) This is your pencil.", "a) This is my pencil.", "Es tuyo, por eso my."),
    ],
    [
        ("Ficha de objeto perdido: «It is a jacket. It is long and black. It has two pockets.» (pocket = bolsillo) ¿Cuál es? a) una chaqueta negra larga con dos bolsillos b) una chaqueta corta sin bolsillos", "a) una chaqueta negra larga con dos bolsillos", "Coinciden color, largo y bolsillos."),
        ("¿Qué descripción permite reconocer mejor tu mochila entre muchas? a) It is small and purple and it has a star. b) It is a bag.", "a) It is small and purple and it has a star.", "Da detalles que la distinguen."),
    ],
    [
        ("Une en una sola oración: «The library is big. It is quiet.»", "The library is big and quiet.", "And junta dos adjetivos tras is."),
        ("Corrige el único error: «I have two cats blacks.»", "I have two black cats.", "El adjetivo va antes y sin s."),
    ],
    [
        ("Escribes el aviso de un estuche encontrado, rojo y nuevo. a) It is a new red pencil case. b) It is a pencil case new reds.", "a) It is a new red pencil case.", "Los adjetivos van antes y sin plural."),
    ],
    [
        ("¿Dónde va el color en «a ___ shirt»? a) antes de shirt b) después de shirt", "a) antes de shirt", "El adjetivo precede al nombre."),
        ("¿Qué palabra agrega información? a) and b) the", "a) and", "Une otra cualidad."),
        ("¿Qué forma va con they? a) have b) has", "a) have", "Has es para una sola persona o cosa."),
    ],
    task(
        "Escribe una ficha de «objetos perdidos» para UNO: (A) un gorro, (B) una botella, (C) un peluche. Dibújalo y escribe cuatro oraciones: qué es, dos cualidades unidas con and, algo que tiene y de quién es.",
        "«It is a cap. It is blue and old. It has a white letter. This is my cap.»",
        ["Cuatro oraciones.", "Dos cualidades con and.", "Una con has o have y una de posesión.", "Coincide con el dibujo."],
        "La ficha con dibujo.",
        ["Poner el adjetivo después del nombre.", "Pluralizar adjetivos."],
        "Mezcla tu dibujo con otros y ve si alguien lo reconoce con tu ficha.",
    ),
    "Describe por escrito tres objetos de tu mesa.",
    "Describe un lugar querido con tres oraciones y dos and.",
)

lesson(
    4,
    "Cuaderno, lápiz y una ventana para mirar el clima.",
    "Escribiré dónde están las cosas, cómo está el clima e información sobre un tema conocido.",
    ["Sé usar is y are.", "Conozco on, in y under."],
    [
        "Posición: The + cosa + is + on / in / under + the + lugar: The key is in the drawer (cajón). Con plural se usa are: The shoes are under the chair. On es apoyado encima, in es dentro y under es debajo.",
        "Clima: Today is sunny, cloudy, rainy, windy, cold o hot. Today va con mayúscula si abre la oración. Puedes unir dos: Today is cold and cloudy.",
        "Información sobre un tema conocido: escribe el sujeto y un verbo como is, are, have, eat o read. Plural o they: Cows eat grass. They have four legs. Uno solo, he, she o it: The cow eats grass. It has a long tail. En una nota informativa cada oración entrega un dato verdadero y distinto.",
    ],
    [("drawer", "cajón"), ("shelf", "repisa"), ("hot", "caluroso"), ("grass", "pasto"), ("tail", "cola"), ("cow", "vaca"), ("newspaper", "diario")],
    [
        ("Posición en plural", "Dos libros están encima de la repisa (shelf).", ["Son dos: books y are.", "Están encima: on.", "Agrego the shelf."], "The books are on the shelf."),
        ("Dato sobre él", "Tu personaje, un abuelo, lee el diario.", ["El sujeto es He.", "El verbo read suma s.", "Agrego the newspaper."], "He reads the newspaper."),
    ],
    [
        ("Escribir The socks is in the bag.", "Socks es plural y is es singular.", "Escribe The socks are in the bag."),
        ("Escribir Today is sun.", "Falta la forma de adjetivo.", "Escribe Today is sunny."),
    ],
    [
        ("¿Cuál indica que algo está debajo? a) under b) on c) in", "a) under", "Under es debajo."),
        ("¿Cómo se escribe nublado? a) cloudy b) cloudi c) clowdy", "a) cloudy", "Viene de cloud más y."),
        ("¿Qué verbo va con «Rabbits ___ carrots»? a) eat b) eats", "a) eat", "Con plural el verbo va sin s."),
    ],
    [
        ("«The remote is under the cushion.» (remote = control remoto, cushion = cojín) ¿Dónde está? a) debajo del cojín b) sobre el cojín", "a) debajo del cojín", "El texto usa under."),
        ("«Today is hot and sunny.» ¿Qué prenda conviene? a) una polera liviana b) un abrigo grueso", "a) una polera liviana", "Con calor se usa ropa liviana."),
        ("«Frogs live near water. They eat insects.» ¿De qué informa la nota? a) de las ranas b) de los peces", "a) de las ranas", "Frogs es el sujeto de la nota."),
    ],
    [
        ("Completa con is o are: «The scissors ___ in the box.»", "are", "Scissors siempre es plural."),
        ("Dibujo: una manzana dentro de una canasta (basket). a) The apple is in the basket. b) The apple is under the basket.", "a) The apple is in the basket.", "El dibujo la muestra dentro."),
        ("Escribe la oración de clima para un día de mucho viento.", "Today is windy.", "El adjetivo de wind es windy."),
    ],
    [
        ("Una nota sobre los gatos dice: «Cats have four legs. My bus is late. Cats sleep a lot.» ¿Qué oración sobra? Cópiala.", "My bus is late.", "No informa sobre los gatos."),
        ("Mamá busca el paraguas porque «Today is rainy». ¿Qué respuesta escrita le ayuda? a) The umbrella is under the stairs. b) Today is rainy and I like it.", "a) The umbrella is under the stairs.", "Dice dónde está lo que busca."),
    ],
    [
        ("Corrige el único error: «The bee have a small body.»", "The bee has a small body.", "Una sola abeja pide has."),
        ("El dibujo muestra un perro bajo un árbol. Ordena: the / The / is / tree / under / dog", "The dog is under the tree", "El que está debajo es el perro y el árbol es el lugar."),
    ],
    [
        ("Dejas una nota a tu hermano para que encuentre su colación, que está dentro del refrigerador (fridge). a) Your snack is in the fridge. b) Your snack is on the fridge.", "a) Your snack is in the fridge.", "Dentro se escribe con in."),
    ],
    [
        ("¿Qué verbo va con shoes? a) are b) is", "a) are", "Shoes es plural."),
        ("¿Qué palabra abre una oración sobre el clima de hoy? a) Today b) Under", "a) Today", "Today significa hoy."),
        ("¿Qué lleva el verbo con he? a) una s b) un apóstrofo", "a) una s", "Reads, eats y has son formas de tercera persona."),
    ],
    task(
        "Escribe un informe de tres partes: (1) el clima de hoy; (2) la posición de tres cosas que puedas ver; (3) tres datos verdaderos sobre UN tema conocido: (A) perros, (B) árboles, (C) tu colegio.",
        "«Today is cloudy. The cup is on the table. The bag is under the chair. The keys are in the bowl. Dogs have a tail. They eat meat. They are good friends.»",
        ["Clima verdadero.", "Tres posiciones correctas.", "Tres datos con verbo concordado."],
        "El informe escrito.",
        ["Usar is con plural.", "Escribir datos dudosos."],
        "Alguien comprueba las posiciones mirando y marca la oración que no coincide.",
    ),
    "Escribe durante tres días el clima en una oración.",
    "Reescribe tus datos hablando de uno solo (it) y ajusta los verbos.",
)

lesson(
    5,
    "Cuaderno y lápiz; una foto o un dibujo propio.",
    "Escribiré preguntas y respuestas para pedir y dar información, y las combinaré con descripciones en un texto propio.",
    ["Sé escribir descripciones y posiciones.", "Conozco What y Where."],
    [
        "Una pregunta escrita termina con signo de interrogación solo al final (en inglés no se usa ¿). What is this? What are these? Where is the ball? Where are my gloves? Is this your pen? Is he your father?",
        "Las respuestas dan la información completa: It is a ruler. They are marbles (bolitas). It is on the sofa. Para sí o no: Yes, it is / No, it isn't; Yes, he is / No, he isn't. Después de Yes o No va una coma. Con there: There is a shop. There are two trees.",
        "En un texto escrito puedes alternar preguntas y respuestas, como en una ficha o una entrevista inventada. La pregunta empieza con la palabra interrogativa o con Is/Are, y la respuesta con el sujeto (it, he, they). Revisa que respondan lo preguntado: Where pide lugar, What pide el nombre de la cosa.",
    ],
    [("these", "estos, estas"), ("gloves", "guantes"), ("marbles", "bolitas"), ("shop", "tienda"), ("question mark", "signo de interrogación"), ("interview", "entrevista"), ("answer", "respuesta")],
    [
        ("Armar la pregunta", "La respuesta es «It is on the bed.» y habla de una gorra (cap). Escribe la pregunta.", ["La respuesta da un lugar.", "Uso Where is.", "Cierro con signo de interrogación."], "Where is the cap?"),
        ("Respuesta de sí o no", "«Is this a map?» Es un calendario.", ["Respondo que no.", "Pongo coma después de No.", "Agrego qué es."], "No, it isn't. It is a calendar."),
    ],
    [
        ("Escribir ¿Where is it?", "En inglés no existe el signo de apertura.", "Escribe Where is it?"),
        ("Contestar Yes, it's a la pregunta Is this your pen?", "La respuesta corta afirmativa no se contrae.", "Escribe Yes, it is."),
    ],
    [
        ("¿Cuál pregunta está bien escrita? a) What is this? b) ¿What is this? c) What this is.", "a) What is this?", "Tiene orden correcto y un solo signo final."),
        ("¿Qué pide Where? a) un lugar b) un nombre de cosa", "a) un lugar", "Where significa dónde."),
        ("Respuesta afirmativa a «Is she your sister?» a) Yes, she is. b) Yes, he is. c) Yes, she's.", "a) Yes, she is.", "Repite el sujeto sin contraer."),
    ],
    [
        ("«A: Where are my gloves? B: They are in your pocket.» ¿Qué hay en el bolsillo? a) los guantes b) las llaves", "a) los guantes", "They reemplaza a gloves."),
        ("«Is this your bike? No, it isn't. It is my brother's bike.» (brother's = de mi hermano) ¿De quién es? a) del hermano b) de quien responde", "a) del hermano", "Niega que sea suya y nombra al hermano."),
        ("Pregunta para la respuesta «There are four trees». a) How many trees are there? b) Where is the tree?", "a) How many trees are there?", "La respuesta entrega una cantidad."),
    ],
    [
        ("Completa con is o are: «What ___ these?»", "are", "These es plural."),
        ("Completa con What o Where: «___ is the post office? It is next to the bank.» (next to = al lado de)", "Where", "La respuesta indica un lugar."),
        ("Responde con respuesta corta: «Is he your father?» (la persona es un amigo, no tu padre).", "No, he isn't.", "Se niega con el mismo sujeto."),
    ],
    [
        ("«What is it? It is on the roof.» ¿Qué falla? a) la respuesta da un lugar y se preguntó el nombre b) falta la letra s", "a) la respuesta da un lugar y se preguntó el nombre", "What pide qué es."),
        ("En una ficha debes averiguar el nombre de un objeto. ¿Qué pregunta escribes? a) What is this? b) Is he your uncle?", "a) What is this?", "Pide identificar la cosa."),
    ],
    [
        ("Ordena: your / Is / lunch box / this / ?", "Is this your lunch box?", "La pregunta de sí o no parte con Is."),
        ("Corrige el único error: «Where is the children?»", "Where are the children?", "Children es plural."),
    ],
    [
        ("En la biblioteca escribes un papel para preguntar por los diccionarios. a) Where are the dictionaries? b) Where is the dictionaries? c) What is dictionaries?", "a) Where are the dictionaries?", "Pide lugar y concuerda en plural."),
    ],
    [
        ("En una pregunta escrita en inglés, ¿en qué lugar se pone el signo? a) solo al final b) al inicio y al final", "a) solo al final", "El inglés usa un único signo."),
        ("¿Qué sigue a No en una respuesta corta? a) una coma b) un punto y coma", "a) una coma", "Separa el no del resto."),
        ("¿Cómo respondes que sí a «Is this your hat?»? a) Yes, it is. b) Yes, he is.", "a) Yes, it is.", "Un gorro es it."),
    ],
    task(
        "Escribe una entrevista inventada de al menos cuatro preguntas con sus respuestas sobre UNO de estos dibujos que harás: (A) una pieza con tres objetos, (B) un parque con personas y un perro. Usa What, Where, una pregunta con Is o Are y How many. Agrega dos oraciones de descripción o gusto.",
        "«What is this? It is a lamp. Where is it? It is on the desk. Is it new? No, it isn't. How many books are there? There are three. The room is small. I like it.»",
        ["Cuatro preguntas variadas con respuestas coherentes.", "Respuesta corta correcta.", "Signos y mayúsculas correctos.", "Dos oraciones extra."],
        "La entrevista escrita.",
        ["Usar ¿ en inglés.", "Responder otra cosa que lo preguntado."],
        "Tapa las preguntas y reconstrúyelas mirando solo las respuestas.",
    ),
    "Escribe cinco preguntas sobre cosas de tu pieza y respóndelas.",
    "Convierte tu entrevista en un párrafo descriptivo de cinco oraciones.",
)

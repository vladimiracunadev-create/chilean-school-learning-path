"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 10 (reproducir y producir textos orales; sonidos ch/sh y b/v).

Todos los textos son originales. Las escuchas las lee un adulto; la pronunciación figurada es una aproximación.
"""
from __future__ import annotations

from student_content_in6_b import A, C, L, task

OA = "IN06 OA 10"
MAT = "Los textos escritos en este cuaderno, lápiz y una persona adulta que lea en voz alta y escuche. Un espejo de mano plástico es opcional."
ADULT = "Un adulto lee en voz alta (tapa el texto): "

# ------------------------------------------------------------------ clase 1
CHANT = "«Chip, chop, chip, chop, / cheese for lunch from the little shop. / Ship, shop, ship, shop, / she sells shoes and fish on top.» (chop = picar, lunch = almuerzo, shop = tienda, sells = vende, on top = encima)"

L(OA, 1, MAT,
  "Aprenderé a escuchar y decir los sonidos ch y sh en un canto breve. Sirve para que chip (papa frita o trocito) no se confunda con ship (barco).",
  ["Conozco palabras como shoe, fish, cheese y lunch."],
  ["En inglés, ch suele sonar como la ch de «chao» bien marcada: la lengua toca el paladar y suelta el aire de golpe. Lo oyes en chip, chair, cheese y lunch.",
   "Sh suena como cuando pides silencio, shhh: el aire sale sin cortarse y los labios se redondean un poco. Lo oyes en ship, shoe, shop y fish. Puedes alargar sh todo lo que quieras, pero no ch.",
   "Estos sonidos pueden ir al comienzo o al final: chip, lunch, shoe, fish. Una letra distinta cambia la palabra: chop (picar) y shop (tienda). Para practicar, escucha, repite despacio y luego repite a ritmo con el canto. Algunas palabras escritas con ch suenan distinto, pero hoy usamos las que siguen la regla."],
  [("chip", "papa frita o trocito"), ("ship", "barco"), ("chop", "picar"), ("shop", "tienda"), ("lunch", "almuerzo"), ("fish", "pez o pescado"), ("shoe", "zapato")],
  [("Clasificar por sonido", CHANT + " ¿Cheese empieza con ch o con sh?", ["Digo la palabra despacio.", "El aire sale de golpe al comienzo."], "Con ch"),
   ("Cambiar un sonido", "Di chop y luego shop. ¿Qué cambia?", ["En chop el aire se suelta de golpe.", "En shop el aire sale seguido."], "Solo el primer sonido, y con eso cambia el significado")],
  [("Decir ship como chip.", "Se corta el aire al comienzo y se oye otra palabra.", "Alarga shhh antes de decir ip."),
   ("Decir shop con la ch de «chao».", "La palabra pasa a sonar como chop.", "Redondea los labios y deja salir el aire seguido.")],
  [C("¿Cuál de estas palabras empieza con el sonido sh?", "shoe comienza con el sonido de silencio.", "shoe", "chair", "cheese"),
   C("¿Cuál termina con el sonido ch?", "lunch acaba con ch.", "lunch", "fish", "brush"),
   C(CHANT + " ¿Qué se come en el almuerzo según el canto?", "El verso 2 dice cheese for lunch.", "cheese", "shoes", "chips")],
  [C("¿Qué sonido puedes alargar sin cortarlo?", "El aire de sh sale continuo.", "sh", "ch", "ninguno de los dos"),
   C("¿Cuál pareja se diferencia solo en ch y sh?", "chop y shop comparten el resto.", "chop y shop", "chair y fish", "lunch y shoe"),
   C(ADULT + "«ship». ¿Qué dibujo señalas?", "ship significa barco.", "un barco", "una papa frita", "un zapato")],
  [A("Escribe la palabra del canto que significa tienda.", "shop", "Aparece al final del verso 2."),
   A("Separa en dos grupos, ch y sh: chair, fish, cheese, shoe.", "ch: chair, cheese; sh: fish, shoe", "Cada palabra va según el sonido que contiene."),
   C(CHANT + " ¿Qué palabra rima con top?", "shop y top terminan igual.", "shop", "fish", "shoes")],
  [C("En una tienda pides «a ship» cuando quieres papas fritas. ¿Qué pueden entender?", "ship nombra un barco.", "que pides un barco", "que pides un zapato", "que pides una silla"),
   C("¿Qué palabra tiene el sonido sh al final?", "fish acaba con sh.", "fish", "lunch", "chip")],
  [A(ADULT + "«cheap, sheep». (cheap = barato, sheep = oveja). Escribe en español cuál es la segunda palabra.", "oveja", "La segunda empieza con sh: sheep."),
   A("En «she sells shoes», ¿cuántas palabras empiezan con el sonido sh?", "2", "she y shoes; sells empieza con s.")],
  [C("Quieres decirle a alguien que se siente en una silla. ¿Qué palabra pronuncias?", "chair es silla y lleva el sonido ch.", "chair, con ch", "share, con sh", "shoe, con sh")],
  [A("¿Cómo suena sh?", "Como cuando se pide silencio: shhh", "Es un aire continuo."),
   A("Escribe una palabra que empiece con ch.", "Por ejemplo: chip, chair o cheese", "Comienza con el sonido ch."),
   A("¿Cambia el significado entre chop y shop?", "Sí", "Un solo sonido distingue picar de tienda.")],
  task("Aprende el canto y dilo dos veces a la persona que te escucha, primero despacio y luego con palmadas. Después di chop y shop mezclados cinco veces para que adivine cuál dijiste.", "Chip, chop, chip, chop... Luego: shop (la persona señala «tienda»).", ["distingue ch y sh al decir", "mantiene el ritmo", "quien escucha acierta la mayoría"], ["canto dicho en voz alta", "registro de aciertos"], ["decir sh como ch", "ir muy rápido"], "Si la persona se confunde, exagera la forma de los labios y repite."),
  "Mírate en un espejo mientras dices shhh y ch y describe la diferencia.",
  "Agrega dos versos al canto usando chair y brush.")

# ------------------------------------------------------------------ clase 2
POEM = "«A blue boat by the bay, / a van that takes me far away. / Vote for the best, bring your vest, / the bees are buzzing, take a rest.» (bay = bahía, van = furgón, vote = votar, vest = chaleco, buzzing = zumbando, rest = descanso)"

L(OA, 2, MAT,
  "Aprenderé a distinguir y producir los sonidos b y v en un poema. Sirve para que boat (bote) no se confunda con vote (votar).",
  ["Conozco palabras como blue, boat y bee."],
  ["En español, b y v suenan igual. En inglés no. Para b se juntan bien los dos labios y se abren de golpe: boat, blue, bee, best.",
   "Para v, los dientes de arriba tocan suavemente el labio inferior y el aire vibra al salir: vote, van, vest, very. La v se puede alargar: vvvv, y con la mano en la garganta sentirás vibración. La b también usa la voz: lo que las distingue es la boca.",
   "Parejas que solo cambian en ese sonido: boat y vote, best y vest, ban (prohibir) y van, bet (apostar) y vet (veterinario). Mira tus labios: si se cierran, es b; si los dientes tocan el labio, es v. Primero escucha, luego repite y al final lee el poema."],
  [("boat", "bote"), ("vote", "votar"), ("best", "el mejor"), ("vest", "chaleco"), ("van", "furgón"), ("vet", "veterinario"), ("very", "muy")],
  [("Decidir el sonido", "¿Cómo pones la boca para van?", ["La primera letra es v.", "Los dientes de arriba tocan el labio inferior."], "Dientes sobre el labio inferior, dejando salir aire con vibración"),
   ("Distinguir un par", POEM + " ¿Qué palabra del poema forma pareja con boat?", ["Busco otra que cambie b por v.", "vote cambia solo el primer sonido."], "vote")],
  [("Pronunciar vote como boat.", "Se juntan los labios en vez de usar los dientes.", "Apoya los dientes en el labio antes de hablar."),
   ("Morderse fuerte el labio en la v.", "El aire no puede salir.", "Apoya los dientes suavemente.")],
  [C("¿Qué sonido se hace juntando los dos labios?", "La b cierra ambos labios.", "b", "v", "ninguno"),
   C("¿Cuál palabra empieza con v?", "van comienza con v.", "van", "bay", "bee"),
   C(POEM + " ¿De qué color es el bote?", "El poema dice a blue boat.", "blue", "green", "red")],
  [C("¿Qué pareja se diferencia solo en b y v?", "best y vest comparten el resto.", "best y vest", "boat y van", "blue y very"),
   C(ADULT + "«vet». ¿A quién nombró?", "vet es veterinario.", "al veterinario", "a una apuesta", "a un bote"),
   C("¿Dónde sientes vibración al decir vvvv?", "La v vibra en la garganta.", "en la garganta", "en la rodilla", "en el codo")],
  [A("Separa en b y v: bee, vest, boat, very.", "b: bee, boat; v: vest, very", "Cada palabra va según su sonido inicial."),
   A(POEM + " Escribe la palabra que significa chaleco.", "vest", "Aparece en bring your vest."),
   C(POEM + " ¿Qué palabra rima con best?", "vest termina igual que best.", "vest", "boat", "far")],
  [C("Dices «I want to boat» para decir que quieres votar. ¿Qué ocurrió?", "Se usaron los dos labios en vez de dientes y labio.", "usé b en lugar de v", "usé v en lugar de b", "no cambió nada"),
   C("¿Cuál palabra tiene v en el medio?", "seven lleva v dentro de la palabra.", "seven", "table", "rabbit")],
  [A(ADULT + "«berry, very». (berry = baya, very = muy). ¿Cuál se dice juntando los dos labios?", "berry", "Empieza con b."),
   A("En «a van that takes me far away», escribe la única palabra con sonido v.", "van", "Las demás no contienen v.")],
  [C("En el aeropuerto buscas el furgón que te lleva al hotel. ¿Cómo lo pides?", "van es furgón y empieza con v.", "the van, con dientes en el labio", "the ban, juntando los labios", "the bee, juntando los labios")],
  [A("¿Suenan igual b y v en inglés?", "No", "Cambia la posición de la boca."),
   A("¿Qué tocan los dientes de arriba al decir v?", "El labio inferior", "Así se forma el sonido."),
   A("Escribe la palabra para bote.", "boat", "Empieza con b.")],
  task("Lee el poema en voz alta y luego di al azar boat o vote, best o vest. La persona que escucha señala lo que entendió. Practica tres rondas.", "Dices vote; la persona señala «votar».", ["cierra los labios para b", "usa dientes y labio para v", "mejora entre rondas"], ["lectura del poema", "marcas de aciertos por ronda"], ["usar la misma boca para los dos", "leer demasiado rápido"], "Anota la pareja que más falla y repítela mirando un espejo."),
  "Alarga vvvv y luego di b varias veces notando cómo se mueven los labios.",
  "Inventa un verso que tenga una palabra con b y otra con v.")

# ------------------------------------------------------------------ clase 3
RIDDLE1 = "«I sail on the sea but I am not a fish. I carry people from beach to beach. What am I?» (sail = navego, carry = llevo, beach = playa)"
RIDDLE2 = "«I have four legs but I cannot walk. You sit on me to eat your lunch. What am I?» (legs = patas, sit = te sientas)"
RIDDLE3 = "«I come in pairs and live on your feet. Without me, the street feels rough. What am I?» (pairs = pares, rough = áspera)"

L(OA, 3, MAT,
  "Aprenderé a decir adivinanzas con una estrategia: escuchar, marcar los sonidos difíciles, ensayar por trozos y decirlas completas. Sirve para hablar con más seguridad.",
  ["Distingo ch y sh, y también b y v."],
  ["Una adivinanza (riddle) describe algo sin nombrarlo y termina con What am I? (¿qué soy?). Se responde con It's a... o You are a...",
   "Estrategia en cuatro pasos: 1) escucha a quien lee; 2) marca las palabras con ch, sh, b o v; 3) ensaya por trozos cortos (chunks), por ejemplo from beach to beach; 4) di la adivinanza completa y cierra con la pregunta.",
   "La posición de la boca ayuda: beach tiene b al comienzo (labios juntos) y ch al final (aire de golpe). Haz pausas en los puntos. En preguntas que empiezan con What, como What am I?, la voz normalmente baja al final. No busques sonar perfecto: busca que se entienda."],
  [("riddle", "adivinanza"), ("What am I?", "¿qué soy?"), ("It's a...", "es un..."), ("chunk", "trozo de frase"), ("beach", "playa"), ("stress", "acento, parte que se dice con más fuerza")],
  [("Marcar sonidos", RIDDLE1 + " ¿Qué sonidos de la lista (b y ch) tiene beach?", ["Miro el comienzo: b.", "Miro el final: ch."], "b al comienzo y ch al final"),
   ("Ensayar por trozos", "Frase: «You sit on me to eat your lunch.» Divídela para ensayar.", ["Separo grupos con sentido.", "Digo cada grupo y luego los uno."], "You sit on me / to eat your lunch")],
  [("Decir la adivinanza de corrido sin entender las pausas.", "Quien escucha no alcanza a pensar.", "Haz una pausa en cada punto."),
   ("Responder con una sola letra o gesto.", "Se pierde la práctica oral.", "Contesta It's a... y el nombre.")],
  [C(RIDDLE1 + " ¿Cuál es la respuesta?", "Un barco navega y lleva personas.", "a ship", "a chip", "a shoe"),
   C(RIDDLE2 + " ¿Cuál es la respuesta?", "Tiene cuatro patas y sirve para sentarse.", "a chair", "a share", "a dog"),
   C(RIDDLE3 + " ¿Cuál es la respuesta?", "Van en pares y se usan en los pies.", "shoes", "cheese", "boats")],
  [C("¿Con qué frase terminan estas adivinanzas?", "Es la pregunta final.", "What am I", "Where is it", "How are you"),
   C(RIDDLE2 + " ¿Qué palabra tiene el sonido ch al final?", "lunch acaba con ch.", "lunch", "legs", "walk"),
   C(RIDDLE1 + " ¿Cuál palabra empieza con b y termina con ch?", "beach tiene ambos sonidos.", "beach", "fish", "carry")],
  [A("Responde en inglés a «I have wheels and four doors. What am I?» (wheels = ruedas). Empieza con It's a.", "It's a car.", "Un auto tiene ruedas y puertas."),
   A("Ordena los pasos: (1) ensayar por trozos, (2) escuchar, (3) decir completa, (4) marcar sonidos. Escribe los números.", "2, 4, 1, 3", "Es el orden de la estrategia."),
   C("¿Dónde conviene hacer una pausa en «I come in pairs and live on your feet. Without me...»?", "El punto señala una pausa.", "después de feet", "después de come", "después de on")],
  [C("Lila dice «a chip» como respuesta a la adivinanza del mar. ¿Qué debe cambiar?", "La respuesta empieza con sh.", "usar el sonido sh", "usar el sonido v", "decir la palabra al revés"),
   C("¿Para qué sirve ensayar por trozos?", "Permite practicar poco a poco.", "para decir frases largas con fluidez", "para eliminar palabras", "para escribir más rápido")],
  [A(ADULT + "«I am very big and I take you to school. I am yellow in many countries. What am I?» Responde con It's a.", "It's a bus.", "Un vehículo grande que lleva al colegio."),
   C("¿Cuál adivinanza contiene el sonido v y el sonido b?", "very tiene v y bus tiene b.", "I am a very big bus", "She sells fish", "Chop the cheese")],
  [C("En un juego dices una adivinanza y nadie entiende la palabra «shoes». ¿Qué haces primero?", "Repetir despacio el sonido ayuda a entenderla.", "repetirla despacio marcando sh", "cambiar de juego", "decirla más rápido")],
  [A("¿Qué es un riddle?", "Una adivinanza", "Describe algo sin nombrarlo."),
   A("¿Cómo se empieza a responder?", "It's a...", "Introduce el nombre de la cosa."),
   A("¿Qué haces antes de decir la adivinanza completa?", "Ensayar por trozos", "Da fluidez y seguridad.")],
  task("Inventa una adivinanza de dos oraciones sobre uno de estos objetos: brush (cepillo), chair o boat. Termina con What am I? Ensaya con los cuatro pasos y dísela a alguien.", "I have many small hairs. You use me on your teeth. What am I?", ["no nombra el objeto", "termina con la pregunta", "se entiende al decirla"], ["adivinanza escrita", "presentación oral"], ["decir la respuesta antes", "no hacer pausas"], "Pregunta qué palabra costó entender y practícala de nuevo."),
  "Repite las tres adivinanzas marcando con una palmada cada palabra con ch o sh.",
  "Escribe otra adivinanza que use una palabra con v.")

# ------------------------------------------------------------------ clase 4
DIAL = "«Vicky: Bob, where is your new watch? Bob: It's in the box by the chair. Vicky: Can you show me? Bob: Sure! But first, wash your hands. We have cherries for you.» (watch = reloj, box = caja, show = mostrar, cherries = cerezas)"

L(OA, 4, MAT,
  "Aprenderé a representar un diálogo cuidando los sonidos ch, sh, b y v, y a pedir que repitan. Sirve para conversar y entenderse.",
  ["Sé decir adivinanzas y distinguir los sonidos."],
  ["En un diálogo cada persona tiene su turno. Antes de actuar, lee una vez y marca las palabras difíciles. watch (reloj) termina en ch y wash (lavar) termina en sh: una sola diferencia cambia el sentido.",
   "Si no entiendes, pide ayuda en inglés: Can you say that again, please? (¿puedes repetirlo, por favor?) o How do you say...? (¿cómo se dice...?). Eso es parte de conversar bien.",
   "La entonación sube en muchas preguntas de sí o no, como Can you show me?, y baja en oraciones como It's in the box y en preguntas con where o what, como Where is your new watch? Actúa mirando a tu compañero y usa gestos que ayuden: mostrar la muñeca para watch o frotar las manos para wash."],
  [("watch", "reloj"), ("wash", "lavar"), ("show", "mostrar"), ("box", "caja"), ("Can you say that again?", "¿puedes repetirlo?"), ("turn", "turno"), ("cherries", "cerezas")],
  [("Diferenciar watch y wash", DIAL + " ¿Cuál de las dos pide Bob que haga Vicky con sus manos?", ["La frase es wash your hands.", "wash termina en sh."], "Lavarlas (wash)"),
   ("Pedir repetición", "No oíste bien una palabra. ¿Qué dices?", ["Busco una frase amable.", "Uso please al final."], "Can you say that again, please?")],
  [("Decir watch your hands cuando se quiere decir lávate.", "watch your hands significa mira tus manos.", "Termina con sh: wash."),
   ("Quedarse callado al no entender.", "El otro no sabe que necesitas ayuda.", "Pide que repitan en inglés.")],
  [C(DIAL + " ¿Dónde está el reloj?", "Bob dice que está en la caja junto a la silla.", "en la caja", "en la mochila", "en el baño"),
   C(DIAL + " ¿Qué fruta ofrece Bob?", "Dice We have cherries.", "cerezas", "bananas", "peras"),
   C("¿Qué palabra termina en sh?", "wash acaba en sh.", "wash", "watch", "chair")],
  [C(DIAL + " ¿Qué pide Vicky?", "Can you show me significa muéstrame.", "que le muestre el reloj", "que lave la caja", "que le compre cerezas"),
   C("¿Qué significa Can you say that again, please?", "Pide repetir con cortesía.", "¿puedes repetirlo, por favor", "¿dónde está mi reloj", "¿quieres lavarte"),
   C(DIAL + " ¿Qué nombre empieza con v?", "Vicky comienza con v y Bob con b.", "Vicky", "Bob", "ninguno")],
  [A(DIAL + " Copia dos palabras de Bob o Vicky que empiecen con ch.", "chair, cherries", "Ambas inician con ese sonido."),
   A("Completa con watch o wash: I ___ my face every morning.", "wash", "Se lava la cara."),
   A("Ordena: again / you / that / can / say / ?", "Can you say that again?", "La pregunta empieza con Can.")],
  [C("¿En cuál frase sube normalmente la voz al final?", "Es una pregunta de sí o no.", "Can you show me", "It's in the box", "We have cherries"),
   C("Un compañero dice «I have a new wash» señalando su muñeca. ¿Qué quiso decir?", "El gesto indica un reloj.", "watch", "wish", "wall")],
  [A(DIAL + " ¿Qué dos palabras de la primera intervención de Bob empiezan con b?", "box y by", "Son las que inician con b en It's in the box by the chair."),
   C("Dices «ban» queriendo decir furgón. ¿Cómo lo corriges?", "van exige dientes en el labio.", "apoyar los dientes en el labio inferior", "juntar con más fuerza los dos labios", "decir shhh")],
  [C("En clase tu pareja de diálogo habla muy rápido. ¿Qué haces?", "Se pide repetir amablemente.", "decir Can you say that again, please", "inventar cualquier respuesta para seguir", "salir de la sala")],
  [A("¿Qué diferencia hay entre watch y wash?", "El sonido final: ch o sh", "Cambia de reloj a lavar."),
   A("En inglés, ¿con qué frase pides que te repitan lo dicho?", "Can you say that again, please?", "Es una petición cortés."),
   A("¿Qué gestos ayudan a entender watch?", "Mostrar la muñeca", "Allí se lleva el reloj.")],
  task("Representa el diálogo de Vicky y Bob con una persona de tu casa y luego cambien de papel. Después cambia el objeto por a ball, a brush o a violin y la ubicación por on the bed.", "Vicky: Bob, where is your brush? Bob: It's on the bed.", ["respeta los turnos", "pronuncia con cuidado ch, sh, b y v", "cambia objeto y lugar con sentido"], ["representación oral", "diálogo modificado escrito"], ["confundir watch y wash", "leer sin mirar a la otra persona"], "La otra persona dice qué palabra sonó dudosa y la repiten juntos."),
  "Practica en pares watch/wash y chair/share cinco veces cada uno.",
  "Agrega dos turnos al diálogo con la palabra vest.")

# ------------------------------------------------------------------ clase 5
MONO = "«Hello! My name is Vicente. On Saturdays I visit the beach with my family. I see boats, shells and birds. I eat a cheese sandwich on a bench. Then I wash my feet and go home. It is the best day of the week!» (shells = conchas, bench = banca, feet = pies, week = semana)"
SONG = "«Shake the shells and wave your hand, / bring your bucket to the sand. / Very big waves, very small, / cheer and cheer, we love them all.» (shake = sacude, wave = saluda u ola, bucket = balde, sand = arena, cheer = animar)"

L(OA, 5, MAT,
  "Aprenderé a presentar un monólogo y un canto por mi cuenta, cuidando los sonidos ch, sh, b y v, y a revisarme. Sirve para hablar en inglés frente a otros con apoyo mínimo.",
  ["Conozco los sonidos ch, sh, b y v y sé ensayar por trozos."],
  ["Un monólogo es cuando una sola persona habla seguido: se presenta, cuenta algo en orden y cierra. Prepara tu monólogo marcando los sonidos que te cuestan y pausando en cada punto.",
   "Repasa la boca: ch suelta el aire de golpe (cheese, bench), sh deja salir un shhh (shells, wash), b junta los labios (beach, boats) y v apoya los dientes en el labio (visit, very).",
   "Revísate con tres preguntas: ¿se entendieron las palabras con esos sonidos?, ¿hice pausas?, ¿hablé con voz suficiente? Puedes decir Let me try again (déjame intentarlo de nuevo) si te equivocas. Equivocarse al ensayar es parte de aprender."],
  [("monologue", "monólogo"), ("visit", "visitar"), ("shells", "conchas"), ("bench", "banca"), ("wave", "ola o saludar"), ("Let me try again", "déjame intentar de nuevo"), ("pause", "pausa")],
  [("Marcar antes de hablar", MONO + " ¿Qué sonido lleva visit al comienzo?", ["La primera letra es v.", "Apoyo los dientes en el labio."], "v"),
   ("Revisar un error", "Dijiste «I bisit the beach». ¿Cómo lo arreglas?", ["La palabra correcta empieza con v.", "Digo Let me try again y la repito."], "I visit the beach")],
  [("Memorizar sin saber qué significa.", "Se pierde la intención y las pausas.", "Entiende cada oración antes de decirla."),
   ("Detenerse y abandonar tras un error.", "Todos se equivocan al practicar.", "Di Let me try again y continúa.")],
  [C(MONO + " ¿Quién habla?", "Se presenta como Vicente.", "Vicente", "Victoria", "Bob"),
   C(MONO + " ¿Qué come?", "Dice a cheese sandwich.", "a cheese sandwich", "a fish soup", "an apple pie"),
   C(SONG + " ¿Qué se lleva a la arena?", "El verso 2 dice bring your bucket.", "a bucket", "a bench", "a van")],
  [C(MONO + " ¿Cuál es la idea general?", "Cuenta qué hace los sábados en la playa.", "un sábado en la playa", "una compra en la feria", "una clase de ciencias"),
   C(MONO + " ¿Qué hace antes de irse a casa?", "Then I wash my feet and go home.", "se lava los pies", "lee un libro", "pasea en furgón"),
   C(SONG + " ¿Qué palabra rima con small?", "all termina igual que small.", "all", "hand", "sand")],
  [A(MONO + " Copia dos palabras con sonido sh.", "shells, wash", "Ambas contienen el sonido sh."),
   A(SONG + " Escribe la palabra que empieza con v.", "very", "Es la que inicia con v en el canto."),
   A("Separa en ch y sh: bench, shake, cheer, shells.", "ch: bench, cheer; sh: shake, shells", "Cada una va según su sonido.")],
  [C(MONO + " Pablo lee «I see votes» en lugar de «I see boats». ¿Qué cambia?", "votes significa votos.", "dice que ve votos y no botes", "no cambia nada", "dice que ve conchas en la arena"),
   C("¿Qué ayuda más a que se entienda un monólogo?", "Las pausas y la voz clara facilitan la escucha.", "pausar en los puntos y hablar claro", "leer muy rápido para terminar antes", "mirar solo al suelo")],
  [A(SONG + " ¿Cuántas veces aparece cheer?", "2", "El verso final dice cheer and cheer."),
   C("¿Qué palabra se dice juntando los labios y termina con aire de golpe?", "beach empieza con b y acaba en ch.", "beach", "very", "shells")],
  [C("Presentas tu monólogo y confundes shells con chells. ¿Qué haces?", "Corregir y seguir es una buena práctica.", "decir Let me try again y repetir shells", "terminar la presentación en silencio", "pasar a otra lengua")],
  [A("Cuando presentas un monólogo, ¿cuántas personas hablan?", "Una sola", "Nadie más responde mientras se habla."),
   A("¿Qué dices para intentar otra vez?", "Let me try again", "Pide una nueva oportunidad."),
   A("¿Qué posición de boca usa la v?", "Dientes de arriba en el labio inferior", "Distingue la v de la b.")],
  task("Prepara y presenta un monólogo de 5 oraciones sobre un día favorito. Usa al menos una palabra con ch, sh, b y v. Banco: beach, bike, visit, very, chair, lunch, shop, wash.", "Hello! On Sundays I ride my bike. I visit a shop. I eat lunch on a chair. It is a very good day.", ["cinco oraciones en orden", "incluye los cuatro sonidos", "hace pausas y se entiende"], ["texto de apoyo", "presentación oral"], ["leer sin pausas", "pronunciar b y v igual"], "Revísate con las tres preguntas y vuelve a decir solo la oración que falló."),
  "Canta o recita el canto de la playa dos veces, la segunda más despacio.",
  "Presenta tu monólogo sin leer, usando solo cuatro dibujos como guía.")

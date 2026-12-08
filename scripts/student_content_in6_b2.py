"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 07 (textos literarios: rimas, poemas, tiras cómicas, cuentos).

Todas las obras son originales; los dibujos se describen por escrito entre corchetes.
"""
from __future__ import annotations

from student_content_in6_b import A, C, L, task

OA = "IN06 OA 07"
MAT = "Los textos y las descripciones de dibujos escritos en este cuaderno, lápiz y una hoja."

# ------------------------------------------------------------------ clase 1
KITE = "[Dibujo: un volantín rojo sobre un cerro y una niña que sujeta el hilo.] «Fly, little kite, fly up high, / paint a red line across the sky. / Fly, little kite, don't come down, / wave to the houses of my town.» (kite = volantín, up high = muy alto, sky = cielo, wave = saluda, town = pueblo)"
RAIN = "[Dibujo: un niño mira por la ventana; afuera llueve y hay un charco.] «Drip, drop, the rain won't stop, / it taps my window, tip, tip, top. / Drip, drop, I sit and wait / to jump in puddles by the gate.» (tap = golpear suave, wait = esperar, puddles = charcos, gate = portón)"

L(OA, 1, MAT,
  "Aprenderé a reconocer rimas y poemas y a descubrir su tema general usando el dibujo, las palabras que riman y las que se repiten. Sirve para disfrutar un poema sin entender cada palabra.",
  ["Conozco palabras de la naturaleza como rain y sky."],
  ["Una rima o poema (rhyme, poem) se escribe en versos, que son líneas cortas. Aquí una barra (/) separa un verso del siguiente. Dos palabras riman cuando suenan igual al final, como high y sky.",
   "La repetición de frases ayuda a recordar y señala lo importante: si Fly, little kite aparece dos veces, el volantín es el centro del poema. El tema (theme) responde «¿de qué trata?» y se puede decir en pocas palabras.",
   "El apoyo visual da pistas antes de leer: aquí los dibujos están descritos entre corchetes. Mira quién aparece, qué hace y cómo está el tiempo. Después lee los versos en voz alta y escucha qué sonidos se parecen al final de cada línea."],
  [("rhyme", "rima"), ("poem", "poema"), ("line", "verso o línea"), ("theme", "tema"), ("kite", "volantín"), ("puddle", "charco"), ("repeat", "repetir")],
  [("Tema con dibujo y repetición", KITE + " ¿De qué trata?", ["El dibujo muestra un volantín.", "Fly, little kite se repite dos veces."], "De un volantín que vuela alto"),
   ("Hallar una rima", KITE + " ¿Qué palabra rima con down?", ["Miro el final de los versos 3 y 4.", "down y town suenan igual."], "town")],
  [("Creer que dos palabras riman porque empiezan igual.", "La rima depende del sonido final.", "Di en voz alta el final de cada palabra."),
   ("Decir que el tema es la primera palabra del poema.", "El tema abarca todo el texto.", "Considera dibujo, repeticiones y acciones juntos.")],
  [C(RAIN + " ¿De qué trata el poema?", "El dibujo y las palabras rain y puddles muestran lluvia.", "de esperar para saltar en los charcos", "de un viaje en avión", "de un cumpleaños"),
   C(KITE + " ¿De qué color es la línea que pinta el volantín?", "El verso 2 dice a red line.", "red", "blue", "green"),
   C(RAIN + " ¿Qué sonido imita Drip, drop?", "Son sonidos que hacen las gotas al caer.", "las gotas de lluvia", "el timbre de casa", "un perro")],
  [C(KITE + " ¿Qué frase se repite?", "Aparece al comienzo de los versos 1 y 3.", "Fly, little kite", "up high", "my town"),
   C(KITE + " ¿Cuál es el par que rima?", "high y sky terminan con el mismo sonido.", "high y sky", "kite y town", "red y line"),
   C(RAIN + " ¿Qué quiere hacer la voz del poema después de esperar?", "El último verso habla de saltar en charcos.", "saltar en charcos", "cerrar la ventana y dormir", "pintar el portón")],
  [A(RAIN + " Escribe la palabra que rima con wait.", "gate", "Los versos 3 y 4 terminan con el mismo sonido."),
   A(RAIN + " ¿Dónde está el niño del dibujo? Escribe en español.", "Mirando por la ventana (dentro de la casa)", "La descripción del dibujo y el verso 2 lo muestran."),
   C(KITE + " ¿Qué pide la voz al volantín en el verso 3?", "Don't come down significa no bajes.", "que no baje", "que se rompa", "que duerma")],
  [C("Quieres que rime: «I see a frog / sitting on a ___». (frog = rana). ¿Qué palabra va?", "log termina con el mismo sonido que frog.", "log", "chair", "stone"),
   C(RAIN + " ¿Qué título resume mejor el tema?", "Debe incluir la lluvia y la espera.", "Waiting for puddles", "My new bicycle", "A day at the beach in summer")],
  [C(KITE + " ¿Qué sentimiento transmite el poema?", "El ánimo es alegre: pide volar alto y saludar al pueblo.", "alegría y entusiasmo", "miedo y peligro", "enojo con la niña"),
   A("Lee: «The sun is warm, the day is long, / the birds are singing a happy ___». (warm = tibio, singing = cantando). Completa con una palabra del banco (song / tree / rock) que rime con long.", "song", "long y song terminan igual y los pájaros cantan una canción.")],
  [C("Un librito muestra el dibujo de una luna grande y estrellas, y el verso se repite «Good night, little house». Antes de leerlo, ¿sobre qué tratará probablemente?", "La luna, las estrellas y good night apuntan a la noche.", "sobre la hora de dormir", "sobre un partido de fútbol", "sobre ir al supermercado")],
  [A("¿Cómo se llama cada línea de un poema en español?", "Verso", "Los poemas se organizan en versos."),
   A("¿Cuándo riman dos palabras?", "Cuando suenan igual al final", "La rima depende del sonido final."),
   A("¿Para qué sirve la repetición en una rima?", "Para recordar y destacar lo importante", "La frase repetida señala el centro del poema.")],
  task("Completa tu propio poema de dos versos usando uno de estos comienzos: «I have a cat, / it sits on a ___» o «Look at the tree, / it is big for ___». Luego dibuja o describe un apoyo visual y di el tema en español.", "I have a cat, / it sits on a mat. Tema: un gato que descansa.", ["los versos riman", "el dibujo o descripción coincide", "dice el tema"], ["poema escrito", "lectura en voz alta"], ["elegir palabras que no riman", "dibujar algo sin relación"], "Léelo en voz alta dos veces y cambia la palabra final si no suena parecida."),
  "Lee en voz alta los dos poemas marcando con palmadas cada palabra que rima.",
  "Agrega dos versos nuevos al poema del volantín que rimen entre sí.")

# ------------------------------------------------------------------ clase 2
STORY = "[Dibujo: un faro blanco, un hombre mayor con linterna y una niña con impermeable amarillo.] «One stormy night, Amparo stayed with her grandfather at the old lighthouse. Suddenly the big lamp went out. Grandfather could not climb the stairs because his knee hurt. Amparo took a torch, climbed the stairs and pressed the red button. The lamp shone again, and a fishing boat found its way home.» (stormy = tormentosa, lighthouse = faro, went out = se apagó, knee = rodilla, torch = linterna, shone = brilló)"

L(OA, 2, MAT,
  "Aprenderé a identificar personajes, lugar, tiempo y acciones en un cuento usando palabras clave y el dibujo. Sirve para contar con tus palabras quién hizo qué, dónde y cuándo.",
  ["Sé reconocer un tema general.", "Conozco palabras de la familia como grandfather."],
  ["Un cuento (story) responde a cuatro preguntas. Who? pide los personajes (characters). Where? pide el lugar (setting). When? pide el tiempo, como one night o in summer. What did they do? pide las acciones.",
   "Las acciones de un cuento suelen estar en pasado: stayed (se quedó), took (tomó), climbed (subió), pressed (apretó). Algunos pasados terminan en -ed y otros cambian, como take que pasa a took o go que pasa a went.",
   "El dibujo anticipa personajes y lugar antes de leer. Luego marca las palabras clave de cada pregunta. La palabra suddenly (de repente) anuncia un problema o cambio, y because explica la razón de algo."],
  [("character", "personaje"), ("setting", "lugar donde ocurre"), ("suddenly", "de repente"), ("because", "porque"), ("climbed", "subió"), ("took", "tomó"), ("lighthouse", "faro")],
  [("Quién y dónde", STORY + " ¿Quiénes son los personajes y dónde están?", ["Busco nombres y personas: Amparo y su abuelo.", "La palabra lighthouse indica el lugar."], "Amparo y su abuelo, en un faro antiguo"),
   ("Cuándo", STORY + " ¿Cuándo ocurre?", ["Miro el comienzo del cuento.", "One stormy night es una expresión de tiempo."], "Una noche de tormenta")],
  [("Confundir el lugar con el tiempo.", "Where pide lugar y when pide momento.", "Anota cada pista bajo su pregunta."),
   ("Atribuir una acción al personaje equivocado.", "El abuelo no subió porque le dolía la rodilla.", "Busca el nombre que va justo antes del verbo.")],
  [C(STORY + " ¿Quién subió las escaleras?", "El texto dice que Amparo tomó la linterna y subió.", "Amparo", "el abuelo", "un pescador"),
   C(STORY + " ¿En qué lugar ocurre?", "Se nombra the old lighthouse.", "en un faro", "en una escuela", "en un tren"),
   C(STORY + " ¿Qué se apagó?", "La oración dice the big lamp went out.", "la gran lámpara", "la cocina", "la radio")],
  [C(STORY + " ¿Por qué el abuelo no subió?", "because introduce que le dolía la rodilla.", "porque le dolía la rodilla", "porque dormía", "porque no tenía linterna"),
   C(STORY + " ¿Cómo era el tiempo esa noche?", "stormy significa con tormenta.", "con tormenta", "soleado", "con nieve"),
   C(STORY + " ¿Cuál es el tema del cuento?", "Una niña resuelve un problema y ayuda a un barco.", "una niña valiente que ayuda", "una fiesta en la playa", "cómo se pesca con red")],
  [A(STORY + " Escribe en inglés el verbo que dice lo que Amparo hizo con el botón rojo.", "pressed", "La oración es pressed the red button."),
   A(STORY + " ¿Qué objeto usó Amparo para alumbrarse? Escríbelo en inglés.", "a torch", "Dice Amparo took a torch."),
   C(STORY + " ¿Qué color tiene el impermeable del dibujo?", "La descripción dice impermeable amarillo.", "amarillo", "rojo", "blanco")],
  [C(STORY + " ¿Qué palabra anuncia que aparece el problema?", "Suddenly marca un cambio repentino.", "Suddenly", "grandfather", "again"),
   C(STORY + " ¿Qué pasó gracias a Amparo?", "Al brillar la lámpara, el bote encontró el camino.", "un bote pudo volver a casa", "la tormenta terminó para siempre", "el abuelo subió corriendo")],
  [A("Lee: «Last summer, Tito and his dog camped near a lake.» Responde en español: quién, dónde y cuándo.", "Tito y su perro; cerca de un lago; el verano pasado", "Cada dato responde una pregunta del cuento."),
   C("Completa en pasado: «Yesterday Lola ___ her umbrella and went out.» (umbrella = paraguas)", "El pasado de take es took.", "took", "take", "takes")],
  [C("Un cuento muestra el dibujo de una cocina, un reloj que marca las ocho de la mañana y un niño quemando tostadas. ¿Qué pista responde a When?", "El reloj indica el momento.", "el reloj que marca las ocho", "la cocina", "el niño")],
  [A("¿Qué pregunta en inglés sirve para encontrar los personajes?", "Who?", "Who pregunta por personas."),
   A("¿Qué significa setting?", "El lugar donde ocurre la historia", "Responde a la pregunta Where."),
   A("¿Qué tiempo verbal suelen usar las acciones de un cuento?", "El pasado", "Narran hechos ya ocurridos.")],
  task("Haz una ficha del cuento del faro con cuatro casillas: characters, setting, time y actions. Escribe las respuestas en inglés copiando palabras del texto.", "Characters: Amparo, grandfather. Setting: old lighthouse. Time: one stormy night. Actions: took a torch, climbed, pressed.", ["las cuatro casillas están completas", "los datos vienen del texto", "las acciones son verbos en pasado"], ["ficha escrita", "relato oral en español usando la ficha"], ["poner el lugar en el tiempo", "inventar personajes"], "Comprueba cada casilla señalando la palabra exacta en el cuento."),
  "Subraya los verbos en pasado del cuento y di su significado.",
  "Cambia el lugar del cuento y escribe dos oraciones con el nuevo escenario.")

# ------------------------------------------------------------------ clase 3
TURTLE = "[Dibujos: 1) una tortuga en un huerto; 2) una cerca rota; 3) la tortuga de vuelta en su caja.] «Pepa the turtle lived in a small garden. One morning, she found a hole in the fence and walked outside. The street was loud and she was scared. Then a boy called Simón saw her. He carried her home and fixed the fence. At night, Pepa slept happily in her box.» (turtle = tortuga, hole = agujero, fence = cerca, loud = ruidosa, scared = asustada, carried = llevó, fixed = arregló)"

L(OA, 3, MAT,
  "Aprenderé a ordenar los hechos de un cuento en inicio, desarrollo y final (beginning, middle, end) usando conectores y dibujos. Sirve para resumir una historia sin perder el orden.",
  ["Sé reconocer personajes, lugar, tiempo y acciones."],
  ["Todo cuento tiene tres partes. El inicio (beginning) presenta quién es el personaje y dónde está. El desarrollo (middle) trae un problema y lo que ocurre. El final (end) muestra cómo termina o se resuelve.",
   "Hay palabras que ayudan a ordenar: one morning o once upon a time suelen abrir; then, after that y suddenly continúan; at night o finally suelen cerrar.",
   "Estrategia: numera los dibujos y escribe una frase corta para cada parte. Si no entiendes una palabra, usa el dibujo y las oraciones vecinas. Un resumen no repite todo: solo los hechos que cambian la historia."],
  [("beginning", "inicio"), ("middle", "desarrollo, parte del medio"), ("end", "final"), ("once upon a time", "había una vez"), ("then / after that", "entonces, después de eso"), ("finally", "finalmente"), ("scared", "asustado")],
  [("Hallar el inicio", TURTLE + " ¿Qué hechos pertenecen al inicio?", ["El inicio presenta personaje y lugar.", "La primera oración nombra a Pepa y el huerto."], "Pepa la tortuga vive en un huerto pequeño"),
   ("Hallar el problema", TURTLE + " ¿Cuál es el problema del desarrollo?", ["Busco la parte donde algo cambia.", "Pepa sale por un agujero y se asusta."], "Pepa sale a la calle por un agujero y se asusta")],
  [("Contar el final primero porque es lo que más gustó.", "Un resumen sigue el orden de los hechos.", "Numera antes de contar."),
   ("Creer que el desarrollo es solo una oración.", "Puede tener varios hechos encadenados.", "Junta todo lo que ocurre desde el problema hasta la solución.")],
  [C(TURTLE + " ¿Quién ayuda a Pepa?", "El texto dice que un niño llamado Simón la ve.", "Simón", "otra tortuga", "un cartero"),
   C(TURTLE + " ¿Cómo termina el cuento?", "La última oración muestra a Pepa durmiendo feliz.", "Pepa duerme feliz en su caja", "Pepa se queda a vivir en la calle", "Simón se pierde"),
   C(TURTLE + " ¿Cómo estaba la calle?", "The street was loud significa ruidosa.", "ruidosa", "vacía", "nevada")],
  [A(TURTLE + " Ordena: (1) Simón la lleva a casa, (2) Pepa encuentra un agujero, (3) Pepa duerme en su caja. Escribe los números.", "2, 1, 3", "El agujero ocurre antes del rescate y del sueño."),
   C(TURTLE + " ¿En qué parte está «Pepa slept happily»?", "Es cómo termina todo.", "end", "beginning", "middle"),
   C(TURTLE + " ¿Qué pasó con la cerca?", "La oración dice fixed the fence.", "Simón la arregló", "Pepa la pintó", "siguió rota")],
  [C("Completa: «Leo lost his cap. ___, he looked under the bed.» (lost = perdió, cap = gorro)", "Then une un hecho con lo que viene después.", "Then", "Once upon a time", "Because of"),
   C("¿Cuál frase abre mejor un cuento?", "Once upon a time presenta el comienzo.", "Once upon a time there was a fox", "Finally the fox went to bed", "After that, the fox ran away"),
   A("Ordena este mini cuento: (A) Finally, they ate it. (B) First, Ana and Beto picked apples. (C) Then they made a pie. (pie = tarta). Escribe las letras.", "B, C, A", "First, then y finally marcan el orden.")],
  [C(TURTLE + " Si se quita la parte del agujero, ¿qué se pierde?", "El agujero explica cómo salió y origina el problema.", "la causa del problema", "el nombre del niño", "el color de la caja"),
   C(TURTLE + " ¿Cuál es el mejor resumen en orden?", "Respeta huerto, escape, rescate y descanso.", "Pepa vivía en un huerto, salió, Simón la salvó y descansó", "Pepa descansó, luego nació y después salió", "Simón salió, Pepa lo salvó y rompió la cerca")],
  [C(TURTLE + " ¿Cómo cambian los sentimientos de Pepa?", "Primero se asusta y al final duerme feliz.", "de asustada a feliz", "de feliz a enojada", "de aburrida a asustada"),
   A("Lee: «A bird was hungry. It found a seed. It ate the seed and sang.» (seed = semilla). Escribe qué oración es el final.", "It ate the seed and sang.", "Muestra cómo se resuelve el hambre.")],
  [C("Tu primo oyó solo «At night, Pepa slept happily in her box». ¿Qué parte le falta para entender por qué eso es bueno?", "Sin el problema no se sabe que estuvo perdida.", "el escape y el susto", "el nombre de la caja", "la hora exacta")],
  [A("¿Cómo se llaman en inglés las tres partes de un cuento?", "beginning, middle, end", "Son inicio, desarrollo y final."),
   A("¿En qué parte suele aparecer el problema?", "En el desarrollo (middle)", "Allí cambia la situación inicial."),
   A("Escribe un conector que suela cerrar un cuento.", "finally (o at night, at last)", "Indica el último hecho.")],
  task("Cuenta el cuento de Pepa en tres oraciones, una para cada parte. Puedes usar: lived in, walked outside, carried her home. Dibuja tres viñetas o descríbelas por escrito.", "Beginning: Pepa lived in a garden. Middle: She walked outside and Simón found her. End: She slept in her box.", ["una oración por parte", "orden correcto", "dibujo o descripción coherente"], ["tres oraciones", "tres viñetas o descripciones"], ["mezclar las partes", "copiar todo el texto"], "Tapa el texto y revisa que tu resumen todavía se entienda."),
  "Recorta mentalmente el cuento en tres trozos y marca con color dónde empieza cada parte.",
  "Escribe un final distinto para Pepa en dos oraciones.")

# ------------------------------------------------------------------ clase 4
COMIC = "Tira cómica. Viñeta 1: [Dibujo: una niña, Fran, y un niño, Joaquín, frente a una torta sin velas.] Fran: «It's Mum's birthday today!» Joaquín: «Let's decorate the cake!» Viñeta 2: [Dibujo: harina en el piso y un perro con la cara blanca.] Fran: «Oh no! Toby!» Viñeta 3: [Dibujo: los niños limpian y el perro se esconde bajo la mesa.] Joaquín: «Let's clean up first.» Viñeta 4: [Dibujo: la mamá sonríe ante la torta con frutillas (strawberries).] Mum: «What a surprise! Thank you!» (decorate = decorar, clean up = limpiar, strawberries = frutillas)"

L(OA, 4, MAT,
  "Aprenderé a leer una tira cómica uniendo dibujos y globos de diálogo, y a completar o escribir un globo con apoyo. Sirve para entender lo que pasa aunque haya pocas palabras.",
  ["Sé ordenar hechos en inicio, desarrollo y final."],
  ["Una tira cómica (comic strip) se divide en viñetas (panels) que se leen de izquierda a derecha y de arriba hacia abajo. En los globos (speech bubbles) está lo que dicen los personajes; aquí se escribe el nombre antes de las palabras.",
   "El dibujo, descrito entre corchetes, cuenta cosas que nadie dice: la harina en el piso muestra un desastre aunque ningún personaje lo explique. Une imagen y palabras para entender la acción.",
   "Hay expresiones comunes en los cómics: Oh no! muestra sorpresa o problema; Let's... propone hacer algo juntos; What a surprise! expresa asombro alegre. Para escribir un globo, mira la cara y la acción del dibujo."],
  [("comic strip", "tira cómica"), ("panel", "viñeta"), ("speech bubble", "globo de diálogo"), ("Let's", "hagamos, vamos a"), ("Oh no!", "¡oh, no!"), ("surprise", "sorpresa"), ("flour", "harina")],
  [("Dibujo que informa", COMIC + " ¿Quién ensució la cocina, según el dibujo?", ["La viñeta 2 muestra harina y un perro con la cara blanca.", "Fran grita el nombre Toby."], "Toby, el perro"),
   ("Entender una expresión", COMIC + " ¿Qué propone Joaquín en la viñeta 1?", ["Let's anuncia una propuesta.", "decorate the cake es decorar la torta."], "Decorar la torta")],
  [("Leer solo los globos y saltarse los dibujos.", "Parte de la historia está en las imágenes.", "Describe cada viñeta antes de leer el texto."),
   ("Leer las viñetas en cualquier orden.", "El orden construye la historia.", "Sigue los números de las viñetas.")],
  [C(COMIC + " ¿De quién es el cumpleaños?", "Fran dice It's Mum's birthday.", "de la mamá", "de Toby", "de Joaquín"),
   C(COMIC + " ¿Qué animal aparece?", "La descripción habla de un perro.", "un perro", "un gato", "un loro"),
   C(COMIC + " ¿Qué fruta tiene la torta al final?", "La viñeta 4 describe frutillas.", "frutillas", "uvas", "naranjas")],
  [C(COMIC + " ¿Qué expresa Oh no!?", "Aparece cuando ven el desorden.", "que hay un problema", "que todo salió bien", "que tienen sueño"),
   C(COMIC + " ¿Qué hacen primero antes de seguir?", "Joaquín dice Let's clean up first.", "limpiar", "comer la torta", "salir a pasear"),
   C(COMIC + " ¿Cuál es el tema de la tira?", "Los niños preparan una sorpresa con un percance.", "preparar una sorpresa", "cuidar una mascota enferma", "aprender a nadar")],
  [C("Viñeta nueva: [Dibujo: Toby mira la torta y se relame.] ¿Qué globo es adecuado para Fran?", "El dibujo muestra que el perro quiere comer la torta.", "No, Toby! That's for Mum", "Good night, Toby", "I can't find my shoes"),
   C("Viñeta: [Dibujo: un niño bajo la lluvia sin paraguas, con cara triste.] ¿Qué globo corresponde?", "La imagen muestra lluvia y falta de paraguas.", "I forgot my umbrella", "What a sunny day", "Happy birthday to me"),
   A(COMIC + " Ordena: (1) la mamá agradece, (2) aparece la harina, (3) limpian. Escribe los números.", "2, 3, 1", "Las viñetas 2, 3 y 4 muestran ese orden.")],
  [C(COMIC + " ¿Por qué el perro se esconde bajo la mesa?", "Se deduce del dibujo: provocó el desorden.", "porque hizo un desorden", "porque tiene frío", "porque quiere dormir en la torta"),
   C(COMIC + " ¿En qué parte de la historia está la viñeta 2?", "Aparece el problema.", "middle", "beginning", "end")],
  [C(COMIC + " La mamá dice «Thank you!». ¿Qué sabe ella según la tira?", "Ve la torta lista, pero nada indica que viera el desorden.", "que le prepararon una torta", "que Toby fue al veterinario", "que Fran perdió un zapato"),
   A("En el globo falta una palabra: «___ make a card for Grandpa!» (card = tarjeta). Escribe la palabra que propone hacer algo juntos.", "Let's", "Let's invita a realizar una acción en conjunto.")],
  [C("Dibujas una viñeta donde tu personaje abre una caja y encuentra un gatito. ¿Qué globo muestra asombro alegre?", "Expresa sorpresa positiva.", "What a surprise", "I'm so bored", "Close the door")],
  [A("Al leer una tira cómica, ¿qué dirección sigues de una viñeta a otra?", "De izquierda a derecha y de arriba hacia abajo", "Es el orden de lectura habitual."),
   A("¿Qué contiene un speech bubble?", "Lo que dice un personaje", "El globo muestra las palabras habladas."),
   A("¿Qué hace la expresión Let's...?", "Propone hacer algo juntos", "Incluye al hablante y a quien escucha.")],
  task("Crea una tira de 3 viñetas sobre una mascota que busca su pelota. Describe cada dibujo entre corchetes y escribe un globo en inglés por viñeta. Banco: Where is my ball?, Look under the bed!, Here it is!", "1 [perro mira alrededor] Dog: Where is my ball? 2 [niña apunta la cama] Girl: Look under the bed! 3 [perro con pelota] Dog: Here it is!", ["tres viñetas en orden", "dibujo o descripción en cada una", "globos coherentes con la acción"], ["tira escrita", "lectura con voces distintas"], ["globos sin relación con el dibujo", "olvidar el final"], "Muestra tu tira a alguien y pregúntale qué pasa solo mirando las descripciones."),
  "Cuenta la tira de Fran en español usando solo las descripciones.",
  "Inventa una quinta viñeta con descripción y globo.")

# ------------------------------------------------------------------ clase 5
GARDEN = "[Dibujo: una abuela y un niño regando; en tres dibujos la planta crece cada vez más.] «Grandma has a garden. She is a good gardener. Every day we do gardening. We plant, we water, we wait. We plant, we water, we wait. In spring, the garden is full of colorful flowers, and Grandma says: Well done!» (gardener = jardinera, gardening = jardinería, spring = primavera, colorful = colorido, well done = bien hecho)"
FAM = "play, player, playful; teach, teacher; paint, painter, painting"

L(OA, 5, MAT,
  "Aprenderé a leer por mi cuenta un cuento breve usando familias de palabras, frases repetidas y expresiones comunes. Sirve para adivinar palabras nuevas a partir de las que ya conoces.",
  ["Sé encontrar personajes, orden y tema."],
  ["Una familia de palabras (word family) comparte una raíz: garden (jardín), gardener (quien cuida el jardín), gardening (la actividad). La terminación -er suele nombrar a la persona que hace algo, como teach y teacher.",
   "La terminación -ful suele describir una cualidad: color y colorful, play y playful. No siempre es exacta, así que comprueba con la oración. La terminación -ing puede nombrar una actividad, como painting.",
   "Las frases repetidas como We plant, we water, we wait marcan el ritmo y las acciones importantes. Las expresiones como Well done! se usan para felicitar. Para leer solo: mira el dibujo, lee todo, usa la raíz de las palabras y comprueba con el contexto."],
  [("word family", "familia de palabras"), ("gardener", "jardinero o jardinera"), ("colorful", "colorido"), ("playful", "juguetón"), ("painter", "pintor o pintora"), ("well done", "bien hecho"), ("wait", "esperar")],
  [("Usar la raíz", "Lee: «My uncle is a farmer.» (farm = granja). ¿Qué será farmer?", ["La raíz es farm.", "La terminación -er nombra a una persona que hace algo."], "Quien trabaja en una granja (granjero)"),
   ("Frase repetida", GARDEN + " ¿Qué acciones destaca la repetición?", ["Busco la frase que aparece dos veces.", "We plant, we water, we wait."], "Plantar, regar y esperar")],
  [("Pensar que toda palabra terminada en -er es una persona.", "Water o flower terminan en -er y no son personas.", "Comprueba si existe una raíz y si la oración tiene sentido."),
   ("Detenerse en cada palabra desconocida.", "Se pierde el hilo del cuento.", "Sigue leyendo y usa el dibujo y la raíz.")],
  [C("Familias: " + FAM + ". ¿Cuál nombra a una persona que enseña?", "teach más -er forma teacher.", "teacher", "painting", "playful"),
   C(GARDEN + " ¿Quién cuida el jardín junto al niño?", "El texto comienza con Grandma has a garden.", "la abuela", "el cartero", "un maestro"),
   C(GARDEN + " ¿En qué estación se llena de flores?", "La palabra spring significa primavera.", "spring", "winter", "autumn")],
  [C(GARDEN + " ¿Cuál es el tema del cuento?", "Trata de cuidar plantas con paciencia.", "cuidar un jardín con paciencia", "cocinar una sopa", "viajar al mar"),
   C("Familias: " + FAM + ". ¿Qué significa playful?", "Describe a quien tiene ganas de jugar.", "juguetón", "pintor", "profesor"),
   C(GARDEN + " ¿Qué expresa Well done!?", "Es una felicitación por el trabajo.", "una felicitación", "una despedida", "una disculpa")],
  [C("Completa con la familia de paint: «Grandma hung a beautiful ___ on the wall.» (hung = colgó, wall = muro)", "Lo que se cuelga en el muro es la obra, painting.", "painting", "painter", "paint"),
   A("Completa con una palabra de la familia de teach: «My ___ reads us a story.»", "teacher", "La persona que enseña es la teacher."),
   A(GARDEN + " Copia la frase de acciones que se repite.", "We plant, we water, we wait.", "Aparece dos veces seguidas.")],
  [C(GARDEN + " ¿Por qué es importante la palabra wait?", "Las flores aparecen después de un tiempo.", "las plantas tardan en crecer", "la abuela siempre llega muy tarde", "no hay que regar"),
   C("¿Cuál palabra NO pertenece a la familia de garden?", "guitar no comparte la raíz garden.", "guitar", "gardener", "gardening")],
  [A("Lee: «The puppy is very playful.» (puppy = cachorro). Escribe la raíz de playful y qué significa.", "play: jugar", "La raíz indica la acción de jugar."),
   C(GARDEN + " ¿Qué orden es correcto?", "Primero se planta, luego se riega y al final se espera.", "plant, water, wait", "wait, water, plant", "water, wait, plant")],
  [C("En un cuento nuevo lees: «Our neighbor is a baker. He makes bread every morning.» (bake = hornear). ¿Qué es un baker?", "La raíz bake y el pan lo muestran.", "una persona que hornea pan", "un horno roto", "un tipo de verdura de la huerta")],
  [A("¿Qué comparten las palabras de una familia?", "La raíz", "De ella nacen las demás."),
   A("¿Qué suele indicar -er en teacher o painter?", "La persona que hace la acción", "Nombra a quien enseña o pinta."),
   A("¿Para qué sirve una frase repetida en un cuento?", "Para destacar acciones y dar ritmo", "Ayuda a recordar lo esencial.")],
  task("Escribe un microcuento de 4 oraciones con una frase repetida y dos palabras de la misma familia. Puedes elegir la familia sing, singer, singing o la familia farm, farmer, farming. (sing = cantar)", "Lila is a singer. She likes singing. We clap, we smile, we cheer. We clap, we smile, we cheer.", ["tiene personaje y acciones", "repite una frase", "usa dos palabras de una familia"], ["cuento escrito", "dibujo o descripción"], ["usar palabras de familias distintas", "no repetir la frase"], "Lee en voz alta y marca la raíz de las palabras de la familia."),
  "Arma en una hoja el árbol de la familia garden con tres ramas.",
  "Busca la raíz de reader, writer y helpful y explica en español cada una.")

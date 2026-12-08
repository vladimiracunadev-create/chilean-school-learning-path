"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 06 (lectura de textos no literarios).

Textos originales con pista en español. Las funciones L y C se reutilizan en in6_b2 a in6_b5.
En las alternativas la correcta se escribe primero; student_lessons.register reparte su posición.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register


def C(stem, why, right, *wrong):
    options = (right,) + wrong
    q = stem + " " + " ".join(f"{letter}) {text}" for letter, text in zip("abc", options))
    return ex(q, f"a) {right}", why)


def A(q, answer, why):
    return ex(q, answer, why)


def L(oa, n, materials, use, prior, explain, vocab, worked, mistakes, rec, und, app, rea, cha, context, selfcheck, open_task, reinforce, extend):
    register(
        oa, n, materials=materials, use=use, prior=prior, explain=explain, vocab=vocab,
        worked=[{"title": t, "problem": p, "steps": s, "answer": a} for t, p, s, a in worked],
        mistakes=[{"wrong": w, "why": y, "fix": f} for w, y, f in mistakes],
        tiers={"recovery": rec, "understand": und, "apply": app, "reason": rea, "challenge": cha},
        context=context, selfcheck=selfcheck, open_task=open_task, reinforce=reinforce, extend=extend,
    )


OA = "IN06 OA 06"
MAT = "Los textos escritos en este cuaderno, lápiz y una hoja."

# ------------------------------------------------------------------ clase 1
NOTE = "«Dad, I took the dog to the vet. We will be home before dinner. Don't worry! Camila.» (took = llevé, vet = veterinario, before = antes de, dinner = comida de la noche)"
POSTC = "«Hi Aunt Rosa! We are in Puerto Varas. Yesterday we saw a big volcano from the lake. The food here is delicious. Hugs, Matías.» (yesterday = ayer, saw = vimos, delicious = deliciosa, hugs = abrazos)"
INV = "«You are invited! Our class science fair is on Friday, November 8, at 10:30 in the school gym. Families are welcome. Please come!» (invited = invitado, science fair = feria científica, welcome = bienvenidas)"
GREET = "«Dear Mrs. Fuentes, Get well soon! We miss your stories in class. From all of 6th grade.» (get well soon = que te mejores pronto, miss = echamos de menos)"

L(OA, 1, MAT,
  "Aprenderé a descubrir para qué se escribió una nota, una postal, una invitación o una tarjeta de saludo y a quién va dirigida. Sirve para saber qué hacer después de leer un mensaje.",
  ["Conozco palabras como home, family, Friday y class."],
  ["Un texto no literario entrega algo útil de la vida diaria. Una nota (note) es un recado corto para alguien cercano. Una postal (postcard) cuenta desde un lugar de viaje. Una invitación (invitation) pide a alguien que asista a una actividad. Una tarjeta de saludo (greeting card) expresa un deseo o un cariño, como felicitar o desear que alguien mejore.",
   "El propósito (purpose) es la razón del texto: avisar, contar, invitar o desear algo. El destinatario (reader) suele aparecer al comienzo (Dad, Hi Aunt Rosa, Dear Mrs. Fuentes) y quien escribe firma al final.",
   "Antes de leer todo, mira la forma: saludo, firma, fecha, hora o lugar. Después busca la frase que muestra la intención: Don't worry tranquiliza, Please come invita y Get well soon desea mejoría. Así entiendes la idea general sin traducir cada palabra."],
  [("note", "nota o recado corto"), ("postcard", "postal"), ("invitation", "invitación"), ("greeting card", "tarjeta de saludo"), ("purpose", "propósito: para qué se escribe"), ("Dear", "querido o querida, al saludar"), ("Hugs", "abrazos, al despedirse")],
  [("Quién escribe a quién", NOTE + " ¿Quién escribe y a quién?", ["El comienzo Dad muestra a quién va el recado.", "El final Camila es la firma."], "Camila escribe a su papá"),
   ("Descubrir el propósito", GREET + " ¿Para qué se escribió?", ["La frase Get well soon desea que la persona mejore.", "We miss your stories muestra cariño."], "Para desear que la profesora mejore pronto")],
  [("Creer que todo texto con un saludo es una invitación.", "Muchos textos saludan, pero solo la invitación pide asistir a algo.", "Busca una frase como Please come o You are invited."),
   ("Confundir al que firma con el destinatario.", "La firma está al final y nombra a quien escribió.", "El destinatario aparece en el saludo inicial.")],
  [C(NOTE + " ¿Qué tipo de texto es?", "Es un recado corto dejado a un familiar.", "una nota", "una postal", "una invitación"),
   C(POSTC + " ¿Qué tipo de texto es?", "Cuenta desde un lugar de viaje y manda abrazos.", "una postal", "una receta", "un aviso de venta"),
   C(INV + " ¿Qué tipo de texto es?", "Dice You are invited y da día, hora y lugar.", "una invitación", "una tarjeta de mejoría", "una lista de compras")],
  [C(NOTE + " ¿Para qué escribió Camila?", "Informa dónde está el perro y que volverán.", "para avisar dónde fue", "para vender un perro", "para invitar a una fiesta"),
   C(POSTC + " ¿Cuál es la idea general?", "Matías cuenta lo que ve y come en su viaje.", "Matías cuenta su viaje", "Matías pide comida", "Matías busca un volcán perdido"),
   C(INV + " ¿A quiénes recibe también la actividad?", "El texto dice Families are welcome.", "a las familias", "solo a otros profesores", "a nadie más")],
  [A(INV + " ¿En qué lugar del colegio es la feria? Escribe la palabra en inglés.", "gym", "La invitación dice in the school gym."),
   A(POSTC + " ¿Quién recibe la postal?", "Aunt Rosa (la tía Rosa)", "El saludo inicial es Hi Aunt Rosa."),
   A(GREET + " ¿Qué curso firma la tarjeta?", "6th grade (sexto)", "El final dice From all of 6th grade.")],
  [C("Pablo lee «Get well soon!» y cree que es una felicitación de cumpleaños. ¿Cuál es el error?", "Get well soon se dice a alguien enfermo.", "la frase desea mejorar de salud", "la frase invita a una feria", "la frase despide un viaje"),
   C("Lee: «Mom, I'm at the library. Call me at six.» (library = biblioteca, call = llamar). ¿Qué espera quien escribe?", "La orden Call me pide un llamado.", "un llamado a las seis", "una postal a las seis", "una visita a la feria")],
  [C(NOTE + " ¿Qué frase busca tranquilizar al lector?", "Don't worry significa no te preocupes.", "Don't worry", "I took the dog", "before dinner"),
   A("Lee: «Congratulations on your new baby sister! Love, Grandma.» (congratulations = felicitaciones). Escribe en español para qué se escribió.", "Para felicitar por la llegada de la hermana", "Congratulations expresa una felicitación.")],
  [C("En tu refrigerador hay un papel: «Vicente, the soccer shirt is in the blue bag. Grandpa.» (shirt = camiseta, bag = bolso). Si eres Vicente, ¿dónde buscas la camiseta?", "El recado nombra el bolso azul.", "en el bolso azul", "en el refrigerador", "en la cancha")],
  [A("¿Qué texto se envía desde un viaje para contar lo que se ve?", "Una postal (postcard)", "La postal cuenta experiencias de un lugar."),
   A("¿Qué significa Please come en una invitación?", "Por favor, ven", "Pide al lector que asista."),
   A("¿En qué parte de un recado aparece normalmente la firma?", "Al final", "Quien escribe cierra el texto con su nombre.")],
  task("Elige una de estas situaciones y escribe en inglés un texto de 3 líneas: (1) una nota para avisar que estás en la plaza, o (2) una invitación a una tarde de juegos el sábado a las cuatro. Puedes usar: I am at the square, Come and play, on Saturday, at four, Love.", "Mom, I am at the square. I will be home at five. Love, Ana.", ["tiene destinatario y firma", "el propósito se entiende", "usa frases en inglés correctas"], ["texto escrito", "explicación en español del propósito"], ["olvidar la firma", "no decir lugar u hora"], "Lee tu texto como si fueras quien lo recibe y comprueba que sabe qué hacer."),
  "Vuelve a la nota, la postal, la invitación y la tarjeta y subraya el saludo y la despedida de cada una.",
  "Escribe una postal inventada de cuatro frases desde un lugar que te gustaría conocer.")

# ------------------------------------------------------------------ clase 2
AD = "«BIG BOOK SALE at Corner Books! Comics, dictionaries and adventure novels. Buy two comics and get one free. Only this weekend. Open from 9 a.m. to 6 p.m.» (sale = oferta, buy = compra, get one free = lleva uno gratis, weekend = fin de semana)"
MENU = "«School Kiosk Menu. Fruit salad $1.200. Cheese sandwich $1.800. Vegetable soup $1.500. Apple juice $900. Water $700.» (fruit salad = ensalada de fruta, soup = sopa, juice = jugo)"
POOL = "«SUMMER SWIMMING LESSONS for children from 8 to 12. Tuesdays and Thursdays, 4 p.m. Bring a towel, a swimming cap and sandals. Sign up at the front desk.» (lessons = clases, towel = toalla, cap = gorro, sign up = inscríbete, front desk = recepción)"

L(OA, 2, MAT,
  "Aprenderé a usar palabras clave (key words) para encontrar datos exactos en avisos y menús. Sirve para comprar, inscribirte o elegir sin leer todo dos veces.",
  ["Sé reconocer el propósito de un mensaje.", "Conozco los precios en pesos y las horas en punto."],
  ["Las palabras clave son las que cargan la información: qué se ofrece, cuánto cuesta, cuándo y dónde. En un aviso publicitario (advertisement) suelen ir en mayúsculas o al comienzo, como SALE o LESSONS. En un menú aparecen como nombres de comida junto a su precio.",
   "El vocabulario temático (topic words) reúne palabras de un mismo asunto. Si lees towel, cap y swimming, el tema es la natación. Si lees soup, sandwich y juice, el tema es la comida.",
   "Para buscar un dato exacto, primero decide qué necesitas: una hora, un precio, un objeto. Después recorre el texto buscando esa pista: los números con $ son precios, a.m. y p.m. indican horas, y los días de la semana empiezan con mayúscula en inglés."],
  [("advertisement / ad", "aviso publicitario"), ("key word", "palabra clave"), ("price", "precio"), ("sale", "oferta o liquidación"), ("free", "gratis"), ("sign up", "inscribirse"), ("weekend", "fin de semana")],
  [("Hallar un precio", MENU + " ¿Cuánto cuesta la sopa de verduras?", ["Busco la palabra clave soup.", "Leo el número que la acompaña."], "$1.500"),
   ("Reconocer el tema", POOL + " ¿Qué palabras muestran el tema?", ["Reviso palabras repetidas o relacionadas.", "SWIMMING, towel y cap se refieren a nadar."], "swimming, towel y swimming cap: el tema son clases de natación")],
  [("Pensar que free significa que todo en la tienda es gratis.", "La palabra free se aplica solo a lo que dice la condición.", "Lee la frase completa: se compra dos para llevar uno gratis."),
   ("Leer el precio de la línea de al lado.", "Cada precio pertenece al alimento que lo precede.", "Señala con el dedo el nombre y luego su número.")],
  [C(MENU + " ¿Cuánto cuesta el jugo de manzana?", "Apple juice aparece junto a 900 pesos.", "$900", "$700", "$1.200"),
   C(AD + " ¿Qué vende el lugar?", "Nombra comics, diccionarios y novelas.", "libros", "bicicletas", "comida"),
   A(POOL + " ¿Qué días son las clases? Escríbelos en inglés.", "Tuesdays and Thursdays", "El aviso nombra esos dos días.")],
  [C(AD + " ¿Cuál es el propósito del aviso?", "Anuncia una oferta para atraer compradores.", "convencer de comprar libros", "enseñar a dibujar comics", "avisar que la tienda cierra"),
   C(POOL + " ¿Para quiénes son las clases?", "Dice children from 8 to 12.", "niños de 8 a 12 años", "adultos mayores de 18", "niños menores de 5"),
   C(MENU + " ¿Qué es lo más barato del menú?", "700 pesos es el menor de los precios.", "el agua", "el jugo de manzana", "la ensalada de fruta")],
  [A(MENU + " Pides un cheese sandwich y un water. ¿Cuánto pagas en total, en pesos?", "$2.500", "Se suman 1.800 y 700 pesos."),
   C(AD + " Compras dos comics. ¿Cuántos te llevas en total?", "Dos pagados más uno gratis son tres.", "tres", "dos", "cuatro"),
   C(POOL + " ¿Dónde te inscribes?", "Sign up at the front desk indica la recepción.", "en la recepción", "en la piscina del colegio", "por teléfono")],
  [C(AD + " Es miércoles. ¿Vale la oferta?", "Only this weekend limita la oferta a sábado y domingo.", "No, es solo el fin de semana", "Sí, vale todos los días", "Sí, vale hasta fin de mes"),
   C("Un texto contiene estas palabras: ticket, platform, train, arrive. (ticket = boleto, platform = andén, arrive = llegar). ¿Cuál es su tema más probable?", "Todas pertenecen a viajar en tren.", "un viaje en tren", "una clase de cocina", "una visita al dentista")],
  [A(MENU + " Tienes $2.000 y quieres sopa más agua. ¿Te alcanza? Responde yes o no.", "no", "1.500 más 700 suman 2.200, más de 2.000."),
   C(POOL + " Josefa lleva toalla y sandalias. ¿Qué le falta según el aviso?", "El aviso pide también un gorro de natación.", "swimming cap", "backpack", "lunch box")],
  [C("En la puerta de un cine lees: «MONDAY DEAL: all tickets $2.000. Children's movies at 3 p.m.» (deal = promoción). Quieres ver una película infantil pagando poco. ¿Cuándo vas?", "El precio rebajado es el lunes y la función infantil a las tres.", "el lunes a las 3 p.m", "el viernes a las 3 p.m", "el lunes a las 9 p.m")],
  [A("¿Cómo se dice «gratis» en un aviso en inglés?", "free", "La palabra free indica que no se paga."),
   A("¿Qué buscas en un menú si quieres saber cuánto pagar?", "El precio (los números con $)", "Cada alimento tiene su valor al lado."),
   A("En un aviso o menú, ¿qué información cargan las palabras clave?", "La información principal", "Dicen qué, cuándo, dónde y cuánto.")],
  task("Diseña un aviso en inglés para una feria de juguetes usados o para un taller de fútbol. Incluye título en mayúsculas, día, hora, lugar y una cosa que se deba llevar. Banco: TOY FAIR, FOOTBALL WORKSHOP, on Saturday, at 11 a.m., in the school yard, bring.", "TOY FAIR! On Saturday at 11 a.m. in the school yard. Bring a bag.", ["tiene los cinco datos", "las palabras clave se ven primero", "los días llevan mayúscula"], ["aviso escrito", "lista de palabras clave subrayadas"], ["olvidar la hora", "escribir saturday con minúscula"], "Pide a una persona de tu casa que busque el día y la hora y mide si los halló rápido."),
  "Subraya en el menú los nombres de comida y encierra los precios.",
  "Inventa un menú de cinco líneas con precios en pesos y escribe dos preguntas sobre él.")

# ------------------------------------------------------------------ clase 3
BEES = "«Bees are small but very important. When a bee visits a flower, yellow powder called pollen sticks to its body. The bee carries it to another flower. This helps many plants make fruit and seeds. We can help bees by planting flowers.» (powder = polvo, sticks = se pega, carries = lleva, seeds = semillas, planting = plantando)"
DESERT = "«The Atacama Desert is in the north of Chile. It is one of the driest places on Earth. The nights can be very cold. The sky there is usually clear, so scientists use big telescopes to study the stars.» (driest = más secos, clear = despejado, so = por eso, scientists = científicos)"
SLEEP = "«Sleep helps your body and your brain. While you sleep, your brain keeps what you learned during the day. Children need more sleep than adults. A dark, quiet room helps you rest.» (brain = cerebro, keeps = guarda, quiet = silencioso, rest = descansar)"

L(OA, 3, MAT,
  "Aprenderé una estrategia en tres pasos para entender un texto expositivo (que explica un tema): mirar rápido la idea general, buscar el dato exacto y comprobarlo. Sirve para estudiar textos informativos.",
  ["Sé usar palabras clave.", "Sé reconocer el propósito de un texto."],
  ["Un texto expositivo explica algo del mundo. Su propósito es informar. La estrategia tiene tres pasos. Paso 1, skim: lee rápido la primera y la última oración para captar la idea general, sin detenerte en cada palabra desconocida.",
   "Paso 2, scan: cuando tienes una pregunta, recorre el texto con los ojos buscando solo la palabra clave, como night, north o telescope. Cuando la encuentres, lee la oración completa.",
   "Paso 3, check: comprueba que tu respuesta esté escrita en el texto y no solo en lo que ya sabías. La idea general (main idea) abarca todo el texto; un detalle (detail) es un dato que pertenece a una sola parte."],
  [("expository text", "texto expositivo: explica un tema"), ("skim", "leer rápido para captar la idea general"), ("scan", "buscar con la vista un dato"), ("main idea", "idea general"), ("detail", "detalle"), ("because", "porque")],
  [("Skim: la idea general", BEES + " ¿Cuál es la idea general?", ["La primera oración dice que las abejas son importantes.", "El resto explica cómo ayudan a las plantas."], "Las abejas son importantes porque ayudan a las plantas a dar fruto y semillas"),
   ("Scan: un dato", DESERT + " ¿En qué parte de Chile está el desierto?", ["La pregunta pide un lugar: busco la palabra Chile.", "Leo la oración completa: dice in the north of Chile."], "En el norte (in the north)")],
  [("Responder con lo que ya sabías y no con lo que dice el texto.", "La pregunta pide información de esa lectura.", "Señala la oración que sostiene tu respuesta."),
   ("Tomar un detalle como idea general.", "Un detalle solo ocupa una oración.", "Pregúntate si tu respuesta sirve para todo el texto.")],
  [C(BEES + " ¿Qué se pega al cuerpo de la abeja?", "La segunda oración nombra el polen.", "pollen", "seeds", "fruit"),
   C(DESERT + " ¿Cómo pueden ser las noches?", "Se lee que las noches pueden ser muy frías.", "cold", "rainy", "short"),
   C(SLEEP + " ¿Quiénes necesitan dormir más?", "Dice que los niños necesitan más que los adultos.", "los niños", "los adultos", "los dos por igual")],
  [C(DESERT + " ¿Cuál es la idea general?", "Todo el texto describe cómo es el desierto de Atacama.", "cómo es el desierto de Atacama", "cómo se fabrica un telescopio", "por qué llueve en el sur"),
   C(SLEEP + " ¿Cuál es la idea general?", "Cada oración se relaciona con la utilidad del sueño.", "dormir ayuda al cuerpo y al cerebro", "las piezas oscuras son bonitas", "los adultos estudian de noche"),
   C(BEES + " ¿Cuál es el propósito del texto?", "Explica un proceso y propone ayudar.", "informar sobre las abejas", "vender miel", "contar un cuento de abejas")],
  [A(BEES + " Según la última oración, ¿cómo podemos ayudar? Responde en inglés.", "by planting flowers", "La oración final lo dice con esas palabras."),
   C(DESERT + " ¿Por qué usan telescopios allí?", "La palabra so une el cielo despejado con la observación.", "porque el cielo suele estar despejado", "porque las noches son calurosas", "porque hay muchos lagos con reflejos"),
   C(SLEEP + " ¿Qué hace el cerebro mientras duermes?", "Dice que guarda lo aprendido en el día.", "guarda lo que aprendiste", "deja de trabajar", "cuenta las horas")],
  [C(BEES + " ¿Cuál de estos es un detalle y no la idea general?", "El polvo amarillo es un dato de una sola oración.", "el polen es amarillo", "las abejas son importantes para las plantas", "las abejas ayudan a que haya frutos"),
   C(DESERT + " Tomás responde: «El desierto tiene muchos camellos». ¿Está en el texto?", "Ninguna oración menciona camellos.", "No, el texto no lo dice", "Sí, en la primera oración", "Sí, en la última oración")],
  [C(SLEEP + " Quieres hallar rápido el consejo sobre la pieza. ¿Qué palabra buscas con scan?", "Room significa pieza o habitación.", "room", "brain", "children"),
   A(BEES + " Ordena el proceso: (1) la abeja lleva el polen a otra flor, (2) el polen se pega a su cuerpo, (3) la abeja visita una flor. Escribe los números en orden.", "3, 2, 1", "Primero visita, luego se pega el polen y después lo lleva.")],
  [C("Tienes cinco minutos para decidir si un texto titulado «How frogs grow» te sirve para una tarea sobre animales. (grow = crecen). ¿Qué haces primero?", "Una lectura rápida muestra de qué trata antes de ir a detalles.", "leer el título y mirar rápido el comienzo y el final", "traducir todas las palabras una por una con diccionario", "copiar el texto completo")],
  [A("¿Cómo se llama leer rápido para captar la idea general?", "skim", "Es el primer paso de la estrategia."),
   A("¿Qué haces cuando usas scan?", "Buscar un dato o palabra clave", "Los ojos recorren el texto buscando solo eso."),
   A("¿Cuál es el propósito de un texto expositivo?", "Informar o explicar un tema", "Entrega datos sobre el mundo.")],
  task("Aplica los tres pasos al texto: «Penguins are birds, but they cannot fly. They are great swimmers. In Chile, some penguins live on islands near the coast.» (penguins = pingüinos, cannot = no pueden, coast = costa). Escribe la idea general en español, un detalle en inglés y copia la oración que lo prueba.", "Idea: los pingüinos son aves que nadan pero no vuelan. Detalle: they cannot fly. Oración: Penguins are birds, but they cannot fly.", ["la idea general abarca todo el texto", "el detalle está en el texto", "copia la oración de prueba"], ["tres respuestas escritas", "marcas sobre las palabras clave"], ["agregar datos que no están", "confundir detalle con idea general"], "Compara tu idea general con el texto completo y corrige si solo sirve para una oración."),
  "Repite skim y scan con el texto del sueño y marca la palabra clave de cada pregunta.",
  "Escribe un texto expositivo de tres oraciones sobre un animal que conozcas bien.")

# ------------------------------------------------------------------ clase 4
MAIL = "«From: Isidora. To: Benjamín. Subject: Our project. Hi Ben! I can't go to school today because I caught a cold. Can you send me the homework? We can finish the poster on Monday. Thanks! Isi.» (subject = asunto, caught a cold = me resfrié, send = enviar, finish = terminar)"
DIAL = "«Nico: Let's have lunch together. Emilia: Sorry, I have to do my homework first. Nico: No problem. Do you want to ride our bikes later? Emilia: Sure! See you at five.» (let's = vamos a, have lunch = almorzar, ride bikes = andar en bicicleta, sure = claro)"
EXPR = "have lunch = almorzar, catch a cold = resfriarse, take a shower = ducharse, do homework = hacer las tareas, take a photo = sacar una foto"

L(OA, 4, MAT,
  "Aprenderé a comprender correos (emails) y diálogos, a reconocer expresiones de uso común y a contestar con apoyo. Sirve para entender mensajes y responder lo que piden.",
  ["Sé buscar datos exactos con palabras clave."],
  ["Un correo tiene remitente (From), destinatario (To) y asunto (Subject). El asunto resume el tema. Un diálogo muestra turnos: cada nombre seguido de dos puntos habla.",
   "Muchas ideas se dicen con expresiones fijas que no conviene traducir palabra por palabra: have lunch no es «tener almuerzo», sino almorzar; catch a cold significa resfriarse; take a shower es ducharse; do homework es hacer las tareas; take a photo es sacar una foto.",
   "Para responder un mensaje, identifica primero qué te pide: una pregunta con Can you...? pide un favor y Do you want to...? hace una propuesta. Puedes aceptar con Sure! o Yes, of course, y rechazar con amabilidad con Sorry, I can't."],
  [("email", "correo electrónico"), ("subject", "asunto"), ("have lunch", "almorzar"), ("catch a cold", "resfriarse (pasado: caught a cold)"), ("do homework", "hacer las tareas"), ("Sure!", "¡claro!"), ("Sorry, I can't", "lo siento, no puedo")],
  [("Qué pide el correo", MAIL + " ¿Qué favor pide Isidora?", ["Busco la pregunta con Can you.", "Send me the homework significa envíame la tarea."], "Que Benjamín le envíe la tarea"),
   ("Entender una expresión", DIAL + " ¿Qué propone Nico primero?", ["Veo Let's, que introduce una propuesta.", "Have lunch es una expresión que significa almorzar."], "Almorzar juntos")],
  [("Traducir have lunch como «tengo un almuerzo guardado».", "Es una expresión fija que indica la acción de comer a mediodía.", "Aprende la expresión completa: have lunch = almorzar."),
   ("Responder «Sure!» y luego decir que no puedes.", "Sure! acepta la propuesta.", "Para rechazar di Sorry, I can't y da una razón.")],
  [C(MAIL + " ¿Quién recibe el correo?", "La línea To indica Benjamín.", "Benjamín", "Isidora", "la profesora"),
   C(EXPR + ". ¿Cuál significa ducharse?", "La lista une take a shower con ducharse.", "take a shower", "take a photo", "have lunch"),
   C(DIAL + " ¿A qué hora se verán?", "Emilia dice See you at five.", "a las cinco", "a las tres", "a las nueve")],
  [C(MAIL + " ¿Por qué Isidora no va al colegio?", "I caught a cold indica un resfrío.", "porque está resfriada", "porque perdió el bus", "porque está de viaje"),
   C(MAIL + " ¿Cuál es el asunto?", "La línea Subject dice Our project.", "Our project", "Hi Ben", "Thanks"),
   C(DIAL + " ¿Qué debe hacer Emilia antes?", "I have to do my homework first lo dice.", "sus tareas", "una foto", "la cama")],
  [C(DIAL + " ¿Cómo acepta Emilia el paseo en bicicleta?", "Sure! es la señal de aceptación.", "Sure", "Sorry", "first"),
   A("Completa con una expresión del banco (catch a cold / take a photo / have lunch): It is one o'clock and I am hungry. Let's ___ .", "have lunch", "Con hambre a la una se almuerza."),
   A("Completa con una expresión del banco (take a photo / do my homework / catch a cold): The rainbow is beautiful. I want to ___ .", "take a photo", "Ante algo bonito se saca una foto.")],
  [C(MAIL + " ¿Qué respuesta de Benjamín contesta el pedido?", "Responde al favor de enviar la tarea.", "Sure! I will send it this afternoon", "I like your blue bike", "Yes, I am ten years old and I am tall"),
   C("Tu amiga escribe: «Do you want to study together at four?» No puedes. ¿Cuál respuesta es amable y clara?", "Rechaza con disculpa y entrega una razón.", "Sorry, I can't. I have a dentist appointment", "Sure! See you at four in the library near my house", "Four is a number")],
  [A(MAIL + " ¿Qué día proponen terminar el afiche? Escríbelo en inglés.", "Monday", "El texto dice finish the poster on Monday."),
   A("Ordena el diálogo: (1) Great, see you there. (2) Do you want to play chess? (3) Sure, in the library. (chess = ajedrez). Escribe los números.", "2, 3, 1", "Primero se propone, luego se acepta y al final se despide.")],
  [C("Te llega: «Hi! I forgot my math book. Can you take a photo of page 20? Thanks, Leo.» (forgot = olvidé, page = página). ¿Qué haces para ayudar?", "Take a photo of page 20 significa fotografiar esa página.", "fotografiar la página 20", "regalarle tu libro", "resolver sus pruebas")],
  [A("¿Qué línea de un correo resume su tema?", "Subject (el asunto)", "El asunto anuncia de qué trata."),
   A("¿Qué significa catch a cold?", "Resfriarse", "Es una expresión de uso común."),
   A("Escribe una forma de aceptar una propuesta en inglés.", "Sure! (o Yes, of course)", "Ambas muestran que se acepta.")],
  task("Contesta este correo en inglés con 3 oraciones: «Hi! Let's make a poster about animals on Friday. Can you bring markers? Pía.» (markers = plumones). Decide si aceptas o rechazas. Banco: Sure!, Sorry, I can't, I can bring, See you, because.", "Sure, Pía! I can bring markers. See you on Friday.", ["acepta o rechaza con claridad", "contesta la pregunta sobre los plumones", "saluda o se despide"], ["correo escrito", "lectura en voz alta"], ["no responder el pedido", "decir sí y no a la vez"], "Revisa que cada pregunta de Pía tenga una respuesta en tu texto."),
  "Lee el diálogo con una persona de tu casa, un turno cada uno, y luego cambien de papel.",
  "Escribe un diálogo de cuatro turnos que use have lunch y do homework.")

# ------------------------------------------------------------------ clase 5
RECIPE = "«Yogurt Parfait. You need: 1 cup of yogurt, 1 banana, 3 spoons of oats. 1. Wash your hands. 2. Slice the banana with a plastic knife. 3. Put yogurt in a cup. 4. Add the banana and the oats. 5. Eat it cold.» (oats = avena, slice = cortar en rodajas, add = agregar)"
PLANT = "«How to plant a bean. First, put wet cotton in a jar. Next, place the bean on the cotton. Then, leave the jar near a window. Finally, water it a little every two days.» (wet cotton = algodón húmedo, jar = frasco, leave = dejar, water = regar)"
SAFE = "«Computer room rules. Don't eat near the keyboards. Close your account when you finish. Push your chair in. Ask the teacher if something does not work.» (keyboard = teclado, push in = acomodar, work = funcionar)"

L(OA, 5, MAT,
  "Aprenderé a leer por mi cuenta recetas, instrucciones y reglas, siguiendo el orden y distinguiendo lo que se debe hacer de lo prohibido. Sirve para cocinar, plantar o usar un lugar sin equivocarse.",
  ["Sé mirar la idea general y buscar datos.", "Conozco expresiones de uso común."],
  ["Las recetas (recipes) tienen dos partes: lo que se necesita (You need) y los pasos numerados. Las instrucciones (instructions) usan verbos en imperativo, que mandan o piden: wash, put, add, leave. El imperativo no lleva sujeto.",
   "Las palabras de orden son pistas: first (primero), next (luego), then (después) y finally (por último). Si un texto no tiene números, esas palabras muestran la secuencia.",
   "Las reglas dicen lo que se hace y lo que no. Don't antes del verbo significa «no lo hagas». Para leer solo, sigue tres preguntas: ¿para qué es este texto?, ¿qué necesito? y ¿qué hago primero? Si una palabra es nueva, mira la oración completa antes de rendirte."],
  [("recipe", "receta"), ("You need", "necesitas"), ("first / next / then / finally", "primero, luego, después, por último"), ("add", "agregar"), ("Don't", "no hagas"), ("rule", "regla")],
  [("Seguir el orden", RECIPE + " ¿Qué se hace justo antes de agregar la banana y la avena?", ["Busco el paso 4, que dice Add.", "El paso anterior es el 3."], "Poner yogur en una taza"),
   ("Entender una prohibición", SAFE + " ¿Qué no se puede hacer cerca de los teclados?", ["Busco Don't.", "Le sigue el verbo eat."], "Comer")],
  [("Leer las instrucciones en cualquier orden.", "Cada paso depende del anterior.", "Marca los números o las palabras first, next, then."),
   ("Ignorar Don't al leer una regla.", "Sin Don't la frase parece una orden de hacerlo.", "Subraya Don't antes de leer el resto.")],
  [C(RECIPE + " ¿Cuál es el primer paso?", "El número 1 es lavarse las manos.", "wash your hands", "eat it cold", "add the oats"),
   C(RECIPE + " ¿Cuánta avena se necesita?", "La lista dice 3 spoons of oats.", "3 cucharadas", "1 taza", "5 cucharadas"),
   C(PLANT + " ¿Dónde se deja el frasco?", "La instrucción dice near a window.", "cerca de una ventana", "dentro del refrigerador", "debajo de la cama")],
  [C(PLANT + " ¿Para qué es este texto?", "Entrega pasos para hacer crecer un poroto.", "para explicar cómo plantar un poroto", "para vender frascos", "para invitar a visitar un jardín botánico"),
   C(SAFE + " ¿Qué haces si algo no funciona?", "La última regla dice que preguntes al profesor.", "preguntar al profesor", "golpear el teclado", "irte sin avisar"),
   C(RECIPE + " ¿Con qué se corta la banana?", "El paso 2 pide un cuchillo plástico.", "con un cuchillo plástico", "con una tijera", "con la cuchara del yogur")],
  [A(PLANT + " Copia la palabra que introduce el último paso.", "Finally", "Finally señala el paso final."),
   A(PLANT + " ¿Cada cuántos días se riega?", "Cada dos días", "Dice every two days."),
   C(SAFE + " Terminaste de usar el computador. ¿Qué regla se aplica?", "Al terminar se cierra la cuenta propia.", "Close your account", "Don't eat", "Ask the teacher")],
  [A("Ordena estos pasos para hacer un sándwich: (1) Finally, eat it. (2) First, take two slices of bread. (3) Next, put cheese on one slice. (slices = rebanadas). Escribe los números.", "2, 3, 1", "First, next y finally indican el orden."),
   C(PLANT + " Ana deja el frasco seco y sin regar. ¿Qué instrucciones no siguió?", "El texto pide algodón húmedo y riego cada dos días.", "las del algodón húmedo y el riego", "la de lavarse los dientes", "la de cerrar la cuenta y acomodar la silla")],
  [C(RECIPE + " Marcos no tiene avena. ¿Qué parte de la receta le avisaba que la necesitaría?", "La lista You need aparece antes de los pasos.", "la lista You need", "el paso 5", "el título"),
   C("Lee: «Don't open the window. It is raining.» (raining = lloviendo). ¿Qué debes hacer?", "La regla prohíbe abrir y da la razón.", "mantener la ventana cerrada", "abrir la ventana", "salir a la lluvia")],
  [C("En la biblioteca ves: «Return books on Fridays. Don't write in the books. Speak softly.» (return = devolver, softly = en voz baja). Es viernes y terminaste tu libro. ¿Qué haces?", "La primera regla pide devolverlo ese día.", "devolverlo sin rayarlo", "escribir tu nombre en él", "leerlo en voz muy alta")],
  [A("¿Qué palabra se usa para «primero» al dar instrucciones?", "First", "Marca el inicio de la secuencia."),
   A("¿Qué indica Don't al comienzo de una frase?", "Una prohibición: no hacerlo", "Niega la acción que sigue."),
   A("¿Qué dos partes suele tener una receta?", "Ingredientes (You need) y pasos", "Primero se reúne todo y luego se actúa.")],
  task("Escribe en inglés instrucciones de 4 pasos para una de estas acciones: lavarse los dientes o preparar la mochila. Usa first, next, then, finally. Banco: take, put, brush, rinse, close, my toothbrush, my books, the bag.", "First, take your books. Next, put your pencil case in the bag. Then, add your lunch. Finally, close the bag.", ["cuatro pasos en orden", "verbos en imperativo", "usa las cuatro palabras de orden"], ["texto numerado", "demostración del procedimiento con una persona de tu casa"], ["pasos en desorden", "escribir I antes de cada orden"], "Pide que alguien siga tus pasos exactamente y corrige donde se confunda."),
  "Vuelve a la receta y encierra todos los verbos que dan una orden.",
  "Escribe tres reglas para un lugar de tu casa usando una vez Don't.")

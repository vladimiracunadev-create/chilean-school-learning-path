"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 14 (completar y escribir textos según un modelo).

Postales, listas, mini libros, rimas y tiras cómicas originales.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 14"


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


CARD = "«Dear Grandpa, I am in Valdivia. It is rainy today. I like the river and the boats. See you soon! Love, Emma»"
LIST = "«Shopping list: 6 eggs, 1 loaf of bread, 4 apples, 2 bottles of milk» (loaf = un pan de molde, bottles = botellas)"
COMIC = "Tira: viñeta 1, un niño mira nubes y su globo dice «Oh no, it's cloudy!»; viñeta 2, llueve y él dice «I need my umbrella.»; viñeta 3, con paraguas dice «Now I'm happy!»"
RHYME = "«A little cat / sits on a mat. / It sees a hat / and sits on that.»"

lesson(
    1,
    "Papel, lápiz y lápices de colores.",
    "Aprenderé a reconocer para qué sirven una postal, una lista, un mini libro, una rima y una tira cómica, y qué partes tiene cada una.",
    ["Sé leer oraciones cortas.", "Conozco like, today y see."],
    [
        "Antes de escribir, mira el modelo y pregúntate para qué sirve. Los textos no literarios informan o ayudan en la vida diaria: una postal (postcard) cuenta noticias desde un lugar; una lista de compras (shopping list) ayuda a recordar qué comprar; un mini libro informativo (mini book) explica un tema página por página.",
        "Los textos literarios juegan con la imaginación y el idioma: una rima (rhyme) tiene versos que terminan con sonidos parecidos; una tira cómica (comic strip) cuenta una historia en viñetas (panels), con globos de diálogo (speech bubbles).",
        "Cada texto tiene partes que se reconocen. La postal tiene saludo (Dear...), mensaje, despedida y firma. La lista tiene título y un elemento por línea, con su cantidad. El mini libro tiene portada (cover) con título y páginas con dibujo y una oración. Seguir el modelo significa conservar las partes y cambiar la información.",
    ],
    [("postcard", "postal"), ("shopping list", "lista de compras"), ("mini book", "mini libro"), ("rhyme", "rima"), ("comic strip", "tira cómica"), ("panel", "viñeta"), ("speech bubble", "globo de diálogo"), ("cover", "portada")],
    [
        ("Reconocer el texto", "«Dear Sam, I am at the beach. Bye, Mia» ¿Qué texto es?", ["Empieza con Dear y un nombre.", "Cuenta dónde está quien escribe.", "Termina con despedida y firma."], "Una postal"),
        ("Reconocer el propósito", LIST + " ¿Para qué sirve?", ["Tiene título y cantidades.", "Nombra alimentos.", "Ayuda a no olvidar compras."], "Para recordar qué comprar"),
    ],
    [
        ("Escribir la lista de compras como un cuento largo.", "Una lista debe mirarse rápido mientras se compra.", "Pon un elemento por línea con su cantidad."),
        ("Pensar que todo texto con dibujos es una tira cómica.", "Un mini libro también tiene dibujos pero no usa viñetas con diálogo.", "Busca viñetas en orden y globos."),
    ],
    [
        (CARD + " ¿Qué texto es? a) una postal b) una lista c) una rima", "a) una postal", "Tiene saludo, mensaje, despedida y firma."),
        (LIST + " ¿Qué texto es? a) una lista de compras b) una postal c) una tira cómica", "a) una lista de compras", "Enumera productos con cantidades."),
        ("¿Cómo se llama la portada de un mini libro en inglés? a) cover b) panel c) rhyme", "a) cover", "Cover es la tapa con el título."),
    ],
    [
        (CARD + " ¿Quién escribe la postal? a) Emma b) Grandpa c) Valdivia", "a) Emma", "La firma al final es Emma."),
        (RHYME + " ¿Por qué es una rima? a) los versos terminan con sonidos parecidos b) tiene un saludo c) tiene cantidades", "a) los versos terminan con sonidos parecidos", "Cat, mat, hat y that suenan parecido al final."),
        (COMIC + " ¿Cuántas viñetas tiene? Escribe el número en inglés.", "three", "Se describen la viñeta uno, dos y tres."),
    ],
    [
        ("Quieres contarle a tu tía desde tus vacaciones cómo estás. ¿Qué escribes? a) a postcard b) a shopping list", "a) a postcard", "La postal envía noticias desde un lugar."),
        ("¿Qué parte falta en una postal que dice «Dear Ana, I am in Arica. It is sunny.»? a) la despedida y firma b) el precio c) las viñetas", "a) la despedida y firma", "El lector no sabe quién escribió."),
        ("Completa con el banco (Dear, Bye, Page): «___ Tomás,» al comenzar la postal.", "Dear", "Dear abre el saludo escrito."),
    ],
    [
        ("Un texto explica cómo es una rana, con una oración y un dibujo por página. ¿Qué es? a) un mini libro informativo b) una lista de compras", "a) un mini libro informativo", "Organiza información en páginas."),
        ("¿Qué texto de estos es literario? a) una rima sobre la luna b) una lista de útiles c) un horario", "a) una rima sobre la luna", "Juega con sonidos e imaginación."),
    ],
    [
        ("Ordena las partes de una postal: (1) Love, Pedro (2) Dear Mum, (3) I am at the camp. Escribe los números.", "2, 3, 1", "Saludo, mensaje y firma."),
        ("¿En qué parte de una tira cómica van las palabras que dice un personaje? Responde en inglés con dos palabras.", "speech bubble", "El globo de diálogo muestra lo dicho."),
    ],
    [
        ("Tu familia va a la feria y no quiere olvidar nada. a) Escribir una shopping list. b) Escribir un comic strip.", "a) Escribir una shopping list.", "La lista sirve como recordatorio."),
    ],
    [
        ("¿Qué significa panel en una tira cómica? a) viñeta b) panadería", "a) viñeta", "Es cada cuadro de la historia."),
        ("¿Qué conservas al seguir un modelo? a) las partes del texto b) los mismos nombres y datos", "a) las partes del texto", "La información sí puede cambiar."),
        ("¿Qué texto tiene saludo y firma? a) la postal b) la lista", "a) la postal", "Se dirige a alguien."),
    ],
    task(
        "Escoge UN propósito: (A) contar a alguien un paseo imaginario a Chiloé, (B) recordar lo que falta para una colación, (C) divertir con una historia de un perro y un charco. Di qué tipo de texto usarías, dibuja su esqueleto con las partes rotuladas en inglés y completa dos de ellas.",
        "Propósito B: shopping list; partes: title «Snack», items «2 bananas», «1 yogurt».",
        ["El tipo de texto corresponde al propósito.", "Las partes están rotuladas.", "Dos partes completadas en inglés."],
        "El esqueleto rotulado.",
        ["Elegir un texto sin pensar para qué sirve.", "Omitir el título o el saludo."],
        "Muestra el esqueleto y pregunta si se reconoce el tipo de texto.",
    ),
    "Mira textos de tu casa y di en español para qué sirve cada uno.",
    "Haz el esqueleto de un segundo propósito de la lista.",
)

lesson(
    2,
    "Papel, lápiz y, si quieres, un envase de alimento para mirar su nombre.",
    "Completaré y escribiré listas con cantidades, plurales y títulos, usando dibujos de apoyo.",
    ["Sé contar hasta veinte.", "Conozco nombres de alimentos."],
    [
        "Una buena lista tiene un título (title) que dice para qué es: Shopping list, Picnic list, My school bag. Cada línea lleva primero la cantidad y luego la cosa: 3 apples, 1 cake. Puedes agregar un dibujo pequeño al lado.",
        "El plural en inglés suele formarse con s: one apple, two apples. Si la palabra termina en o, ch, sh o x, a menudo se agrega es: tomatoes, peaches, boxes. Una excepción útil: one potato, two potatoes. Bread, milk, rice y water no se cuentan solos: se usa un envase o porción: a bottle of milk, a bag of rice.",
        "Modelo: «Picnic list: 5 sandwiches, 3 peaches, a bottle of water, a bag of cherries». Para completar una lista mira el dibujo, cuenta y escribe número y plural. Revisa que ninguna cosa se repita en dos líneas.",
    ],
    [("title", "título"), ("item", "elemento de la lista"), ("a bottle of", "una botella de"), ("a bag of", "una bolsa de"), ("a box of", "una caja de"), ("peach", "durazno"), ("cherries", "cerezas")],
    [
        ("Formar el plural", "El dibujo muestra cuatro tomates (tomato).", ["Son más de uno: plural.", "Tomato termina en o.", "Se agrega es."], "4 tomatoes"),
        ("Algo que no se cuenta", "Necesitas arroz para el picnic.", ["Rice no se cuenta pieza a pieza.", "Viene en bolsa.", "Uso a bag of."], "a bag of rice"),
    ],
    [
        ("Escribir 3 milks.", "Milk no se cuenta así en una lista.", "Escribe 3 bottles of milk o 3 cartons of milk."),
        ("Escribir 5 apple.", "Con más de uno falta la s del plural.", "Escribe 5 apples."),
    ],
    [
        ("Elige el plural correcto: a) boxes b) boxs c) boxis", "a) boxes", "Las palabras terminadas en x suman es."),
        ("¿Qué significa a bag of? a) una bolsa de b) una botella de c) una taza de", "a) una bolsa de", "Bag es bolsa."),
        ("¿Qué es el title de una lista? a) su título b) su último elemento", "a) su título", "Dice para qué es la lista."),
    ],
    [
        (LIST + " ¿Cuántas manzanas hay que comprar? Escribe la cifra.", "4", "La línea dice 4 apples."),
        (LIST + " ¿Qué producto se compra en botellas? a) la leche b) el pan c) los huevos", "a) la leche", "Dice 2 bottles of milk."),
        ("«My school bag: 2 notebooks, 1 ruler, 6 pencils.» ¿Para qué sirve? a) recordar útiles de la mochila b) invitar a una fiesta", "a) recordar útiles de la mochila", "El título nombra la mochila escolar."),
    ],
    [
        ("Un dibujo muestra siete huevos. Completa la línea con la palabra en plural: «7 ___».", "eggs", "Egg suma s en plural."),
        ("Completa con el banco (bottle, bag, loaf): «a ___ of juice» (juice = jugo).", "bottle", "El líquido va en botella."),
        ("¿Cuál título calza con «balloons, cake, candles, juice»? a) Birthday party list b) My school bag c) Winter clothes", "a) Birthday party list", "Globos y velas son de cumpleaños."),
    ],
    [
        ("Lista: «2 pears, 1 loaf of bread, 3 pears». ¿Qué conviene hacer? a) juntar las líneas en 5 pears b) agregar otra línea de pears c) borrar el pan", "a) juntar las líneas en 5 pears", "Dos y tres peras suman cinco sin repetir línea."),
        ("¿Por qué se pone la cantidad? a) para comprar lo justo b) para que rime", "a) para comprar lo justo", "El número evita que falte o sobre."),
    ],
    [
        ("Corrige la línea: «two peach».", "two peaches", "Peach termina en ch y suma es."),
        ("Escribe en inglés la línea: nueve zanahorias (carrot).", "9 carrots", "El número va antes y la palabra en plural. También vale nine carrots."),
    ],
    [
        ("Cuatro amigos hacen un picnic y cada uno comerá dos sándwiches. a) 8 sandwiches b) 6 sandwiches c) 4 sandwiches", "a) 8 sandwiches", "Cuatro personas por dos son ocho."),
    ],
    [
        ("¿Cuál es el plural de potato? a) potatoes b) potatos", "a) potatoes", "Se le agrega la terminación es."),
        ("¿Qué va primero en cada línea? a) la cantidad b) el dibujo de despedida", "a) la cantidad", "Así se lee cuánto se necesita."),
        ("¿Cómo se dice una caja de cereal? a) a box of cereal b) a bottle of cereal", "a) a box of cereal", "El cereal viene en caja."),
    ],
    task(
        "Completa y amplía la lista «Healthy lunch for two». Datos: 2 huevos, 4 tomates, 1 botella de agua, pan. Agrega tú dos frutas. Escribe título, seis líneas con cantidad y plural correcto y un dibujo para tres líneas.",
        "«Healthy lunch for two: 2 eggs, 4 tomatoes, a bottle of water, 2 slices of bread, 2 kiwis, 2 oranges.»",
        ["Título claro.", "Seis líneas con cantidad.", "Plurales y envases correctos.", "Tres dibujos."],
        "La lista escrita.",
        ["Escribir plural en water o bread.", "Olvidar la cantidad."],
        "Revisa línea por línea con el modelo y corrige con otro color.",
    ),
    "Escribe una lista de cinco cosas de tu pieza con cantidades.",
    "Haz una lista para un día de lluvia y explica en una oración por qué incluyes una cosa.",
)

lesson(
    3,
    "Una hoja doblada como postal, lápices de colores.",
    "Escribiré una postal siguiendo un modelo: saludo, lugar, clima, gustos, despedida y firma.",
    ["Sé describir el clima.", "Sé usar I like."],
    [
        "Una postal tiene dos lados: en uno va la imagen del lugar y en el otro el mensaje. El mensaje sigue un orden: saludo (Dear Grandma,), dónde estás (I am in...), cómo está el tiempo (It is sunny), algo que haces o te gusta (I like...), despedida (See you soon, Love) y tu nombre.",
        "Modelo: «Dear Uncle Tito, I am in La Serena. It is cloudy in the morning. I walk on the beach and I like the lighthouse. See you soon! Love, Dani.» (lighthouse = faro, soon = pronto). Para escribir la tuya cambia el destinatario, el lugar, el clima y la actividad.",
        "Los nombres de personas y lugares empiezan con mayúscula, y también la palabra I (yo). Después del saludo se pone una coma, y al final de cada oración, un punto. No pongas direcciones ni datos personales reales en este ejercicio: usa nombres inventados si prefieres.",
    ],
    [("Dear", "querido, querida"), ("See you soon", "nos vemos pronto"), ("Love", "con cariño"), ("lighthouse", "faro"), ("walk", "caminar"), ("visit", "visitar"), ("mountain", "montaña")],
    [
        ("Completar según el modelo", "Completa «I am in the south. It is ___» con un día de lluvia.", ["La frase describe el tiempo.", "Para lluvia el adjetivo es rainy.", "Cierro con punto."], "It is rainy."),
        ("Escoger la despedida", "Terminas tu postal a un primo.", ["La despedida va antes de la firma.", "Expreso que lo veré.", "Agrego mi nombre."], "See you soon! Love, Alex"),
    ],
    [
        ("Escribir i am in pucón.", "Faltan mayúsculas en I y en el nombre del lugar.", "Escribe I am in Pucón."),
        ("Firmar al comienzo y saludar al final.", "El lector espera el saludo arriba y el nombre abajo.", "Sigue el orden del modelo."),
    ],
    [
        ("¿Con qué palabra empieza el saludo de la postal? a) Dear b) Love c) Soon", "a) Dear", "Dear abre el mensaje."),
        ("¿Qué significa See you soon? a) Nos vemos pronto b) Te veo mal c) Mira el sol", "a) Nos vemos pronto", "Es una despedida."),
        ("¿Qué palabra se escribe siempre con mayúscula? a) I b) and c) sunny", "a) I", "El pronombre I siempre va en mayúscula."),
    ],
    [
        ("«Dear Uncle Tito, I am in La Serena. It is cloudy in the morning.» ¿Para quién es la postal? a) para el tío Tito b) para Serena", "a) para el tío Tito", "El nombre después de Dear es el destinatario."),
        ("«I walk on the beach and I like the lighthouse.» ¿Qué le gusta? a) el faro b) la montaña c) el bus", "a) el faro", "Lighthouse significa faro."),
        ("«It is windy here, so I fly my kite.» ¿Qué actividad cuenta? a) elevar un volantín b) nadar", "a) elevar un volantín", "Kite es volantín."),
    ],
    [
        ("Completa con el banco (in, on, under): «I am ___ Temuco.»", "in", "Con ciudades se usa in."),
        ("Postal desde la montaña con nieve. a) It is snowy and I like the mountain. b) It is sunny and I swim in the sea.", "a) It is snowy and I like the mountain.", "El clima y el lugar coinciden con la imagen."),
        ("Completa con el banco (like, am, is): «I ___ the small boats.»", "like", "Expresa gusto por los botes."),
    ],
    [
        ("La imagen de la postal muestra un desierto soleado. ¿Qué mensaje NO calza? a) It is raining all the time and I wear boots. b) It is sunny and I wear a cap.", "a) It is raining all the time and I wear boots.", "Contradice la imagen."),
        ("¿Por qué una postal usa oraciones cortas? a) porque hay poco espacio b) porque no tiene lector", "a) porque hay poco espacio", "El mensaje cabe en media cara."),
    ],
    [
        ("Ordena: soon / you / See / !", "See you soon!", "See va primero y soon al final."),
        ("Corrige el único error de mayúscula: «Dear Rosa, I am in arica.»", "Dear Rosa, I am in Arica.", "Los nombres de ciudades llevan mayúscula."),
    ],
    [
        ("Visitas un museo con tu curso y quieres contarlo a tu abuela. a) Dear Grandma, I am at a museum. I like the old maps. b) Museum list: 2 maps, 1 ticket.", "a) Dear Grandma, I am at a museum. I like the old maps.", "Saluda y cuenta la experiencia."),
    ],
    [
        ("¿Qué va justo antes de la firma? a) la despedida b) el saludo", "a) la despedida", "Cierra el mensaje."),
        ("¿Qué signo sigue a «Dear Rosa»? a) una coma b) un signo de pregunta", "a) una coma", "La coma separa el saludo del mensaje."),
        ("¿Qué significa Love antes de la firma? a) con cariño b) con apuro", "a) con cariño", "Es una despedida afectuosa."),
    ],
    task(
        "Haz una postal desde UNO de estos lugares, reales o imaginados: (A) a lake with ducks, (B) a big city with a park, (C) a farm with sheep. Dibuja la imagen y escribe el mensaje con saludo, lugar, clima, una actividad, un gusto, despedida y firma (puede ser un nombre inventado).",
        "«Dear Dad, I am at a farm. It is sunny. I feed the sheep. I like the little lamb. See you soon! Love, Kim»",
        ["Están las partes del modelo en orden.", "El mensaje coincide con el dibujo.", "Mayúsculas y puntos correctos."],
        "La postal terminada.",
        ["Olvidar el clima o la firma.", "Poner datos personales."],
        "Pide que alguien diga dónde estás y qué tiempo hace tras leerla.",
    ),
    "Copia el modelo cambiando tres datos.",
    "Escribe la respuesta que enviaría quien recibe tu postal.",
)

lesson(
    4,
    "Una hoja dividida en tres cuadros y lápices.",
    "Completaré rimas y tiras cómicas siguiendo un modelo, usando palabras que suenan parecido y globos de diálogo.",
    ["Conozco palabras de animales y clima.", "Sé que un texto literario puede jugar con sonidos."],
    [
        "Dos palabras riman (rhyme) cuando suenan igual al final: cat–hat, sun–fun, bee–tree, rain–train, night–light, cake–lake. Manda el sonido, no la escritura. Para completar una rima, di el verso en voz alta y busca la palabra que suene igual y además tenga sentido.",
        "Modelo de rima: «The yellow sun / is full of fun. / I see a bee / near a green tree.» Para crear otra cambia las parejas: The silver rain / falls on the train.",
        "Una tira cómica tiene viñetas en orden: al comienzo se presenta algo, luego pasa un problema y al final se resuelve. Lo que un personaje dice va en un globo, con frases cortas y expresivas como Oh no!, Look!, Help me, please! o Great! El dibujo muestra lo que las palabras no dicen.",
    ],
    [("rhyme", "rimar, rima"), ("bee", "abeja"), ("lake", "lago"), ("light", "luz"), ("Oh no!", "¡oh, no!"), ("Look!", "¡mira!"), ("Great!", "¡genial!")],
    [
        ("Completar una rima", "«I have a frog, / it sits on a ___.» Opciones: log (tronco) o stone.", ["El primer verso termina en frog.", "Log suena igual al final.", "Una rana puede sentarse en un tronco."], "log"),
        ("Ordenar viñetas", "A: el gato baja feliz. B: un gato sube a un árbol. C: el gato no puede bajar y dice Help!", ["Primero se presenta la subida: B.", "Luego el problema: C.", "Al final la solución: A."], "B, C, A"),
    ],
    [
        ("Creer que dos palabras riman porque empiezan igual, como cat y cup.", "La rima depende del sonido final.", "Compara los finales: cat y hat."),
        ("Escribir un párrafo largo dentro de un globo.", "No cabe y tapa el dibujo.", "Usa una frase corta."),
    ],
    [
        ("¿Qué palabra rima con cake? a) lake b) cat c) milk", "a) lake", "Terminan con el mismo sonido."),
        ("¿Qué palabra rima con tree? a) bee b) leaf c) top", "a) bee", "Ambas terminan con el sonido i larga."),
        ("¿Qué expresión pide auxilio? a) Help me, please! b) Great! c) Look!", "a) Help me, please!", "Help es ayudar."),
    ],
    [
        (RHYME + " ¿Dónde se sienta primero el gato? a) en una esterilla (mat) b) en una silla c) en un árbol", "a) en una esterilla (mat)", "El segundo verso dice sits on a mat."),
        (COMIC + " ¿Cuál es el problema de la historia? a) llueve y no tiene todavía paraguas b) perdió su perro c) hace mucho calor", "a) llueve y no tiene todavía paraguas", "En la segunda viñeta pide el paraguas bajo la lluvia."),
        (COMIC + " ¿Qué dice al final? Copia la frase del globo.", "Now I'm happy!", "Es el globo de la tercera viñeta."),
    ],
    [
        ("Completa la rima: «The moon is bright / in the dark ___.» (banco: night, day, room)", "night", "Night suena igual que bright."),
        ("Completa la rima: «I ride the train / in the ___.» (banco: rain, sun, snow)", "rain", "Rain rima con train."),
        ("Viñeta: una niña ve un arcoíris y lo muestra a su hermano. ¿Qué globo calza? a) Look! A rainbow! b) Oh no! My shoe! c) Good night.", "a) Look! A rainbow!", "Invita a mirar lo que aparece."),
    ],
    [
        ("¿Qué verso sigue mejor a «I have a red hat»? a) I give it to my cat. b) I give it to my dog.", "a) I give it to my cat.", "Cat rima con hat."),
        ("Si la viñeta 2 muestra un helado en el suelo, ¿qué globo expresa la reacción? a) Oh no! b) Great!", "a) Oh no!", "Se lamenta una pérdida."),
    ],
    [
        ("Lee: «There is a duck / that swims in the lake. / It has a friend, / a little green snake.» ¿Qué palabra rima con lake?", "snake", "Snake y lake terminan igual."),
        ("Escribe una palabra del banco que rime con fun: (run, ran, fan).", "run", "Run termina con el mismo sonido."),
    ],
    [
        ("Para el diario mural harás una tira sobre cuidar el agua: se ve una llave abierta. ¿Qué globo ayuda? a) Close the tap, please! b) Open more taps!", "a) Close the tap, please!", "Resuelve el problema de gastar agua."),
    ],
    [
        ("¿En qué se fija una rima? a) en el sonido final b) en el tamaño de la palabra", "a) en el sonido final", "Las terminaciones deben sonar igual."),
        ("¿Qué muestra la última viñeta del modelo de tira? a) la solución b) el título", "a) la solución", "Cierra la historia."),
        ("¿Qué pareja rima? a) rain – train b) rain – road", "a) rain – train", "Comparten el sonido final."),
    ],
    task(
        "Haz UNA de estas creaciones: (A) una rima de cuatro versos usando dos parejas de la clase; (B) una tira de tres viñetas sobre un niño que olvidó su colación y un amigo que comparte. Léela en voz alta.",
        "Opción B: 1 «Oh no! My lunch!» 2 «Look! I have two apples.» 3 «Great! Thank you!»",
        ["A: dos pares que riman y tienen sentido.", "B: problema y solución en orden, con globos cortos.", "Se lee en voz alta."],
        "La rima o la tira terminada.",
        ["Forzar una rima sin sentido.", "Desordenar las viñetas."],
        "Escucha si las rimas suenan bien o si alguien entiende la tira, y cambia una línea.",
    ),
    "Busca en el diccionario del nivel dos palabras que rimen.",
    "Agrega una cuarta viñeta con un final sorpresa.",
)

lesson(
    5,
    "Cuatro cuartos de hoja unidos como librito y lápices.",
    "Planificaré y escribiré un mini libro informativo propio, con portada y páginas que combinan dibujo y oración.",
    ["Sé escribir oraciones con is, are y have.", "Conozco las partes de un mini libro."],
    [
        "Un mini libro comparte información sobre un tema. La portada lleva el título y un dibujo. Cada página siguiente trata una sola idea con una o dos oraciones. La última página puede cerrar con una opinión o una invitación: I like bees. Protect them!",
        "Modelo, tema abejas. Cover: «Bees». Página 1: «This is a bee. It is small.» Página 2: «It has six legs and four wings.» Página 3: «Bees visit flowers.» Página 4: «We eat their honey. Plant flowers!» (honey = miel, protect = proteger). Primero describe, luego dice qué tiene y qué hace.",
        "Para escribirlo solo: elige el tema, anota cuatro ideas, ordénalas, dibuja y escribe. Usa el marco This is... It has... It lives... I like... Revisa que cada dibujo muestre lo que dice su oración y que no inventes datos: si no estás seguro de algo, pregunta o quítalo.",
    ],
    [("honey", "miel"), ("flower", "flor"), ("leg", "pata, pierna"), ("live", "vivir"), ("protect", "proteger"), ("page", "página"), ("visit", "visitar")],
    [
        ("Ordenar ideas", "Ideas para un libro del sapo: (a) It eats insects. (b) This is a toad. (c) It lives near water.", ["La presentación va primero: b.", "Luego dónde vive: c.", "Después qué come: a."], "b, c, a"),
        ("Dibujo y oración", "Dibujo: un árbol con manzanas rojas.", ["Nombro lo que hay: tree, apples.", "Uso It has.", "Agrego el color."], "It has red apples"),
    ],
    [
        ("Poner todas las ideas en una sola página.", "El lector no distingue una idea de otra.", "Deja una idea por página."),
        ("Dibujar algo distinto a lo que dice la oración.", "El apoyo visual confunde en lugar de ayudar.", "Dibuja exactamente lo escrito."),
    ],
    [
        ("¿Qué va en la portada de un mini libro? a) el título y un dibujo b) la firma de una carta c) los precios", "a) el título y un dibujo", "Presenta el tema."),
        ("¿Qué significa honey? a) miel b) hormiga c) hoja", "a) miel", "La producen las abejas."),
        ("¿Qué oración presenta el tema en la primera página? a) This is a whale. b) Protect it!", "a) This is a whale.", "Primero se muestra de qué se habla."),
    ],
    [
        ("Modelo: «It has six legs and four wings.» ¿Cuántas patas tiene la abeja según el modelo? Escribe la cifra.", "6", "Dice six legs."),
        ("Modelo: «Bees visit flowers.» ¿Qué dibujo corresponde? a) una abeja en una flor b) un frasco vacío c) un pez", "a) una abeja en una flor", "Muestra la acción de visitar flores."),
        ("«We eat their honey. Plant flowers!» ¿Qué pide la última oración? a) plantar flores b) comer flores", "a) plantar flores", "Plant es plantar."),
    ],
    [
        ("Completa con el banco (has, is, are): «A tortoise ___ a hard shell.» (shell = caparazón)", "has", "Indica una parte que posee."),
        ("Completa con el banco (lives, has, are): «A fish ___ in water.»", "lives", "Describe dónde habita."),
        ("Libro sobre tu colegio, página con un patio. a) This is the playground. It is big. b) This is a kitchen. It is hot.", "a) This is the playground. It is big.", "La oración describe lo dibujado."),
    ],
    [
        ("En un libro sobre perros, ¿qué oración NO debe ir? a) My bike is blue. b) Dogs have four legs.", "a) My bike is blue.", "No trata del tema del libro."),
        ("No sabes cuánto vive un animal. ¿Qué haces? a) lo averiguo en una fuente confiable o lo quito b) escribo cualquier número", "a) lo averiguo en una fuente confiable o lo quito", "Un libro informativo no debe inventar datos."),
    ],
    [
        ("Ordena las páginas: (1) Water the plant! (2) This is a plant. (3) It has green leaves. Escribe los números.", "2, 3, 1", "Presenta, describe y termina con una invitación."),
        ("Corrige el único error: «Penguins has black and white feathers.»", "Penguins have black and white feathers", "Con un plural se usa have."),
    ],
    [
        ("Harás un mini libro para niños pequeños sobre lavarse las manos. a) una acción por página con un dibujo grande b) una página con diez oraciones", "a) una acción por página con un dibujo grande", "Se entiende paso a paso."),
    ],
    [
        ("¿Cuántas ideas principales van por página en el modelo? a) una b) todas", "a) una", "Cada página trata una idea."),
        ("¿Qué marco sirve para decir dónde vive algo? a) It lives... b) It has...", "a) It lives...", "Live significa vivir."),
        ("¿Qué revisas al final? a) que dibujo y oración coincidan b) que todas las páginas sean iguales", "a) que dibujo y oración coincidan", "El apoyo visual debe confirmar el texto."),
    ],
    task(
        "Crea tu mini libro de portada y cuatro páginas sobre UN tema: (A) mi alimento saludable favorito, (B) un animal que conoces bien, (C) un lugar de tu barrio. Planifica cuatro ideas antes de escribir y no uses datos de los que dudes.",
        "Cover «The park». 1 «This is the park.» 2 «It has tall trees.» 3 «Children play here.» 4 «I like it. Keep it clean!»",
        ["Portada con título y dibujo.", "Cuatro páginas con una idea cada una.", "Oraciones con verbo correcto.", "Dibujos que corresponden."],
        "El mini libro terminado.",
        ["Repetir la misma idea en dos páginas.", "Inventar datos."],
        "Alguien hojea el libro y te dice un dato que aprendió; si no puede, mejora esa página.",
    ),
    "Lee tu libro en voz alta señalando cada dibujo.",
    "Agrega una página con una pregunta para el lector.",
)

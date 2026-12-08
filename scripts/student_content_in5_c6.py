"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 16 (proceso de escritura: organizar, escribir, corregir y publicar).

Diccionario en línea y procesador de texto se enseñan con alternativa en papel.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 16"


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
    "Conoceré los cuatro pasos para escribir en inglés y decidiré para qué y para quién escribo antes de empezar.",
    ["Sé escribir oraciones cortas.", "Conozco algunos tipos de texto."],
    [
        "Escribir bien es un proceso con cuatro pasos: 1) organize (organizar las ideas), 2) write (escribir un borrador), 3) correct (revisar y corregir) y 4) publish (compartir la versión final). El borrador (draft) es una primera versión: puede tener errores porque todavía se va a mejorar.",
        "Antes del paso 1 pregúntate: ¿para qué escribo? (purpose) y ¿quién va a leer? (reader). Una nota para un amigo puede ser corta y cercana: Hi, Leo! Un cartel para la sala debe ser claro y grande: Please close the door.",
        "El propósito decide las ideas. Si quieres invitar, necesitas qué, cuándo y dónde. Si quieres presentarte, tu nombre, tu edad y tus gustos. Si quieres disculparte, I'm sorry y la razón. Una idea que no ayuda al propósito se deja fuera. El docente u otra persona puede orientarte en cualquier paso.",
    ],
    [("organize", "organizar ideas"), ("draft", "borrador"), ("correct", "corregir"), ("publish", "publicar, compartir"), ("reader", "lector"), ("purpose", "propósito"), ("invitation", "invitación")],
    [
        ("Elegir ideas según el propósito", "Quieres invitar a una feria de ciencias. Ideas: day, place, my shoe size.", ["El propósito es invitar.", "El lector necesita saber cuándo y dónde.", "La talla de zapato no sirve."], "Se usan day y place"),
        ("Ordenar pasos", "Hiciste un borrador. ¿Qué viene?", ["El borrador es el paso 2.", "Después se revisa.", "Solo luego se publica."], "Corregir"),
    ],
    [
        ("Publicar el borrador sin releerlo.", "Los errores llegan al lector.", "Corrige antes de compartir."),
        ("Empezar a escribir sin saber quién leerá.", "El tono y los datos pueden no servir.", "Decide lector y propósito primero."),
    ],
    [
        ("¿Cuál es el primer paso? a) organize b) publish c) correct", "a) organize", "Antes de escribir se ordenan ideas."),
        ("¿Qué es un draft? a) un borrador b) un dibujo final c) un diccionario", "a) un borrador", "Es la primera versión."),
        ("¿Cuál es el último paso? a) publish b) write c) organize", "a) publish", "Se comparte al final."),
    ],
    [
        ("«Come to our book fair! It is on Friday in the library.» ¿Para qué se escribió? a) para invitar b) para disculparse", "a) para invitar", "Dice Come to y da día y lugar."),
        ("«I'm sorry I broke your ruler. I will bring you a new one.» ¿Quién es el lector probable? a) la dueña de la regla b) cualquier turista", "a) la dueña de la regla", "El mensaje habla de your ruler."),
        ("«Hello! I am Nora. I am eleven and I like chess.» (chess = ajedrez) ¿Cuál es el propósito? a) presentarse b) dar una receta", "a) presentarse", "Da nombre, edad y gusto."),
    ],
    [
        ("Completa con el banco (publish, correct, organize): «First I ___ my ideas.»", "organize", "Es lo que se hace al comenzar."),
        ("Para disculparte por llegar tarde, ¿qué frase va? a) I'm sorry I am late. b) Come to my party. c) How old are you?", "a) I'm sorry I am late.", "Pide perdón y dice la razón."),
        ("Cartel para recordar apagar la luz. a) Please turn off the light. b) Dear light, how are you today, I want to tell you many things.", "a) Please turn off the light.", "Un cartel es breve y claro."),
    ],
    [
        ("Invitación: «Come to my game! It is at the school court.» (court = cancha) ¿Qué dato falta? a) cuándo es b) dónde es", "a) cuándo es", "Hay lugar pero no día ni hora."),
        ("¿Qué idea sobra en una nota para pedir un libro prestado? a) My grandmother has a green hat. b) May I borrow your book?", "a) My grandmother has a green hat.", "No ayuda a pedir el libro."),
    ],
    [
        ("Ordena los pasos: (1) publish (2) write (3) organize (4) correct. Escribe los números.", "3, 2, 4, 1", "Organizar, escribir, corregir y publicar."),
        ("Anotaste «cake, Saturday, my house». Escribe en una palabra inglesa de la clase el tipo de texto que probablemente prepararás.", "invitation", "Reúne qué, cuándo y dónde de una invitación."),
    ],
    [
        ("El curso hará un diario mural para otro curso sobre cuidar el agua. a) Primero anotar ideas sobre ahorro de agua. b) Primero pegar la versión final.", "a) Primero anotar ideas sobre ahorro de agua.", "El proceso parte organizando."),
    ],
    [
        ("¿Cuántos pasos tiene el proceso? Escribe el número en inglés.", "four", "Organize, write, correct y publish."),
        ("¿Se permiten errores en el borrador? a) sí, se corrigen después b) no, nunca", "a) sí, se corrigen después", "El borrador es provisional."),
        ("¿Qué significa reader? a) lector b) regla", "a) lector", "Es quien leerá tu texto."),
    ],
    task(
        "Planifica (todavía sin escribir el texto final) UNO: (A) invitación a una tarde de juegos, (B) nota de disculpa por olvidar devolver un lápiz, (C) presentación para un compañero nuevo. Completa en inglés: Purpose, Reader y tres ideas.",
        "Opción C: Purpose: introduce myself. Reader: a new classmate. Ideas: my name, I am eleven, I like music.",
        ["Propósito y lector escritos.", "Tres ideas útiles para ese propósito.", "Ninguna idea sobrante."],
        "La ficha de planificación.",
        ["Escribir ideas que no sirven al propósito.", "Olvidar al lector."],
        "Pide a alguien que adivine el tipo de texto leyendo tus ideas.",
    ),
    "Recita los cuatro pasos y di qué se hace en cada uno.",
    "Planifica la misma idea para dos lectores distintos y compara.",
)

lesson(
    2,
    "Papel, lápiz y un diccionario (en línea con un adulto, o impreso; también sirve el diccionario del nivel).",
    "Organizaré ideas con un mapa y usaré el diccionario para encontrar y escribir bien las palabras que necesito.",
    ["Sé que primero se organizan ideas.", "Conozco el abecedario."],
    [
        "Un mapa de ideas (mind map) tiene el tema al centro y ramas con ideas. Para «My house»: rooms, garden, pets. Luego numeras las ramas en el orden en que escribirás.",
        "Si te falta una palabra, busca en un diccionario en línea o impreso. Una entrada muestra la palabra, su clase (noun = sustantivo, verb = verbo, adjective = adjetivo), la pronunciación, el significado y un ejemplo. Entrada modelo: «kite (noun) /kaɪt/: volantín. Example: My kite is red.»",
        "Algunas palabras tienen dos usos: water (noun) es agua y water (verb) es regar. Mira la clase de palabra y el ejemplo para escoger. En una página web, pide ayuda a un adulto, escribe solo la palabra que buscas y no entregues datos personales. Copia la palabra letra por letra.",
    ],
    [("mind map", "mapa de ideas"), ("noun", "sustantivo"), ("verb", "verbo"), ("adjective", "adjetivo"), ("entry", "entrada de diccionario"), ("pet", "mascota"), ("example", "ejemplo")],
    [
        ("Leer una entrada", "«brave (adjective): valiente. Example: The brave girl helps.» ¿Qué tipo de palabra es?", ["Miro el paréntesis.", "Dice adjective.", "Sirve para describir."], "Un adjetivo"),
        ("Escoger el uso", "«I water the plants.» ¿Water es sustantivo o verbo?", ["Va después de I.", "Indica una acción.", "La acción es regar."], "Verbo"),
    ],
    [
        ("Tomar la primera traducción sin mirar la clase de palabra.", "Puede ser otro uso y la oración queda mal.", "Revisa noun, verb o adjective y el ejemplo."),
        ("Hacer ramas con ideas que no son del tema.", "El texto se desordena.", "Comprueba cada rama contra el centro."),
    ],
    [
        ("¿Qué significa noun? a) sustantivo b) verbo c) número", "a) sustantivo", "Nombra personas o cosas."),
        ("En un mapa de ideas, ¿qué va al centro? a) el tema b) la firma c) los errores", "a) el tema", "De él salen las ramas."),
        ("¿Qué palabra está primero en un diccionario? a) apple b) kite c) zebra", "a) apple", "La a va antes que k y z."),
    ],
    [
        ("«kite (noun) /kaɪt/: volantín. Example: My kite is red.» ¿Qué muestra la última parte? a) un ejemplo de uso b) la pronunciación", "a) un ejemplo de uso", "Example presenta la palabra en una oración."),
        ("«play (verb): jugar. play (noun): obra de teatro.» En «We watch a play», ¿qué significa play? a) obra de teatro b) jugar", "a) obra de teatro", "Va después de a y es sustantivo."),
        ("Mapa «My pet»: name, food, colour. ¿Qué texto saldrá? a) uno sobre una mascota b) uno sobre el clima", "a) uno sobre una mascota", "Las tres ramas hablan del animal."),
    ],
    [
        ("Ordena alfabéticamente: rabbit, bird, dog.", "bird, dog, rabbit", "El orden es b, d y r."),
        ("Mapa «Healthy snack». ¿Qué rama sobra? a) bicycle b) fruit c) water", "a) bicycle", "No es parte de una colación."),
        ("Necesitas la palabra para «tijeras». ¿Qué haces? a) busco en el diccionario y copio bien la palabra b) invento una palabra parecida", "a) busco en el diccionario y copio bien la palabra", "El diccionario entrega la forma correcta."),
    ],
    [
        ("«light (adjective): liviano. light (noun): luz.» ¿Cuál uso tiene en «The box is light»? a) liviano b) luz", "a) liviano", "Describe cómo es la caja."),
        ("¿Por qué numerar las ramas del mapa? a) para saber en qué orden escribir b) para contar letras", "a) para saber en qué orden escribir", "El número guía la secuencia."),
    ],
    [
        ("En «a tall tree», ¿la palabra tall es noun, verb o adjective?", "adjective", "Describe cómo es el árbol."),
        ("Ordena alfabéticamente: pen, pig, pan.", "pan, pen, pig", "Con la misma p se compara la segunda letra."),
    ],
    [
        ("Buscas en internet cómo se dice «abeja». ¿Qué es lo seguro? a) escribir solo la palabra, con ayuda de un adulto b) registrarte con tu dirección", "a) escribir solo la palabra, con ayuda de un adulto", "No se entregan datos personales."),
    ],
    [
        ("¿Qué significa verb? a) verbo b) vocal", "a) verbo", "Indica una acción o estado."),
        ("¿Qué parte de la entrada ayuda a escoger el uso? a) la clase de palabra y el ejemplo b) el color de la letra", "a) la clase de palabra y el ejemplo", "Muestran cómo funciona la palabra."),
        ("¿Para qué sirve un mapa de ideas? a) para organizar antes de escribir b) para publicar", "a) para organizar antes de escribir", "Es parte del primer paso."),
    ],
    task(
        "Haz un mapa de ideas sobre UN tema: (A) my school day, (B) my favourite season, (C) a rainy afternoon. Pon tres ramas numeradas con dos palabras cada una. Busca dos palabras nuevas en un diccionario y anota su clase y un ejemplo tuyo.",
        "Tema C: 1 weather (rain, clouds); 2 clothes (boots, socks); 3 activities (read, draw). «puddle (noun): charco. There is a puddle.»",
        ["Tres ramas pertinentes y numeradas.", "Dos palabras buscadas con su clase.", "Un ejemplo propio para cada una."],
        "El mapa y las dos entradas copiadas con ejemplo propio.",
        ["Copiar la palabra con letras cambiadas.", "Confundir el uso de sustantivo y verbo."],
        "Revisa letra por letra las palabras copiadas.",
    ),
    "Busca tres palabras en el diccionario del nivel y di su clase.",
    "Agrega una cuarta rama y una palabra con dos significados.",
)

lesson(
    3,
    "Cuaderno, lápiz y tu mapa de ideas.",
    "Escribiré un borrador de párrafo breve siguiendo un modelo, usando conectores y expresiones comunes.",
    ["Sé organizar ideas.", "Conozco and y but."],
    [
        "Un párrafo breve (short paragraph) habla de una sola cosa. Empieza con una oración que presenta el tema (My best day is Saturday.), sigue con dos o tres detalles y termina con una oración de cierre (I love Saturdays!). Las oraciones van seguidas, sin lista.",
        "Los conectores unen: and (y) suma, but (pero) contrasta, because (porque) explica la causa y so (así que) presenta la consecuencia. Modelo: «My best day is Saturday. I get up late and I eat pancakes. I want to play outside, but sometimes it is rainy. I like Saturdays because my family is at home.»",
        "También puedes escribir mensajes con expresiones comunes: Excuse me, may I use the computer? I'm sorry I can't go. How old is your puppy? Para seguir el modelo, cambia los datos y conserva la estructura. En el borrador no te detengas por una duda: márcala con un círculo y revísala después.",
    ],
    [("paragraph", "párrafo"), ("because", "porque"), ("outside", "afuera"), ("sometimes", "a veces"), ("late", "tarde"), ("puppy", "cachorro"), ("I can't go", "no puedo ir")],
    [
        ("Elegir la oración inicial", "Detalles: has a slide, has trees, children play there. ¿Qué oración abre?", ["Los detalles hablan de un lugar de juego.", "La primera oración presenta el tema.", "Escribo sobre la plaza."], "My favourite place is the park."),
        ("Unir con because", "«I like summer. I can swim.»", ["La segunda oración da la razón.", "Uso because.", "Quito el punto intermedio."], "I like summer because I can swim."),
    ],
    [
        ("Meter en el párrafo ideas de otro tema.", "El lector pierde el hilo.", "Cada oración debe hablar del tema inicial."),
        ("Unir todo solo con and.", "La oración se alarga y no muestra razones ni contrastes.", "Usa puntos, but y because donde corresponda."),
    ],
    [
        ("¿Qué conector explica una razón? a) because b) but c) and", "a) because", "Responde por qué."),
        ("¿Qué oración va primero en un párrafo? a) la que presenta el tema b) la de despedida", "a) la que presenta el tema", "Orienta al lector."),
        ("¿Qué frase pide disculpas por faltar a un cumpleaños? a) I'm sorry I can't go. b) Excuse me, how old?", "a) I'm sorry I can't go.", "Se disculpa y avisa que no irá."),
    ],
    [
        ("«My best day is Saturday. I get up late and I eat pancakes.» ¿Qué come? a) panqueques b) sopa", "a) panqueques", "Pancakes son panqueques."),
        ("«I want to play outside, but sometimes it is rainy.» ¿Qué impide jugar a veces? a) la lluvia b) el sueño", "a) la lluvia", "But introduce el obstáculo."),
        ("«I like Saturdays because my family is at home.» ¿Por qué le gustan? a) porque su familia está en casa b) porque hay clases", "a) porque su familia está en casa", "Because da la razón."),
    ],
    [
        ("Completa con and, but o because: «I like tea ___ I don't like coffee.»", "but", "Contrasta un gusto y un disgusto."),
        ("Completa con and, but o because: «I wear a hat ___ the sun is strong.»", "because", "El sol fuerte es la causa."),
        ("Quieres saber la edad del cachorro de tu vecina. a) How old is your puppy? b) How many is your puppy?", "a) How old is your puppy?", "How old pregunta la edad."),
    ],
    [
        ("Párrafo: «My school has a garden. We plant lettuce. My uncle drives a taxi. We water it on Fridays.» ¿Qué oración sobra? Cópiala.", "My uncle drives a taxi.", "No habla del huerto del colegio."),
        ("¿Cuál es el mejor cierre para un párrafo sobre tu perro? a) I love my dog! b) Today is Monday.", "a) I love my dog!", "Cierra el mismo tema."),
    ],
    [
        ("Ordena el párrafo: (1) It has a big window. (2) I love my room! (3) This is my room. (4) I read next to that window. Escribe los números.", "3, 1, 4, 2", "Presenta, da detalles y cierra."),
        ("Corrige el conector: «I am hungry because I eat a sandwich now.» El sentido es de consecuencia. Escribe la palabra que reemplaza a because (banco: so, but).", "so", "El hambre causa que coma, así que se usa so."),
    ],
    [
        ("La profesora habla con alguien y necesitas usar el computador para tu borrador. a) Excuse me, may I use the computer? b) I'm sorry, computer.", "a) Excuse me, may I use the computer?", "Interrumpe con respeto y pide permiso."),
    ],
    [
        ("¿Cuántos temas tiene un párrafo breve? a) uno b) varios sin relación", "a) uno", "Todas las oraciones lo desarrollan."),
        ("¿Qué haces con una duda en el borrador? a) la marco y sigo b) abandono el texto", "a) la marco y sigo", "Se revisa en el paso de corrección."),
        ("¿Qué conector contrasta? a) but b) and", "a) but", "Opone dos ideas."),
    ],
    task(
        "Escribe el borrador de un párrafo de cinco oraciones sobre UNO: (A) My best day, (B) My favourite place, (C) A person who helps me (puede ser inventada). Usa inicio, tres detalles y cierre, con al menos and y because. Marca con un círculo tus dudas.",
        "«My favourite place is the library. It is quiet and warm. I read comics there. I go on Mondays because I have time. I love it!»",
        ["Inicio, detalles y cierre.", "Dos conectores bien usados.", "Un solo tema.", "Dudas marcadas."],
        "El borrador (guárdalo para la clase siguiente).",
        ["Copiar el modelo sin cambiar datos.", "Escribir una lista en vez de párrafo."],
        "Lee en voz alta y marca dónde necesitas un punto.",
    ),
    "Une pares de oraciones tuyas con and, but y because.",
    "Escribe además un mensaje de dos líneas con Excuse me o I'm sorry.",
)

lesson(
    4,
    "Tu borrador, dos lápices de distinto color y un diccionario.",
    "Revisaré y corregiré un texto con una lista de control: ideas, mayúsculas, puntuación, ortografía y concordancia.",
    ["Tengo un borrador escrito o sé cómo es.", "Sé usar el diccionario."],
    [
        "Corregir es releer con una pregunta cada vez. Primera vuelta, ideas: ¿se entiende?, ¿sobra o falta algo? Segunda, mayúsculas: al inicio de oración, en I, nombres, días (Monday) y meses. Tercera, puntuación: punto al final o signo de interrogación en preguntas.",
        "Cuarta, ortografía (spelling): mira las palabras dudosas en el diccionario; algunas se confunden, como friend (amigo, con i antes de e) o because. Quinta, gramática: he/she/it con s (She plays), plural con s (two books), a o an, y is o are.",
        "El corrector del procesador de texto subraya algunas palabras, pero no lo ve todo: «I have a bog» no se marca porque bog existe, aunque querías decir dog. Por eso siempre relee tú. Pedir a otra persona que lea ayuda; ella sugiere y tú decides y corriges.",
    ],
    [("checklist", "lista de control"), ("spelling", "ortografía"), ("capital letter", "letra mayúscula"), ("full stop", "punto"), ("friend", "amigo, amiga"), ("spellchecker", "corrector ortográfico"), ("mistake", "error")],
    [
        ("Corregir por vueltas", "«my friend play tennis on friday»", ["Mayúsculas: My y Friday.", "Concordancia: friend es uno, plays.", "Punto final."], "My friend plays tennis on Friday."),
        ("Lo que el corrector no ve", "«I drink a glass of walter.» Walter es un nombre de persona.", ["El corrector acepta Walter.", "Pero la oración habla de beber.", "La palabra era water."], "I drink a glass of water."),
    ],
    [
        ("Confiar en que, si nada aparece subrayado, no hay errores.", "El corrector acepta palabras reales mal escogidas.", "Relee buscando el sentido."),
        ("Intentar revisar todo a la vez.", "Se pasan errores por alto.", "Haz una vuelta por cada punto de la lista."),
    ],
    [
        ("¿Cuál está bien escrito? a) friend b) freind c) frend", "a) friend", "La i va antes de la e."),
        ("¿Qué palabra lleva siempre mayúscula? a) Tuesday b) school c) happy", "a) Tuesday", "Los días de la semana llevan mayúscula en inglés."),
        ("¿Qué signo cierra «Where do you live»? a) un signo de interrogación b) un punto c) una coma", "a) un signo de interrogación", "Es una pregunta."),
    ],
    [
        ("«She like mangoes.» ¿Qué falla? a) falta la s en like b) mangoes está en plural", "a) falta la s en like", "Con she el verbo suma s."),
        ("«I have two dog.» ¿Qué falta? a) la s de dogs b) un signo de pregunta", "a) la s de dogs", "Two pide plural."),
        ("«It is a elephant.» ¿Qué palabra se cambia? a) a por an b) It por He", "a) a por an", "Elephant empieza con vocal."),
    ],
    [
        ("Corrige: «we are in july.»", "We are in July.", "Mayúscula inicial y en el mes."),
        ("Corrige: «My brother and i like soccer.»", "My brother and I like soccer.", "El pronombre I siempre es mayúscula."),
        ("Corrige la palabra mal escrita: «I am happy becaus it is Sunday.»", "because", "Falta la e final."),
    ],
    [
        ("«My hat is read.» No aparece subrayado. ¿Qué palabra se quería escribir? a) red b) road", "a) red", "Read existe pero el sentido pide un color."),
        ("Una compañera sugiere cambiar una oración correcta. ¿Qué haces? a) la compruebo y decido yo b) la cambio sin mirar", "a) la compruebo y decido yo", "Quien escribe decide tras verificar."),
    ],
    [
        ("Reescribe sin errores (revisa mayúscula, verbo, artículo y punto): «he have a orange»", "He has an orange.", "Mayúscula, has y an, con punto final."),
        ("Reescribe sin errores (revisa el verbo y el punto): «There is five apples»", "There are five apples.", "Plural con are y punto final."),
    ],
    [
        ("Antes de pegar tu cartel en la sala lees «Pleace be quiet». a) Please be quiet. b) Pleas be quiet.", "a) Please be quiet.", "Please se escribe con s y termina en e."),
    ],
    [
        ("¿Qué es una checklist? a) una lista de control para revisar b) una lista de compras", "a) una lista de control para revisar", "Guía cada vuelta de corrección."),
        ("¿El corrector detecta todos los errores? a) no b) sí", "a) no", "No entiende el sentido de la oración."),
        ("¿Qué significa full stop? a) punto b) pare del bus", "a) punto", "Cierra la oración."),
    ],
    task(
        "Corrige tu borrador de la clase anterior o este: «my favourite animal is the horse. it are big and strong. horses eats grass. i like horses becaus they run fast». Haz una vuelta por cada punto de la lista, marca con otro color y escribe la versión limpia.",
        "«My favourite animal is the horse. It is big and strong. Horses eat grass. I like horses because they run fast.»",
        ["Se ven las marcas de corrección.", "Mayúsculas y puntos correctos.", "Verbos concordados.", "Versión limpia completa."],
        "El texto marcado y la versión limpia.",
        ["Borrar sin dejar ver los cambios.", "Revisar una sola vez y a la rápida."],
        "Compara las dos versiones y anota tu error más repetido.",
    ),
    "Arma tu propia lista de control en una tarjeta.",
    "Intercambia textos inventados con alguien y sugiere un cambio con respeto.",
)

lesson(
    5,
    "Un computador o tablet con procesador de texto si hay (con permiso), o papel y lápices de colores.",
    "Completaré el proceso y publicaré mi texto con título, formato claro e imagen, de forma segura.",
    ["Sé organizar, escribir y corregir.", "Tengo un texto corregido o puedo escribir uno."],
    [
        "Publicar es entregar la versión final al lector: en el diario mural, en un librito, en una carta o en un documento. En un procesador de texto (word processor) escribes con el teclado, pones un título más grande, dejas espacio entre las partes y agregas una imagen propia o permitida.",
        "Botones útiles: Bold (negrita) destaca el título, Center lo pone al medio, Save (guardar) conserva el trabajo y Print (imprimir) lo pasa a papel. Para escribir una mayúscula se usa la tecla Shift. Guarda con un nombre claro, como my-park.",
        "Antes de publicar, última lectura en voz alta. No incluyas dirección, teléfono, contraseñas ni fotos de otras personas sin permiso. Si usas un dibujo ajeno, di de quién es. Sin computador, publica en papel: letra clara, título grande y dibujo. Después pide un comentario a tu lector.",
    ],
    [("word processor", "procesador de texto"), ("title", "título"), ("bold", "negrita"), ("save", "guardar"), ("print", "imprimir"), ("keyboard", "teclado"), ("picture", "imagen")],
    [
        ("Dar formato", "Quieres que «Our Garden» se note como título.", ["Es el título del texto.", "Lo pongo más grande y en negrita.", "Lo centro arriba."], "Título grande, en negrita y centrado"),
        ("Revisar la seguridad", "El texto dice «I live at (calle y número)».", ["Es un dato personal.", "El texto se verá en público.", "Lo reemplazo por algo general."], "I live near a park"),
    ],
    [
        ("Cerrar el programa sin guardar.", "El trabajo se puede perder.", "Usa Save antes de cerrar y durante la escritura."),
        ("Publicar una foto de un compañero sin preguntarle.", "No respeta su privacidad.", "Usa un dibujo o pide permiso y consulta a un adulto."),
    ],
    [
        ("¿Qué botón conserva tu trabajo? a) Save b) Bold c) Center", "a) Save", "Save significa guardar."),
        ("¿Qué hace Print? a) imprimir b) borrar", "a) imprimir", "Pasa el documento a papel."),
        ("¿Dónde va el título? a) arriba del texto b) al final, después de la firma", "a) arriba del texto", "Presenta el tema al lector."),
    ],
    [
        ("«Use Bold for the title.» ¿Qué hay que hacer? a) poner el título en negrita b) borrar el título", "a) poner el título en negrita", "Bold es negrita."),
        ("«Press Shift and the letter m.» ¿Qué aparece? a) una M mayúscula b) un número", "a) una M mayúscula", "Shift produce mayúsculas."),
        ("«Add a picture of your garden.» ¿Qué pide? a) agregar una imagen del jardín b) escribir otro párrafo", "a) agregar una imagen del jardín", "Picture es imagen."),
    ],
    [
        ("Completa con el banco (save, print, bold): «Click ___ before you close the file.»", "save", "Guardar evita perder lo escrito."),
        ("¿Qué título calza con un texto sobre reciclar en la sala? a) We Recycle! b) My Birthday", "a) We Recycle!", "Anuncia el contenido."),
        ("¿Qué nombre de archivo ayuda a encontrarlo luego? a) recycling-poster b) aaa111", "a) recycling-poster", "El nombre dice de qué trata."),
    ],
    [
        ("¿Qué texto es seguro para el diario mural? a) I am eleven and I like gardens. b) My phone number is on this page.", "a) I am eleven and I like gardens.", "No entrega datos de contacto."),
        ("Tu cartel tiene letra diminuta y se verá de lejos. ¿Qué cambias? a) agrando la letra b) agrego más texto pequeño", "a) agrando la letra", "El lector debe poder leerlo desde su lugar."),
    ],
    [
        ("Ordena: (1) print (2) write the draft (3) correct (4) make a mind map. Escribe los números.", "4, 2, 3, 1", "Se organiza, escribe, corrige y se publica."),
        ("Última lectura: corrige «Thank you for read my story.» (banco: reading, reads)", "Thank you for reading my story.", "Después de for el verbo va con ing."),
    ],
    [
        ("Harás una tarjeta de agradecimiento para quien cuida la biblioteca. a) título «Thank you!», dos oraciones corregidas y un dibujo b) el borrador con tachones", "a) título «Thank you!», dos oraciones corregidas y un dibujo", "La versión publicada va limpia y clara."),
    ],
    [
        ("¿Qué paso es imprimir o pegar el texto final? a) publish b) organize", "a) publish", "Es compartir con el lector."),
        ("¿Se puede publicar sin computador? a) sí, en papel b) no", "a) sí, en papel", "Basta letra clara y buen formato."),
        ("¿Qué no se debe publicar? a) contraseñas b) el título", "a) contraseñas", "Son datos privados."),
    ],
    task(
        "Haz tu publicación final recorriendo los cuatro pasos sobre UNO: (A) How we can save water, (B) My favourite game, (C) An invitation to a reading afternoon. Entrega: mapa de ideas, borrador, corrección marcada y versión final con título, 4 a 6 oraciones e imagen.",
        "Opción A: «Save Water! Water is important. Close the tap. Take short showers. We can help because every drop counts.» (drop = gota)",
        ["Se ven los cuatro pasos.", "Texto de 4 a 6 oraciones corregido.", "Título destacado e imagen relacionada.", "Sin datos personales."],
        "Las cuatro hojas o archivos y la versión publicada.",
        ["Saltarse la corrección.", "Usar una imagen sin permiso."],
        "Pide a tu lector una cosa que entendió y una que mejorar.",
    ),
    "Practica en el teclado escribiendo tres oraciones con mayúscula y punto.",
    "Publica el mismo texto en otro formato, como un mini libro.",
)

"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 13 (vocabulario temático, palabras frecuentes y expresiones)."""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 13"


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
    "Papel, lápiz y objetos de tu casa para señalar.",
    "Aprenderé palabras de la escuela, la casa y la familia, y las ordenaré por categorías para recordarlas.",
    ["Conozco book, bed y mum.", "Sé usar This is."],
    [
        "El vocabulario temático son las palabras de un mismo tema. Agruparlas ayuda a recordarlas. Escuela: classroom (sala), library (biblioteca), playground (patio), board (pizarra), ruler (regla). Casa: kitchen (cocina), bedroom (dormitorio), bathroom (baño), living room (sala de estar), garden (jardín).",
        "Familia: mother (madre), father (padre), sister (hermana), brother (hermano), grandmother (abuela), grandfather (abuelo), aunt (tía), uncle (tío), cousin (primo o prima). Cada familia es distinta: puedes hablar de una familia inventada o de las personas que quieras.",
        "Un mapa de categorías tiene el tema al centro y las palabras alrededor. Para aprender una palabra, mírala, dila, escríbela y úsala en una oración: There is a board in my classroom. Algunas palabras están formadas por dos: bed + room = bedroom, class + room = classroom. Room significa pieza o sala.",
    ],
    [("classroom", "sala de clases"), ("playground", "patio de juegos"), ("kitchen", "cocina"), ("living room", "sala de estar"), ("aunt / uncle", "tía / tío"), ("cousin", "primo o prima"), ("room", "pieza, sala")],
    [
        ("Clasificar", "Ordena kitchen, aunt y ruler en casa, familia o escuela.", ["Kitchen es una parte de la casa.", "Aunt es una persona de la familia.", "Ruler es un útil escolar."], "kitchen: casa; aunt: familia; ruler: escuela"),
        ("Palabra compuesta", "¿Qué significa bathroom? Usa sus partes.", ["Bath es baño en la tina.", "Room es pieza.", "Juntas nombran la pieza del baño."], "el baño"),
    ],
    [
        ("Pensar que library es librería.", "Se parece al español pero nombra el lugar donde se prestan libros.", "Library es biblioteca; librería es bookshop."),
        ("Usar parents como si fuera parientes.", "Parents significa padre y madre.", "Para parientes en general di relatives."),
    ],
    [
        ("¿Qué palabra es de la escuela? a) board b) uncle c) bathroom", "a) board", "Board es la pizarra de la sala."),
        ("¿Qué significa grandfather? a) abuelo b) tío c) padrino", "a) abuelo", "Es el padre de tu padre o de tu madre."),
        ("¿Dónde se cocina? a) in the kitchen b) in the bedroom c) in the library", "a) in the kitchen", "Kitchen significa cocina."),
    ],
    [
        ("«My aunt is my mother's ___.» (banco: sister, son, grandmother)", "sister", "La hermana de la madre es la tía."),
        ("«I borrow books there and I speak quietly.» ¿Qué lugar es? a) library b) playground c) kitchen", "a) library", "En la biblioteca se prestan libros."),
        ("¿Cuál palabra NO pertenece al grupo bedroom, garden, kitchen, cousin? Escríbela.", "cousin", "Es una persona y las otras son partes de la casa."),
    ],
    [
        ("Completa: «At break I run in the ___.» (banco: playground, bathroom, board)", "playground", "En el recreo se corre en el patio."),
        ("«The sofa is in the ___.» a) living room b) bathroom c) playground", "a) living room", "El sillón va en la sala de estar."),
        ("Forma la palabra compuesta: class + room.", "classroom", "Las dos partes nombran la sala de clases."),
    ],
    [
        ("Leo dice «My cousin is my uncle's son». ¿Puede ser cierto lo que dice? a) sí b) no", "a) sí", "Los hijos de los tíos son primos."),
        ("¿Qué grupo está completo de útiles o cosas de sala? a) ruler, board, eraser b) ruler, aunt, bed c) garden, board, uncle", "a) ruler, board, eraser", "Los tres se usan en clases."),
    ],
    [
        ("Ordena alfabéticamente: ruler, kitchen, aunt.", "aunt, kitchen, ruler", "El orden sigue las letras a, k y r."),
        ("«My mother's father is my ___.» Escribe la palabra en inglés.", "grandfather", "El padre de la madre es el abuelo."),
    ],
    [
        ("Un visitante extranjero pregunta dónde puede lavarse las manos en tu casa. a) In the bathroom. b) In the bedroom.", "a) In the bathroom.", "El lavamanos suele estar en el baño."),
    ],
    [
        ("¿Qué significa bedroom? a) dormitorio b) comedor c) patio", "a) dormitorio", "Es la pieza de la cama."),
        ("¿Qué es una categoría? a) un grupo de palabras de un tema b) una letra mayúscula", "a) un grupo de palabras de un tema", "Reúne palabras relacionadas."),
        ("¿Qué palabra nombra al tío? a) uncle b) aunt", "a) uncle", "Aunt es tía y uncle es tío."),
    ],
    task(
        "Haz un mapa de categorías con tres ramas: school, house, family (puede ser una familia inventada). Pon cuatro palabras en cada rama, con un dibujo para dos de ellas, y di tres oraciones usando palabras distintas.",
        "«There is a board in my classroom. The sofa is in the living room. My uncle has a bike.»",
        ["Tres ramas con cuatro palabras bien ubicadas.", "Tres oraciones, una por tema.", "Escritura revisada con el vocabulario de la clase."],
        "El mapa y las oraciones.",
        ["Copiar palabras sin saber su significado.", "Confundir library con librería."],
        "Tapa las palabras y nómbralas mirando solo los dibujos.",
    ),
    "Pega papelitos con el nombre en inglés a cinco cosas o lugares de tu casa, con permiso.",
    "Agrega una cuarta rama sobre los lugares de tu barrio.",
)

lesson(
    2,
    "Papel, lápiz y ropa o alimentos para nombrar.",
    "Aprenderé vocabulario de ropa, comida y clima, y reconoceré familias de palabras como rain y rainy.",
    ["Sé decir Today is sunny.", "Conozco apple y bread."],
    [
        "Ropa: shirt (camisa), T-shirt (polera), trousers (pantalones), skirt (falda), jacket (chaqueta), raincoat (impermeable), boots (botas), cap (gorro con visera). Comida: bread, milk, rice, fish, eggs, vegetables (verduras), fruit. Una alimentación variada incluye alimentos de distintos grupos.",
        "Una familia de palabras comparte una parte: rain (lluvia), rainy (lluvioso), raincoat (impermeable), rainbow (arcoíris). Sun, sunny (soleado), sunglasses (lentes de sol). Snow, snowy (nevado), snowman (mono de nieve). Reconocer la raíz te ayuda a adivinar una palabra nueva.",
        "El clima y la ropa se relacionan: It is cold, so I wear a jacket. Wear significa llevar puesto. So significa así que. Trousers, jeans y shorts se usan en plural en inglés: My trousers are blue, aunque sea una sola prenda.",
    ],
    [("wear", "llevar puesto"), ("trousers", "pantalones"), ("raincoat", "impermeable"), ("boots", "botas"), ("vegetables", "verduras"), ("rainbow", "arcoíris"), ("snowy", "nevado"), ("so", "así que")],
    [
        ("Usar la raíz", "¿Qué puede ser snowman?", ["Reconozco snow: nieve.", "Man es hombre.", "Es una figura de persona hecha de nieve."], "un mono de nieve"),
        ("Ropa según el clima", "Hace sol y calor. Elige entre T-shirt y raincoat.", ["Con calor se usa ropa liviana.", "El raincoat es para la lluvia.", "Escojo T-shirt."], "I wear a T-shirt"),
    ],
    [
        ("Decir My trousers is black.", "Trousers es plural en inglés.", "Di My trousers are black."),
        ("Usar rain para decir que el día está lluvioso: Today is rain.", "Rain nombra la lluvia y para describir el día se usa el adjetivo.", "Di Today is rainy."),
    ],
    [
        ("¿Qué es una skirt? a) una falda b) una polera c) un calcetín", "a) una falda", "Skirt es una prenda: la falda."),
        ("¿Cuál es una verdura? a) carrot b) bread c) milk", "a) carrot", "Carrot es zanahoria."),
        ("¿Qué significa wear? a) llevar puesto b) lavar c) comprar", "a) llevar puesto", "Se usa con la ropa."),
    ],
    [
        ("«It is rainy, so I wear my boots and raincoat.» ¿Cómo está el día? a) lluvioso b) soleado c) nevado", "a) lluvioso", "Rainy describe la lluvia."),
        ("¿Qué palabra NO es de la familia de sun? sunny, sunglasses, snowman. Escríbela.", "snowman", "Viene de snow y no de sun."),
        ("«After the rain I see colours in the sky.» ¿Qué se ve? a) a rainbow b) a raincoat c) a snowman", "a) a rainbow", "El arcoíris tiene colores y aparece con lluvia y sol."),
    ],
    [
        ("Completa: «It is very sunny. I wear my ___.» (banco: sunglasses, raincoat, snowman)", "sunglasses", "Protegen los ojos del sol."),
        ("Completa con is o are: «Her jeans ___ new.»", "are", "Jeans va siempre en plural."),
        ("¿Qué desayuno tiene un alimento de la leche, uno de fruta y uno de pan? a) milk, a banana and bread b) bread, rice and pasta c) apples, grapes and pears", "a) milk, a banana and bread", "Reúne los tres grupos pedidos."),
    ],
    [
        ("En la ciudad nieva (It is snowy). ¿Qué ropa tiene más sentido? a) a warm jacket and boots b) shorts and sandals", "a) a warm jacket and boots", "Con nieve hace frío y hay que abrigarse."),
        ("Si cloud es nube, ¿qué significa cloudy? a) nublado b) soleado c) mojado", "a) nublado", "La terminación y forma el adjetivo desde la raíz."),
    ],
    [
        ("Forma el adjetivo del clima a partir de wind.", "windy", "Se agrega la letra y a la raíz."),
        ("Corrige el único error: «Today is sun and I wear a cap.»", "Today is sunny and I wear a cap", "Para describir el día se usa el adjetivo."),
    ],
    [
        ("Vas de paseo y el pronóstico dice «Cold and rainy». ¿Qué llevas? a) a raincoat b) sunglasses c) a swimsuit", "a) a raincoat", "Protege de la lluvia."),
    ],
    [
        ("¿Qué comparten rain, rainy y raincoat? a) la raíz rain b) el color", "a) la raíz rain", "Por eso son una familia de palabras."),
        ("¿Qué significa boots? a) botas b) botones c) botellas", "a) botas", "Son un tipo de calzado."),
        ("¿Qué palabra significa así que? a) so b) and c) but", "a) so", "Une una causa con su consecuencia."),
    ],
    task(
        "Dibuja a una persona inventada para UN clima: sunny, rainy o snowy. Rotula cuatro prendas en inglés, agrega dos alimentos para su merienda y escribe o di dos oraciones, una con so.",
        "«It is rainy, so Nico wears a raincoat and boots. He eats an apple and bread.»",
        ["Cuatro prendas rotuladas y adecuadas al clima.", "Dos alimentos.", "Una oración con so."],
        "El dibujo rotulado y las dos oraciones.",
        ["Usar is con trousers.", "Elegir ropa contraria al clima."],
        "Cambia el clima y reemplaza las prendas que ya no sirvan.",
    ),
    "Nombra cada mañana en inglés la ropa que llevas puesta.",
    "Busca en tu diccionario de nivel dos palabras de una misma familia y escríbelas con su significado.",
)

lesson(
    3,
    "Papel, lápiz y colores.",
    "Aprenderé palabras muy frecuentes y estrategias para adivinar palabras nuevas: el contexto, el dibujo y el parecido con el español.",
    ["Sé usar and y on.", "Conozco there is."],
    [
        "Las palabras de uso frecuente aparecen en casi todos los textos: the (el, la), a, and (y), but (pero), because (porque), with (con), very (muy), my, your, this, that, there. No nombran cosas, pero unen las ideas: I like apples but I don't like pears.",
        "Cuando veas una palabra nueva, no te detengas. Mira las palabras de al lado (contexto): The elephant drinks water with its trunk. Si el elefante bebe con eso, trunk es la trompa. Los dibujos también dan pistas. Luego comprueba en un diccionario.",
        "Algunas palabras se parecen al español y significan lo mismo: planet, animal, music, family, telephone, chocolate. Se llaman cognados. Pero algunas engañan: library es biblioteca, carpet es alfombra y exit es salida. Si la oración suena rara con tu idea, revisa.",
    ],
    [("but", "pero"), ("because", "porque"), ("with", "con"), ("very", "muy"), ("trunk", "trompa"), ("carpet", "alfombra"), ("exit", "salida"), ("cognate", "palabra parecida en dos idiomas")],
    [
        ("Elegir and o but", "«I like swimming ___ I don't like cold water.»", ["La primera idea es un gusto.", "La segunda es un disgusto que contrasta.", "El contraste se marca con but."], "but"),
        ("Adivinar por contexto", "«It is dark, so I turn on the torch.» ¿Qué es torch?", ["Dice que está oscuro.", "Se enciende algo para ver.", "Torch debe dar luz."], "una linterna"),
    ],
    [
        ("Traducir exit como éxito.", "Se parece pero significa otra cosa.", "Exit es salida; éxito es success."),
        ("Usar because para contrastar dos ideas.", "Because da una razón, no un contraste.", "Para contrastar usa but."),
    ],
    [
        ("En «I stay home because it rains», ¿qué significa because? a) porque b) pero c) con", "a) porque", "Introduce una razón."),
        ("¿Cuál es un cognado con el mismo significado en español? a) planet b) carpet c) exit", "a) planet", "Planet significa planeta."),
        ("¿Qué palabra significa muy? a) very b) with c) there", "a) very", "Very refuerza un adjetivo."),
    ],
    [
        ("«The soup is very hot, so I wait.» (hot = caliente) ¿Por qué espera? a) porque la sopa quema b) porque no tiene cuchara", "a) porque la sopa quema", "Very hot indica que está muy caliente."),
        ("«A giraffe has a long neck.» Un dibujo señala la parte entre la cabeza y el cuerpo. ¿Qué es neck? a) cuello b) cola c) pata", "a) cuello", "La pista del dibujo señala el cuello."),
        ("«The dog sleeps on the carpet.» ¿Dónde duerme? a) sobre la alfombra b) sobre la carpeta de papeles", "a) sobre la alfombra", "Carpet es alfombra, aunque se parezca a carpeta."),
    ],
    [
        ("Completa con and o but: «I have a pen ___ a ruler.»", "and", "Suma dos objetos sin contraste."),
        ("Completa con because o but: «I wear a jacket ___ it is cold.»", "because", "El frío es la razón."),
        ("Completa con with o very: «I cut the paper ___ safe scissors.»", "with", "With señala el instrumento."),
    ],
    [
        ("«She was thirsty, so she drank a glass of water.» ¿Qué significa thirsty? a) con sed b) con sueño c) con frío", "a) con sed", "Beber agua soluciona la sed."),
        ("Entiendes exit como éxito en un letrero sobre una puerta. ¿Por qué revisar? a) un letrero en una puerta suele indicar la salida b) porque todas las palabras cortas son falsas", "a) un letrero en una puerta suele indicar la salida", "El contexto no calza con éxito."),
    ],
    [
        ("Une en una sola oración con but: «I like cats.» «I don't have one.»", "I like cats but I don't have one", "But une un gusto con un contraste."),
        ("«The bird builds a nest in the tree for its eggs.» ¿Qué es nest? Responde en español.", "nido", "Es lo que un ave construye para sus huevos."),
    ],
    [
        ("En un museo lees «Please don't touch» junto a una vasija. Touch se muestra con una mano tachada. a) No tocar b) No fotografiar c) No hablar", "a) No tocar", "El dibujo de la mano explica la palabra."),
    ],
    [
        ("¿Qué haces primero ante una palabra nueva? a) miro el contexto y el dibujo b) dejo de leer", "a) miro el contexto y el dibujo", "Las pistas permiten adivinar y seguir."),
        ("¿Qué significa with? a) con b) sin c) hacia", "a) con", "Indica compañía o instrumento."),
        ("¿Por qué conviene comprobar en el diccionario? a) porque la adivinanza puede fallar b) porque está prohibido adivinar", "a) porque la adivinanza puede fallar", "Algunas palabras parecidas engañan."),
    ],
    task(
        "Lee este texto y escribe: tres palabras que adivines y la pista que usaste, y una oración tuya con but o because. Texto: «Tomorrow is a special day. My family plants a small tree in the garden. We dig a hole with a spade. Then we water the tree because it is thirsty.» (Opciones para adivinar: plants, dig, hole, spade.)",
        "«spade: pala, porque se usa para hacer un hoyo. I like trees because they give shade.»",
        ["Tres significados razonables con su pista.", "Una oración correcta con but o because.", "Comprueba una palabra en un diccionario si puedes."],
        "La lista de palabras con pistas y la oración.",
        ["Adivinar sin decir la pista.", "Confundir because con but."],
        "Compara tu adivinanza con el diccionario y anota si cambió.",
    ),
    "Cuenta en el texto de la tarea cuántas veces aparecen the, a y because.",
    "Escribe tres cognados y úsalos en oraciones.",
)

lesson(
    4,
    "Papel, lápiz y una persona para practicar.",
    "Usaré expresiones comunes como Excuse me y How old...? junto con vocabulario del medioambiente y la tecnología.",
    ["Sé pedir permiso con May I.", "Conozco thank you y sorry."],
    [
        "Algunas expresiones se aprenden enteras. Excuse me (disculpe) sirve para llamar la atención o pasar entre personas, antes de molestar. I'm sorry se dice después de hacer algo mal. How old is he? pregunta la edad. What's your name? pregunta el nombre. Here you are se dice al entregar algo.",
        "Vocabulario del medioambiente: recycle (reciclar), rubbish (basura), bin (basurero), water (agua o regar), save (cuidar, ahorrar), tree. Expresiones: Save water. Don't drop rubbish (no botes basura). Pick it up (recógelo).",
        "Vocabulario de tecnología: computer, screen (pantalla), keyboard (teclado), mouse, tablet, message (mensaje), password (clave). Una regla de seguridad: Don't share your password. Para pedir ayuda: Excuse me, can you help me with the computer?",
    ],
    [("Excuse me", "disculpe (antes de molestar)"), ("recycle", "reciclar"), ("rubbish / bin", "basura / basurero"), ("save", "cuidar, ahorrar"), ("screen", "pantalla"), ("keyboard", "teclado"), ("password", "clave secreta"), ("share", "compartir")],
    [
        ("Excuse me o I'm sorry", "Quieres preguntar la hora a una señora que lee.", ["Todavía no hice nada malo.", "Voy a interrumpirla.", "Uso la expresión de antes de molestar."], "Excuse me"),
        ("Preguntar la edad de otro", "Quieres saber la edad de una niña (she).", ["La edad se pregunta con How old.", "Con she se usa is.", "Armo la pregunta."], "How old is she?"),
    ],
    [
        ("Decir I'm sorry para pedir permiso de pasar sin haber molestado.", "Para interrumpir antes se usa otra fórmula.", "Di Excuse me."),
        ("Preguntar How many years do you have?", "Es una traducción literal que no se usa en inglés.", "Di How old are you?"),
    ],
    [
        ("¿Qué significa rubbish? a) basura b) goma c) rubí", "a) basura", "Es lo que se bota."),
        ("¿Qué parte del computador sirve para escribir? a) keyboard b) screen c) message", "a) keyboard", "Keyboard es el teclado."),
        ("¿Qué dices al entregar un cuaderno? a) Here you are. b) Excuse me. c) How old?", "a) Here you are.", "Acompaña la entrega de algo."),
    ],
    [
        ("«Don't share your password.» ¿Qué recomienda? a) no compartir la clave b) cambiar de computador c) escribir la clave en la pared", "a) no compartir la clave", "Share es compartir."),
        ("«A: Excuse me, where is the bin? B: It is next to the door.» (next to = al lado de) ¿Qué busca A? a) el basurero b) la puerta c) un teclado", "a) el basurero", "Bin es basurero."),
        ("«Close the tap and save water.» (tap = llave de agua) ¿Qué significa save aquí? a) cuidar, no gastar b) guardar un archivo c) beber", "a) cuidar, no gastar", "Cerrar la llave evita malgastar."),
    ],
    [
        ("Completa: «___, can you tell me the time?» (banco: Excuse me, You're welcome, Here you are)", "Excuse me", "Llama la atención antes de preguntar."),
        ("Completa: «We ___ paper and cans.» (banco: recycle, screen, old)", "recycle", "Recycle es la acción sobre papel y latas."),
        ("Se te cae agua sobre el dibujo de un amigo. a) I'm sorry. b) Excuse me. c) How old are you?", "a) I'm sorry.", "Se pide perdón por el daño hecho."),
    ],
    [
        ("Un compañero botó un envoltorio. ¿Qué frase pide con respeto corregirlo? a) Excuse me, please pick it up. b) Drop more rubbish.", "a) Excuse me, please pick it up.", "Pide recogerlo de forma amable."),
        ("¿Qué grupo es solo de tecnología? a) screen, keyboard, tablet b) screen, tree, bin c) rubbish, mouse, water", "a) screen, keyboard, tablet", "Los tres son aparatos o sus partes."),
    ],
    [
        ("Ordena: is / old / How / your / dog / ?", "How old is your dog?", "How old va seguido de is y el sujeto."),
        ("Corrige la expresión equivocada: «Here you are, may I pass?» dicho entre dos personas que te tapan el paso. Escribe la expresión que reemplaza a Here you are.", "Excuse me", "Para abrirse paso se usa esa fórmula."),
    ],
    [
        ("El computador de la sala no enciende y la profesora conversa con otra persona. a) Excuse me, can you help me with the computer? b) I'm sorry, how old is the computer?", "a) Excuse me, can you help me with the computer?", "Interrumpe con respeto y pide ayuda."),
    ],
    [
        ("¿Qué expresión pregunta la edad? a) How old are you? b) How are you?", "a) How old are you?", "How are you pregunta cómo estás."),
        ("¿Qué es screen? a) pantalla b) teclado c) cable", "a) pantalla", "Es donde se ve la imagen."),
        ("¿Qué significa bin? a) basurero b) bolsillo", "a) basurero", "Allí se deja la basura."),
    ],
    task(
        "Crea un afiche con reglas en inglés para UNA opción: (A) cuidar el patio, (B) usar el computador de la sala. Escribe tres reglas cortas con dibujos y representa un diálogo de cuatro turnos que empiece con Excuse me.",
        "Opción A: «Use the bin. Save water. Don't drop rubbish. — Excuse me, is this the paper bin? — Yes, it is. — Thank you. — You're welcome.»",
        ["Tres reglas con vocabulario de la clase.", "Diálogo de cuatro turnos con Excuse me.", "Cada regla tiene un dibujo."],
        "El afiche y el diálogo.",
        ["Usar I'm sorry en vez de Excuse me.", "Escribir reglas sin verbo."],
        "Lee las reglas a alguien y comprueba que entienda mirando los dibujos.",
    ),
    "Practica seis expresiones en tarjetas: situación por un lado y frase por el otro.",
    "Agrega a tu afiche una pregunta con How many sobre objetos del lugar.",
)

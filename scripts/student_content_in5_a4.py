"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 04 (reaccionar a textos escuchados).

Las escuchas las lee un adulto. Las respuestas personales van en la actividad abierta; los ejercicios cerrados fijan
los datos de quien reacciona en el propio enunciado.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 04"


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


def L(text):
    return "Un adulto lee en voz alta (tapa el guion): " + text + " "


# ------------------------------------------------------------------ clase 1: preferencias
KITE = L("«Lalo has a red kite. On windy days, he runs in the field and the kite flies very high.» (kite = volantín, field = cancha o campo)")
ICE = L("«Our new ice cream shop has three flavours: lemon, chocolate and strawberry.» (flavours = sabores, strawberry = frutilla)")

lesson(
    OA, 1,
    "Los textos de los ejercicios (los lee un adulto), una hoja con una cara feliz, una neutra y una triste.",
    "Aprenderé a reaccionar a lo que escucho diciendo si me gusta, no me gusta o qué prefiero.",
    ["Entiendo textos orales sencillos sobre temas conocidos.", "Sé decir mi nombre y algunas comidas en inglés."],
    [
        "Reaccionar (react) es contar qué te produce un texto que escuchaste. No hay una sola reacción correcta, porque tus gustos son tuyos. Lo que sí debe cumplirse es que la reacción hable del texto y use bien las palabras.",
        "Para gustos usa I like (me gusta), I love (me encanta) e I don't like (no me gusta). Con acciones se puede agregar -ing: I like flying kites. Para comparar usa I prefer (prefiero): I prefer lemon to chocolate significa que prefieres limón antes que chocolate. Tu favorito se dice My favourite part is, «mi parte favorita es».",
        "Para opinar sobre el texto completo puedes decir It is fun (es entretenido), It is nice (es agradable), It is funny (es gracioso) o It is boring (es aburrido). Para decir que compartes un gusto, agrega too (también) al final: I like chess too. Antes de reaccionar, asegúrate de haber entendido: si el volantín es rojo, no digas que te gusta el volantín azul del cuento.",
    ],
    [("I like", "me gusta"), ("I love", "me encanta"), ("I don't like", "no me gusta"), ("I prefer", "prefiero"), ("favourite", "favorito"), ("fun", "entretenido"), ("boring", "aburrido")],
    [
        ("Reaccionar con gusto", KITE + "Sofía quiere decir que le gustó la parte en que el volantín vuela alto.", ["Elige la expresión My favourite part is.", "Nombra la parte tal como está en el texto."], "My favourite part is when the kite flies high"),
        ("Expresar preferencia", ICE + "Tomás elige frutilla antes que limón. ¿Cómo lo dice?", ["Usa I prefer.", "Pone primero lo que elige y después to."], "I prefer strawberry to lemon"),
    ],
    [
        ("Decir I like kite is red para opinar.", "Se juntan dos frases en una.", "Di primero I like the red kite o separa en dos frases."),
        ("Invertir el orden en I prefer.", "Se olvida que lo preferido va primero.", "Lo que eliges va antes de to."),
    ],
    [
        ("¿Qué expresión significa «me encanta»? a) I love b) I don't like c) I prefer not", "a) I love", "Love expresa un gusto muy fuerte."),
        ("Una carita triste. ¿Qué frase la acompaña? a) I love it b) I don't like it c) It is fun", "b) I don't like it", "Es la única reacción negativa."),
        (KITE + "¿De qué objeto puedes opinar según este texto? a) de una bicicleta b) de un robot c) de un volantín rojo", "c) de un volantín rojo", "El texto habla de ese objeto."),
    ],
    [
        ("¿Cómo se dice «prefiero el té a la leche»? a) I prefer milk to tea b) I prefer tea to milk c) I like tea milk", "b) I prefer tea to milk", "Lo preferido va antes de to."),
        (ICE + "Ana dice «My favourite flavour is lemon». ¿Qué informa? a) que no le gusta el limón b) que solo hay limón c) que el limón es el que más le gusta", "c) que el limón es el que más le gusta", "Favourite indica el elegido."),
        ("¿Qué significa «It is boring»? a) es aburrido b) es entretenido c) es sabroso", "a) es aburrido", "Boring es la opinión contraria a fun."),
    ],
    [
        (KITE + "Beto disfruta mucho esa actividad. Completa: «I ___ flying kites». a) don't like b) loves c) love", "c) love", "Love acompaña a la acción con -ing."),
        (ICE + "A Lía no le gusta el chocolate. ¿Qué dice? a) I don't like chocolate b) I like not chocolate c) I no like chocolate", "a) I don't like chocolate", "La negación correcta es don't antes de like."),
        ("Completa con el banco (is, are, am): «My favourite part ___ the end». a) are b) is c) am", "b) is", "My favourite part es una sola cosa."),
    ],
    [
        (KITE + "¿Cuál reacción NO habla de este texto? a) I like the blue whale b) I like windy days c) It is fun to run in the field", "a) I like the blue whale", "En el texto no hay ninguna ballena."),
        ("Dos niños reaccionan distinto al mismo cuento. ¿Qué es correcto? a) solo vale la primera opinión b) ambos pueden tener razón, son sus gustos c) uno debe cambiar de opinión", "b) ambos pueden tener razón, son sus gustos", "Las preferencias son personales."),
    ],
    [
        (L("«Rina sings in the shower every morning. Her dog howls with her!» (shower = ducha, howls = aúlla)") + "Quieres decir que te parece divertido. ¿Qué eliges? a) It is sad b) It is cold c) It is funny", "c) It is funny", "Funny significa gracioso."),
        (ICE + "Corrige: «I prefer chocolate than lemon». a) I prefer chocolate that lemon b) I prefer chocolate to lemon c) I prefers chocolate to lemon", "b) I prefer chocolate to lemon", "Con prefer se usa to para la segunda cosa."),
    ],
    [("Tu primo te cuenta por audio que juega ajedrez. A ti te gusta mucho. ¿Qué le respondes? a) I don't like rain b) My name is chess c) I like chess too", "c) I like chess too", "Too significa también y responde al tema.")],
    [
        ("¿Qué verbo significa «prefiero»? a) prefer b) present c) prepare", "a) prefer", "Se usa para comparar gustos."),
        ("¿Cuál es una opinión positiva? a) It is boring b) I don't like it c) It is nice", "c) It is nice", "Nice significa agradable."),
        ("Completa: «I don't ___ spiders». a) like b) likes c) liking", "a) like", "Después de don't va el verbo base."),
    ],
    task("Un adulto lee: «On Sunday, Pablo builds a big tower with blocks. His little sister knocks it down and they laugh.» (blocks = bloques, knocks it down = la bota). Reacciona: di o escribe dos frases (una con I like o I don't like y otra con My favourite part is o It is) y dibuja una cara que muestre tu opinión.",
         "I like the big tower. My favourite part is when they laugh. Dibujo de una cara feliz.",
         ["Las dos frases se refieren al texto.", "Usa correctamente una expresión de gusto.", "La cara coincide con lo dicho."],
         "Las dos frases y el dibujo.",
         ["Opinar de algo que no se contó.", "Escribir I no like."],
         "Valoren la claridad de la opinión, no si coincide con la de otro."),
    "Muestra pulgar arriba o abajo y di I like o I don't like ante tres cosas que te nombren.",
    "Compara dos comidas tuyas con I prefer y explícaselo a una persona de tu casa.",
)

# ------------------------------------------------------------------ clase 2: razones y acuerdo
PARK = L("«The park near my school is great. It has green grass and big trees. Children play there, and old people sit on the benches.» (grass = pasto, benches = bancas)")
TALK = L("«Emma: I like the story about the whale. Max: Me too, because the whale helps the boat. Emma: The storm is scary. Max: I agree.» (whale = ballena, storm = tormenta, scary = que da miedo)")

lesson(
    OA, 2,
    "Los textos de los ejercicios (los lee un adulto), una hoja y lápiz.",
    "Aprenderé a atrapar partes útiles de lo escuchado para dar mi opinión con una razón y para mostrar acuerdo o desacuerdo.",
    ["Puedo decir I like, I don't like e I prefer.", "Sé reconocer palabras clave en un texto oral."],
    [
        "Una opinión se entiende mejor si tiene una razón. Se une con because, que significa «porque»: I like the park because it has big trees. La razón conviene tomarla del texto que escuchaste: así muestras que lo comprendiste.",
        "Las razones usan grupos de palabras que puedes pescar mientras escuchas, como it has (tiene), there are (hay) o the whale helps (la ballena ayuda). Anota uno o dos y úsalos después de because. No cambies el sentido: si el texto dice big trees, no digas small trees.",
        "Cuando alguien opina, puedes responder. Me too significa «yo también», I agree es «estoy de acuerdo» e I don't agree, «no estoy de acuerdo». Con respeto, agrega tu propia razón. Estar en desacuerdo no es una pelea: es decir otra mirada con calma.",
    ],
    [("because", "porque"), ("Me too", "yo también"), ("I agree", "estoy de acuerdo"), ("I don't agree", "no estoy de acuerdo"), ("it has", "tiene"), ("scary", "que da miedo"), ("great", "genial")],
    [
        ("Dar una razón del texto", PARK + "Completa: I like this park because…", ["Busco un grupo útil: it has big trees.", "Lo pongo después de because."], "I like this park because it has big trees"),
        ("Responder a una opinión", TALK + "¿Cómo muestra Max que comparte el gusto?", ["Escucho su primera respuesta.", "Dice Me too y agrega una razón."], "Dice Me too y explica con because"),
    ],
    [
        ("Dar una opinión sin ninguna razón cuando se pide.", "Se cree que basta con decir I like it.", "Agrega because y un dato escuchado."),
        ("Usar why para decir porque.", "Se confunden la pregunta y la respuesta.", "Why pregunta por qué; because responde."),
    ],
    [
        ("¿Qué palabra introduce una razón? a) but b) because c) and then", "b) because", "Because significa porque."),
        (TALK + "¿Qué dice Max para estar de acuerdo con que la tormenta da miedo? a) I agree b) I don't agree c) See you", "a) I agree", "Es su última frase."),
        (PARK + "¿Qué grupo de palabras sirve como razón? a) my school b) it has green grass c) the park", "b) it has green grass", "Dice una cualidad que justifica el gusto."),
    ],
    [
        (TALK + "¿Por qué a Max le gusta el cuento? a) porque la tormenta es corta b) porque el barco es azul c) porque la ballena ayuda al barco", "c) porque la ballena ayuda al barco", "Lo dice después de because."),
        ("¿Qué significa «Me too»? a) yo tampoco puedo b) yo también c) para mí no", "b) yo también", "Se usa para sumarse a un gusto afirmativo."),
        ("¿Qué pregunta responde una frase con because? a) where b) who c) why", "c) why", "Why pregunta la causa."),
    ],
    [
        (PARK + "Completa: «The park is great because children can ___ there». a) play b) sleep c) swim", "a) play", "El texto dice Children play there."),
        ("Lees: «I like winter because I love snow». ¿Cuál es la razón? a) I like winter b) because I c) I love snow", "c) I love snow", "La razón está después de because."),
        ("Una compañera dice «Cats are better than dogs» y tú piensas distinto. ¿Qué respondes con respeto? a) I don't agree, because dogs play with me b) You are silly c) Me too", "a) I don't agree, because dogs play with me", "Muestra desacuerdo con una razón y sin ofender."),
    ],
    [
        (PARK + "¿Cuál razón NO sale del texto? a) because it has big trees b) because it has a swimming pool c) because there are benches", "b) because it has a swimming pool", "Nunca se menciona una piscina."),
        (TALK + "Si Emma dijera «I don't like storms», ¿qué razón del diálogo la apoya? a) the storm is scary b) the whale helps c) I like the story", "a) the storm is scary", "El miedo explica que no le gusten."),
    ],
    [
        ("Ordena para formar la frase: because / I like / is / it / fun. a) Because I like fun it is it b) I like it because it is fun c) I like because it fun is it", "b) I like it because it is fun", "Primero la opinión y luego because con la razón."),
        ("Corrige: «I am agree». a) I agrees b) I agree c) I am agreed", "b) I agree", "Agree es un verbo y no lleva am."),
    ],
    [(L("«Our class will plant flowers on Friday. Bring a small spade and old clothes.» (spade = pala, old clothes = ropa vieja)") + "Te entusiasma la idea. ¿Qué respuesta usa un dato del aviso? a) Great, because we will cook pizza b) Great, because it is Sunday c) Great, because we will plant flowers", "c) Great, because we will plant flowers", "La razón repite la actividad anunciada.")],
    [
        ("¿Cómo se dice «porque»? a) before b) because c) behind", "b) because", "Une la opinión con su causa."),
        ("¿Qué expresa «I don't agree»? a) despedida b) agradecimiento c) desacuerdo", "c) desacuerdo", "No comparte la opinión del otro."),
        ("Completa: «I like it ___ it is funny». a) because b) why c) than", "a) because", "Introduce la razón."),
    ],
    task("Un adulto lee: «My grandpa has a small garden. He grows tomatoes and mint. Every evening he waters the plants and sings.» (grows = cultiva, mint = menta). Di o escribe: una opinión con because usando un dato del texto y una respuesta a la frase «Gardens are boring».",
         "I like this garden because he grows tomatoes. I don't agree, because it is nice to water plants.",
         ["La razón usa un dato del texto.", "Responde con I agree o I don't agree.", "Mantiene un tono respetuoso."],
         "Las dos frases dichas o escritas.",
         ["Poner la razón sin because.", "Atribuir al abuelo cosas que no hace."],
         "Subrayen el dato del texto que se usó como razón."),
    "Un adulto opina sobre una fruta y tú respondes Me too o I don't agree.",
    "Da dos razones unidas con and sobre tu lugar favorito.",
)

# ------------------------------------------------------------------ clase 3: conexiones personales
GRAN = L("«Every Saturday, Julia helps her grandma make bread. The kitchen smells nice. Julia gets flour on her nose.» (smells = huele, flour = harina, nose = nariz)")
MOVE = L("«Omar has a new school. On the first day he feels nervous. A girl says: Sit with me! Now he has a friend.» (feels = se siente, nervous = nervioso)")

lesson(
    OA, 3,
    "Los textos de los ejercicios (los lee un adulto), una hoja doblada en dos: «el texto» y «mi vida».",
    "Aprenderé una estrategia para conectar lo que escucho con mis experiencias y decirlo en inglés.",
    ["Puedo opinar con because.", "Entiendo textos orales sobre la familia y la escuela."],
    [
        "Hacer una conexión (connection) es descubrir que algo del texto se parece, o no, a tu vida. Primero escoge un momento del texto; después busca en tu memoria algo relacionado; al final dilo con una frase modelo. En tu hoja anota el texto a la izquierda y tu vida a la derecha.",
        "Para parecidos usa It reminds me of (me recuerda a), I also (yo también) o In my house (en mi casa). Para diferencias usa but: Julia makes bread, but I make salad. Fíjate en que also va antes del verbo: I also help my grandma.",
        "El verbo cambia según quién hace la acción. Con he o she se agrega s: Julia helps. Con I no se agrega: I help. Si no tienes una experiencia parecida, está bien decir I don't do that o I would like to try, «me gustaría probar». Nunca estás obligado a contar algo privado.",
    ],
    [("connection", "conexión entre el texto y tu vida"), ("It reminds me of", "me recuerda a"), ("I also", "yo también (antes del verbo)"), ("but", "pero"), ("I would like to try", "me gustaría probar"), ("nervous", "nervioso")],
    [
        ("Encontrar un parecido", GRAN + "Rodrigo cocina con su tío. Conecta.", ["Elige el momento: Julia ayuda a hacer pan.", "Su experiencia: él también cocina.", "Usa I also."], "I also cook with my uncle"),
        ("Marcar una diferencia", MOVE + "Fran nunca cambió de escuela. ¿Cómo lo dice?", ["Compara su vida con la de Omar.", "Usa but para mostrar el contraste."], "Omar has a new school, but I don't"),
    ],
    [
        ("Contar una experiencia que no tiene relación con el texto.", "Se habla de lo primero que se recuerda.", "Señala qué parte del texto se parece a lo tuyo."),
        ("Decir I also helps.", "Se copia el verbo con s que se oyó en el texto.", "Con I usa el verbo sin s: I also help."),
    ],
    [
        ("¿Qué significa «It reminds me of my dog»? a) mi perro me llama b) recuerdo dar comida al perro c) me recuerda a mi perro", "c) me recuerda a mi perro", "Remind es hacer recordar."),
        (GRAN + "¿Qué experiencia se parece más? a) cocinar con un adulto b) viajar en avión c) arreglar una bicicleta", "a) cocinar con un adulto", "Julia prepara pan con su abuela."),
        (MOVE + "¿Qué sentimiento puedes conectar con tu vida? a) tener hambre de noche b) estar nervioso el primer día c) sentir frío en la nieve", "b) estar nervioso el primer día", "Omar se siente nervous."),
    ],
    [
        ("¿Qué palabra marca una diferencia? a) but b) also c) too", "a) but", "But opone dos ideas."),
        ("¿Dónde va «also» en «I help at home»? a) I help also at home b) I also help at home c) Also I at home help", "b) I also help at home", "Also va antes del verbo principal."),
        (GRAN + "Completa: «Julia ___ her grandma». a) help b) helping c) helps", "c) helps", "Con she, el verbo lleva s."),
    ],
    [
        (MOVE + "Pía tiene un amigo que conoció en el recreo. Completa: «It reminds me of my friend. We play together at ___». a) midnight b) break time c) bedtime", "b) break time", "Break time es el recreo."),
        ("Leo no sabe hacer pan, pero quiere aprender. ¿Qué dice? a) I also make bread every day b) I don't like grandmas c) I would like to try", "c) I would like to try", "Expresa deseo de probar sin inventar experiencia."),
        ("Corrige: «In my house, I helps my dad». a) In my house, I help my dad b) In my house, I helping my dad c) In my house, me helps my dad", "a) In my house, I help my dad", "El sujeto I no lleva s en el verbo."),
    ],
    [
        (GRAN + "¿Cuál NO es una conexión con este texto? a) My dad and I make soup b) My kitchen smells nice on Sundays c) My bike is blue", "c) My bike is blue", "Una bicicleta no se relaciona con cocinar."),
        (MOVE + "Una niña dice: «In my school, I invite new students to play». ¿Con qué personaje conecta? a) con la niña que lo invita a sentarse b) con Omar c) con ningún personaje", "a) con la niña que lo invita a sentarse", "Ambas acogen a quien llega."),
    ],
    [
        (L("«Teo loses his umbrella and walks home in the rain. His socks are wet.» (loses = pierde, wet = mojados)") + "A ti te pasó algo así. ¿Cuál frase une parecido y diferencia? a) I like umbrellas b) I also get wet in the rain, but I never lose my umbrella c) Teo is a boy", "b) I also get wet in the rain, but I never lose my umbrella", "Usa also para el parecido y but para la diferencia."),
        ("Completa con also o but: «Julia makes bread on Saturdays, ___ I make it on Sundays». a) but b) also c) because", "a) but", "Se contrastan dos días distintos."),
    ],
    [(L("«At the library, Ana reads stories to her little cousin.» (cousin = prima)") + "Tú lees cuentos a tu hermano. ¿Qué dices? a) It reminds me of playing football b) It reminds me of reading with my brother c) I don't read to anyone", "b) It reminds me of reading with my brother", "Conecta la lectura compartida con la tuya.")],
    [
        ("¿Qué frase sirve para conectar? a) How much is it b) Close the door c) It reminds me of", "c) It reminds me of", "Introduce un recuerdo relacionado."),
        ("Completa: «He plays, and I ___ play». a) but b) also c) than", "b) also", "Muestra que haces lo mismo."),
        ("¿Es obligatorio contar algo privado? a) sí, siempre b) sí, si es largo c) no, puedes elegir qué compartir", "c) no, puedes elegir qué compartir", "Tú decides qué experiencia contar."),
    ],
    task("Un adulto lee: «Carlos has a vegetable box on his balcony. He is very happy when the first radish grows.» (radish = rabanito, balcony = balcón). Dobla tu hoja: a un lado dibuja un momento del texto y al otro algo de tu vida (parecido o distinto). Escribe o di una frase con I also, but o It reminds me of.",
         "Dibujo de Carlos y su rabanito; al otro lado, mi planta en un vaso de plástico. It reminds me of my little plant.",
         ["El lado del texto muestra algo escuchado.", "El otro lado se relaciona con ese momento.", "La frase usa una expresión de conexión."],
         "La hoja de dos lados con la frase.",
         ["Dibujar algo sin relación.", "Usar I also con un verbo terminado en s."],
         "Pregunten con calma: ¿en qué se parecen los dos lados?"),
    "Elige un texto ya escuchado y di una diferencia con but.",
    "Cuenta una conexión con tres frases: parecido, diferencia y deseo.",
)

# ------------------------------------------------------------------ clase 4: componer la reacción (oral, escrita, dibujo)
FROG = L("«A little frog wants to see the moon. She jumps on a rock, then on a branch. At last she sees the moon in the pond.» (branch = rama, pond = laguna, at last = por fin)")
CARD = "Tarjeta de reacción de Dani: «I like the frog. My favourite part is the pond, because the moon is there. It reminds me of nights in the countryside.» (countryside = campo)"

lesson(
    OA, 4,
    "Los textos de los ejercicios (los lee un adulto), hojas, lápices de colores.",
    "Aprenderé a armar una reacción completa a un texto escuchado: hablada, escrita o dibujada, con apoyo de un modelo.",
    ["Puedo expresar gustos y dar razones.", "Sé conectar un texto con mi vida."],
    [
        "Una reacción completa junta lo aprendido en tres partes: lo que te gustó o no (I like), la parte favorita con su razón (My favourite part is… because) y una conexión (It reminds me of). Puedes presentarla en una tarjeta escrita, contarla en voz alta o dibujarla con un título.",
        "Si dibujas, elige un momento preciso del texto y agrega una frase corta que lo explique, por ejemplo The frog is on the rock. El dibujo debe mostrar datos escuchados: los personajes, el lugar y lo que pasa. Los colores pueden ser los que quieras si el texto no los dice.",
        "Si hablas, usa pausas y mira a quien te escucha; no importa tu acento, importa que se entienda. Puedes terminar preguntando What about you?, «¿y tú?», para que la otra persona reaccione. Así la reacción se convierte en una conversación.",
    ],
    [("card", "tarjeta"), ("moment", "momento"), ("What about you?", "¿y tú?"), ("pond", "laguna"), ("branch", "rama"), ("drawing", "dibujo")],
    [
        ("Revisar una tarjeta modelo", CARD + " ¿Cuáles son sus tres partes?", ["Primera frase: dice que le gusta la rana.", "Segunda: parte favorita con because.", "Tercera: conexión con It reminds me of."], "Gusto, parte favorita con razón y conexión"),
        ("Dibujar con datos", FROG + "¿Qué debe tener un dibujo del final?", ["Escucho At last she sees the moon in the pond.", "Dibujo la rana, la laguna y la luna reflejada."], "La rana mirando la luna en la laguna"),
    ],
    [
        ("Dibujar algo lindo que no está en el texto y presentarlo como reacción.", "Se dibuja lo que se sabe hacer.", "Comprueba que el dibujo muestre personajes y momento escuchados."),
        ("Terminar de hablar sin dejar responder.", "Se piensa que reaccionar es solo un monólogo.", "Agrega What about you? y escucha."),
    ],
    [
        (FROG + "¿Qué quiere ver la rana? a) la luna b) el sol c) un puente", "a) la luna", "Se dice wants to see the moon."),
        (CARD + " ¿Cuál es la parte favorita de Dani? a) la roca b) la rama c) la laguna", "c) la laguna", "Escribió My favourite part is the pond."),
        ("¿Qué pregunta invita a la otra persona a reaccionar? a) What about you b) Where is my bag c) How old is the moon", "a) What about you", "Significa ¿y tú?"),
    ],
    [
        (FROG + "¿Dónde salta primero? a) a una rama b) a una roca c) a una hoja", "b) a una roca", "El orden es rock y después branch."),
        (CARD + " ¿Qué frase es la conexión personal? a) It reminds me of nights in the countryside b) I like the frog c) because the moon is there", "a) It reminds me of nights in the countryside", "Relaciona el cuento con la vida de Dani."),
        ("¿Qué forma de reaccionar usa quien hace un dibujo con una frase? a) solo gesto b) ilustración con texto c) un mapa del tiempo", "b) ilustración con texto", "Combina imagen y palabras."),
    ],
    [
        (FROG + "Elige el título para un dibujo del momento sobre la rama. a) The frog is in a bed b) The bird is on the rock c) The frog is on the branch", "c) The frog is on the branch", "Coincide con un salto del cuento."),
        ("Completa la tarjeta: «My favourite part is the end, ___ the frog is happy». a) but b) because c) than", "b) because", "La segunda idea es la razón."),
        ("Ordena las partes de una reacción como en el modelo: 1 conexión, 2 gusto, 3 parte favorita. a) 1, 2, 3 b) 3, 1, 2 c) 2, 3, 1", "c) 2, 3, 1", "El modelo va de gusto a parte favorita y conexión."),
    ],
    [
        (CARD + " ¿Qué demuestra que Dani entendió el cuento? a) escribe con letra grande b) dice que le gusta el campo c) menciona la rana, la laguna y la luna", "c) menciona la rana, la laguna y la luna", "Son datos tomados del texto escuchado."),
        (FROG + "Un dibujo muestra a la rana nadando en el mar con un tiburón. ¿Por qué no sirve como reacción al cuento? a) porque cambia el lugar y agrega un personaje b) porque usa color azul c) porque no tiene marco", "a) porque cambia el lugar y agrega un personaje", "El cuento ocurre junto a una laguna, sin tiburón."),
    ],
    [
        ("Corrige la tarjeta: «I likes the frog». a) I liking the frog b) Me likes the frog c) I like the frog", "c) I like the frog", "Con I el verbo va sin s."),
        ("Alguien pregunta «What about you?» después de decir que le gustó el final. ¿Qué respuesta continúa la conversación? a) I prefer the first jump, because it is funny b) My name is Pat c) It is Tuesday", "a) I prefer the first jump, because it is funny", "Responde con una preferencia y su razón."),
    ],
    [(CARD + " Vas a leer tu propia tarjeta al curso. ¿Qué haces para que se entienda? a) leer muy rápido sin pausas b) hablar despacio y mirar a quienes escuchan c) tapar la boca con la hoja", "b) hablar despacio y mirar a quienes escuchan", "Las pausas y la mirada ayudan a comunicar.")],
    [
        ("¿Cuántas partes tiene la reacción completa del modelo? a) tres b) una c) siete", "a) tres", "Gusto, parte favorita y conexión."),
        ("¿Qué debe respetar un dibujo de reacción? a) un solo color b) los datos escuchados c) el tamaño de la letra", "b) los datos escuchados", "Así muestra comprensión."),
        ("¿Qué significa «At last»? a) al principio b) nunca c) por fin", "c) por fin", "Introduce el final esperado."),
    ],
    task("Un adulto lee dos veces: «A boy and his dog go to the hill. They fly a paper plane. The dog catches it and runs away!» (hill = cerro, paper plane = avión de papel, catches = atrapa). Elige un formato (hablar, escribir o dibujar con una frase) y arma tu reacción: gusto, parte favorita con because y una conexión. Cierra con What about you?",
         "I like the story. My favourite part is the end, because the dog runs with the plane. It reminds me of my neighbour's dog. What about you?",
         ["Incluye las tres partes.", "Usa datos del cuento.", "El formato elegido se entiende e invita a responder."],
         "La tarjeta, la grabación casera o el dibujo con su frase.",
         ["Contar de nuevo todo el cuento sin opinar.", "Olvidar la razón de la parte favorita."],
         "Marquen con un color cada una de las tres partes."),
    "Practica tu reacción dos veces frente a una persona de tu casa.",
    "Escucha su respuesta y contesta con Me too o I don't agree.",
)

"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 09 (estrategias antes, durante y después de leer).

Los elementos visuales se describen por escrito («Dibujo: …»). Textos originales con pista en español, en formato impreso y de pantalla.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 09"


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


# ------------------------------------------------------------------ clase 1: prelectura
BEES = "Portada: título «Busy Bees». Dibujo: tres abejas sobre flores amarillas y un frasco de miel."
BEES_T = "Texto: «Bees visit many flowers. They collect nectar. In the hive, they make honey.» (nectar = néctar, hive = colmena, honey = miel)"
VOLC = "Portada: título «A Day in the Snow». Dibujo: dos niños con gorros y guantes junto a un mono de nieve."
SHIP = "Portada: título «The Space Trip». Dibujo: un cohete, la Luna y una astronauta que saluda."

lesson(
    1,
    "Las portadas descritas y el texto escrito en los ejercicios; hoja y lápiz.",
    "Aprenderé a predecir de qué tratará un texto antes de leerlo, usando el título, el dibujo y lo que ya sé.",
    ["Conozco palabras de animales, clima y naturaleza.", "Sé hallar el tema de un texto."],
    [
        "Antes de leer (pre-reading) puedes preparar la mente. Mira el título y el dibujo y pregúntate: ¿de qué tratará? Esa idea es una predicción (prediction). No es adivinar al azar: se apoya en lo que ves y en lo que ya sabes, tu conocimiento previo (prior knowledge).",
        "Para decirla usa I think it is about… (creo que trata de…) o Maybe… (quizás…). Puedes agregar palabras que esperas encontrar: si ves abejas, quizás aparezcan flower, honey o bee.",
        "Una predicción puede cambiar. Después de leer, compárala con el texto: Yes, I was right (tenía razón) o No, I was wrong (me equivoqué). Equivocarse no es un problema; lo útil es leer con una pregunta en la cabeza. En pantalla se hace igual: mira el título y las imágenes antes de bajar.",
    ],
    [("prediction", "predicción"), ("I think it is about", "creo que trata de"), ("Maybe", "quizás"), ("cover", "portada"), ("before", "antes"), ("bee", "abeja"), ("snow", "nieve")],
    [
        ("Predecir con portada", BEES + " Haz una predicción.", ["Leo el título: Busy Bees.", "Veo abejas, flores y miel.", "Sé que las abejas visitan flores."], "I think it is about bees and honey."),
        ("Comprobar la predicción", BEES_T + " Mi predicción fue: trata de abejas y miel.", ["Leo el texto.", "Encuentro Bees y make honey."], "Yes, I was right."),
    ],
    [
        ("Predecir algo sin relación con el título ni el dibujo.", "Una predicción necesita pistas.", "Di qué viste que te hace pensar eso."),
        ("Creer que la predicción ya es lo que dice el texto.", "Solo es una idea que hay que comprobar.", "Lee y compárala."),
    ],
    [
        (BEES + " ¿De qué tratará probablemente? a) de autos b) de peces c) de abejas", "c) de abejas", "El título y el dibujo lo muestran."),
        (VOLC + " ¿Qué palabra esperas encontrar? a) snow b) beach c) rocket", "a) snow", "El título y el mono de nieve lo anuncian."),
        ("¿Qué se mira antes de leer? a) la última palabra b) el título y el dibujo c) el número de letras", "b) el título y el dibujo", "Dan las primeras pistas."),
    ],
    [
        (SHIP + " ¿Cuál es la mejor predicción? a) I think it is about cooking. b) I think it is about a trip to space. c) I think it is about a farm.", "b) I think it is about a trip to space.", "Hay cohete, Luna y astronauta."),
        (VOLC + " ¿Qué conocimiento previo ayuda? a) en la playa hay arena y se usa traje de baño b) las abejas hacen miel c) en la nieve hace frío y se usa abrigo", "c) en la nieve hace frío y se usa abrigo", "Se relaciona con el dibujo."),
        ("¿Qué expresión muestra que no estás seguro? a) Maybe b) The end c) Thank you", "a) Maybe", "Maybe significa quizás."),
    ],
    [
        (SHIP + " Completa: «I think it is ___ a trip to the Moon.»", "about", "La expresión es it is about."),
        (BEES_T + " Mi predicción incluía la palabra hive. ¿Aparece en el texto? Responde Yes o No.", "Yes", "La última frase dice In the hive."),
        (VOLC + " Escribe en inglés la prenda de las manos, usando gloves o shoes.", "gloves", "Los guantes van en las manos."),
    ],
    [
        ("Una niña ve el título «Busy Bees» y predice que hablará de un tren. ¿Qué le falta? a) leer más rápido b) saber la fecha en que se imprimió el libro c) usar las pistas de la portada", "c) usar las pistas de la portada", "Título y dibujo apuntan a abejas."),
        (SHIP + " Al leer descubres que es un sueño: la niña nunca salió de su cama. ¿Qué haces con tu predicción? a) la ajustas con lo leído b) borras el texto c) la mantienes sin cambios", "a) la ajustas con lo leído", "La predicción se compara y se corrige."),
    ],
    [
        ("Pantalla: título «Make a Paper Frog», botón «Steps» y foto de papel verde doblado. ¿Qué predices? a) la vida de las ranas en el río b) instrucciones para hacer una rana de papel c) una canción para cantar junto a un estanque", "b) instrucciones para hacer una rana de papel", "Make, paper y Steps anuncian pasos."),
        (BEES + " " + BEES_T + " Además de Bees, escribe en inglés otras dos palabras del texto que el dibujo ya dejaba esperar.", "flowers y honey", "El dibujo mostraba flores y miel."),
    ],
    [("En la biblioteca buscas un libro sobre el invierno sin abrirlo. ¿Cuál portada eliges? a) Busy Bees b) A Day in the Snow c) The Space Trip", "b) A Day in the Snow", "La nieve y los gorros indican invierno.")],
    [
        ("¿Qué es una prediction? a) un resumen final b) un título c) una idea anticipada con pistas", "c) una idea anticipada con pistas", "Se hace antes de leer."),
        ("¿Qué significa cover? a) portada b) final c) pregunta", "a) portada", "Es la cara del libro."),
        ("¿Cuándo se comprueba la predicción? a) nunca b) antes de ver el título c) al leer y después", "c) al leer y después", "El texto la confirma o la cambia."),
    ],
    task("Elige una portada (nieve o espacio). Escribe una predicción con I think o Maybe, anota tres palabras en inglés que esperas encontrar y en español qué pistas usaste.",
         "I think it is about two children playing in the snow. Words: snow, cold, hat. Pistas: título y gorros.",
         ["La predicción usa título o dibujo.", "Las tres palabras se relacionan con ella.", "Nombra las pistas."],
         "La predicción, las palabras y las pistas.",
         ["Predecir sin mirar la portada.", "Anotar palabras de otro tema."],
         "Explica tu predicción a alguien y escucha la suya."),
    "Predice a partir de la portada de las abejas diciendo cada pista en voz alta.",
    "Dibuja una portada con título en inglés y pide a alguien que prediga.",
)

# ------------------------------------------------------------------ clase 2: títulos, subtítulos e imágenes
FOX = "Página: título «The Desert Fox». Subtítulo 1 «Home»: «This fox lives in a dry place. It sleeps in a den.» Subtítulo 2 «Food»: «It eats insects, small animals and fruit.» Subtítulo 3 «Body»: «Its big ears help it stay cool.» Dibujo: un zorro de orejas grandes. (desert = desierto, den = madriguera, ears = orejas, cool = fresco)"
WEB = "Pantalla: título «School Garden». Botones: «Plants», «Tools», «Calendar». Bajo «Tools»: «We use a watering can and a small shovel.» Bajo «Calendar»: «We water on Mondays and Fridays.» (tools = herramientas, watering can = regadera, shovel = pala)"

lesson(
    2,
    "La página y la pantalla escritas en los ejercicios; hoja y lápiz.",
    "Aprenderé a usar títulos, subtítulos, botones y dibujos como organizadores para ubicar información mientras leo.",
    ["Sé hacer predicciones.", "Sé buscar un dato."],
    [
        "Mientras lees (while reading), los organizadores te ahorran trabajo. El título (title) dice el tema de todo el texto. Un subtítulo (subtitle) dice el tema de una parte. Así no tienes que leer todo para hallar un dato: vas a la parte correcta.",
        "Los dibujos e imágenes (pictures) ayudan a entender palabras. Si lees big ears y ves un zorro con orejas enormes, ya sabes qué son las ears. En una pantalla, los botones o pestañas hacen de subtítulos: al tocar Tools aparece lo de las herramientas.",
        "Estrategia: lee la pregunta, piensa bajo qué subtítulo estaría la respuesta, ve allí y comprueba con el dibujo. Si no está, vuelve a mirar los demás subtítulos. Elige por el significado, no por la posición en la hoja.",
    ],
    [("title", "título"), ("subtitle", "subtítulo"), ("picture", "dibujo o imagen"), ("button", "botón"), ("food", "comida"), ("home", "hogar"), ("body", "cuerpo")],
    [
        ("Elegir el subtítulo", FOX + " ¿Dónde buscas qué come el zorro?", ["La pregunta es sobre comida.", "Comida en inglés es Food."], "Bajo el subtítulo Food"),
        ("Usar la imagen", FOX + " No sé qué significa ears.", ["Leo big ears.", "El dibujo muestra un zorro de orejas grandes."], "Ears son las orejas"),
    ],
    [
        ("Leer toda la página para buscar un solo dato.", "Se pierde tiempo y se confunde la información.", "Mira primero los subtítulos."),
        ("Ignorar el dibujo.", "El dibujo puede explicar una palabra difícil.", "Relaciona cada dibujo con las palabras cercanas."),
    ],
    [
        (FOX + " ¿Cuál es el tema de toda la página? a) el zorro del desierto b) un huerto c) las orejas de un conejo", "a) el zorro del desierto", "Lo dice el título."),
        (FOX + " ¿Bajo qué subtítulo se dice dónde vive? a) Food b) Home c) Body", "b) Home", "Home trata del hogar."),
        (WEB + " ¿Cuántos botones hay? a) uno b) tres c) cinco", "b) tres", "Plants, Tools y Calendar."),
    ],
    [
        (WEB + " Quieres saber qué días se riega. ¿Qué botón tocas? a) Tools b) Plants c) Calendar", "c) Calendar", "Los días van en el calendario."),
        (FOX + " ¿Qué ayudan a hacer sus orejas grandes? a) mantenerse fresco b) cavar la madriguera c) comer fruta", "a) mantenerse fresco", "Help it stay cool."),
        (WEB + " ¿Qué herramienta sirve para regar? a) the shovel b) the calendar c) the watering can", "c) the watering can", "Su nombre tiene water, agua."),
    ],
    [
        (FOX + " Escribe en inglés el subtítulo donde se habla de las orejas.", "Body", "Las orejas son parte del cuerpo."),
        (FOX + " Completa: «It sleeps in a ___.»", "den", "La parte Home lo dice."),
        (WEB + " Escribe en inglés los dos días de riego.", "Mondays y Fridays", "Están bajo Calendar."),
    ],
    [
        (FOX + " Quieres agregar la frase «It drinks very little water.» ¿Bajo qué subtítulo calza mejor? a) Food b) Home c) el título", "a) Food", "Habla de lo que consume el zorro."),
        (WEB + " ¿Por qué los botones ayudan al lector? a) cambian el idioma del texto b) permiten ir directo a la parte que necesita c) borran la información que el lector no quiere ver", "b) permiten ir directo a la parte que necesita", "Funcionan como subtítulos."),
    ],
    [
        ("Un texto tiene el título «My Town» y los subtítulos «Parks», «Shops» y «Schools». Escribe en inglés bajo cuál buscarías una panadería. (bakery = panadería)", "Shops", "Una panadería es una tienda."),
        ("Lee: «Penguins swim very well.» con un dibujo de un ave negra y blanca nadando. ¿Qué significa swim? a) volar b) nadar c) dormir", "b) nadar", "La imagen muestra al ave en el agua."),
    ],
    [("Tu curso quiere plantar y necesita saber qué llevar para trabajar la tierra. En la pantalla School Garden, ¿qué botón revisa? a) Calendar b) ninguno c) Tools", "c) Tools", "Allí aparecen la regadera y la pala.")],
    [
        ("¿Qué dice un subtítulo? a) el tema de una parte b) el precio c) el final del cuento", "a) el tema de una parte", "Organiza el texto por partes."),
        ("¿Qué hace de subtítulo en una pantalla? a) la batería b) el brillo c) los botones", "c) los botones", "Separan la información."),
        ("¿Para qué sirve una imagen? a) solo para adornar b) para apoyar el significado", "b) para apoyar el significado", "Muestra lo que dicen las palabras."),
    ],
    task("Organiza estas frases bajo dos subtítulos en inglés y ponles un título: «Cats have soft fur.» «Cats like to sleep.» «Cats have long tails.» «Cats like to play.» (fur = pelaje) Agrega un dibujo.",
         "Title: Cats. Body: soft fur, long tails. Actions: sleep, play.",
         ["El título abarca todas las frases.", "Cada subtítulo agrupa dos frases afines.", "El dibujo apoya al menos una palabra."],
         "La página armada con título, subtítulos y dibujo.",
         ["Mezclar cuerpo y acciones.", "Usar un subtítulo para una sola idea sin relación."],
         "Pide a alguien que busque un dato usando tus subtítulos."),
    "Tapa los textos y di qué esperas bajo cada subtítulo del zorro.",
    "Dibuja una pantalla con tres botones sobre un tema que te guste.",
)

# ------------------------------------------------------------------ clase 3: organizar en diagramas
FROG = "Texto: «A frog lays eggs in the water. Tadpoles come out of the eggs. Then the tadpoles grow legs. Finally, they become young frogs.» (lays eggs = pone huevos, tadpoles = renacuajos, legs = patas)"
TWO = "Texto: «Ducks and fish both live in the pond. Ducks have wings and can walk. Fish have fins and cannot walk.» (pond = laguna, wings = alas, fins = aletas)"
FAV = "Texto: «Our class has three corners. In the art corner, there are paints and brushes. In the book corner, there are comics and stories. In the game corner, there are puzzles and cards.» (corner = rincón, brushes = pinceles)"

lesson(
    3,
    "Los textos escritos en los ejercicios; hoja y lápiz para dibujar diagramas.",
    "Aprenderé a organizar lo leído en un diagrama: de secuencia, de comparación o de grupos.",
    ["Sé ordenar hechos.", "Sé usar subtítulos."],
    [
        "Después de leer (after reading), un diagrama (diagram o chart) muestra la información de un vistazo. Elegir bien el diagrama depende de cómo está organizado el texto.",
        "Si el texto cuenta pasos o cambios en orden, usa una cadena con flechas (sequence chart): eggs → tadpoles. Si compara dos cosas, usa dos círculos que se cruzan: en el centro va lo que tienen las dos (both = ambos) y a los lados lo propio de cada una. Si separa en grupos, usa una tabla o un mapa con ramas.",
        "En el diagrama no se copian oraciones enteras: bastan palabras clave. Después, mirando solo el diagrama, intenta contar el texto. Si no puedes, relee y completa lo que falta.",
    ],
    [("diagram", "diagrama"), ("sequence chart", "cadena de pasos"), ("both", "ambos"), ("group", "grupo"), ("arrow", "flecha"), ("tadpole", "renacuajo"), ("pond", "laguna")],
    [
        ("Cadena de cambios", FROG + " Haz la cadena con palabras clave.", ["Identifico el orden: eggs, tadpoles, legs, young frogs.", "Uno con flechas."], "eggs → tadpoles → legs → young frogs"),
        ("Dos círculos", TWO + " ¿Qué va en el centro?", ["El centro es lo común.", "Busco both: viven en la laguna."], "live in the pond"),
    ],
    [
        ("Copiar el texto completo dentro del diagrama.", "Deja de verse la organización.", "Usa solo palabras clave."),
        ("Poner wings en el centro de los círculos.", "Los peces del texto no tienen alas.", "En el centro va solo lo que comparten."),
    ],
    [
        (FROG + " ¿Qué va primero en la cadena? a) eggs b) legs c) young frogs", "a) eggs", "La rana pone huevos al comienzo."),
        (TWO + " ¿Qué tienen los peces? a) wings b) fins c) legs", "b) fins", "Fish have fins."),
        (FAV + " ¿Cuántos grupos tiene el texto? a) dos b) tres c) cuatro", "b) tres", "Hay tres rincones."),
    ],
    [
        (FROG + " ¿Qué diagrama calza mejor? a) dos círculos b) un menú de precios c) una cadena con flechas", "c) una cadena con flechas", "El texto muestra cambios en orden."),
        (TWO + " ¿Qué diagrama calza mejor? a) dos círculos que se cruzan b) una cadena de pasos c) un calendario", "a) dos círculos que se cruzan", "Compara dos animales."),
        (FAV + " ¿En qué grupo van puzzles? a) art corner b) book corner c) game corner", "c) game corner", "Lo dice la última frase."),
    ],
    [
        (FROG + " Completa la cadena: eggs → ___ → legs → young frogs.", "tadpoles", "Salen de los huevos."),
        (TWO + " Escribe en inglés qué va solo en el círculo de los patos: dos cosas.", "wings y can walk", "Los peces no tienen ninguna de las dos."),
        (FAV + " Completa la rama «art corner» con las dos cosas en inglés.", "paints y brushes", "El texto las nombra juntas."),
    ],
    [
        (FROG + " Un compañero puso legs antes de tadpoles. ¿Por qué está mal? a) porque primero son renacuajos y luego les crecen patas b) porque las ranas no tienen patas c) porque en una cadena las patas no se pueden escribir nunca", "a) porque primero son renacuajos y luego les crecen patas", "El texto usa Then para las patas."),
        (TWO + " ¿Qué dato NO sirve en este diagrama? a) Ducks have wings. b) The sky is blue. c) Fish have fins.", "b) The sky is blue.", "No está en el texto ni compara los animales."),
    ],
    [
        ("Lee: «To plant a bean, put soil in a cup. Next, push the seed in. Then add water.» (bean = poroto, soil = tierra). Escribe las tres palabras clave en orden: water, soil, seed.", "soil, seed, water", "Es el orden de los pasos."),
        (FAV + " ¿Dónde pondrías «a chess set» (juego de ajedrez)? Escribe el nombre del rincón en inglés.", "game corner", "El ajedrez es un juego."),
    ],
    [("Debes explicar a tu familia las diferencias entre dos mascotas imaginarias. ¿Qué diagrama dibujas? a) una cadena de pasos b) dos círculos que se cruzan c) un horario", "b) dos círculos que se cruzan", "Permite mostrar lo común y lo distinto.")],
    [
        ("¿Qué significa both? a) ninguno b) primero c) ambos", "c) ambos", "Va en el centro del diagrama."),
        ("¿Qué muestran las flechas? a) el orden b) los precios c) los colores", "a) el orden", "Conducen de un paso al otro."),
        ("¿Qué se escribe en un diagrama? a) todas las oraciones b) palabras clave", "b) palabras clave", "Así se ve la organización."),
    ],
    task("Elige uno de los tres textos (rana, patos y peces, rincones) y haz su diagrama con palabras clave en inglés. Luego tapa el texto y explícalo mirando el diagrama.",
         "Rincones: Class → art (paints, brushes), books (comics, stories), games (puzzles, cards).",
         ["El tipo de diagrama calza con el texto.", "La información es correcta.", "Puede explicar el texto con el diagrama."],
         "El diagrama y la explicación oral.",
         ["Usar flechas donde no hay orden.", "Copiar oraciones completas."],
         "Compara el diagrama con el texto y agrega lo que falte."),
    "Di en voz alta la cadena de la rana señalando cada flecha.",
    "Haz un diagrama de dos círculos con dos objetos de tu casa y cuatro palabras en inglés.",
)

# ------------------------------------------------------------------ clase 4: releer e interactuar
TRAIN = "Texto: «The little train leaves the station at nine. It goes through a tunnel and over a bridge. It stops at Apple Village for ten minutes. Then it goes back.» (station = estación, tunnel = túnel, bridge = puente, village = pueblo)"
SHELL = "Texto: «Paz collects shells. She has twelve white shells and three pink ones. She keeps them in a blue box under her bed. She never takes shells with animals inside.» (collects = colecciona, keeps = guarda, never = nunca)"

lesson(
    4,
    "Los textos escritos en los ejercicios; una hoja para taparlos y lápiz.",
    "Aprenderé a releer con un propósito para confirmar o corregir respuestas, trabajando con otra persona o conmigo mismo.",
    ["Sé organizar información en diagramas.", "Sé predecir antes de leer."],
    [
        "Releer (reread) no es repetir sin pensar: es volver al texto a buscar algo preciso. Primera lectura: idea general. Segunda lectura: datos que faltan o dudas. Tercera, si hace falta: comprobar la respuesta.",
        "Puedes practicar en parejas. Una persona tapa el texto y pregunta; la otra responde y, si duda, dice Let me read it again (déjame leerlo otra vez). Después muestran la línea: Here it is (aquí está). Para acordar dicen Yes, that's right o No, look.",
        "Fíjate en palabras pequeñas que cambian el sentido: never (nunca), under (debajo de), then (luego), back (de regreso). Son las que más conviene releer, porque es fácil saltarlas la primera vez.",
    ],
    [("reread", "releer"), ("Let me read it again", "déjame leerlo otra vez"), ("Here it is", "aquí está"), ("That's right", "así es"), ("never", "nunca"), ("under", "debajo de"), ("back", "de regreso")],
    [
        ("Releer para corregir", SHELL + " Respondí que la caja está sobre la cama. Reviso.", ["Busco box en el texto.", "Leo under her bed."], "Está debajo de la cama (under)"),
        ("Responder con la línea", TRAIN + " Mi compañero pregunta cuánto se detiene.", ["Busco stops.", "Muestro la línea con for ten minutes."], "Ten minutes. Here it is."),
    ],
    [
        ("Contestar de memoria sin revisar cuando hay duda.", "La memoria mezcla datos.", "Di Let me read it again y busca la línea."),
        ("Saltarse never al releer.", "La frase pasa a significar lo contrario.", "Subraya las palabras pequeñas importantes."),
    ],
    [
        (TRAIN + " ¿A qué hora sale el tren? a) at ten b) at twelve c) at nine", "c) at nine", "Leaves the station at nine."),
        (SHELL + " ¿De qué color es la caja? a) blue b) pink c) white", "a) blue", "She keeps them in a blue box."),
        ("¿Qué significa reread? a) predecir b) releer c) dibujar", "b) releer", "Es volver a leer."),
    ],
    [
        (TRAIN + " ¿Qué hace el tren después de detenerse? a) entra a un museo b) vuelve c) se queda para siempre", "b) vuelve", "Then it goes back."),
        (SHELL + " ¿Qué conchas no recoge Paz? a) las blancas b) las rosadas c) las que tienen un animal dentro", "c) las que tienen un animal dentro", "Dice never takes shells with animals inside."),
        ("Dudas de un dato y quieres revisar. ¿Qué dices? a) Let me read it again. b) You're welcome. c) Come with me.", "a) Let me read it again.", "Pide tiempo para releer."),
    ],
    [
        (SHELL + " ¿Cuántas conchas tiene Paz en total? Escribe el número.", "15", "Son doce blancas y tres rosadas."),
        (TRAIN + " Completa: «It goes through a tunnel and over a ___.»", "bridge", "Releer la segunda frase lo confirma."),
        ("Completa el acuerdo con right o box: «Yes, that's ___.»", "right", "That's right confirma la respuesta."),
    ],
    [
        (TRAIN + " Ana dice «The train stops for nine minutes.» ¿Qué confundió? a) el túnel con el puente b) el nombre del pueblo con el nombre de la estación c) la hora de salida con el tiempo de parada", "c) la hora de salida con el tiempo de parada", "Nueve es la hora; la parada dura diez."),
        (SHELL + " ¿Qué palabra conviene releer para saber dónde está la caja? a) under b) twelve c) Paz", "a) under", "Indica la posición."),
    ],
    [
        (SHELL + " Corrige la frase: «She has three white shells.»", "She has twelve white shells", "Las tres son las rosadas."),
        (TRAIN + " Ordena y escribe las letras: (A) It stops at Apple Village. (B) It goes through a tunnel. (C) It leaves the station.", "C, B, A", "Es el orden del recorrido."),
    ],
    [("Lees en una pantalla: «The museum is closed on Mondays.» (closed = cerrado). Tu familia quiere ir un lunes. Antes de decidir, ¿qué conviene? a) ir igual el lunes sin volver a mirar la pantalla b) releer la frase y proponer otro día c) leer solo la palabra museum", "b) releer la frase y proponer otro día", "El museo está cerrado ese día.")],
    [
        ("¿Para qué se hace la segunda lectura? a) para buscar datos o resolver dudas b) para cambiar el texto", "a) para buscar datos o resolver dudas", "Tiene un propósito preciso."),
        ("¿Qué dices al mostrar la línea? a) I'm late. b) Here it is. c) Good night.", "b) Here it is.", "Señala la evidencia."),
        ("¿Qué significa never? a) siempre b) a veces c) nunca", "c) nunca", "Niega que ocurra."),
    ],
    task("Con otra persona (o solo, tapando el texto), haz tres preguntas sobre el texto del tren o de las conchas. Responde de memoria, relee y marca si estabas en lo correcto usando That's right o No, look.",
         "How long does the train stop? — Ten minutes. Let me read it again. Yes, that's right.",
         ["Las preguntas se responden con el texto.", "Relee para comprobar.", "Usa al menos dos expresiones de la clase."],
         "Las preguntas, las respuestas y las marcas de revisión.",
         ["Preguntar algo que no está en el texto.", "No volver al texto."],
         "Anota qué dato olvidaste en la primera lectura."),
    "Lee el texto dos veces y la segunda vez busca solo los números.",
    "Dibuja el recorrido del tren sin mirar y después relee para corregirlo.",
)

# ------------------------------------------------------------------ clase 5: las tres fases de forma independiente
TURTLE = "Portada: título «Sea Turtles». Dibujo: una tortuga nadando y una playa con huellas. Subtítulo «Nest»: «A mother turtle digs a nest in the sand. She lays many eggs and covers them.» Subtítulo «Babies»: «The baby turtles come out and walk to the sea.» Subtítulo «Help»: «Do not leave litter on the beach.» (digs = cava, nest = nido, covers = cubre, litter = basura)"

lesson(
    5,
    "El texto de las tortugas escrito en los ejercicios; hoja y lápiz.",
    "Aprenderé a usar solo las estrategias antes, durante y después de leer y a decir cuál me ayudó.",
    ["Sé predecir, usar subtítulos, hacer diagramas y releer."],
    [
        "Un buen lector tiene un plan en tres momentos. Antes: mira el título y el dibujo, recuerda lo que sabe y hace una predicción.",
        "Durante: usa el título, los subtítulos y las imágenes para ubicar la información y entender palabras nuevas. No se detiene en cada una; sigue y vuelve si hace falta.",
        "Después: ordena las ideas en un diagrama, relee los datos dudosos y compara con su predicción. Al final se pregunta qué estrategia le sirvió más (Which strategy helped me?). La respuesta puede cambiar de un texto a otro, y sirve tanto para un libro como para una pantalla.",
    ],
    [("strategy", "estrategia"), ("before", "antes"), ("while", "mientras"), ("after", "después"), ("nest", "nido"), ("turtle", "tortuga"), ("helped", "ayudó")],
    [
        ("Antes de leer", TURTLE + " Mira solo el título y el dibujo y predice.", ["Leo Sea Turtles.", "Veo una tortuga y una playa con huellas."], "I think it is about turtles in the sea and on the beach."),
        ("Después de leer", TURTLE + " Haz una cadena de lo que pasa con los huevos.", ["Busco los subtítulos Nest y Babies.", "Ordeno las acciones."], "nest → eggs → babies → sea"),
    ],
    [
        ("Saltarse la predicción y empezar a traducir.", "Se lee sin una pregunta que guíe.", "Dedica un minuto a la portada."),
        ("Terminar la lectura sin revisar nada.", "No sabes si entendiste.", "Haz un diagrama corto y relee las dudas."),
    ],
    [
        (TURTLE + " ¿Qué se hace antes de leer? a) mirar título y dibujo y predecir b) hacer el diagrama final c) corregir respuestas", "a) mirar título y dibujo y predecir", "Son las pistas iniciales."),
        (TURTLE + " ¿Dónde cava el nido la tortuga? a) in a tree b) under the water c) in the sand", "c) in the sand", "Está bajo el subtítulo Nest."),
        (TURTLE + " ¿Hacia dónde caminan las crías? a) to the sea b) to the forest c) to a house", "a) to the sea", "Walk to the sea."),
    ],
    [
        (TURTLE + " ¿Bajo qué subtítulo está cómo ayudar? a) Nest b) Help c) Babies", "b) Help", "Help significa ayudar."),
        (TURTLE + " ¿Qué consejo da el texto? a) llevarse los huevos b) no dejar basura en la playa c) hacer ruido de noche", "b) no dejar basura en la playa", "Do not leave litter."),
        ("¿Cuál es una estrategia de después de leer? a) mirar la portada b) predecir por el título c) organizar en un diagrama", "c) organizar en un diagrama", "Ordena lo ya leído."),
    ],
    [
        (TURTLE + " Completa la cadena: nest → ___ → babies → sea.", "eggs", "La madre pone huevos en el nido."),
        (TURTLE + " Escribe en inglés qué hace la madre con los huevos después de ponerlos.", "covers them", "La segunda frase de Nest lo dice."),
        (TURTLE + " El dibujo ayuda a entender una palabra del título. Escribe en inglés el animal.", "turtle", "El dibujo muestra una tortuga."),
    ],
    [
        (TURTLE + " Predijiste «turtles eat pizza» y el texto no lo dice. ¿Qué haces? a) cambias la predicción con lo que sí leíste b) la anotas como un dato seguro en tu diagrama c) dejas de leer", "a) cambias la predicción con lo que sí leíste", "La predicción se ajusta al texto."),
        (TURTLE + " ¿Por qué el subtítulo ayuda a responder rápido dónde están los huevos? a) porque está escrito en español b) porque repite exactamente el título de la portada c) porque Nest reúne la información del nido", "c) porque Nest reúne la información del nido", "Cada subtítulo agrupa un tema."),
    ],
    [
        ("Ordena las tres estrategias y escribe las letras: (A) make a diagram, (B) make a prediction, (C) read the subtitles.", "B, C, A", "Antes se predice, durante se usan subtítulos y después se organiza."),
        (TURTLE + " Corrige: «The father turtle digs the nest.»", "The mother turtle digs the nest", "El texto habla de la madre."),
    ],
    [("En una visita a la playa ves un envoltorio en la arena. Según el texto, ¿qué ayuda a las tortugas? a) botarlo en un basurero con ayuda de una persona adulta b) enterrarlo bien hondo en la arena para que nadie lo vea más c) dejarlo donde está", "a) botarlo en un basurero con ayuda de una persona adulta", "El texto pide no dejar basura en la playa.")],
    [
        ("¿Qué significa strategy? a) tortuga b) estrategia c) nido", "b) estrategia", "Es un plan para comprender."),
        ("¿Cuándo usas los subtítulos? a) mientras lees b) solo al terminar el año", "a) mientras lees", "Guían la búsqueda."),
        ("¿Qué palabra significa después? a) before b) after c) while", "b) after", "Es el momento posterior."),
    ],
    task("Aplica el plan al texto de las tortugas: escribe tu predicción, un diagrama de palabras clave, un dato que releíste y en español qué estrategia te ayudó más y por qué.",
         "Prediction: turtles in the sea. Diagram: nest → eggs → babies → sea. Reread: covers. Me ayudaron los subtítulos porque encontré todo rápido.",
         ["Hay una evidencia de cada momento.", "El diagrama es correcto.", "Explica qué estrategia le ayudó."],
         "La hoja con las tres fases y la reflexión.",
         ["Omitir un momento.", "Escribir datos que el texto no da."],
         "Compara tu predicción con el diagrama final."),
    "Repasa las tres preguntas guía: ¿qué veo?, ¿dónde está?, ¿cómo lo ordeno?",
    "Repite el plan con el texto del zorro del desierto de la clase 2.",
)

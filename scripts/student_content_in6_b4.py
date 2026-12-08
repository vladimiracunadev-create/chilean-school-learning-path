"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 09 (estrategias de prelectura, lectura y poslectura, impreso y digital)."""
from __future__ import annotations

from student_content_in6_b import A, C, L, task

OA = "IN06 OA 09"
MAT = "Los textos y las páginas descritas en este cuaderno, lápiz y una hoja. No se necesita conexión."

# ------------------------------------------------------------------ clase 1
PRE1 = "Portada: título «The Night Animals» (animales nocturnos). [Dibujo: una luna, un búho en una rama y un zorro.] (night = noche, owl = búho, fox = zorro)"
PRE2 = "Pantalla de una página web: título «Make Your Own Paper Boat». [Imagen: una hoja doblada y un barquito flotando en una fuente.] Botón: «See the steps». (paper = papel, boat = barco, steps = pasos)"
PRE3 = "Afiche: título «Save Water at School». [Dibujo: una llave que gotea y una mano que la cierra.] (save = ahorrar, tap = llave de agua)"

L(OA, 1, MAT,
  "Aprenderé a predecir de qué tratará un texto antes de leerlo, usando lo que ya sé, las imágenes y el contexto. Sirve para leer con una pregunta en la cabeza.",
  ["Conozco nombres de animales y objetos escolares."],
  ["La prelectura (pre-reading) es lo que haces antes de leer. Mira el título, la imagen y el formato (portada, página web, afiche). Pregúntate: What do I know about this? (¿qué sé de esto?).",
   "Una predicción es una suposición con pistas. Se dice: I think the text is about... o Maybe it will explain... (tal vez explicará). No es adivinar al azar: se apoya en algo que se ve.",
   "Después de leer, comprueba: si el texto dice algo distinto, cambias tu predicción. En una pantalla las pistas pueden incluir botones, menús o enlaces; en papel, la portada y las páginas. En ambos formatos el título y la imagen son las primeras pistas."],
  [("pre-reading", "prelectura"), ("predict", "predecir"), ("title", "título"), ("picture", "imagen"), ("maybe", "tal vez"), ("button", "botón")],
  [("Predecir con título e imagen", PRE1 + " Haz una predicción.", ["El título dice night animals.", "La imagen muestra luna, búho y zorro."], "I think the text is about animals that are awake at night"),
   ("Usar lo que ya sé", PRE3 + " ¿Qué sabes que ayude?", ["Sé que una llave mal cerrada pierde agua.", "El título habla de ahorrar agua."], "El texto probablemente dará consejos para no perder agua en el colegio")],
  [("Predecir algo sin ninguna pista.", "Una suposición al azar no ayuda a leer.", "Señala la palabra o imagen que apoya tu idea."),
   ("Negarse a cambiar la predicción.", "Predecir sirve para comprobar, no para acertar siempre.", "Ajusta la idea cuando el texto muestre otra cosa.")],
  [C(PRE1 + " ¿Qué muestra la imagen?", "Se describen la luna, un búho y un zorro.", "luna, búho y zorro", "sol, vaca y caballo", "mar, barco y pez"),
   C(PRE2 + " ¿Qué formato tiene el texto?", "Es una página en pantalla con un botón.", "una página web", "una carta a mano", "una portada de cuaderno"),
   C(PRE3 + " ¿Cuál es el título en inglés?", "Es el que está antes de la descripción del dibujo.", "Save Water at School", "Make Your Own Paper Boat", "The Night Animals")],
  [C(PRE1 + " ¿Qué predicción tiene mejor apoyo?", "Coincide con el título y la imagen.", "It is about animals that are active at night", "It is about cooking dinner", "It is about a football match played on a Saturday"),
   C(PRE2 + " ¿Qué encontrarás probablemente al tocar See the steps?", "El botón anuncia los pasos.", "las instrucciones del barquito", "una lista de animales", "el precio de un barco real"),
   C(PRE3 + " ¿Para quiénes parece hecho el afiche?", "El título menciona at School.", "para la comunidad del colegio", "para los pescadores", "para turistas de montaña")],
  [A("Completa la frase de predicción: I ___ the text is about owls. (usa think o am)", "think", "La predicción se anuncia con I think."),
   C("Título «My First Camping Trip» e imagen de una carpa y una mochila. (camping = campamento). ¿Qué palabra esperas leer?", "tent es carpa y calza con acampar.", "tent", "elevator", "office"),
   C(PRE2 + " ¿Qué conocimiento previo te ayuda más?", "Saber doblar papel se relaciona con el texto.", "haber doblado hojas antes", "saber el nombre de un cantante", "conocer los días de la semana")],
  [C("Predijiste que el libro del búho era un cuento, pero trae datos de dónde viven los zorros. ¿Qué haces?", "La predicción se corrige con la evidencia.", "cambio mi predicción a un texto informativo", "ignoro los datos", "dejo de leer porque no acerté la primera vez"),
   C(PRE3 + " ¿Cuál pista hace pensar en consejos y no en un cuento?", "El verbo Save pide actuar.", "el verbo Save en el título", "que es de color", "que tiene un título")],
  [A(PRE1 + " Ordena las palabras para formar una pregunta que guíe tu lectura: night / are / animals / Which / at / awake / ? (awake = despiertos)", "Which animals are awake at night?", "Una pregunta previa guía la lectura."),
   C("Una pantalla muestra el título «Healthy Snacks», fotos de frutas y un menú con «Recipes». (healthy = sano, snacks = colaciones). ¿Qué predices?", "Título, fotos y menú apuntan a comida sana.", "ideas y recetas de colaciones sanas", "una historia de piratas", "reglas para jugar un juego de mesa")],
  [C("Debes buscar cómo ahorrar luz y ves tres títulos. ¿Cuál abrirías?", "El título anuncia consejos sobre energía.", "Easy Ways to Save Energy", "The Life of Penguins", "My Summer Photos")],
  [A("¿Cuándo se hace la prelectura?", "Antes de leer", "Prepara la comprensión."),
   A("Nombra dos pistas para predecir.", "El título y la imagen", "Aparecen antes del texto."),
   A("¿Qué haces si el texto contradice tu predicción?", "La cambio", "La evidencia manda.")],
  task("Mira esta portada descrita: título «The Lost Kitten»; [dibujo: un gatito bajo la lluvia junto a un paraguas]. (kitten = gatito). Escribe en inglés una predicción, una cosa que ya sabes sobre gatos y una pregunta.", "I think the story is about a kitten that gets lost. Cats don't like rain. Where is the kitten's home?", ["predicción con pista", "un conocimiento previo", "una pregunta"], ["tres oraciones", "explicación oral de las pistas usadas"], ["predecir sin pistas", "no escribir la pregunta"], "Señala con el dedo en la descripción qué pista apoyó cada idea."),
  "Observa los tres títulos y di en español qué esperas de cada uno.",
  "Inventa una portada descrita y pide a alguien que prediga el tema.")

# ------------------------------------------------------------------ clase 2
PAGE = "Página: Título «Volcanoes». Subtítulo 1 «What is a volcano?»: «A volcano is an opening in the Earth. Hot melted rock can come out.» Subtítulo 2 «Volcanoes in Chile»: «Chile has many volcanoes. Villarrica is one of them.» [Imagen con rótulo: «crater», la boca en la cima]. Nota al margen: «lava = melted rock outside». (opening = abertura, melted = derretida, rock = roca)"
APP = "Pantalla: Título «Bird Watching». Pestañas: «Food», «Nests», «Songs». Pestaña abierta «Nests»: «Many birds build nests with small branches. Some use mud.» [Imagen: nido con tres huevos]. (nests = nidos, branches = ramas, mud = barro)"

L(OA, 2, MAT,
  "Aprenderé a usar títulos, subtítulos, imágenes, rótulos y notas para encontrar información mientras leo. Sirve para no leer todo cuando buscas una sola cosa.",
  ["Sé predecir antes de leer."],
  ["Durante la lectura (while reading), los organizadores del texto funcionan como señales. El título (title) dice el tema general. El subtítulo (subtitle) dice de qué trata cada parte.",
   "Las imágenes pueden llevar rótulos (labels) que nombran sus partes. Las notas (notes) al margen explican palabras o recuerdan algo. En una pantalla, las pestañas (tabs) o el menú cumplen un papel parecido al de los subtítulos.",
   "Cuando tengas una pregunta, mira primero qué subtítulo o pestaña le corresponde y lee solo esa parte. Puedes anotar al lado una palabra clave en español o en inglés: esa nota te ayudará a volver después."],
  [("subtitle", "subtítulo"), ("label", "rótulo de una imagen"), ("note", "nota"), ("tab", "pestaña en una pantalla"), ("section", "parte o sección"), ("crater", "cráter")],
  [("Usar el subtítulo", PAGE + " ¿Dónde buscas un nombre de volcán chileno?", ["La pregunta habla de Chile.", "El subtítulo 2 es Volcanoes in Chile."], "En el subtítulo Volcanoes in Chile: Villarrica"),
   ("Usar el rótulo", PAGE + " ¿Qué indica el rótulo crater?", ["Miro la imagen.", "El rótulo nombra la boca en la cima."], "La abertura de la parte alta del volcán")],
  [("Leer toda la página para un dato que está en una sola sección.", "Se pierde tiempo y atención.", "Elige primero el subtítulo adecuado."),
   ("Saltarse las notas al margen.", "Suelen explicar palabras difíciles.", "Léelas cuando aparezca una palabra nueva.")],
  [C(PAGE + " ¿Cuál es el título?", "Es la palabra que encabeza toda la página.", "Volcanoes", "Villarrica", "crater"),
   C(APP + " ¿Cuántas pestañas hay?", "Food, Nests y Songs son tres.", "tres", "dos", "cuatro"),
   C(PAGE + " ¿Qué explica la nota al margen?", "Define lava como roca derretida afuera.", "qué es la lava", "cuánto mide un volcán", "dónde queda Santiago")],
  [C(APP + " Quieres saber cómo cantan. ¿Qué pestaña abres?", "Songs significa cantos.", "Songs", "Food", "Nests"),
   C(PAGE + " ¿Para qué sirven los dos subtítulos?", "Dividen la información en partes.", "para separar temas dentro de la página", "para adornar la página con letras grandes", "para decir el autor"),
   C(APP + " Según la pestaña abierta, ¿qué usan algunas aves además de ramas?", "El texto dice Some use mud.", "barro", "plástico", "arena de mar")],
  [A(APP + " ¿Cuántos huevos muestra la imagen del nido?", "Tres", "La descripción dice tres huevos."),
   A(PAGE + " Copia el subtítulo donde se define qué es un volcán.", "What is a volcano?", "Es una pregunta que anuncia la definición."),
   C("Página con subtítulos «Breakfast», «Lunch» y «Dinner». Buscas ideas para la mañana. ¿Cuál lees?", "Breakfast es el desayuno.", "Breakfast", "Lunch", "Dinner")],
  [C(PAGE + " ¿Qué dato NO está en la página?", "No se menciona la altura de ningún volcán.", "la altura del Villarrica", "que Chile tiene muchos volcanes", "que puede salir roca derretida"),
   C("¿En qué se parecen una pestaña y un subtítulo?", "Ambos anuncian el tema de una parte.", "anuncian qué hay en una parte", "tienen sonido", "cambian el idioma")],
  [C(PAGE + " ¿Qué nota al margen resume mejor la sección Volcanoes in Chile?", "La sección dice que Chile tiene muchos volcanes.", "Chile: muchos volcanes", "Chile: un solo volcán", "lava: roca fría"),
   C(APP + " Tu tarea es sobre qué comen las aves. La pestaña abierta es Nests. ¿Qué haces?", "La información está en la pestaña de comida.", "cambio a la pestaña Food", "leo otra vez Nests", "cierro la aplicación")],
  [C("En un folleto del zoológico ves el título «Zoo Guide», el subtítulo «Feeding times» y la nota «Lions: 3 p.m.». (feeding times = horas de comida). ¿Qué puedes saber?", "La nota entrega la hora de los leones.", "a qué hora comen los leones", "cuánto cuesta la entrada", "cómo se llama el guardia")],
  [A("¿Qué indica un subtítulo?", "El tema de una parte", "Organiza el texto."),
   A("¿Qué es un label?", "Un rótulo que nombra algo en una imagen", "Une la palabra con lo dibujado."),
   A("¿Qué haces primero para buscar un dato?", "Mirar títulos, subtítulos o pestañas", "Indican dónde buscar.")],
  task("Organiza este texto desordenado poniéndole un título y dos subtítulos en inglés: «Dogs need water and food every day. Dogs also need walks and games.» (walks = paseos). Banco: Taking Care of Dogs, Food and Water, Exercise, My Pencil.", "Title: Taking Care of Dogs. Subtitle 1: Food and Water. Subtitle 2: Exercise.", ["el título abarca las dos ideas", "cada subtítulo calza con su oración", "descarta lo que no sirve"], ["texto con organizadores", "una nota al margen"], ["usar My Pencil", "cambiar el orden de los subtítulos"], "Tapa el texto y comprueba si con los subtítulos se sabe de qué trata cada parte."),
  "Señala en las dos fuentes cada organizador y di su nombre en inglés.",
  "Diseña una pantalla con tres pestañas sobre tu animal favorito.")

# ------------------------------------------------------------------ clase 3
FROGS = "«Frogs and toads are amphibians. Frogs usually have smooth, wet skin and long legs for jumping. Toads usually have dry, bumpy skin and shorter legs. Both lay eggs and eat insects.» (frog = rana, toad = sapo, smooth = lisa, bumpy = con bultos, both = ambos, lay eggs = ponen huevos)"
BREAD = "«To make toast, first you cut two slices of bread. Next, you put them in the toaster. Then you wait. Finally, you add jam.» (toast = pan tostado, jam = mermelada)"

L(OA, 3, MAT,
  "Aprenderé a organizar en un diagrama lo que leí: comparar con dos círculos (Venn), ordenar con flechas y agrupar en un mapa. Sirve para recordar y repasar sin releer todo.",
  ["Sé usar subtítulos y notas."],
  ["Después de leer (after reading), un diagrama ordena la información. El diagrama de Venn tiene dos círculos que se cruzan: en el centro va lo común (both) y en los lados lo propio de cada uno.",
   "Una secuencia con flechas (flow chart) muestra pasos en orden: first, next, then, finally. Un mapa de ideas (mind map) pone el tema al centro y los detalles alrededor.",
   "Para elegir el diagrama mira la forma del texto: si compara dos cosas, usa Venn; si cuenta pasos, usa flechas; si describe un solo tema con varias características, usa un mapa. Escribe en el diagrama solo palabras clave, no oraciones completas."],
  [("Venn diagram", "diagrama de Venn"), ("both", "ambos"), ("flow chart", "diagrama de flechas"), ("mind map", "mapa de ideas"), ("only", "solo"), ("organize", "organizar")],
  [("Llenar un Venn", FROGS + " ¿Dónde se anota eat insects?", ["Busco la palabra Both.", "Comen insectos los dos."], "En el centro, porque es común a ranas y sapos"),
   ("Hacer una secuencia", BREAD + " Escribe los pasos con flechas.", ["Marco first, next, then, finally.", "Anoto una palabra por paso."], "cut → toaster → wait → jam")],
  [("Escribir oraciones completas en cada casilla.", "El diagrama pierde claridad.", "Anota solo palabras clave."),
   ("Poner en el centro del Venn algo que solo tiene uno.", "El centro es para lo común.", "Comprueba que ambos lo tengan.")],
  [C(FROGS + " ¿Quién tiene la piel con bultos?", "El texto dice que los sapos tienen bumpy skin.", "toads", "frogs", "insects"),
   C(FROGS + " ¿Qué va en el centro del Venn?", "Both lay eggs: es común a los dos.", "lay eggs", "long legs", "dry skin"),
   C(BREAD + " ¿Cuál es el último paso?", "Finally introduce la mermelada.", "add jam", "cut the bread", "wait")],
  [C(FROGS + " ¿Qué diagrama conviene para este texto?", "El texto compara dos animales.", "Venn diagram", "flow chart", "a price list"),
   C(BREAD + " ¿Qué diagrama conviene para este texto?", "Presenta pasos en orden.", "flow chart", "Venn diagram", "a world map"),
   C(FROGS + " ¿Qué va solo en el lado de las ranas?", "Las piernas largas se atribuyen a las ranas.", "long legs", "eat insects", "dry skin")],
  [A(BREAD + " Completa la secuencia: cut → ___ → wait → jam.", "toaster (poner en el tostador)", "El segundo paso es ponerlos en el tostador."),
   A("Texto: «My school has a library, a garden and a gym.» En un mapa de ideas, ¿qué palabra va al centro?", "school", "Las demás son partes del colegio."),
   A(FROGS + " Escribe dos palabras clave para el lado de los sapos.", "Dos cualesquiera de estas: dry, bumpy, shorter legs", "Son rasgos que el texto atribuye a los sapos.")],
  [C(FROGS + " Vale anota «amphibians» solo en el lado de las ranas. ¿Por qué está mal?", "El texto dice que ambos son anfibios.", "ambos son anfibios", "las ranas no son anfibios", "los sapos son insectos"),
   C("Quieres recordar las partes de una planta: raíz, tallo, hojas. ¿Cuál diagrama sirve más?", "Un tema con varias partes se organiza alrededor.", "mind map", "flow chart", "Venn diagram")],
  [A("Ordena para un diagrama de flechas: (1) bloom, (2) seed, (3) small plant. (bloom = florecer, seed = semilla). Escribe los números.", "2, 3, 1", "La semilla crece como planta pequeña y luego florece."),
   C(FROGS + " ¿Qué oración se puede escribir mirando el centro del Venn?", "Usa información común a los dos.", "Both frogs and toads eat insects", "Only toads lay eggs", "Both have long legs")],
  [C("Debes explicar a tu curso en qué se diferencian el bus y la bicicleta y en qué se parecen. ¿Qué organizador usas?", "Hay dos elementos que comparar.", "un diagrama de Venn", "una lista de precios", "una secuencia de pasos")],
  [A("¿Qué va en el centro de un Venn?", "Lo que ambos tienen en común", "Es la zona donde se cruzan."),
   A("¿Qué diagrama muestra pasos?", "El de flechas (flow chart)", "Las flechas indican orden."),
   A("¿Se escriben oraciones largas en un diagrama?", "No, palabras clave", "Así se lee de un vistazo.")],
  task("Dibuja un Venn sobre dos medios de transporte usando el texto: «A train and a boat carry people. A train runs on rails. A boat floats on water.» (rails = rieles, floats = flota). Escribe una palabra clave en cada zona.", "Train: rails. Boat: water. Both: carry people.", ["los dos círculos están rotulados", "el centro tiene lo común", "usa palabras clave"], ["diagrama dibujado", "una oración con Both"], ["poner rails en el centro", "copiar oraciones completas"], "Lee tu diagrama sin el texto y reconstruye una oración de cada zona."),
  "Rehaz el Venn de ranas y sapos sin mirar y compáralo con el texto.",
  "Convierte en flechas la rutina de tu mañana en cuatro palabras en inglés.")

# ------------------------------------------------------------------ clase 4
LIGHT = "«The first lighthouses used fire to guide ships. Today most lighthouses use electric lamps. Many are automatic, so nobody has to live there.» (lighthouses = faros, guide = guiar, automatic = automáticos, nobody = nadie)"
WEB = "Pantalla: título «City Bikes». Texto: «You can rent a bike for one hour for free. After that, each hour costs $500. Helmets are not included. Updated: March.» (rent = arrendar, free = gratis, helmets = cascos, included = incluidos, updated = actualizado)"

L(OA, 4, MAT,
  "Aprenderé a releer con un propósito para comprobar respuestas y corregir errores, en papel y en pantalla. Sirve para no fiarme solo de la primera impresión.",
  ["Sé organizar información en diagramas."],
  ["Releer (reread) no es leer todo igual otra vez. Primero formula lo que quieres comprobar: un número, una palabra como most o not, o quién hizo algo.",
   "Hay palabras pequeñas que cambian el sentido: most (la mayoría) no es all (todos); not niega; after that indica lo que pasa después. Vuelve a ellas con atención.",
   "Comprueba con una evidencia: copia la parte del texto que apoya tu respuesta. En digital, además, puedes mirar la fecha de actualización y el título de la página para saber si la información corresponde a lo que buscas. En papel, usa tu dedo o un marcador para señalar la línea."],
  [("reread", "releer"), ("check", "comprobar"), ("most", "la mayoría"), ("all", "todos"), ("not", "no"), ("evidence", "evidencia, prueba")],
  [("Releer una palabra pequeña", LIGHT + " ¿Es correcto «All lighthouses use electric lamps»?", ["Releo la segunda oración.", "Dice most, no all."], "No: el texto dice la mayoría"),
   ("Citar la evidencia", WEB + " ¿Están incluidos los cascos?", ["Busco helmets.", "Leo not included."], "No; la evidencia es Helmets are not included")],
  [("Leer most como si fuera all.", "most deja excepciones.", "Subraya most, all, some y not."),
   ("Responder de memoria sin volver al texto.", "La memoria puede cambiar los números.", "Vuelve a la línea y cópiala.")],
  [C(LIGHT + " ¿Qué usaban los primeros faros?", "La primera oración dice used fire.", "fire", "electric lamps", "mirrors only"),
   C(WEB + " ¿Cuánto cuesta la primera hora?", "El texto dice for free.", "nada, es gratis", "$500", "$1.000"),
   C(WEB + " ¿Qué indica Updated: March?", "Muestra cuándo se actualizó la información.", "el mes en que se actualizó", "el mes en que se arrienda gratis", "el nombre del ciclista")],
  [C(LIGHT + " ¿Por qué nadie tiene que vivir en muchos faros?", "Many are automatic explica la causa.", "porque son automáticos", "porque usan fuego", "porque no hay barcos"),
   C(WEB + " Para comprobar el precio de la segunda hora, ¿qué frase relees?", "After that se refiere a lo que sigue a la primera hora.", "After that, each hour costs $500", "Helmets are not included", "Updated: March"),
   C(LIGHT + " ¿Qué evidencia muestra que no todos usan lámparas eléctricas?", "La palabra most deja fuera algunos.", "la palabra most", "la palabra fire", "la palabra ships")],
  [A(WEB + " Arriendas una bicicleta tres horas. ¿Cuántos pesos pagas?", "$1.000", "La primera es gratis y las otras dos cuestan 500 cada una."),
   A(LIGHT + " Corrige con una palabra del texto: «Many lighthouses are old, so nobody has to live there.»", "automatic (en lugar de old)", "La razón del texto es que son automáticos."),
   C(WEB + " Un amigo lleva su propio casco. ¿Es necesario según el texto?", "La página dice que no vienen incluidos, así que llevarlo ayuda.", "le sirve, porque no vienen incluidos", "no sirve, la página regala uno", "está prohibido llevar un casco propio")],
  [C("¿Qué relectura es más útil para responder «How much does it cost?»?", "Va directo a precios y horas.", "buscar los números y palabras de precio", "volver a leer solo el título", "contar las letras"),
   C(LIGHT + " «The first lighthouses used electric lamps.» ¿Qué muestra la relectura?", "El texto atribuye las lámparas eléctricas a hoy.", "es falso: usaban fuego", "es verdadero", "el texto no habla de eso")],
  [A(WEB + " Copia la evidencia de que los cascos no vienen con el arriendo.", "Helmets are not included.", "Es la oración que niega su inclusión."),
   C(WEB + " Hoy es noviembre y la página dice Updated: March. ¿Qué es prudente hacer?", "El precio podría haber cambiado desde marzo.", "confirmar si el precio sigue igual", "suponer que ahora todo es gratis", "borrar la página")],
  [C("Un afiche dice «Most classes start at nine». Tu amiga afirma que todas empiezan a las nueve. ¿Qué le dices?", "Most significa la mayoría, no todas.", "que es solo la mayoría", "que tiene razón", "que ninguna empieza a las nueve")],
  [A("¿Qué significa reread?", "Releer", "Es volver al texto."),
   A("¿Es lo mismo most que all?", "No", "Most deja excepciones."),
   A("¿Qué es una evidencia en lectura?", "La parte del texto que apoya la respuesta", "Permite comprobar la respuesta.")],
  task("Lee: «Some museums are free on Sundays. This one is free only on the first Sunday of the month.» Escribe dos afirmaciones en inglés, una verdadera y una falsa, y copia la evidencia que las comprueba.", "True: This museum is free on the first Sunday. False: All museums are free on Sundays. Evidence: Some museums are free; free only on the first Sunday.", ["una afirmación verdadera y una falsa", "evidencia copiada", "atiende some y only"], ["dos afirmaciones", "evidencia subrayada"], ["leer some como all", "no copiar evidencia"], "Pide a alguien que decida cuál es falsa y muéstrale la evidencia."),
  "Vuelve a los textos y encierra not, most, only y after that.",
  "Escribe una trampa con most o all y explícala.")

# ------------------------------------------------------------------ clase 5
MODEL = "«My Favorite Place. My favorite place is the park near my house. It has tall trees and a small fountain. I go there on Sundays. I like it because it is quiet.» (near = cerca de, fountain = fuente)"

L(OA, 5, MAT,
  "Aprenderé a usar un texto leído como modelo para escribir uno propio, cambiando solo las partes que corresponden. Sirve para escribir en inglés con una estructura segura.",
  ["Sé releer y organizar información."],
  ["Un texto modelo (model text) muestra cómo organizar. Primero mira su estructura: título, presentación del tema, descripción, un hábito y una razón con because.",
   "Después separa lo fijo de lo que se cambia. Fijo: My favorite... is..., It has..., I go there..., I like it because... Cambiable: el lugar, las características, el día y la razón.",
   "Cuando escribas, revisa mayúsculas al inicio y en los días (Sunday), el punto final y que it vaya con has y no con have. No copies las ideas del modelo: usa las tuyas o las de un banco. Al final relee y compara con el modelo."],
  [("model text", "texto modelo"), ("structure", "estructura, cómo se organiza"), ("favorite", "favorito"), ("It has", "tiene (para una cosa o lugar)"), ("quiet", "tranquilo"), ("draft", "borrador")],
  [("Identificar la estructura", MODEL + " ¿Qué hace la última oración?", ["Empieza con I like it because.", "Entrega el motivo del gusto."], "Da la razón por la que le gusta el lugar"),
   ("Cambiar las partes variables", "Modelo: «My favorite place is the park.» Cambia el lugar por la biblioteca (library).", ["La parte fija es My favorite place is the...", "Solo reemplazo park."], "My favorite place is the library.")],
  [("Copiar el modelo sin cambiar nada.", "El texto no dice nada de ti.", "Reemplaza lugar, detalles, día y razón."),
   ("Escribir It have.", "Con it se usa has.", "Escribe It has.")],
  [C(MODEL + " ¿Cuál es el título del modelo?", "Es la primera línea del texto.", "My Favorite Place", "Sundays", "Quiet Trees"),
   C(MODEL + " ¿Qué tiene el lugar?", "Se nombran árboles altos y una fuente.", "árboles y una fuente", "una piscina y juegos", "una feria y puestos"),
   C(MODEL + " ¿Qué día va?", "La oración dice on Sundays.", "los domingos", "los lunes", "los viernes")],
  [C(MODEL + " ¿Qué parte es fija y sirve para otro texto?", "Es el comienzo de la razón, útil con cualquier tema.", "I like it because", "tall trees", "the park"),
   C(MODEL + " ¿Qué parte se debe cambiar al escribir sobre la playa?", "El nombre del lugar es variable.", "the park near my house", "My favorite place is", "I like it because"),
   C(MODEL + " ¿Qué orden sigue el texto?", "Presenta, describe, cuenta el hábito y explica.", "tema, descripción, hábito y razón", "razón, precio, hora y firma", "pasos numerados de una receta")],
  [A("Completa según el modelo: My favorite place is the beach. It ___ soft sand. (has o have)", "has", "Con it se usa has."),
   A("Ordena la oración: because / like / is / I / it / fun / it.", "I like it because it is fun.", "Primero el gusto y luego la razón."),
   A("Corrige: «i go there on saturdays.»", "I go there on Saturdays.", "I y los días llevan mayúscula.")],
  [C("¿Cuál texto respeta la estructura del modelo?", "Tiene tema, descripción y razón.", "My favorite room is the kitchen. It has a big table. I like it because it smells good", "Kitchen table big. Yes", "Wash the dishes. Then dry them. Finally put them away"),
   C("Raúl cambia el lugar pero deja «It has tall trees and a small fountain» para su cocina. ¿Qué pasa?", "Los detalles deben corresponder al lugar nuevo.", "los detalles no corresponden al lugar", "falta anotar la hora del autobús", "sobra el título")],
  [A("Usa el modelo para una oración sobre la biblioteca con quiet como razón, empezando con I like it because.", "I like it because it is quiet.", "La parte fija se completa con la razón."),
   C("¿Qué revisarías en un borrador antes de terminar?", "Son los puntos de revisión de la explicación.", "mayúsculas, puntos y has con it", "el color del lápiz", "el número de hojas de un árbol")],
  [C("Tienes que escribir una ficha sobre tu juego favorito usando el modelo. ¿Cuál es el mejor primer renglón?", "Adapta la parte fija al nuevo tema.", "My favorite game is chess", "I go there on Sundays", "It has tall trees")],
  [A("¿Qué es un texto modelo?", "Un texto que muestra cómo organizar el propio", "Sirve de guía de estructura."),
   A("¿Qué palabra introduce la razón en el modelo?", "because", "Une el gusto con su motivo."),
   A("¿Qué verbo va con it para decir tiene?", "has", "Es la forma de tercera persona.")],
  task("Escribe un texto de 4 oraciones con título, siguiendo el modelo, sobre uno de estos lugares: your bedroom, the school yard o your grandma's kitchen (o inventado). Revisa con la lista: mayúsculas, puntos, has, because.", "My Favorite Place. My favorite place is the school yard. It has a long bench. I go there at break. I like it because I can talk with friends.", ["sigue la estructura", "cambia las ideas", "pasa la lista de revisión"], ["borrador y versión final", "lectura en voz alta"], ["copiar los árboles del modelo", "olvidar la razón"], "Compara oración por oración con el modelo y corrige la que falte."),
  "Colorea en el modelo las partes fijas y encierra las cambiables.",
  "Usa el mismo modelo para escribir sobre un lugar que no te gusta.")

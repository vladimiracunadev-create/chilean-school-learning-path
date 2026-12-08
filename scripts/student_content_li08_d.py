"""Cuaderno del estudiante, 8.º básico, Lengua Indígena, OF D: las lenguas como expresión viva de culturas.

Las únicas palabras en lengua originaria son filas copiadas de los diccionarios con `cita()`; no se interpreta
nada más allá de lo que la fila dice.
"""
from __future__ import annotations

from li_common import L, M, T, W, cita, ex

OA = "LI08 OF D"
MAT = "Lápiz y hojas. Las filas de diccionario van citadas con su fuente; las demás situaciones son inventadas."


def S(*items):
    return [ex(*item) for item in items]


Q_RIMAY = cita(8, "quechua", "Rimay")
R_REO = cita(8, "rapa-nui", "Re'o henua")
M_KAKE = cita(8, "mapuzugun", "Kake zugun")
A_IST = cita(8, "aymara", "Muspa arunaja ist'aña")

# --- clase 1
L(OA, 1, materials=MAT,
  use="Aprenderé a situar lo que digo sobre una lengua: cuál es, de qué fuente viene la información y hasta dónde llega.",
  prior=["Sé que en Chile se hablan distintas lenguas.", "Sé citar una fuente."],
  explain=[
      "El sector de Lengua Indígena tiene programas de 7.º y 8.º básico para cuatro lenguas: aymara, quechua, mapuzugun y rapa nui. Son lenguas distintas entre sí; no existe una sola «lengua indígena».",
      "Para hablar de una lengua hay que situar: nombrarla, decir de dónde sale el dato y reconocer que dentro de ella puede haber variantes según el lugar y las personas. Un programa o un diccionario escolar muestra una selección, no la lengua entera.",
      "Las lenguas viven en quienes las usan hoy, en el campo y en las ciudades, en conversaciones, escuelas, radios o teléfonos. Un ejemplo de fila citada es " + R_REO + ". Leerla no enseña a hablar rapa nui: eso se aprende con hablantes.",
  ],
  vocab=[("lengua", "sistema con el que una comunidad se comunica"), ("variante", "forma distinta de una lengua según lugar o grupo"), ("hablante", "persona que usa una lengua"), ("fuente", "de dónde sale un dato"), ("repertorio", "selección de palabras reunidas")],
  worked=[
      W("Situar una fila", R_REO + ". ¿Qué datos sitúan esta información?", ["Lengua: rapa nui.", "Fuente: programa de 8.º básico del Mineduc.", "Ubicación: la página citada."], "Es una palabra rapa nui tomada de ese programa, en la página indicada."),
      W("Corregir una frase", "«En lengua indígena se dice así».", ["No hay una sola lengua indígena.", "Falta nombrarla y dar la fuente."], "«En rapa nui, según el programa citado, ...»."),
  ],
  mistakes=[
      M("Hablar de «el idioma indígena» como si fuera uno.", "Son lenguas distintas.", "Nombra cada lengua."),
      M("Pensar que las lenguas originarias solo existen en el pasado.", "Hay personas que las usan y aprenden hoy.", "Escribe en presente y evita suponer dónde viven."),
  ],
  R=S(("¿Cuántas lenguas tienen programa de Lengua Indígena en 7.º y 8.º, según esta clase?", "Cuatro", "Aymara, quechua, mapuzugun y rapa nui."),
      (R_REO + ". ¿A qué lengua pertenece esta fila?", "Rapa nui", "Lo indica el paréntesis de la cita."),
      ("¿Cuál NO es una de las cuatro lenguas nombradas en esta clase? A) quechua B) francés C) mapuzugun", "B", "El francés no es de este sector.")),
  C=S(("¿Qué es un repertorio escolar de palabras? A) la lengua completa, con todos sus usos B) una selección reunida para un fin C) una lista de reglas gramaticales", "B", "Solo recoge algunas voces."),
      ("Verdadero o falso: dentro de una misma lengua puede haber variantes.", "Verdadero", "El uso cambia según lugar y grupo."),
      ("Una persona vive en una ciudad grande. ¿Puede ser hablante de una lengua originaria?", "Sí", "Las lenguas viven también en ciudades.")),
  A=S(('¿Cuál corrige mejor «Los indígenas hablan indígena»? A) «Hay distintas lenguas, como aymara, quechua, mapuzugun y rapa nui, y no se puede suponer quién las habla» B) «Todos los indígenas hablan la misma lengua originaria» C) «Cada persona de un pueblo habla siempre su lengua»', 'A', 'Nombra lenguas y no presume quién las usa.'),
      (Q_RIMAY + ". Escribe los tres datos que anotarías al usarla.", "Lengua quechua, programa de 8.º básico y página de la cita", "Permiten rastrear la fuente."),
      ("Un cartel dice «palabra originaria: amistad» sin lengua ni fuente. ¿Qué pides?", "La lengua y la fuente", "Sin ellas no se puede verificar.")),
  Z=S(("¿Por qué no basta un repertorio de palabras para decir que conoces una lengua?", "Porque no entrega su uso, su gramática ni su pronunciación completa", "Una lengua es más que una lista."),
      ("Un compañero deduce que todo hablante de una lengua piensa igual. ¿Qué error comete?", "Generaliza y borra la diversidad entre personas", "Compartir lengua no iguala opiniones.")),
  D=S(('¿Qué pregunta a un hablante invitado trata el uso actual sin pedir datos privados? A) ¿dónde vive su familia? B) ¿en qué situaciones usa hoy la lengua? C) ¿verdad que ya casi nadie la usa?', 'B', 'Pregunta por el presente sin suponer ni indagar.'),
      ('¿Qué ficha de cuatro casillas sirve para registrar un dato sobre una lengua? A) color de la lámina, dibujo, título y nota B) pueblo, rumor, gusto, adorno C) lengua, dato, fuente y límite', 'C', 'Sitúa la información y la acota.')),
  context=S(('El mural mostrará una palabra quechua y una rapa nui. ¿Qué título es preciso? A) «Palabras en quechua y en rapa nui, con su fuente» B) «Nuestra lengua originaria» C) «Así se habla en indígena»', 'A', 'Nombra las dos lenguas sin fundirlas.')),
  selfcheck=S(('«En lengua indígena se saluda así». ¿Qué dato falta primero?', 'El nombre de la lengua', 'No existe una sola lengua indígena.'),
              ('En una cita de diccionario, ¿qué dato indica dónde buscar dentro del programa?', 'La página', 'Permite comprobar la palabra.'),
              ("¿Aprendí a hablarla con esta clase?", "No", "Solo aprendí a situar información.")),
  task=T("Crea una lámina con las cuatro lenguas nombradas y una columna «qué sé y de qué fuente» y otra «qué no sé».",
         "Rapa nui: una fila del programa de 8.º; no sé pronunciarla.",
         ["Cuatro lenguas.", "Fuentes declaradas.", "Límites honestos."], "La lámina.",
         ["Rellenar de memoria.", "Usar imágenes estereotipadas."], "Revisar que nada carezca de fuente."),
  reinforce="Repite por escrito los nombres de las cuatro lenguas y su fuente común: los programas.",
  extend="Pregunta en tu escuela qué lenguas se usan, sin pedir que nadie declare su origen.")

# --- clase 2
L(OA, 2, materials=MAT,
  use="Aprenderé a leer una fila de diccionario respetando sus límites: lo que informa y lo que no.",
  prior=["Sé situar una lengua y su fuente.", "Sé distinguir dato e inferencia."],
  explain=[
      "Una fila de diccionario entrega una forma escrita, un significado dado en castellano y su ubicación en la fuente. Con eso se puede citar la palabra y encontrarla de nuevo.",
      "La fila no dice cómo se pronuncia, cómo forma plural, cómo se combina en una frase, quién la usa ni en qué momentos. Tampoco asegura que el significado en castellano abarque todo lo que expresa. Una traducción es un puente, no una copia exacta.",
      "Para saber más hay que ir a hablantes, educadoras o educadores tradicionales y otras fuentes serias. Mientras tanto, se escribe la palabra tal como aparece, con sus signos, sin «castellanizarla». Un ejemplo es " + Q_RIMAY + ".",
  ],
  vocab=[("entrada", "cada fila o palabra de un diccionario"), ("traducción", "explicación en otra lengua"), ("grafía", "manera de escribir"), ("pronunciación", "manera de decir los sonidos"), ("uso", "cuándo y cómo se emplea")],
  worked=[
      W("Qué informa una fila", Q_RIMAY + ". Haz dos listas.", ["Informa: forma, significado, lengua y página.", "No informa: sonido, plural, frases."], "Solo se puede afirmar lo de la primera lista."),
      W("Cuidar la grafía", M_KAKE + ". ¿Puedes escribirla como te parezca que suena?", ["La fuente la escribe de una forma.", "Cambiarla impediría encontrarla."], "No; se copia tal cual."),
  ],
  mistakes=[
      M("Armar una oración pegando palabras del diccionario.", "No conoces cómo se combinan.", "Cita la palabra sola y pregunta."),
      M("Afirmar cómo suena una palabra leyéndola con sonidos del castellano.", "Las letras pueden representar otros sonidos.", "Pide a un hablante que la enseñe."),
  ],
  R=S((Q_RIMAY + ". ¿Qué significado en castellano entrega la fila?", "Conversar", "Es lo que dice la cita."),
      (M_KAKE + ". ¿Qué expresión castellana la acompaña?", "Otras formas de hablar", "La fila da ese significado."),
      ("¿Qué dato permite volver a encontrar la palabra en la fuente? A) la página B) el color C) tu opinión", "A", "La cita incluye la página.")),
  C=S(("¿Qué NO entrega una fila de este tipo? A) significado B) la forma escrita de la palabra C) cómo hacer el plural", "C", "Eso es gramática que no aparece."),
      ("Verdadero o falso: una traducción corta puede dejar fuera matices.", "Verdadero", "Las lenguas no calzan palabra por palabra."),
      ("Si una palabra tiene un apóstrofo en la fuente, ¿lo puedes quitar para que sea más fácil?", "No", "Es parte de su escritura.")),
  A=S(("Clasifica como DATO DE LA FILA o SUPOSICIÓN: a) Rimay se traduce como «Conversar»; b) se usa solo en reuniones.", "a dato de la fila, b suposición", "La fila no habla de ocasiones."),
      ('¿Qué nota es honesta bajo una palabra citada en un afiche? A) «Así la dice todo el pueblo» B) «Significado según el programa citado; no indica pronunciación ni uso» C) «Se pronuncia tal como se lee»', 'B', 'Declara la fuente y sus límites.'),
      ("Un amigo te pide cómo se dice «yo converso» usando la fila de Rimay. ¿Qué respondes?", "Que la fila no alcanza para saberlo y hay que preguntar a quien sabe", "No se conjuga sin conocer la lengua.")),
  Z=S((R_REO + ". Alguien concluye que «henua» sola significa «pueblo». ¿Está justificado?", "No, la fila traduce la expresión completa y no sus partes", "Partir la expresión es inventar."),
      ("¿Qué fuente resolvería mejor una duda de uso actual? A) un hablante dispuesto a enseñar B) tu intuición a partir de cómo suena C) una imagen decorativa", "A", "Conoce el uso real.")),
  D=S(('¿Cuál de estas preguntas sí queda respondida por la fila de Rimay? A) ¿cómo se pronuncia? B) ¿cómo se usa en una frase? C) ¿en qué página de la fuente aparece?', 'C', 'La cita entrega la página; lo demás no consta.'),
      ("Evalúa este afiche: «Rimay: palabra mágica indígena para conversar». Indica dos errores.", "No nombra el quechua y agrega que es mágica sin fuente", "Falta precisión y se inventa un atributo.")),
  context=S(("La biblioteca imprimirá marcapáginas con una palabra. ¿Qué cuatro elementos pides que incluyan?", "Palabra bien escrita, lengua, significado y fuente", "Permiten usarla con respeto.")),
  selfcheck=S(('¿Una fila permite asegurar cómo se pronuncia la palabra?', 'No', 'Solo trae escritura, significado y ubicación.'),
              ('¿Puedes cambiar las letras de una palabra citada para que parezca más fácil?', 'No', 'Cambiarla altera lo que registra la fuente.'),
              ("¿A quién pregunto lo que falta?", "A hablantes o educadores tradicionales", "Tienen ese conocimiento.")),
  task=T("Haz la ficha de dos filas citadas en esta clase: dato, fuente, tres cosas que no sabes y a quién preguntarías.",
         "Rimay: Conversar; no sé el sonido.",
         ["Copia exacta.", "Límites claros.", "Persona o fuente de consulta."], "Dos fichas.",
         ["Inventar pronunciación.", "Crear frases."], "Comparar la escritura con la cita."),
  reinforce="Copia una palabra citada revisando letra por letra.",
  extend="Mira una entrada de un diccionario de castellano y compara qué más informa.")

# --- clase 3
C3 = ("Caso inventado: en la radio de la escuela quieren una sección sobre lenguas. Nicole propone leer una lista de palabras; Andrés propone invitar a una hablante "
      "y preguntarle en qué situaciones usa su lengua hoy; Sofía propone contar qué significan los sonidos según lo que ella imagina.")
L(OA, 3, materials=MAT,
  use="Aprenderé a relacionar lengua, personas y situaciones de uso para explicar por qué una lengua está viva, sin inventar su cultura.",
  prior=["Sé leer una fila con límites.", "Sé reconocer relaciones entre ideas."],
  explain=[
      "Una lengua se relaciona con la vida de quienes la hablan: con ella se conversa, se enseña, se recuerda, se bromea y se nombran cosas. Por eso expresa maneras de vivir una cultura, que además cambian con el tiempo.",
      "Una muestra de que las lenguas cambian es que pueden incorporar palabras. En el diccionario escolar aparece " + cita(8, "rapa-nui", "Kupu vānaŋa 'āpī") + ". La fila no dice cuáles son esas palabras nuevas ni quién las propone.",
      "No se puede deducir la forma de pensar de un pueblo a partir de una palabra suelta, ni de cómo suena. Qué expresa una lengua lo explican sus hablantes, y no todos dirán lo mismo. Este cuaderno no explica cosmovisiones.",
  ],
  vocab=[("lengua viva", "la que hoy tiene personas que la usan o la aprenden"), ("neologismo", "palabra nueva en una lengua"), ("situación de uso", "momento en que se emplea"), ("deducir", "sacar una conclusión"), ("diversidad", "existencia de formas distintas")],
  worked=[
      W("Comparar propuestas", C3 + " ¿Cuál muestra mejor que una lengua está viva?", ["La lista muestra palabras aisladas.", "Las imaginaciones de Sofía no son fuente.", "La invitada habla de usos actuales."], "La de Andrés."),
      W("Relacionar sin exagerar", "La fila de neologismos, ¿qué permite afirmar?", ["La fuente registra una expresión para «nuevas palabras».", "No entrega ejemplos."], "Que la fuente nombra ese fenómeno, no cuáles son las palabras."),
  ],
  mistakes=[
      M("Decir que una palabra demuestra cómo piensa todo un pueblo.", "Es una conclusión sin base.", "Pregunta a hablantes y limita lo que afirmas."),
      M("Creer que usar palabras nuevas hace que una lengua deje de ser auténtica.", "Las lenguas cambian con quienes las usan.", "Trata el cambio como parte de su vida."),
  ],
  R=S((C3 + " ¿Quién propone invitar a una hablante?", "Andrés", "El caso lo atribuye a él."),
      (cita(8, "rapa-nui", "Kupu vānaŋa 'āpī") + ". ¿Qué significado entrega la fila?", "Neologismos, nuevas palabras", "Así lo registra la fuente."),
      ("¿Cuál es una situación de uso? A) conversar en una feria B) el número de página de la fuente C) la portada", "A", "Es un momento en que se habla.")),
  C=S(("¿Por qué una lengua viva puede cambiar? A) porque las personas enfrentan situaciones nuevas B) porque pierde valor C) porque al escribirla deja de ser la misma lengua", "A", "El uso responde a la vida actual."),
      ("Verdadero o falso: todos los hablantes de una lengua explicarán igual su importancia.", "Falso", "Hay experiencias y opiniones diversas."),
      ("Una persona usa su lengua en mensajes de teléfono. ¿Eso muestra un uso actual o solo antiguo?", "Un uso actual", "La tecnología es parte de la vida presente.")),
  A=S(('¿Qué mejora la propuesta de Nicole para unir palabras y uso? A) leer más palabras y más rápido B) leer pocas palabras con fuente y preguntar a un hablante cuándo las usa C) agregar a cada palabra una historia imaginada', 'B', 'Une el dato escrito con situaciones reales.'),
      ("¿Por qué no debe salir al aire la propuesta de Sofía?", "Porque presenta imaginaciones como significados", "No hay fuente alguna."),
      ('¿Qué pregunta sobre cambios en la lengua no sugiere la respuesta? A) ¿qué ha pasado con las palabras para cosas actuales? B) ¿cierto que las palabras nuevas la arruinan? C) ¿verdad que nunca cambia?', 'A', 'Deja que la hablante responda desde su experiencia.')),
  Z=S(('¿Por qué importan los espacios para aprender y practicar una lengua que pocas personas usan? A) porque así deja de cambiar B) porque reemplazan a los hablantes C) porque dan ocasiones para que más personas la usen', 'C', 'Una lengua se sostiene cuando se usa.'),
      ("Un afiche dice «esta lengua es más rica que las otras». ¿Cómo lo corriges?", "Cada lengua tiene su propia riqueza; no se ordenan en un ranking", "La comparación jerárquica no tiene base.")),
  D=S(('¿Qué guion para la sección radial no inventa nada? A) «Hoy hablaremos de lenguas. Nuestra invitada contará cuándo usa la suya. Escuchemos» B) «Esta lengua suena a naturaleza. Escuchen su misterio» C) «Todos sus hablantes piensan igual; se lo explicamos»', 'A', 'Deja que la información venga de la invitada.'),
      ('¿Qué cadena representa la idea de esta clase? A) lengua → deja de usarse → está viva B) personas la usan → la adaptan a lo nuevo → la lengua sigue viva C) palabra suelta → adivinamos la cultura → lengua viva', 'B', 'El uso y el cambio sostienen la lengua.')),
  context=S(('La invitada prefiere no ser grabada. ¿Qué haces? A) grabo solo una parte corta, sin avisarle B) invento sus respuestas después C) tomo notas si ella acepta y le pido que las revise', 'C', 'Su decisión se respeta en la nueva forma.')),
  selfcheck=S(('¿Conversar hoy por teléfono en una lengua es un uso actual?', 'Sí', 'Muestra que se usa en el presente.'),
              ("¿Deduzco una cosmovisión de una palabra?", "No", "Eso sería inventar contenido."),
              ("¿Comparo lenguas con un ranking?", "No", "Ninguna es superior.")),
  task=T("Planifica la sección radial: objetivo, invitada posible o fuente, tres preguntas sobre usos actuales y permisos que pedirías.",
         "Pregunta: ¿dónde conversa en su lengua durante la semana?",
         ["Preguntas sobre uso real.", "Permisos previstos.", "Sin afirmaciones inventadas."], "El plan.",
         ["Escribir las respuestas por ella.", "Pedir datos familiares."], "Preguntar qué haría ante una negativa."),
  reinforce="Anota tres situaciones en que usas tu propia forma de hablar.",
  extend="Observa una palabra nueva del castellano que uses y explica para qué surgió según lo que sabes.")

# --- clase 4
L(OA, 4, materials=MAT,
  use="Aprenderé a responder qué aporta la diversidad de lenguas con una opinión propia, apoyada en fuentes atribuidas.",
  prior=["Sé relacionar lengua y uso.", "Sé citar una fila con límites."],
  explain=[
      "Una respuesta atribuida combina tu idea con apoyos que se pueden revisar. Primero la afirmación, luego el dato con su fuente, después tu explicación y un límite.",
      "La riqueza de las lenguas no se demuestra juntando palabras curiosas. Se argumenta con razones: permiten a sus hablantes comunicarse, transmitir lo que saben y decidir cómo nombrar el mundo actual. Cada comunidad puede destacar razones distintas.",
      "Puedes apoyarte en una fila, como " + A_IST + ", diciendo que es un enunciado recogido en un programa escolar. No puedes asegurar que todo el pueblo aymara piense algo por esa línea. Tu opinión queda como tuya.",
  ],
  vocab=[("afirmación", "idea que se sostiene"), ("apoyo", "dato o ejemplo que la respalda"), ("explicación", "cómo se une el apoyo con la idea"), ("límite", "hasta dónde vale lo dicho"), ("opinión propia", "postura de quien escribe")],
  worked=[
      W("Armar el párrafo", A_IST + ". Úsala como apoyo para: «Escuchar varias lenguas puede enriquecer».", ["Afirmación como opinión.", "Cita con fuente.", "Límite: es una fila."], "«Pienso que escuchar varias lenguas enriquece. El programa citado recoge una expresión aymara sobre escuchar muchas lenguas. Eso no muestra qué opina cada persona aymara»."),
      W("Revisar un apoyo débil", "«Las lenguas son ricas porque suenan bonito».", ["Es un gusto personal.", "No explica qué permiten hacer."], "Cambiar por: «porque permiten a sus hablantes comunicarse y enseñar lo que saben»."),
  ],
  mistakes=[
      M("Escribir «los aymaras creen que...» a partir de una fila.", "La fila no es una encuesta.", "Di «el programa recoge la expresión...»."),
      M("Poner la cita sin explicar para qué sirve.", "El lector no ve la relación.", "Agrega una frase que la una con tu idea."),
  ],
  R=S((A_IST + ". ¿De qué lengua es esta expresión?", "Aymara", "La cita lo indica entre paréntesis."),
      (cita(8, "aymara", "Muspa arunaja ist'aña") + " ¿Qué acción nombra su traducción?", "Escuchar", "La traducción habla de escuchar muchas lenguas."),
      ("¿Qué parte de un párrafo dice hasta dónde vale la idea? A) la afirmación B) el límite C) el título", "B", "Acota lo que se sostiene.")),
  C=S(("¿Cuál es una opinión presentada como propia? A) «Pienso que aprender lenguas abre conversaciones» B) «Todos saben que es así» C) «El pueblo entero cree»", "A", "Se hace cargo quien la dice."),
      ("Verdadero o falso: una cita se explica sola y no necesita relacionarse con la idea.", "Falso", "Hay que decir cómo la apoya."),
      ("¿Qué apoyo es más sólido para decir que una lengua se usa hoy: un testimonio autorizado de un hablante o un dibujo?", "El testimonio autorizado", "Proviene de quien la usa.")),
  A=S(("Ordena: a) límite, b) cita con fuente, c) afirmación, d) explicación.", "c, b, d, a", "Se sostiene, apoya, une y acota."),
      ('Alguien escribió «Los quechuas piensan que conversar es todo» apoyado solo en la fila de Rimay. ¿Cómo se corrige? A) «El programa de 8.º registra Rimay con el significado de conversar» B) «Muchos quechuas piensan que conversar es todo» C) «Rimay demuestra que conversar es lo central»', 'A', 'Se limita a lo que la fuente dice.'),
      ('¿Qué frase pone un límite a «Las lenguas ayudan a las personas a reunirse»? A) «Y esto vale para todos siempre» B) «Es mi opinión; cada comunidad puede destacar otras razones» C) «Nadie podría pensar otra cosa»', 'B', 'Reconoce hasta dónde llega la idea.')),
  Z=S(("¿Por qué una opinión favorable también necesita cuidado? Piensa en «todas las lenguas originarias enseñan a ser mejores personas».", "Porque atribuye una virtud sin fuente y generaliza", "El elogio también puede estereotipar."),
      ("Alguien responde: «Con un solo idioma bastaría». ¿Qué respuesta argumenta sin atacar? A) «Eres ignorante» B) «Para sus hablantes, su lengua permite relaciones y saberes que quieren mantener; preguntémosles» C) «Porque sí»", "B", "Da una razón y abre a escuchar.")),
  D=S(('¿Qué párrafo tiene opinión propia, apoyo y límite? A) «Las lenguas son lindas. Punto» B) «Todos los pueblos creen que su lengua es magia, lo dice una fila» C) «Pienso que varias lenguas amplían las formas de comunicarse. Hay programas escolares para cuatro de ellas. No hablo por ningún pueblo»', 'C', 'Distingue la opinión, el dato y su alcance.'),
      ('¿Qué pregunta pone a prueba tu propia opinión? A) ¿qué diría un hablante que no esté de acuerdo conmigo? B) ¿verdad que tengo razón? C) ¿cuántas líneas escribí?', 'A', 'Abre la idea a una revisión real.')),
  context=S(("Tu párrafo irá al mural junto a una palabra citada. ¿Qué verificas antes de pegarlo?", "Escritura exacta, lengua, fuente y que la opinión figure como mía", "Evita atribuciones falsas.")),
  selfcheck=S(('«Pienso que importan». ¿Es dato de fuente u opinión?', 'Opinión', 'La expresión «pienso» la marca como propia.'),
              ('Después de poner una cita en tu párrafo, ¿qué frase debe seguir?', 'La que explica cómo apoya mi idea', 'La cita no se explica sola.'),
              ('Con una sola fila aymara, ¿puedes asegurar qué piensa todo ese pueblo?', 'No', 'Una expresión no es la voz de todos.')),
  task=T("Escribe una respuesta de 8 líneas a «¿Por qué importan las distintas lenguas?» con una cita de esta clase, su fuente, tu explicación y un límite.",
         "Pienso que importan porque sus hablantes se comunican con ellas.",
         ["Opinión identificada.", "Cita exacta.", "Límite claro."], "La respuesta.",
         ["Hablar en nombre de un pueblo.", "Hacer rankings de lenguas."], "Preguntar qué parte viene de la fuente."),
  reinforce="Marca con cuatro colores las partes de tu párrafo.",
  extend="Escribe una respuesta a una opinión contraria con una razón y una pregunta.")

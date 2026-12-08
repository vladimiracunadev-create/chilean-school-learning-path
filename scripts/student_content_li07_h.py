"""Cuaderno del estudiante, 7.º básico, Lengua Indígena, OF H: producción escrita de relatos situados.

Relatos, autoras, autores y lugares inventados; ninguno pertenece a un pueblo real.
"""
from __future__ import annotations

from li_common import L, M, T, W, cita, ex

OA = "LI07 OF H"
MAT = "Lápiz y hojas. Los relatos están escritos aquí y son inventados para la escuela."


def S(*items):
    return [ex(*item) for item in items]


# --- clase 1
R1 = ("Tres textos inventados. T1: «El lunes perdí la llave de mi casillero y la encontré dentro de mi propio estuche». "
      "T2: «En 1.º semestre, la feria de libros se hizo en el patio; abrió a las 10:00 y cerró a las 13:00». "
      "T3: «Una radio escolar empezó a transmitir sola y solo daba noticias del día siguiente».")
L(OA, 1, materials=MAT,
  use="Aprenderé a situar un relato antes de escribirlo: qué clase de relato es, quién lo cuenta, de dónde viene y qué permiso tiene.",
  prior=["Sé que un relato cuenta hechos en un orden.", "Sé distinguir algo que pasó de algo imaginado."],
  explain=[
      "No todos los relatos son iguales. En la escuela se suele distinguir la anécdota, que cuenta un episodio vivido; la crónica, que registra hechos reales con sus momentos; y el relato de ficción, que presenta hechos imaginados. Son categorías escolares, útiles para planificar.",
      "Cada pueblo puede tener sus propias maneras de nombrar y clasificar sus relatos, con reglas sobre quién cuenta, cuándo y para quién. Esas maneras no se deducen de las categorías escolares ni se inventan. Se aprenden de la educadora o el educador tradicional y de la comunidad, y aquí no las vamos a suponer.",
      "Situar un relato es anotar quién lo cuenta o escribe, con qué fuente, para qué lectores y con qué permiso. Si el relato es tuyo e inventado, se dice así. Nunca se presenta una invención escolar como relato de un pueblo.",
  ],
  vocab=[("anécdota", "relato breve de un episodio vivido"), ("crónica", "relato de hechos reales con sus momentos"), ("ficción", "hechos imaginados"), ("fuente", "de dónde viene lo contado"), ("rótulo", "nota que informa qué es un texto")],
  worked=[
      W("Reconocer el tipo", R1 + " ¿Qué tipo es cada uno?", ["T1 es un episodio personal breve.", "T2 registra una actividad con horas.", "T3 cuenta algo que no puede ocurrir así."], "T1 anécdota, T2 crónica, T3 ficción."),
      W("Rotular una invención", "Escribiste T3 para el mural. ¿Qué rótulo le pones?", ["Es imaginado por ti.", "No viene de una comunidad."], "«Relato de ficción inventado por un estudiante»."),
  ],
  mistakes=[
      M("Inventar un relato y titularlo «relato de un pueblo originario».", "Atribuye a un pueblo algo que no dijo.", "Rotula tu invención como tuya."),
      M("Creer que las categorías escolares sirven para clasificar los relatos de cualquier cultura.", "Cada pueblo puede ordenarlos de otro modo.", "Pregunta a quienes conocen esos relatos."),
  ],
  R=S((R1 + " ¿Cuál de los tres es una crónica?", "T2", "Registra hechos reales con horarios."),
      ("Un texto cuenta el día en que su autora confundió la sal con el azúcar. ¿Qué tipo escolar es?", "Anécdota", "Es un episodio vivido y breve."),
      ("¿Qué dato sitúa un relato? A) el color del papel B) quién lo cuenta C) la cantidad de adjetivos", "B", "La autoría o fuente ubica el relato.")),
  C=S(("¿Cuál necesita más comprobación de fechas y datos? A) un cuento fantástico B) una crónica C) un chiste inventado", "B", "La crónica afirma hechos reales."),
      ("Verdadero o falso: las categorías anécdota, crónica y ficción describen necesariamente cómo cada pueblo ordena sus relatos.", "Falso", "Son categorías escolares, no de cada pueblo."),
      ("Un compañero escribe una historia imaginada sobre un puente que canta. ¿Cómo la rotula?", "Como ficción inventada por él", "Así nadie la toma por hecho o tradición.")),
  A=S(("Quieres contar lo que ocurrió en la reunión del club, con horas y acuerdos. ¿Qué tipo eliges?", "Crónica", "Se registran hechos reales en sus momentos."),
      ("Escribe la ficha de T1: autor Nicolás, lectores del curso, hecho propio. Indica tipo y permiso necesario.", "Anécdota; basta su propio permiso porque no aparecen otras personas", "El episodio solo lo involucra a él."),
      ("Encontraste un relato sin autor en una hoja suelta. ¿Qué haces antes de copiarlo? A) averiguo fuente y permiso B) le pongo mi nombre C) digo que es muy antiguo", "A", "Sin fuente no se sabe quién puede autorizar.")),
  Z=S(("¿Por qué no basta que un relato mencione un cerro y un río para decir que es de un pueblo indígena?", "Porque la procedencia la da una fuente, no los elementos del paisaje", "Cualquier relato puede nombrar cerros y ríos."),
      ("¿Qué rótulo es honesto para un texto que escribiste inspirándote en la anécdota de una amiga? A) «Ficción propia basada en una anécdota contada con su permiso» B) «Hecho real que me pasó a mí y que nadie más conoce, contado tal cual» C) sin rótulo", "A", "Declara invención, origen y permiso.")),
  D=S(('Idea: «se perdió la pelota del curso». ¿Cuál de estos planes es de crónica? A) la pelota decide irse de paseo B) anotar cuándo se notó la falta y quién la buscó, según testigos C) un detective gato interroga a los arcos', 'B', 'La crónica registra hechos reales y sus momentos.'),
      ('Un libro inventado presenta «cuentos del sur» sin decir quién los contó. ¿Qué pregunta ayuda a situarlos y respetarlos? A) ¿cuántas páginas tiene cada cuento? B) ¿cuál de todos los cuentos es el más entretenido para leer en voz alta? C) ¿quién los contó y con qué permiso se publicaron?', 'C', 'La fuente y el permiso sitúan los relatos.')),
  context=S(("La biblioteca ordena textos en tres cajas: vivido, registrado, imaginado. ¿Dónde va T3?", "En imaginado", "Sus hechos son de ficción.")),
  selfcheck=S(("¿Puedo llamar tradicional a un relato que acabo de inventar?", "No", "Sería una atribución falsa."),
              ("¿Qué anoto para situar un relato?", "Autoría o fuente, lectores y permiso", "Son los datos que lo ubican."),
              ("Las formas propias de relatar de un pueblo, ¿quién las enseña?", "Sus educadores tradicionales y comunidad", "Ellos tienen ese conocimiento.")),
  task=T("Planifica un relato escolar sobre un huerto, un puente o una radio: tipo, autoría, lectores, fuente, permiso y rótulo.",
         "Tipo: ficción. Tema: la radio. Rótulo: inventado por mí.",
         ["El tipo calza con el plan.", "El rótulo es claro.", "No se atribuye a un pueblo."], "La ficha de planificación.",
         ["Mezclar hechos reales e inventados sin avisar.", "Usar personas reales sin permiso."], "Pedir que explique por qué eligió ese tipo."),
  reinforce="Clasifica tres cosas que te pasaron o imaginaste esta semana.",
  extend="Escribe el mismo tema como anécdota y como ficción, en cuatro líneas cada una.")

# --- clase 2
R2 = ("Relato inventado «La llave del invernadero», de la autora inventada Paula Ríos: «Sofía tenía que regar el sábado. Al llegar, la puerta estaba cerrada. "
      "Tocó donde don Mario, que guardaba una copia. Cuando por fin entraron, las lechugas estaban caídas, pero se recuperaron antes del lunes». "
      "Nota: se permite leerlo en clase; no se permite publicarlo.")
L(OA, 2, materials=MAT,
  use="Aprenderé a leer un relato antes de escribir a partir de él, respetando lo que dice, lo que no dice y los permisos de uso.",
  prior=["Sé situar un relato.", "Sé distinguir explícito e inferencia."],
  explain=[
      "Para escribir bien un relato hay que leer relatos con atención. Se identifica quién cuenta, qué hechos se narran, qué sienten o piensan los personajes si el texto lo dice, y qué queda abierto.",
      "Los vacíos de un relato no se rellenan como si fueran parte de él. Puedes inventar una continuación, pero debes presentarla como tuya. Esto es muy importante con relatos que vienen de una comunidad: agregar explicaciones, símbolos o significados espirituales que nadie te dio es falsear.",
      "También hay límites de uso. Un permiso para leer en clase no autoriza a grabar, publicar o adaptar. Puede que un relato real no esté disponible para estudiarse fuera de su contexto; en ese caso se respeta y se trabaja con otro texto. Aquí todos los relatos son inventados.",
  ],
  vocab=[("narrador", "voz que cuenta"), ("personaje", "quien participa en el relato"), ("vacío", "algo que el relato no cuenta"), ("adaptar", "transformar un texto para otro uso"), ("uso permitido", "lo que se autoriza hacer con un texto")],
  worked=[
      W("Leer hechos y vacíos", R2 + " ¿Por qué estaba cerrada la puerta?", ["El relato dice que estaba cerrada.", "No explica quién la cerró ni por qué."], "No se sabe: es un vacío del relato."),
      W("Respetar el uso", "Con la nota del relato, un grupo quiere subirlo a la web del curso.", ["La nota permite leer en clase.", "Prohíbe publicar."], "No pueden subirlo."),
  ],
  mistakes=[
      M("Contar que don Mario cerró la puerta por enojo.", "El texto no lo dice.", "Si lo imaginas, rotúlalo como continuación tuya."),
      M("Añadir que las lechugas se recuperaron por un poder especial.", "Inventa una explicación que el relato no entrega.", "Quédate con que se recuperaron antes del lunes."),
  ],
  R=S((R2 + " ¿Quién guardaba una copia de la llave?", "Don Mario", "El relato lo dice directamente."),
      ("En «La llave del invernadero», ¿qué día debía regar Sofía?", "El sábado", "Es el primer dato del relato."),
      ("¿Quién es la autora inventada de «La llave del invernadero»?", "Paula Ríos", "La presentación del texto la nombra.")),
  C=S(("¿Cuál es un vacío del relato del invernadero? A) cómo quedaron las lechugas B) quién cerró la puerta C) quién tenía copia", "B", "Ese dato no aparece."),
      ("Verdadero o falso: del texto se infiere que Sofía no tenía llave propia.", "Verdadero", "Tuvo que pedir la copia a don Mario."),
      ("El narrador del invernadero, ¿es un personaje que dice «yo» o una voz externa?", "Una voz externa", "Cuenta sobre Sofía en tercera persona.")),
  A=S(('¿Qué resumen de «La llave del invernadero» no agrega causas? A) «Sofía halló cerrado el invernadero y recurrió a don Mario; las lechugas caídas se recuperaron» B) «Don Mario cerró el invernadero y Sofía tuvo que reclamarle la llave» C) «Sofía olvidó regar y por eso don Mario salvó las lechugas»', 'A', 'Reúne solo hechos escritos en el relato.'),
      ("Quieres escribir qué pasó el domingo. ¿Cómo lo presentas? A) como parte del relato de Paula Ríos B) como continuación inventada por mí C) como noticia", "B", "El relato no cubre ese día."),
      ("Un profesor de otro curso pide una fotocopia para publicar en un folleto. ¿Qué respondes?", "Que no está permitido publicarlo sin nueva autorización", "La nota solo permite lectura en clase.")),
  Z=S(("¿Por qué agregar un significado oculto a un relato ajeno puede ser una falta de respeto?", "Porque pone en boca de otros algo que no dijeron", "Cambia el sentido sin autorización."),
      ("Lee: «La puerta estaba cerrada». ¿Qué conclusión excede el texto? A) no se podía entrar sin abrirla B) alguien la cerró para molestar a Sofía C) en el lugar había al menos una puerta", "B", "No hay pista sobre la intención.")),
  D=S(('¿Qué pregunta a la autora apunta a un vacío sin sugerir la respuesta? A) ¿don Mario la cerró por enojo, cierto? B) ¿por qué estaba cerrada la puerta? C) ¿quién guardaba una copia?', 'B', 'Es abierta y trata algo que el relato no cuenta.'),
      ('Quieres sumar que el lunes Sofía pidió una copia propia. ¿Cómo lo presentas? A) «El lunes Sofía pidió una copia», pegado al final del relato B) «Paula Ríos cuenta que el lunes Sofía pidió una copia» C) «(Continuación mía) El lunes Sofía pidió una copia»', 'C', 'El rótulo separa lo agregado del original.')),
  context=S(("El curso quiere grabar la lectura del relato para la radio. Según la nota, ¿se puede?", "No sin una autorización nueva", "Grabar y emitir va más allá de leer en clase.")),
  selfcheck=S(("¿Un vacío se completa como si el autor lo hubiera escrito?", "No", "Lo agregado se declara como propio."),
              ("Permiso para leer, ¿incluye permiso para adaptar?", "No", "Cada uso se autoriza aparte."),
              ("¿Qué miro antes de usar un relato?", "Su fuente y el uso permitido", "Así se respetan los límites.")),
  task=T("Haz una ficha de lectura del invernadero: hechos en orden, una inferencia con pista, dos vacíos y los usos permitidos y no permitidos.",
         "Inferencia: Sofía no tenía llave. Pista: pidió la copia.",
         ["Hechos en orden.", "Vacíos reales.", "Usos correctos."], "La ficha.",
         ["Rellenar vacíos como hechos.", "Olvidar la nota de uso."], "Contrastar cada dato con el texto."),
  reinforce="Numera los hechos del relato en el margen.",
  extend="Escribe una continuación de seis líneas claramente rotulada.")

# --- clase 3
R3 = ("Relato inventado: «(1) Todos los viernes, Iván cruzaba el puente de tablas para devolver libros. (2) Un viernes de lluvia, una tabla se soltó. "
      "(3) Iván avisó al encargado y esperó con la mochila abrazada. (4) Repararon la tabla y él llegó cuando cerraban. (5) La bibliotecaria le sostuvo la puerta».")
L(OA, 3, materials=MAT,
  use="Aprenderé a reconocer cómo se relacionan las partes de un relato para escribir uno con inicio, problema, acciones y cierre.",
  prior=["Sé identificar hechos y vacíos.", "Sé usar conectores de tiempo y causa."],
  explain=[
      "Un relato se arma con relaciones. El inicio presenta a alguien en una situación; un problema o cambio la rompe; las acciones responden a ese problema; el desenlace muestra en qué queda todo. Los personajes se relacionan con un lugar y un tiempo.",
      "Cada parte debe tener motivo en la anterior. Si el desenlace aparece de la nada, el lector no entiende. Los detalles también cumplen una función: una lluvia puede explicar un accidente, y una mochila abrazada puede mostrar que se cuidan unos libros.",
      "Esta estructura es una herramienta escolar frecuente, pero no es la única manera de narrar. Hay relatos que repiten, que vuelven atrás o que no cierran. No se corrige el relato de otra cultura para que encaje en este molde: se escucha cómo está construido y se pregunta a quienes lo conocen.",
  ],
  vocab=[("inicio", "presentación de la situación"), ("problema", "hecho que altera la situación"), ("desenlace", "cómo termina"), ("ambiente", "lugar y tiempo del relato"), ("función", "para qué sirve un detalle")],
  worked=[
      W("Identificar la estructura", R3 + " Asigna inicio, problema, acciones y desenlace.", ["(1) muestra la costumbre.", "(2) la rompe.", "(3) y la reparación responden.", "(4) y (5) cierran."], "Inicio 1; problema 2; acciones 3; desenlace 4 y 5."),
      W("Explicar un detalle", "¿Para qué sirve mencionar que llovía en el relato del puente?", ["La tabla se suelta ese día.", "La lluvia hace creíble el problema y la espera."], "Crea el ambiente que vuelve verosímil el accidente."),
  ],
  mistakes=[
      M("Resolver el problema con «y de pronto todo se arregló».", "No muestra qué acción lo solucionó.", "Escribe quién hace qué."),
      M("Decir que un relato sin final cerrado está mal hecho.", "Hay distintas formas de narrar.", "Describe cómo está construido antes de juzgarlo."),
  ],
  R=S((R3 + " ¿Qué número presenta el problema?", "2", "Allí se suelta la tabla."),
      ("En el relato de Iván, ¿qué hacía él cada viernes?", "Cruzar el puente para devolver libros", "Es la situación inicial."),
      ("¿Dónde ocurre el problema del relato de Iván? A) en la biblioteca B) en el puente C) en su casa", "B", "La tabla del puente se suelta.")),
  C=S(("¿Qué relación hay entre (2) y (3)? A) la acción responde al problema B) son dos hechos sueltos sin relación C) (3) causa (2)", "A", "Iván avisa porque la tabla se soltó."),
      ("Verdadero o falso: «abrazar la mochila» puede sugerir que Iván protege los libros.", "Verdadero", "Es una inferencia apoyada en la lluvia y la tarea."),
      ("¿Qué parte falta aquí: «Lola armó un volantín. Lo guardó feliz tras volarlo»?", "El problema", "Pasa del inicio al cierre sin cambio.")),
  A=S(('Entre «Lola salió a volar su volantín» y «Volvió con él remendado», ¿qué problema encaja? A) el volantín se rasgó en una rama B) el viento sopló suave toda la tarde C) Lola compró hilo antes de salir', 'A', 'Explica por qué el volantín vuelve remendado.'),
      ("Ordena: a) Pidió ayuda al panadero. b) El carro de la feria perdió una rueda. c) Llegaron a tiempo. d) Marta iba a la feria cada sábado.", "d, b, a, c", "Costumbre, problema, acción y desenlace."),
      ('El carro de la feria de Marta perdió una rueda. ¿Qué final reemplaza mejor «y todo se solucionó»? A) «y de pronto ya no había problema» B) «el panadero ajustó la rueda y Marta siguió camino» C) «y al final fue un gran día para todos»', 'B', 'Muestra quién resuelve y cómo.')),
  Z=S(("Si se quita la oración (3) del relato de Iván, ¿qué deja de entenderse?", "Cómo se enteró alguien de la tabla y por qué se reparó", "Es el vínculo entre problema y solución."),
      ("Una compañera afirma que un relato que repite tres veces un episodio está «mal escrito». ¿Qué respondes? A) tiene razón siempre B) la repetición puede ser una decisión de construcción C) hay que borrar dos de las tres veces para que quede correcto", "B", "No todos narran del mismo modo.")),
  D=S(('¿Qué desenlace distinto para Iván sigue ligado a la tabla suelta? A) ganó un concurso de dibujo B) se compró una mochila nueva C) halló la biblioteca cerrada y devolvió los libros el lunes', 'C', 'El cierre nace del atraso que causó la tabla.'),
      ('¿Qué detalle en la oración (1) prepara el accidente de (2)? A) una de las tablas crujía desde hacía días B) la biblioteca tiene muros blancos C) Iván prefiere los libros de aventuras', 'A', 'Anticipa el problema sin contarlo.')),
  context=S(("El taller de escritura pide que otra persona pueda dibujar tu relato en cuatro viñetas. ¿Qué cuatro partes dibujaría?", "Inicio, problema, acción y desenlace", "Son los momentos de la estructura escolar.")),
  selfcheck=S(('Si el final de un relato aparece sin relación con las acciones, ¿qué le falta?', 'Un vínculo con las acciones anteriores', 'El desenlace debe nacer de lo ocurrido.'),
              ("¿Esta estructura es la única forma de narrar?", "No", "Hay otras construcciones válidas."),
              ('En el relato del puente, ¿qué función cumple la lluvia: preparar el problema o cerrar la historia?', 'Preparar el problema', 'Hace creíble que la tabla se suelte.')),
  task=T("Escribe un relato de ficción de 10 líneas sobre una feria, un huerto o un puente con inicio, problema, acciones y desenlace; marca cada parte en el margen y rotúlalo «inventado».",
         "Inicio: cada martes la feria abría a las nueve...",
         ["Las partes se reconocen.", "Cada parte tiene motivo.", "Está rotulado."], "Relato con marcas.",
         ["Cerrar de golpe.", "Agregar explicaciones sobre un pueblo."], "Pedir que explique la unión entre problema y desenlace."),
  reinforce="Dibuja las cuatro viñetas del relato de Iván.",
  extend="Reescríbelo empezando por la puerta sostenida y volviendo atrás.")

# --- clase 4
N4 = ("Relato oral inventado que doña Berta, vecina, te contó y autorizó a escribir cambiando su nombre: «Cuando la micro no subía hasta acá, yo llevaba el pan en una caja. Un día se me volcó entera y los vecinos me ayudaron a recogerla».")
L(OA, 4, materials=MAT,
  use="Aprenderé a pasar a la escritura un relato que alguien me contó, declarando qué es suyo y qué es mío.",
  prior=["Sé la estructura de un relato.", "Sé citar y parafrasear."],
  explain=[
      "Escribir un relato que otra persona contó es un trabajo de dos voces. Quien cuenta aporta la historia y decide cómo puede usarse. Quien escribe ordena, puntúa y a veces explica, y debe decir qué cambió.",
      "La atribución puede ir al comienzo o al final: quién contó, cuándo, quién escribió, qué se modificó y qué se autorizó. Si la persona pide no ser nombrada, se usa un nombre cambiado y se avisa. Antes de publicar, se le muestra el texto.",
      "No se agregan diálogos, paisajes ni palabras en otra lengua para que «suene auténtico». Una voz de un diccionario, como " + cita(7, "rapa-nui", "Vānaŋa") + ", solo informa lo que dice su fila; no se pone en boca de quien relata si no la dijo.",
  ],
  vocab=[("atribución", "nota que indica de quién es cada aporte"), ("transcribir", "escribir las palabras tal como se dijeron"), ("reescribir", "contar por escrito con otra organización"), ("nombre cambiado", "nombre que protege la identidad"), ("devolución", "mostrar el texto a quien aportó")],
  worked=[
      W("Escribir la atribución", N4 + " Redacta la nota.", ["Indica que lo contó una vecina con nombre cambiado.", "Indica quién lo escribió.", "Declara los cambios."], "«Contado por una vecina (nombre cambiado), escrito por mí; ordené las frases y puntué»."),
      W("Separar lo agregado", "Quieres sumar que la caja era roja.", ["Doña Berta no lo dijo.", "Sería una invención dentro de su relato."], "No se agrega, salvo que ella lo confirme."),
  ],
  mistakes=[
      M("Firmar el relato solo con tu nombre.", "Borra a quien lo contó.", "Declara ambas participaciones."),
      M("Inventar un diálogo entre los vecinos como si ella lo hubiera dicho.", "Le atribuye palabras ajenas.", "Pregúntale o márcalo como ficción aparte."),
  ],
  R=S((N4 + " ¿Qué cosa se le volcó?", "La caja del pan", "Lo cuenta en la segunda oración."),
      ("Doña Berta autorizó escribir su relato con una condición. ¿Cuál?", "Cambiar su nombre", "Así se protege su identidad."),
      ("¿Escribir las palabras exactamente como se dijeron se llama: A) transcribir B) resumir las ideas C) adaptar", "A", "Transcribir conserva las palabras.")),
  C=S(("¿Cuál cambio es solo de escritura y no de contenido? A) agregar un perro B) poner puntos y separar oraciones C) cambiar el pan de la caja por unas frutas de estación", "B", "La puntuación no altera los hechos."),
      ("Verdadero o falso: si ordeno el relato, puedo omitir decir que lo ordené.", "Falso", "Los cambios se declaran."),
      (cita(7, "rapa-nui", "Vānaŋa") + ". ¿Puedes concluir de esta fila cómo se usa en una oración?", "No", "Solo entrega la palabra y su significado.")),
  A=S(('¿Qué versión pasa «Yo llevaba el pan en una caja» a tercera persona sin cambiar el hecho? A) «Tú llevabas el pan en una caja» B) «Ella llevaba el pan en una caja» C) «Ella repartía pasteles en un canasto»', 'B', 'Cambia la voz y conserva lo contado.'),
      ('¿Cuál es una cita directa y atribuida de la ayuda de los vecinos? A) Los vecinos la ayudaron, según parece B) Me ayudaron los vecinos, como a todos C) La vecina contó: «Los vecinos me ayudaron a recogerla»', 'C', 'Copia sus palabras e indica quién las dijo.'),
      ("Antes de poner el texto en el mural, ¿qué haces? A) se lo muestro y confirmo B) lo publico como sorpresa para que le guste C) agrego su apellido", "A", "La devolución permite corregir y decidir.")),
  Z=S(("Un compañero escribe el nombre real de la vecina «porque queda más serio». ¿Qué incumple?", "La condición con que ella autorizó", "Solo permitió un nombre cambiado."),
      ("¿Por qué no conviene agregar palabras en otra lengua para dar color al relato?", "Porque quien relató no las dijo y pueden usarse mal", "Se falsea la voz y la lengua.")),
  D=S(('¿Qué versión en tercera persona del relato del pan no agrega hechos? A) «Cuando la micro no subía, una vecina llevaba pan en una caja. Un día se volcó y los vecinos la ayudaron» B) «Una vecina llevaba pan en su caja roja. Un día de lluvia se volcó» C) «Una vecina vendía pan caro. Al volcarse, nadie compró»', 'A', 'Conserva los hechos contados y ninguno nuevo.'),
      ('Pasaste el relato a tercera persona. ¿Qué pregunta de devolución consulta ese cambio? A) ¿le gustó, verdad? B) ¿le parece bien que cuente su historia diciendo «ella»? C) ¿tiene otras historias de esos años que me pueda contar para mi cuaderno?', 'B', 'Pregunta por un cambio concreto del texto.')),
  context=S(("La radio quiere leer tu versión. Doña Berta autorizó «escribirlo». ¿Basta?", "No, hay que preguntarle por la radio", "Escribir y emitir son usos distintos.")),
  selfcheck=S(('Tú escribes lo que contó una vecina. ¿Cuántas participaciones declaras: una o dos?', 'Dos', 'Una persona contó y otra escribió.'),
              ('En una versión del relato del pan aparece un perro que doña Berta no mencionó. ¿Es un hecho de su relato?', 'No', 'Ella nunca contó nada sobre un perro.'),
              ('¿Cuándo se muestra el texto a quien aportó el relato: antes o después de publicarlo?', 'Antes', 'Así puede corregir y decidir.')),
  task=T("Escribe la versión de 8 líneas del relato del pan, con nota de atribución y lista de cambios.",
         "Nota: contado por una vecina (nombre cambiado). Cambios: orden y puntuación.",
         ["No agrega hechos.", "Nota completa.", "Cambios declarados."], "Texto, nota y lista.",
         ["Firmar solo como autor.", "Revelar el nombre real."], "Comparar cada oración con el relato original."),
  reinforce="Marca en tu versión cada frase que venga de ella.",
  extend="Escribe aparte una ficción inspirada en el tema y rotúlala como tuya.")

# --- clase 5
V5 = ("Dos versiones escritas inventadas. Versión A (de Hugo): «La campana de la escuela se quedó muda el día del acto, y la inspectora tocó una olla». "
      "Versión B (de Nadia): «Antes del acto, la campana no sonó. Algunos se rieron; yo pensé que lo suspenderían. La inspectora golpeó una olla y salimos todos».")
L(OA, 5, materials=MAT,
  use="Aprenderé a comparar dos relatos escritos de un mismo hecho para tomar decisiones de escritura sin declarar uno superior.",
  prior=["Sé atribuir relatos.", "Sé reconocer la estructura."],
  explain=[
      "Dos escritores cuentan un mismo episodio de manera distinta: eligen narrador, detalles, extensión y tono. Comparar permite ver esas decisiones y aprender de ellas.",
      "Un narrador en primera persona participa y puede contar lo que sintió. Uno en tercera persona mira desde fuera. Una versión breve va al punto; una más larga detiene el relato en reacciones y expectativas. Ninguna decisión es mejor en general: depende del propósito y del lector.",
      "Cuando existen versiones de un relato que viene de una comunidad, no se elige «la verdadera» desde la sala ni se mezclan para fabricar una nueva. Se registra de quién es cada una y se pregunta a quienes saben qué se puede comparar. Entre culturas tampoco se ordena una forma de narrar sobre otra.",
  ],
  vocab=[("primera persona", "narra desde «yo»"), ("tercera persona", "narra sobre otros"), ("tono", "actitud que transmite el texto"), ("variación", "diferencia entre versiones"), ("decisión de escritura", "elección que hace quien escribe")],
  worked=[
      W("Comparar narradores", V5 + " ¿Qué narrador usa cada versión?", ["A habla de la campana y la inspectora sin «yo».", "B dice «yo pensé»."], "A usa tercera persona; B, primera."),
      W("Relacionar detalle y efecto", "¿Qué logra Nadia al contar que pensó que suspenderían el acto?", ["Muestra una expectativa.", "El lector siente la duda."], "Crea suspenso desde su experiencia."),
  ],
  mistakes=[
      M("Elegir la versión B como correcta porque es más larga.", "La extensión no determina la calidad ni la verdad.", "Di qué logra cada una."),
      M("Mezclar ambas y firmar la mezcla como relato original.", "Borra autorías.", "Si combinas, decláralo y pide permiso."),
  ],
  R=S((V5 + " ¿Qué usó la inspectora para avisar?", "Una olla", "Ambas versiones lo cuentan."),
      ("¿En qué versión de la campana aparecen risas?", "En la B", "Nadia escribe que algunos se rieron."),
      ("Un texto con «yo vi» está narrado en: A) primera persona B) tercera persona C) segunda persona", "A", "El pronombre indica participación.")),
  C=S(("¿En qué coinciden las dos versiones de la campana? A) en que no sonó y se usó una olla B) en que hubo risas C) en que el acto terminó suspendido", "A", "Son los hechos compartidos."),
      ("Verdadero o falso: la versión A niega que alguien se riera.", "Falso", "Solo no lo menciona."),
      ("¿Qué expresión de Hugo da un tono juguetón a la campana?", "«se quedó muda»", "La presenta como si perdiera la voz.")),
  A=S(('¿Qué oración pasa el comienzo de Hugo a primera persona, como testigo? A) «Vi que la campana de la escuela se quedó muda el día del acto» B) «La campana se quedó muda, según dicen» C) «Tú viste la campana muda el día del acto»', 'A', 'Incorpora la voz de quien presenció el hecho.'),
      ("Necesitas un aviso breve del hecho para un boletín. ¿Qué versión sirve de modelo y por qué?", "La A, porque es breve y va a los hechos", "Calza con el propósito."),
      ("Quieres transmitir nervios. ¿Qué tomarías como modelo? A) la expectativa de la versión B B) la brevedad de la A C) la mención de la escuela al comienzo", "A", "La duda de Nadia genera nervios.")),
  Z=S(('A dice que la inspectora tocó una olla; un tercer texto dice que la campana sí sonó. ¿Qué es esto último? A) una variación de tono B) un detalle que solo amplía C) una contradicción que hay que verificar', 'C', 'Choca con un hecho que el otro texto afirma.'),
      ("Dos familias de un pueblo cuentan un relato de modo distinto. ¿Qué corresponde en la escuela? A) votar en el curso cuál de las dos es la correcta y guardar solo esa B) registrar cada una con su fuente y consultar C) fusionarlas", "B", "No es la sala quien decide.")),
  D=S(('¿Qué texto, rotulado como inventado, narra desde la inspectora sin negar los hechos? A) «Toqué la campana y sonó fuerte» B) «Tiré de la cuerda y nada; entonces golpeé una olla» C) «La inspectora, dicen, no hizo nada»', 'B', 'Cambia el narrador y respeta lo ocurrido.'),
      ('¿Cuál es un criterio para comparar finales sin decir cuál es mejor? A) cuál final es el correcto B) cuál de las dos personas que escribieron redacta mejor sus finales C) qué efecto produce cada final en el lector', 'C', 'Describe efectos en vez de jerarquizar.')),
  context=S(("El libro del curso incluirá ambas versiones. ¿Cómo las presentas? A) una como principal y otra como mala B) lado a lado con sus autores C) sin autores", "B", "Respeta ambas autorías.")),
  selfcheck=S(('«La versión B gana». ¿Esa frase describe un efecto o reparte un premio?', 'Reparte un premio', 'No dice qué logra la versión.'),
              ('La versión A no menciona las risas. ¿Las omite o las contradice?', 'Las omite', 'No afirma que nadie se riera.'),
              ("Al combinar versiones, ¿qué declaro?", "De quién es cada parte", "Se conservan las autorías.")),
  task=T("Compara A y B en un cuadro (narrador, detalles, tono, efecto) y escribe tu propia versión rotulada, indicando qué tomaste de cada una.",
         "De B tomé la expectativa; de A, el inicio breve.",
         ["Cuadro completo.", "No declara ganadora.", "Reconoce préstamos."], "Cuadro y versión.",
         ["Copiar sin atribuir.", "Calificar de mala una versión."], "Preguntar qué efecto buscó con cada decisión."),
  reinforce="Subraya en B lo que no está en A.",
  extend="Escribe la versión como mensaje breve a una familia.")

# --- clase 6
B6 = ("Borrador inventado: «La biblioteca ambulante. Cuento tradicional de la zona, por Leo. Los martes llegaba una furgoneta con libros. Un martes no llegó. "
      "Entonces los niños hicieron su propia caja de préstamos». Dato: Leo lo inventó la semana pasada.")
L(OA, 6, materials=MAT,
  use="Aprenderé a revisar y compartir un relato propio con un rótulo veraz, validación pertinente y créditos.",
  prior=["Sé comparar versiones.", "Sé revisar permisos y datos."],
  explain=[
      "Antes de compartir un relato conviene hacer tres revisiones: que el rótulo diga la verdad sobre su origen; que la historia se entienda; y que la escritura esté cuidada. Un lector de prueba puede decir dónde se perdió.",
      "Validar no significa pedir que alguien apruebe cualquier cosa. A quien aporta datos se le pregunta por esos datos; a un lector, si se entiende; y si el texto tratara de la lengua o la cultura de un pueblo, a la educadora o el educador tradicional y a la comunidad, que pueden decir también que no se publique.",
      "Al comunicar se indica título, autoría, fecha, tipo de relato y permisos. Si usaste ayuda de otra persona o de una herramienta, también se declara. Un relato inventado puede ser muy bueno sin fingir que es antiguo o tradicional.",
  ],
  vocab=[("rótulo veraz", "etiqueta que dice el origen real"), ("lector de prueba", "quien lee antes para dar observaciones"), ("créditos", "reconocimiento de aportes"), ("validación", "revisión por quien tiene conocimiento o derecho"), ("versión final", "texto que se comparte")],
  worked=[
      W("Corregir el rótulo", B6, ["Leo lo inventó hace una semana.", "«Cuento tradicional de la zona» es falso."], "«Cuento inventado por Leo»."),
      W("Usar al lector de prueba", "Nina pregunta: «¿Quién hizo la caja?, ¿todos?». ¿Qué mejoras?", ["La duda está en la tercera acción.", "Se puede precisar quiénes y cómo."], "«Tres niñas y dos niños juntaron libros en una caja»."),
  ],
  mistakes=[
      M("Llamar «tradicional» al relato para que parezca importante.", "Engaña sobre su origen.", "Usa un rótulo veraz."),
      M("Aceptar todos los comentarios sin pensar.", "La autoría implica decidir.", "Responde cada observación: la tomo o no, y por qué."),
  ],
  R=S((B6 + " ¿Qué parte del encabezado es falsa?", "Que sea un cuento tradicional de la zona", "Leo lo inventó hace una semana."),
      ("En «La biblioteca ambulante», ¿qué día llegaba la furgoneta?", "Los martes", "Es la costumbre inicial."),
      ("¿Cómo se llama quien lee antes de publicar para señalar dudas?", "Lector de prueba", "Su tarea es observar el borrador.")),
  C=S(("¿Qué se revisa con un lector de prueba? A) si la historia se entiende B) si el relato es antiguo C) quién es dueño de la lengua", "A", "Puede decir dónde se confundió."),
      ("Verdadero o falso: quien valida puede responder que un texto no debe publicarse.", "Verdadero", "Validar incluye poder decir que no."),
      ("¿Qué falta en los créditos «Título: La biblioteca ambulante. Autor: Leo»? A) fecha y tipo de relato B) número de página del cuaderno C) edad de los lectores", "A", "Ambos datos sitúan el texto.")),
  A=S(('¿Qué encabezado es veraz para el borrador de Leo? A) «Antiguo cuento de la zona, recogido por Leo» B) «La biblioteca ambulante. Cuento inventado por Leo» C) «La biblioteca ambulante. Historia real del barrio»', 'B', 'Declara el origen real del texto.'),
      ("Su hermana le sugirió el final. ¿Qué agrega Leo en los créditos?", "Que su hermana aportó la idea del final", "Los aportes se reconocen."),
      ("Un lector no entiende por qué no llegó la furgoneta. ¿Qué puede decidir Leo? A) explicarlo o dejarlo abierto a propósito B) borrar el cuento C) responderle que el cuento está claro y que lo lea otra vez", "A", "El autor decide con el comentario a la vista.")),
  Z=S(("¿Qué daño puede causar que un relato inventado circule como tradicional de un lugar?", "Hacer creer cosas falsas sobre la gente de ese lugar", "Los lectores confían en el rótulo."),
      ("¿A quién preguntarías si el relato de otro compañero usara palabras de una lengua originaria sin fuente? A) a nadie B) pediría la fuente y consultaría al educador tradicional C) a un lector cualquiera", "B", "Ni la fuente ni la lengua se dan por supuestas.")),
  D=S(('Leo escribió hoy una ficción, con idea final de su hermana, autorizada para el mural. ¿Qué créditos están completos? A) «La biblioteca ambulante, por Leo» B) «La biblioteca ambulante. Cuento tradicional, para publicar libremente» C) «La biblioteca ambulante. Ficción de Leo, escrita hoy; idea final de su hermana; solo para el mural»', 'C', 'Incluye tipo, autoría, fecha, aporte y alcance.'),
      ('Leo tiene dos preguntas: «¿en qué parte te perdiste?» y «¿puedo mencionar tu idea?». ¿A quién hace cada una? A) la primera al lector de prueba y la segunda a su hermana B) la primera a su hermana y la segunda al lector de prueba C) ambas a cualquier persona del curso', 'A', 'Cada persona responde lo que le corresponde.')),
  context=S(("La biblioteca escolar quiere guardar los relatos del curso en un estante «Cuentos del territorio». ¿Qué pides para el de Leo?", "Que lleve el rótulo de ficción inventada o vaya en otro estante", "El nombre del estante podría sugerir un origen falso.")),
  selfcheck=S(('Un cuento inventado la semana pasada, ¿puede rotularse como antiguo?', 'No', 'El lector creería un origen falso.'),
              ('Un compañero te propuso el título. ¿En qué parte de la publicación lo anotas?', 'En los créditos', 'Ahí se reconocen los aportes.'),
              ("¿Puedo publicar si quien corresponde dijo que no?", "No", "La negativa se respeta.")),
  task=T("Toma un relato tuyo de esta unidad (o el de Leo corregido), pásalo por un lector de prueba o una relectura en voz alta y entrega la versión final con créditos y dos cambios justificados.",
         "Cambié «los niños» por cinco niños para que se entienda quiénes.",
         ["Rótulo veraz.", "Dos cambios explicados.", "Créditos completos."], "Versión final y notas.",
         ["Fingir origen tradicional.", "Omitir ayudas."], "Revisar que cada crédito corresponda a un aporte real."),
  reinforce="Lee tu relato en voz alta y marca donde te detienes.",
  extend="Prepara una contratapa de tres líneas sin exagerar el origen.")

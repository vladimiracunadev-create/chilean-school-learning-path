"""Cuaderno del estudiante, 7.º básico, Lengua Indígena, OF G: escritura sobre vivencias familiares y sociales.

Personas, barrios y textos inventados. Las palabras en lengua originaria se copian del diccionario con `cita()`.
"""
from __future__ import annotations

from li_common import L, M, T, W, cita, ex

OA = "LI07 OF G"
MAT = "Lápiz y hojas. Todos los textos que se necesitan están escritos aquí y son inventados."

# --- clase 1
F1 = ("Ficha de escritura (inventada). Autora: Marta, 12 años. Vivencia: la jornada en que su cuadra pintó los bancos de la plaza. "
      "Lectores: el curso. Fuente: lo que ella vio y lo que le contó don Raúl, vecino. Permiso: don Raúl aceptó que se escriba su nombre; no aceptó que se cuente dónde vive.")
L(OA, 1, materials=MAT,
  use="Aprenderé a preparar un texto sobre una vivencia: qué contaré, para quién, con qué fuentes y con qué permisos.",
  prior=["Sé contar algo que viví en orden.", "Sé que lo que otra persona me cuenta no es lo mismo que lo que yo vi."],
  explain=[
      "Una vivencia es algo que una persona o un grupo vivió: una jornada en la cuadra, una feria, un viaje corto, una reunión. Escribir sobre ella no es solo recordar. Antes hay que decidir el propósito, quiénes leerán y qué parte de lo ocurrido se puede contar.",
      "Cuando la vivencia involucra a otras personas, ellas tienen derecho a decidir qué se publica. Pedir permiso es parte del trabajo de escribir. Si alguien dice que no, se respeta y se escribe sobre otra cosa o se omite ese detalle. Nadie está obligado a contar asuntos de su familia: una experiencia de la escuela sirve igual.",
      "Escribir sobre vivencias situadas en un pueblo y un territorio reales se hace junto a quienes pueden enseñarlo. Eso no se aprende aquí. Practicamos con vivencias inventadas la habilidad de situar un texto antes de escribirlo.",
  ],
  vocab=[("vivencia", "experiencia que alguien vivió"), ("propósito", "para qué se escribe"), ("destinatario", "quién leerá el texto"), ("fuente", "persona o registro que entrega un dato"), ("permiso", "autorización para contar o publicar algo")],
  worked=[
      W("Leer la ficha antes de escribir", F1 + " ¿Qué puede poner Marta sobre don Raúl?", ["La ficha dice que aceptó que aparezca su nombre.", "También dice que no aceptó contar dónde vive.", "Lo demás que ella vio de la jornada puede escribirlo."], "Puede nombrarlo, pero no decir dónde vive."),
      W("Elegir el propósito", "Marta quiere que otras cuadras se animen a pintar sus bancos. ¿Informar, convencer o solo guardar un recuerdo?", ["Busca que otras personas hagan algo.", "Eso va más allá de informar o recordar."], "Su propósito es convencer, así que debe dar razones."),
  ],
  mistakes=[
      M("Empezar a escribir sin saber quién leerá.", "El destinatario cambia las palabras y los detalles que hacen falta.", "Anota primero el propósito y los lectores."),
      M("Poner el nombre de un vecino porque «todos lo conocen».", "Que alguien sea conocido no es un permiso.", "Pregunta antes y respeta la respuesta."),
  ],
  R=[
      ex(F1 + " ¿Para qué lectores escribe Marta?", "Para su curso", "La ficha lo indica en «Lectores»."),
      ex("Lee: «Don Raúl aceptó que se escriba su nombre, pero no que se cuente dónde vive». ¿Qué dato queda fuera del texto?", "Dónde vive don Raúl", "Él no autorizó publicar ese dato."),
      ex("¿Cuál es una vivencia? A) una lista de precios B) la mañana en que el curso ordenó la biblioteca C) la definición de «biblioteca» que aparece en un diccionario escolar", "B", "Es algo que un grupo vivió."),
  ],
  C=[
      ex("Un texto para niños de 1.º básico sobre la jornada de la plaza necesita: A) frases cortas y palabras conocidas B) cifras y términos técnicos C) los mismos detalles que un informe para adultos", "A", "El destinatario determina cómo se escribe."),
      ex("Verdadero o falso: si la vivencia es mía, puedo publicar todo lo que otras personas hicieron o dijeron en ella.", "Falso", "Esas personas deciden qué se publica de ellas."),
      ex("«Escribo para recordar cómo quedó la plaza». ¿Esa frase señala el propósito, la fuente o el permiso?", "El propósito", "Dice para qué se escribe."),
  ],
  A=[
      ex("Elisa quiere contar la feria de su barrio. Ella llegó a las 12:00 y su vecina le dijo que abrió a las 9:00. ¿Cómo debe escribir la hora de apertura? A) «Vi que abrió a las 9:00» B) «Según mi vecina, abrió a las 9:00» C) «Estoy segura de que abrió a las 12:00, porque llegué»", "B", "Ella no lo vio: debe atribuir el dato."),
      ex("Un compañero no quiere que se cuente que se cayó pintando. El texto trata de la jornada. ¿Qué haces? A) lo cuento sin su nombre pero con su polera y su curso B) lo omito C) lo cuento porque es verdad", "B", "No autorizó y el detalle no es necesario."),
      ex("Ordena los pasos: a) escribir el borrador, b) decidir propósito y lectores, c) pedir permiso a quienes aparecerán.", "b, c, a", "Primero se decide, luego se autoriza y después se redacta."),
  ],
  Z=[
      ex("Joaquín escribe una vivencia con tres nombres de vecinos y dice: «No pregunté porque son buenas historias». ¿Qué problema hay?", "Publica sobre otras personas sin su permiso", "El interés de una historia no autoriza a contarla."),
      ex("¿Por qué una vivencia inventada de un barrio no permite decir cómo viven las vivencias las familias de un pueblo indígena? A) porque no es una fuente de ese pueblo B) porque es demasiado corta para describir a muchas familias C) porque no tiene título", "A", "Solo una fuente del propio pueblo puede informar sobre él."),
  ],
  D=[
      ex("Completa la ficha: Elisa quiere avisar a las familias del curso que el sábado hubo una jornada de limpieza y agradecer a quienes fueron. Indica propósito y lectores.", "Propósito: informar y agradecer; lectores: las familias del curso", "Ambos datos están en lo que ella quiere hacer."),
      ex("Dos opciones para escribir: a) la discusión que escuchaste en casa de un amigo; b) el día en que tu curso plantó almácigos, con permiso de quienes aparecen. ¿Cuál escoges y por qué?", "La b, porque es una vivencia propia y autorizada", "La primera expone asuntos ajenos sin permiso."),
  ],
  context=[ex("La revista escolar pide una vivencia con foto. Tienes una foto donde se reconoce a una niña de otro curso. ¿Qué haces antes de enviarla? A) la envío B) pido autorización a ella y a un adulto responsable, o uso otra foto C) solo le pongo un título bonito", "B", "La imagen de una persona requiere autorización.")],
  selfcheck=[ex('Antes de dar por lista tu ficha: ¿basta con saber el tema, o también necesitas propósito y lectores?', 'También propósito y lectores', 'Ellos guían qué y cómo escribir.'), ex('Tu hermana te contó que el acto empezó tarde y tú no estabas. ¿Lo escribes como visto o como contado?', 'Como contado', 'No lo presenciaste tú misma.'), ex('¿Necesita permiso escribir el apodo de un vecino que aparece en tu vivencia?', 'Sí', 'El apodo también permite identificarlo.')],
  task=T("Prepara la ficha de escritura de una vivencia escolar (puede ser: ordenar la sala, una feria del curso o una caminata del colegio): propósito, lectores, fuentes, permisos y un detalle que decidiste no contar.",
         "Vivencia: feria del curso. Propósito: recordar. Lectores: apoderados. Fuentes: yo y Elisa. Permiso: Elisa sí. No cuento: cuánto dinero juntó cada puesto.",
         ["Las cinco partes están completas.", "Cada persona nombrada tiene su permiso anotado.", "El propósito calza con los lectores."],
         "La ficha escrita.", ["Poner «permiso: sí» sin decir de quién.", "Contar asuntos de otras familias."],
         "Revisar si cada nombre tiene autorización y si el propósito es claro."),
  reinforce="Toma la ficha de Marta y cambia los lectores por «vecinos de otra cuadra»: anota qué detalles agregarías.",
  extend="Escribe dos primeras frases de la misma vivencia, una para recordar y otra para convencer.")

# --- clase 2
D2 = ("Diario inventado de Tomás: «Sábado. Fuimos con el curso a la feria de Puente Norte. Vendimos 15 bolsas de compost. "
      "La señora del puesto vecino nos prestó una mesa. A mediodía empezó a llover y guardamos todo. Creo que volveremos el otro mes».")
L(OA, 2, materials=MAT,
  use="Aprenderé a leer un texto sobre una vivencia distinguiendo lo que dice, lo que se puede inferir y lo que no dice.",
  prior=["Sé situar un texto: quién escribe y para quién.", "Sé localizar un dato en un párrafo."],
  explain=[
      "Leer con límites es aceptar que un texto responde algunas preguntas y deja otras abiertas. Un dato explícito está escrito tal cual. Una inferencia es una conclusión que se apoya en pistas del texto, aunque no aparezca con esas palabras. Una suposición no tiene pistas suficientes.",
      "En los textos sobre vivencias aparecen también opiniones y deseos de quien escribe, marcados a veces con «creo», «me pareció» u «ojalá». Esas partes muestran su mirada y no deben leerse como hechos comprobados.",
      "Además, un diario, una carta o una crónica hablan de una situación concreta. No sirven para afirmar cómo es un pueblo entero ni todas las familias. Cuando una vivencia viene de un pueblo indígena real, solo se puede leer con autorización y junto a quienes conocen su contexto; aquí practicamos con textos inventados.",
  ],
  vocab=[("explícito", "dicho directamente en el texto"), ("inferencia", "conclusión apoyada en pistas"), ("suposición", "idea sin pistas suficientes"), ("opinión", "lo que alguien piensa o cree"), ("límite", "lo que el texto no permite afirmar")],
  worked=[
      W("Clasificar tres afirmaciones", D2 + " Clasifica: «vendieron 15 bolsas», «la lluvia terminó la venta», «ganaron mucho dinero».", ["Las 15 bolsas aparecen escritas: explícito.", "Guardaron todo al llover: se infiere que dejaron de vender.", "No hay precios ni ganancias: es suposición."], "Explícito, inferencia y suposición, en ese orden."),
      W("Reconocer una opinión", "En el diario dice «Creo que volveremos el otro mes». ¿Es un hecho?", ["La palabra «creo» muestra que no está confirmado.", "Habla de algo que todavía no ocurre."], "No es un hecho: es una expectativa de Tomás."),
  ],
  mistakes=[
      M("Tratar una suposición como dato.", "El texto no entrega pistas que la sostengan.", "Pregunta qué frase exacta apoya tu idea."),
      M("Concluir «en Puente Norte siempre llueve».", "El diario habla de un solo sábado.", "Limita la afirmación a lo ocurrido ese día."),
  ],
  R=[
      ex(D2 + " ¿Cuántas bolsas de compost vendieron?", "15", "El número está escrito en el diario."),
      ex("En el diario de Tomás se lee: «La señora del puesto vecino nos prestó una mesa». ¿Quién prestó la mesa?", "La señora del puesto vecino", "La oración la nombra directamente."),
      ex("Una carta dice: «Ojalá repitan el taller». ¿La palabra «ojalá» marca un hecho o un deseo?", "Un deseo", "Expresa lo que la persona quiere que ocurra."),
  ],
  C=[
      ex("«Carla llegó empapada y con el paraguas roto». ¿Qué se puede inferir? A) que llovió o hubo mal tiempo B) que compró el paraguas ese día C) que vive lejos", "A", "Las pistas apuntan al tiempo que hacía."),
      ex("Verdadero o falso: una inferencia necesita al menos una pista del texto.", "Verdadero", "Sin pistas es solo una suposición."),
      ex("Crónica: «El taller de bicicletas terminó a las 17:00». ¿Permite saber cuántas personas asistieron?", "No", "La frase solo informa la hora de término."),
  ],
  A=[
      ex("Mensaje: «Llevamos 20 sillas a la reunión y faltaron; varios quedaron de pie». Clasifica «asistieron más de 20 personas»: explícito, inferencia o suposición.", "Inferencia", "Si faltaron sillas, había más personas que asientos."),
      ex("Sobre el mensaje «El curso pintó el mural el viernes», ¿cuál es una suposición? A) pintaron un mural B) fue un viernes C) el mural quedó precioso", "C", "Nada en la frase describe el resultado."),
      ex('Un texto dice: «Me pareció que el recorrido fue largo». ¿Qué línea de resumen no convierte la impresión en hecho? A) «El recorrido fue largo» B) «Fue un recorrido larguísimo que cansó a todas las personas» C) «A quien escribe le pareció largo el recorrido»', 'C', 'Conserva que se trata de una impresión personal.'),
  ],
  Z=[
      ex("Dos lectores discuten el diario de Tomás: Ana dice «volverán»; Bruno dice «Tomás cree que volverán». ¿Quién respeta el texto y por qué?", "Bruno, porque conserva que es una creencia", "El diario no confirma el regreso."),
      ex("Un blog inventado cuenta la huerta de una sola familia. ¿Qué afirmación excede sus límites? A) esa familia riega temprano B) todas las familias de la región riegan temprano C) el blog habla de una huerta", "B", "Una experiencia no representa a toda una región."),
  ],
  D=[
      ex("Lee: «Salimos a las 8:00. El bus se detuvo media hora por un arreglo en el camino. Llegamos tarde a la visita». ¿Cuál es la causa del atraso según el texto?", "La detención del bus por un arreglo en el camino", "Es el único hecho que explica el retraso."),
      ex('¿Cuál de estas preguntas NO se puede responder con el diario de Tomás? A) ¿cuánto costaba cada bolsa? B) ¿quién les prestó una mesa? C) ¿cuándo empezó a llover?', 'A', 'El diario no menciona ningún precio.'),
  ],
  context=[ex("Te piden resumir el diario de Tomás para el mural del curso. ¿Cuál resumen respeta sus límites? A) «El curso ganó mucho en la feria y volverá» B) «El curso vendió 15 bolsas de compost y guardó todo cuando llovió» C) «Las ferias al aire libre siempre se suspenden cuando se pone a llover»", "B", "Incluye solo hechos escritos.")],
  selfcheck=[ex('Si una idea tuya no tiene ninguna pista en el texto, ¿cómo la llamas?', 'Suposición', 'Nada escrito la sostiene.'), ex('Al escribir «se nota que estaban apurados», ¿qué debes poder mostrar?', 'La pista del texto que lo indica', 'Una inferencia se justifica con pistas.'), ex('¿Un texto corto sobre una tarde permite saber cómo es todo un año?', 'No', 'Informa solo sobre esa tarde.')],
  task=T("Con el diario de Tomás, haz una tabla con dos datos explícitos, una inferencia con su pista, una opinión y dos preguntas sin respuesta en el texto.",
         "Inferencia: dejaron de vender. Pista: guardaron todo al llover.",
         ["Los datos coinciden con el diario.", "La inferencia tiene pista.", "Las preguntas no se responden con el texto."],
         "La tabla completa.", ["Anotar como dato algo imaginado.", "Dar inferencias sin pista."],
         "Pedir que señale la frase que sostiene cada fila."),
  reinforce="Subraya en el diario de Tomás los hechos y encierra la opinión.",
  extend="Agrega al diario dos frases que respondan una de tus preguntas y marca que las inventaste tú.")

# --- clase 3
C3 = ("Relato inventado de Rosa: «Como la sede se quedó sin luz, la junta de vecinos de Los Aromos trasladó la once solidaria a la escuela. "
      "Primero avisaron por la radio del barrio; después, cada familia llevó algo. Gracias a eso, la actividad se hizo el mismo día».")
L(OA, 3, materials=MAT,
  use="Aprenderé a reconocer y escribir relaciones dentro de una vivencia social: quiénes participan, cuándo, por qué y con qué resultado.",
  prior=["Sé distinguir datos e inferencias.", "Sé ordenar hechos en el tiempo."],
  explain=[
      "Una vivencia social se entiende cuando se ven sus relaciones: quién hizo algo con quién, qué ocurrió antes y qué después, y qué hecho provocó otro. Una lista de acciones sueltas no muestra eso.",
      "Los conectores ayudan. «Primero», «luego» y «después» ordenan el tiempo. «Porque», «como» y «ya que» introducen una causa. «Por eso», «así que» y «gracias a eso» introducen una consecuencia. «Aunque» y «pero» marcan un contraste. Elegir mal el conector cambia lo que se está diciendo.",
      "Que dos hechos ocurran seguidos no significa que uno cause el otro. Además, las relaciones que muestra un relato son las de ese caso. En un pueblo real, las formas de organizarse y de ayudarse las explican sus propias personas; no se deben suponer.",
  ],
  vocab=[("relación", "vínculo entre personas, hechos o ideas"), ("conector", "palabra que une ideas e indica cómo se relacionan"), ("causa", "por qué ocurre algo"), ("consecuencia", "lo que resulta de algo"), ("secuencia", "orden de los hechos en el tiempo")],
  worked=[
      W("Mapear causa y consecuencia", C3 + " ¿Cuál es la causa del traslado y cuál la consecuencia de la organización?", ["«Como la sede se quedó sin luz» da la causa.", "«Gracias a eso» introduce el resultado.", "El resultado fue hacer la actividad el mismo día."], "Causa: falta de luz. Consecuencia: la once se hizo igual el mismo día."),
      W("Unir con el conector justo", "Une: «Llovía. Hicimos la feria bajo el alero».", ["La lluvia pudo impedir la feria, pero se hizo.", "Hay causa del cambio de lugar."], "«Como llovía, hicimos la feria bajo el alero»."),
  ],
  mistakes=[
      M("Usar «porque» para indicar una consecuencia: «Se cortó la luz porque trasladamos la once».", "Invierte causa y resultado.", "Escribe «Trasladamos la once porque se cortó la luz»."),
      M("Encadenar todo con «y... y... y».", "No permite saber cómo se relacionan los hechos.", "Cambia al menos algunos «y» por conectores de tiempo o causa."),
  ],
  R=[
      ex(C3 + " ¿Qué ocurrió primero: el aviso por radio o que las familias llevaran algo?", "El aviso por radio", "El relato usa «primero» y «después»."),
      ex("¿Qué conector introduce una causa? A) por eso B) ya que C) después", "B", "«Ya que» explica el motivo."),
      ex("En «La cancha estaba mojada, así que jugamos en el gimnasio», ¿cuál es la consecuencia?", "Jugar en el gimnasio", "«Así que» presenta el resultado."),
  ],
  C=[
      ex("«Aunque faltaron mesas, todos comieron». ¿Qué relación marca «aunque»? A) contraste B) orden temporal C) causa", "A", "Presenta un obstáculo que no impidió el hecho."),
      ex("Verdadero o falso: si Pedro llegó y luego se cortó la luz, Pedro causó el corte.", "Falso", "El orden temporal no demuestra causa."),
      ex("Completa con «por eso» o «porque»: «Nadie trajo llaves; ___ esperamos afuera».", "por eso", "Introduce el resultado del olvido."),
  ],
  A=[
      ex('La frase «El puente estaba cerrado porque dimos un rodeo» está al revés. ¿Cuál la corrige? A) «Dimos un rodeo, así que el puente estaba cerrado» B) «Dimos un rodeo porque el puente estaba cerrado» C) «Aunque dimos un rodeo, el puente estaba cerrado»', 'B', 'El cierre del puente es la causa del rodeo.'),
      ex("Ordena: a) Por eso se agotó el pan. b) La feria abrió a las 10:00. c) Después llegaron dos cursos completos.", "b, c, a", "La llegada masiva explica que se agotara el pan."),
      ex("«Hugo, que coordina la biblioteca, prestó la sala al club de ajedrez». ¿Qué relación une a Hugo con el club?", "Les prestó la sala", "La oración muestra la acción entre ambos."),
  ],
  Z=[
      ex("Un texto dice: «Desde que pintaron la sede, va más gente; la pintura es la causa». En ese mes también empezó un taller gratuito. ¿Qué falla?", "Atribuye la asistencia a la pintura sin descartar el taller", "Hay otra causa posible."),
      ex("¿Cuál muestra mejor las relaciones? A) «Hubo lluvia. Hubo carpa. Hubo comida» B) «Como llovió, pusimos una carpa y así pudimos servir la comida» C) «Hubo lluvia y hubo carpa y además hubo comida para toda la gente»", "B", "Enlaza causa y resultado."),
  ],
  D=[
      ex('Hechos: se rompió la llave de agua, avisamos al encargado y esa tarde no se regó. ¿Qué versión muestra bien causa y consecuencia? A) «Como se rompió la llave, avisamos al encargado; mientras la arreglaban, no hubo riego» B) «Se rompió la llave porque no hubo riego; por eso avisamos» C) «Avisamos al encargado, así que se rompió la llave y no hubo riego»', 'A', 'La rotura provoca el aviso y deja sin riego.'),
      ex('En el relato de Rosa, ¿qué dato permitiría saber si el aviso por radio fue lo que reunió a las familias? A) a qué hora se cortó la luz B) qué comida decidió llevar cada familia a la escuela C) por qué medio se enteraron quienes fueron', 'C', 'Sin ese dato la relación no está comprobada.'),
  ],
  context=[ex("La junta de vecinos quiere repetir lo que funcionó. Según el relato de Rosa, ¿qué dos acciones ayudaron a hacer la once el mismo día?", "Avisar por la radio del barrio y que cada familia llevara algo", "Son las acciones previas a «gracias a eso».")],
  selfcheck=[ex('En «No salimos porque granizó», ¿cuál es la causa?', 'Que granizó', 'La palabra «porque» la introduce.'), ex('¿Qué conector usarías para sumar un resultado: «por eso» o «aunque»?', 'por eso', 'Presenta lo que resulta.'), ex('Sonó el timbre y después empezó a llover. ¿El timbre causó la lluvia?', 'No', 'Solo ocurrieron uno tras otro.')],
  task=T("Escribe un párrafo de 6 a 8 oraciones sobre una vivencia colectiva (opciones: preparar un acto escolar, limpiar una plaza, organizar un campeonato) con un conector de tiempo, uno de causa, uno de consecuencia y uno de contraste, subrayados.",
         "«Primero juntamos escobas. Como faltaban, la escuela prestó tres; por eso terminamos antes, aunque hacía calor».",
         ["Usa los cuatro tipos de conector.", "Las causas son razonables.", "Se entiende quién hizo qué."],
         "El párrafo subrayado.", ["Usar «porque» para una consecuencia.", "Mencionar personas sin permiso."],
         "Pedir que explique la relación que indica cada conector."),
  reinforce="Haz un esquema con flechas del relato de Rosa.",
  extend="Reescribe el relato empezando por el resultado sin perder las relaciones.")

# --- clase 4
N4 = ("Notas inventadas de una entrevista a don Ernesto, encargado del huerto escolar (autorizó citarlo): "
      "«Empezamos el huerto hace dos años. Al principio no crecía casi nada. Lo que más me gusta es ver a los niños regar». Dato visto por ti: hoy hay seis bancales.")
L(OA, 4, materials=MAT,
  use="Aprenderé a escribir un texto sobre una vivencia atribuyendo cada dato y eligiendo el tipo de texto que sirve al propósito.",
  prior=["Sé reconocer relaciones de causa y tiempo.", "Sé que un permiso autoriza un uso determinado."],
  explain=[
      "Atribuir es decir de dónde viene cada información. Una cita textual copia las palabras exactas entre comillas. Una paráfrasis dice la idea con tus palabras y también nombra a quien la aportó. Lo que observaste se escribe como observación propia.",
      "El tipo de texto depende del propósito. Una carta se dirige a alguien; una invitación entrega qué, cuándo y dónde; una noticia responde qué pasó, quién, cuándo y dónde; una crónica narra en orden e incluye la mirada de quien escribe.",
      "No se puede poner entre comillas algo que la persona no dijo, ni mejorar sus palabras dentro de la cita. Tampoco se agregan saludos o expresiones en una lengua originaria de memoria: si se quiere incluir una voz, debe venir de una fuente declarada, como " + cita(7, "quechua", "Rimay") + ". Saber esa fila no enseña a hablar la lengua.",
  ],
  vocab=[("atribuir", "indicar de quién viene un dato o idea"), ("cita textual", "palabras exactas entre comillas"), ("paráfrasis", "idea ajena dicha con palabras propias"), ("crónica", "relato ordenado de hechos con la mirada de quien escribe"), ("invitación", "texto que convoca e informa qué, cuándo y dónde")],
  worked=[
      W("Cita, paráfrasis y observación", N4 + " Escribe una oración de cada tipo.", ["Cita: copia exacta entre comillas con su nombre.", "Paráfrasis: la idea con otras palabras y el nombre.", "Observación: lo que viste tú."], "«Al principio no crecía casi nada», contó don Ernesto. Según él, el huerto tiene dos años. Hoy conté seis bancales."),
      W("Escoger el tipo de texto", "Quieres convocar a las familias a la cosecha del viernes a las 15:00 en el huerto.", ["El propósito es convocar.", "Hacen falta actividad, día, hora y lugar."], "Corresponde una invitación con esos cuatro datos."),
  ],
  mistakes=[
      M("Escribir: don Ernesto dijo «el huerto es lo mejor de la escuela».", "Esa frase no está en las notas.", "Pon entre comillas solo lo que dijo literalmente."),
      M("Presentar como tuya la idea de que al principio no crecía nada.", "Tú no estabas; la información es de él.", "Agrega «según don Ernesto»."),
  ],
  R=[
      ex(N4 + " ¿Qué dato de las notas es una observación tuya?", "Que hoy hay seis bancales", "Las notas lo marcan como visto por ti."),
      ex("¿Qué signos encierran una cita textual en español? A) paréntesis B) comillas C) puntos suspensivos", "B", "Las comillas marcan palabras exactas."),
      ex("Una invitación a un acto dice la actividad y el día, pero no el lugar ni la hora. ¿Qué dos datos faltan?", "Lugar y hora", "Sin ellos nadie puede llegar."),
  ],
  C=[
      ex("¿Cuál es una paráfrasis de «Al principio no crecía casi nada»? A) «Al principio no crecía casi nada» B) Don Ernesto contó que los primeros cultivos prosperaron muy poco C) El huerto creció enseguida", "B", "Conserva la idea con otras palabras y la atribuye."),
      ex("Verdadero o falso: una paráfrasis no necesita nombrar a la fuente porque cambia las palabras.", "Falso", "La idea sigue siendo de quien la aportó."),
      ex(cita(7, "quechua", "Rimay") + ". ¿Qué se puede afirmar con esta fila: su significado o cómo se pronuncia?", "Su significado", "La fila no entrega pronunciación."),
  ],
  A=[
      ex('Don Ernesto te contó cuándo empezó el huerto; tú no estabas. ¿Cómo lo escribes? A) «Vi empezar el huerto hace dos años» B) «Según don Ernesto, el huerto empezó hace dos años» C) «Todo el mundo sabe que el huerto empezó hace dos años exactos»', 'B', 'El dato queda unido a su fuente real.'),
      ex("Quieres agradecer por escrito a don Ernesto por la entrevista. ¿Qué texto conviene? A) noticia B) carta C) invitación", "B", "Una carta se dirige a una persona."),
      ex("Transforma en cita textual: Don Ernesto dijo que lo que más le gusta es ver regar a los niños.", "Don Ernesto dijo: «Lo que más me gusta es ver a los niños regar»", "La cita copia las palabras de las notas."),
  ],
  Z=[
      ex("Don Ernesto autorizó citarlo en el diario mural. Un compañero quiere subir la entrevista a una red social. ¿Qué corresponde?", "Pedir un nuevo permiso", "La autorización era para otro uso."),
      ex("Una noticia dice: «Los niños adoran el huerto». Las notas solo recogen la opinión de don Ernesto. ¿Qué problema tiene?", "Afirma algo de los niños sin fuente", "Nadie entrevistó a los niños."),
  ],
  D=[
      ex('Datos: hoy contaste seis bancales; los dos años de funcionamiento los contó don Ernesto. ¿Qué primera oración de noticia atribuye bien? A) «Según don Ernesto, el huerto tiene seis bancales y yo recuerdo que nació hace dos años» B) «El huerto, que todos saben que tiene dos años, cuenta con seis bancales» C) «El huerto escolar, que según don Ernesto funciona hace dos años, tiene hoy seis bancales»', 'C', 'Atribuye lo contado y deja lo observado como propio.'),
      ex("En «Según don Ernesto, hoy hay seis bancales», ¿qué está mal si tú los contaste?", "Atribuye a otra persona una observación propia", "La fuente debe ser la verdadera."),
  ],
  context=[ex("El diario mural pide una crónica breve del huerto. ¿Cuál comienzo es adecuado? A) «Querido señor Ernesto:» B) «Entré al huerto una mañana y conté seis bancales» C) «Viernes a las 15:00 en el huerto de la escuela: no faltes»", "B", "Narra en orden desde la mirada de quien escribe.")],
  selfcheck=[ex('Si copias las palabras exactas de alguien, ¿qué dos cosas agregas?', 'Comillas y su nombre', 'Así queda marcada la cita.'), ex('Si dices la idea de otra persona con tus palabras, ¿debes nombrarla?', 'Sí', 'La idea sigue siendo suya.'), ex('Para convocar a una reunión, ¿escribes una crónica o una invitación?', 'Una invitación', 'Su propósito es convocar.')],
  task=T("Escribe una crónica de 8 a 10 líneas sobre el huerto con las notas de don Ernesto: una cita textual, una paráfrasis y una observación.",
         "«Seis bancales verdes me recibieron. Según don Ernesto, todo partió hace dos años».",
         ["Incluye los tres tipos de información.", "Las citas son exactas.", "No agrega datos ni voces sin fuente."],
         "La crónica.", ["Inventar frases del entrevistado.", "Olvidar quién aportó un dato."],
         "Comparar cada comilla con las notas."),
  reinforce="Copia las notas y marca con tres colores qué es cita, qué paráfrasis posible y qué observación.",
  extend="Convierte la crónica en una invitación a visitar el huerto sin perder la atribución.")

# --- clase 5
V5 = ("Dos versiones inventadas de la misma jornada. Versión de Ana: «La limpieza del canal empezó temprano. Fue agotadora, pero quedó despejado hasta el puente». "
      "Versión de Luis: «Llegué a las 11:00. Me divertí clasificando botellas. Quedaron bolsas sin retirar».")
L(OA, 5, materials=MAT,
  use="Aprenderé a comparar dos escritos sobre una misma vivencia sin decidir que una persona o una forma de contar vale más.",
  prior=["Sé atribuir citas y paráfrasis.", "Sé separar hechos y opiniones."],
  explain=[
      "Dos personas pueden vivir lo mismo y escribirlo distinto porque llegaron a otra hora, hicieron otra tarea o dan importancia a otras cosas. Las diferencias no prueban que alguien mienta.",
      "Para contrastar conviene usar los mismos criterios para ambas versiones: qué hechos cuenta, desde dónde mira, qué siente u opina y qué deja fuera. Luego se anota en qué coinciden, en qué se complementan y en qué se contradicen de verdad.",
      "Contrastar sin jerarquizar significa no concluir que una versión es mejor por ser más larga, más formal o por usar una lengua u otra. Esto vale también entre pueblos y culturas: se comparan situaciones concretas con sus fuentes, no se ordenan en superiores e inferiores. Sí se puede revisar si un dato está bien respaldado.",
  ],
  vocab=[("versión", "forma en que alguien cuenta algo"), ("coincidencia", "lo que ambas dicen"), ("complemento", "dato que una aporta y la otra no menciona"), ("contradicción", "afirmaciones que no pueden ser ciertas a la vez"), ("jerarquizar", "ordenar algo como superior o inferior")],
  worked=[
      W("Comparar con el mismo criterio", V5 + " ¿Se contradicen «quedó despejado hasta el puente» y «quedaron bolsas sin retirar»?", ["La primera habla del canal.", "La segunda habla de las bolsas.", "Un canal puede quedar despejado y las bolsas esperar retiro."], "No se contradicen: se complementan."),
      W("Explicar una diferencia", "Ana cuenta que empezaron temprano y Luis no dice nada de eso. ¿Por qué?", ["Luis llegó a las 11:00.", "No presenció el inicio."], "La hora de llegada explica que su versión no incluya el comienzo."),
  ],
  mistakes=[
      M("Concluir que Ana miente porque Luis se divirtió y ella se cansó.", "Son sensaciones personales distintas.", "Anota cada sensación con su autor."),
      M("Decir que la versión de Ana es superior porque es más ordenada.", "El orden no la hace más verdadera.", "Compara los datos y su respaldo."),
  ],
  R=[
      ex(V5 + " ¿A qué hora llegó Luis?", "A las 11:00", "Su versión lo dice al comienzo."),
      ex("Ana escribe que la jornada fue agotadora y Luis que se divirtió. ¿Son hechos medibles o experiencias personales?", "Experiencias personales", "Cada uno describe cómo lo vivió."),
      ex("Cuando dos versiones dicen lo mismo, hay: A) contradicción B) coincidencia C) omisión", "B", "Comparten la misma información."),
  ],
  C=[
      ex("¿Qué par es una contradicción verdadera? A) «empezó a las 9» y «empezó a las 11» B) «hacía frío» y «llevé gorro» C) «limpié» y «Eva clasificó»", "A", "Un mismo inicio no puede tener dos horas."),
      ex("Verdadero o falso: si una versión omite algo, entonces lo niega.", "Falso", "Callar un dato no es afirmar lo contrario."),
      ex("Para comparar justo dos relatos conviene: A) usar distintos criterios B) hacer las mismas preguntas a ambos C) elegir primero el relato favorito y después buscarle razones", "B", "Los mismos criterios evitan favorecer a uno."),
  ],
  A=[
      ex("Versión 1: «La rifa juntó fondos para pelotas». Versión 2: «En la rifa atendí con mi hermano». ¿Coinciden, se complementan o se contradicen?", "Se complementan", "Aportan datos distintos y compatibles."),
      ex("Un acta dice «asistieron 30» y una carta dice «fuimos como 50». ¿Qué haces? A) saco el promedio, 40, y lo publico como la asistencia B) informo ambas cifras con su fuente y busco un registro C) elijo la mayor", "B", "La diferencia se declara y se verifica."),
      ex('Alguien escribió: «Mi abuelo contó la feria bien y la vecina mal». ¿Cuál la reescribe sin jerarquizar? A) «Mi abuelo y la vecina destacaron cosas distintas de la feria» B) «Mi abuelo contó la feria mejor que la vecina» C) «La vecina también contó la feria, aunque su relato tiene menos valor»', 'A', 'Describe la diferencia sin calificar a las personas.'),
  ],
  Z=[
      ex("Una compañera afirma: «El texto escrito siempre es más confiable que lo contado de viva voz». ¿Por qué no basta el formato?", "Porque la confiabilidad depende de la fuente y su respaldo", "Un escrito también puede equivocarse."),
      ex("Luis no vio el inicio. ¿Para qué dato conviene más Ana? A) cuándo empezó B) qué le divirtió a Luis C) a qué hora llegó él", "A", "Ella estuvo desde temprano."),
  ],
  D=[
      ex('¿Qué oración integra a Ana y a Luis sobre el final del canal? A) «El canal quedó despejado y sin bolsas» B) «Según Ana, el canal quedó despejado hasta el puente; Luis agrega que quedaron bolsas sin retirar» C) «Ana se equivocó, porque Luis vio bolsas sin retirar»', 'B', 'Une ambos datos y conserva quién dijo cada uno.'),
      ex('¿Qué pregunta sirve para saber qué pasó después con las bolsas? A) ¿quién se divirtió clasificando botellas? B) ¿a qué hora empezó la limpieza? C) ¿quién retiró las bolsas y cuándo?', 'C', 'Ninguna de las dos versiones cubre lo posterior.'),
  ],
  context=[ex("El boletín solo permite una frase sobre cómo se sintió la gente. ¿Cuál es fiel? A) «Todos lo pasaron muy bien, aunque algunos terminaron cansados» B) «Ana la encontró agotadora y Luis divertida» C) «Fue una tortura»", "B", "Conserva las dos experiencias sin generalizar.")],
  selfcheck=[ex('Una versión menciona la colación y la otra no. ¿Hay contradicción?', 'No', 'Una omisión no niega el dato.'), ex('¿Qué haces primero para comparar dos relatos: fijar criterios o elegir ganador?', 'Fijar criterios', 'Se comparan sin jerarquizar.'), ex('«A mí me aburrió». ¿Cómo la incluyes en una síntesis?', 'Atribuida a quien la dijo', 'Es una experiencia personal.')],
  task=T("Haz un cuadro de Ana y Luis (hechos, sensaciones, omisiones) y redacta un párrafo que reúna ambas versiones con autoría.",
         "Coinciden en que hubo limpieza; difieren en lo que destacan.",
         ["El cuadro usa los mismos criterios.", "El párrafo atribuye cada dato.", "No califica a ninguna persona."],
         "Cuadro y párrafo.", ["Mezclar las voces.", "Convertir una sensación en hecho general."],
         "Revisar que cada frase tenga autor."),
  reinforce="Marca con un signo igual las coincidencias y con un signo más los complementos.",
  extend="Escribe una tercera versión desde quien retira las bolsas, rotulada como inventada por ti.")

# --- clase 6
B6 = ("Borrador inventado: «El sabado fuimos a la plaza. Doña Irma que vive en la casa verde nos regaló jugo. "
      "Todas las familias del barrio participaron. Fue entretenido».")
L(OA, 6, materials=MAT,
  use="Aprenderé a revisar, validar y compartir un texto sobre una vivencia antes de publicarlo.",
  prior=["Sé comparar versiones.", "Sé atribuir datos y pedir permiso."],
  explain=[
      "Un borrador no es el texto final. Revisarlo tiene capas: primero si el contenido es cierto y está autorizado; luego si se entiende y está bien ordenado; al final, ortografía y puntuación. Empezar por las tildes deja sin mirar los problemas más serios.",
      "Validar es preguntar a quienes pueden confirmar o corregir: las personas que aparecen, quien aportó los datos y, si el texto trata de un pueblo indígena, la educadora o el educador tradicional y la comunidad. Una aprobación del curso no reemplaza la de ellos.",
      "Antes de compartir se anota autoría, fecha, fuentes y permisos, y se decide el medio. Un mural escolar y una página abierta no tienen el mismo alcance. Si alguien retira su permiso o aparece un error, se corrige o se retira el texto.",
  ],
  vocab=[("borrador", "versión que todavía se puede cambiar"), ("revisar", "leer para detectar y corregir problemas"), ("validar", "confirmar con quien tiene conocimiento o derecho"), ("autoría", "quién escribió"), ("alcance", "hasta dónde llega lo publicado")],
  worked=[
      W("Revisar por capas", B6 + " ¿Qué se revisa primero?", ["La casa verde identifica dónde vive doña Irma.", "«Todas las familias» no está comprobado.", "La falta de tilde se arregla al final."], "Primero se quita el dato de la casa y se limita la generalización."),
      W("Pedir una validación útil", "Quieres que doña Irma revise la mención.", ["Muestra la frase exacta.", "Di dónde se publicará.", "Pregunta si autoriza y si cambiaría algo."], "«Quiero publicar en el mural: “Doña Irma nos regaló jugo”. ¿Lo autoriza o desea cambiarlo?»."),
  ],
  mistakes=[
      M("Publicar y pedir permiso después.", "Lo publicado ya fue leído.", "Pregunta antes de compartir."),
      M("Preguntar solo «¿está bonito?».", "No confirma datos ni permisos.", "Pregunta por datos concretos y por la autorización."),
  ],
  R=[
      ex(B6 + " ¿Qué palabra lleva falta de tilde?", "«sabado» debe ser «sábado»", "Es una palabra esdrújula."),
      ex("¿Quién escribió el texto? Ese dato se llama: A) alcance B) autoría C) permiso", "B", "La autoría identifica a quien escribe."),
      ex("Antes de poner en el mural una foto y el nombre de un vecino, ¿qué se necesita?", "Su autorización", "Imagen y nombre son datos de esa persona."),
  ],
  C=[
      ex("¿Qué capa se revisa primero? A) márgenes B) veracidad y permisos C) tildes", "B", "Un dato falso o sin permiso es lo más grave."),
      ex("Verdadero o falso: si al curso le gusta un texto sobre un pueblo indígena, queda validado.", "Falso", "El curso no tiene ese conocimiento ni esa autoridad."),
      ex("¿Qué publicación tiene mayor alcance: una página abierta en internet o una hoja en la sala?", "La página abierta en internet", "Puede leerla cualquier persona."),
  ],
  A=[
      ex('Solo viste a las familias de tu cuadra. ¿Qué reemplaza a «Todas las familias del barrio participaron»? A) «Participaron familias de mi cuadra» B) «Casi todo el barrio participó» C) «Las familias de este barrio siempre participan»', 'A', 'La frase se ajusta a lo observado.'),
      ex('¿Qué versión de «Doña Irma que vive en la casa verde nos regaló jugo» cuida sus datos, si autorizó su nombre? A) «Doña Irma, de la casa verde, nos regaló jugo» B) «Doña Irma nos regaló jugo» C) «La señora de la casa verde nos regaló jugo»', 'B', 'Quita la señal de su domicilio, que no hace falta.'),
      ex("Doña Irma pide que no aparezca su nombre. ¿Qué opción respeta su decisión? A) «Una vecina nos ofreció jugo», si ella acepta B) «Doña I., la de verde» C) dejarlo porque ya está escrito", "A", "No permite identificarla y se confirma con ella."),
  ],
  Z=[
      ex("Un texto se autorizó para el mural y luego alguien lo copia a una red social. ¿Se respetó el permiso? Explica.", "No, porque se amplió el alcance sin autorización", "El permiso era para el mural."),
      ex("Después de publicar descubres que la fecha estaba mal. ¿Qué es honesto? A) dejarla B) corregirla e indicar que se corrigió C) quitar mi nombre para que nadie sepa quién se equivocó", "B", "Los lectores deben recibir el dato correcto."),
  ],
  D=[
      ex('Marta escribió en diciembre con datos de doña Irma, autorizados solo para el mural. ¿Qué línea de créditos está completa? A) «Por Marta, con permiso» B) «Autora: doña Irma. Publicar donde se quiera» C) «Autora: Marta. Diciembre. Fuente: doña Irma. Permiso: solo mural»', 'C', 'Reúne autoría, fecha, fuente y alcance.'),
      ex("Ordena la revisión: a) tildes, b) permisos y veracidad, c) orden y claridad.", "b, c, a", "Se va de lo más grave a lo más fino."),
  ],
  context=[ex("La radio escolar quiere leer tu texto, autorizado solo para el mural. ¿Qué haces?", "Pido autorización para la radio a las personas que aparecen", "Es un medio y un público distintos.")],
  selfcheck=[ex('¿Se corrigen las comas antes de confirmar si un dato es cierto?', 'No', 'La veracidad se revisa primero.'), ex('¿Qué le muestras a quien validará una mención suya?', 'La frase exacta y dónde se publicará', 'Debe saber qué autoriza.'), ex('¿Qué cuatro datos acompañan un texto antes de compartirlo?', 'Autoría, fecha, fuentes y permisos', 'Permiten rastrear y respetar el texto.')],
  task=T("Corrige el borrador de la plaza, anota cada cambio con su motivo y agrega créditos y una pregunta de validación.",
         "Cambio: quité «la casa verde» porque revela dónde vive.",
         ["Corrige permiso, generalización y tilde.", "Explica cada cambio.", "Declara alcance."],
         "Borrador corregido y notas.", ["Corregir solo ortografía.", "Inventar que ya hubo permiso."],
         "Preguntar quién debería confirmar cada dato."),
  reinforce="Revisa el borrador con tres lápices, uno por capa.",
  extend="Diseña una pauta de revisión de cinco preguntas para tu curso.")

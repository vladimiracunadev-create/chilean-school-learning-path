"""Cuaderno del estudiante, 8.º básico, Lengua Indígena, OF A: creación y recreación de relatos de tradición oral.

Relatos y personas inventados, escolares y cotidianos; ninguno pertenece a un pueblo real.
"""
from __future__ import annotations

from li_common import L, M, T, W, cita, ex

OA = "LI08 OF A"
MAT = "Lápiz y hojas; si quieres, tu voz. Los relatos están escritos aquí y son inventados."


def S(*items):
    return [ex(*item) for item in items]


# --- clase 1
F1 = ("Ficha inventada. Relato: «El pan de las siete». Cuenta: Hernán, panadero de Villa Estación. Escenario: en la fila de la panadería. "
      "Oyentes: vecinos. Registro: audio de un estudiante, autorizado para escuchar en clase. No autorizado: difundir.")
L(OA, 1, materials=MAT,
  use="Aprenderé a situar un relato contado de viva voz antes de recrearlo: quién cuenta, dónde, a quiénes, cómo se registró y qué está permitido.",
  prior=["Sé que un relato puede contarse o escribirse.", "Sé anotar la fuente de un texto."],
  explain=[
      "Un relato oral ocurre entre personas: alguien cuenta, alguien escucha, en un momento y un lugar. La persona que cuenta puede cambiar detalles según quién está. Una grabación o una transcripción es solo un registro de una de esas ocasiones.",
      "Situarlo significa anotar quién contó, dónde, para quiénes, cómo se registró y qué usos autorizó. Sin esos datos, no se sabe qué se puede hacer con el relato.",
      "Un relato de tradición oral de un pueblo indígena puede tener reglas propias sobre cuándo se cuenta y quién lo cuenta. Eso no se averigua inventando ni se aprende en este cuaderno: se pregunta a la educadora o el educador tradicional y a la comunidad. Aquí practicamos con relatos escolares inventados.",
  ],
  vocab=[("oralidad", "comunicación de viva voz"), ("ocasión", "momento y situación en que se cuenta"), ("registro", "grabación o escrito que guarda algo dicho"), ("recrear", "contar de nuevo con cambios declarados"), ("autorización", "permiso para un uso determinado")],
  worked=[
      W("Leer la ficha", F1 + " ¿Se puede subir el audio a internet?", ["La ficha autoriza escucharlo en clase.", "Dice expresamente que no se difunde."], "No se puede."),
      W("Distinguir relato y registro", "Si Hernán vuelve a contar el relato y agrega un gato, ¿el audio queda «mal»?", ["El audio guarda una ocasión.", "En otra ocasión puede haber cambios."], "No; cada vez que se cuenta es una versión."),
  ],
  mistakes=[
      M("Tratar la grabación como la única forma correcta del relato.", "Solo guarda una ocasión.", "Anota fecha y circunstancia del registro."),
      M("Recrear un relato escuchado sin decir quién lo contó.", "Borra la fuente.", "Comienza o termina con la atribución."),
  ],
  R=S((F1 + " ¿Quién cuenta el relato?", "Hernán, panadero de Villa Estación", "La ficha lo señala en «Cuenta»."),
      ("Según la ficha de «El pan de las siete», ¿dónde se contó?", "En la fila de la panadería", "Es el escenario anotado."),
      ("¿Qué es un registro? A) la reacción y el aplauso del público presente B) una grabación o escrito del relato C) el permiso", "B", "Guarda lo que se dijo.")),
  C=S(("¿Por qué una persona puede contar distinto a niños y a adultos? A) porque se adapta a quienes escuchan B) porque miente C) porque olvida partes de la historia cada vez", "A", "La oralidad responde al público presente."),
      ("Verdadero o falso: si escuché un relato, ya tengo permiso para contarlo en cualquier lugar.", "Falso", "El permiso depende de quien cuenta y del contexto."),
      ("¿Qué dato de la ficha del panadero define un uso prohibido?", "No autorizado: difundir", "Pone un límite explícito.")),
  A=S(('¿Qué frase atribuye bien una recreación en clase de «El pan de las siete»? A) «Esto me pasó a mí una mañana» B) «Lo contó Hernán, panadero de Villa Estación; esta es mi recreación» C) «Dicen por ahí que una vez faltó pan»', 'B', 'Nombra la fuente y declara que es recreación.'),
      ("Te contaron una historia en el bus, sin permiso para repetirla. ¿Qué haces? A) la grabo igual B) pregunto antes de usarla C) la publico igual, pero sin decir quién la contó", "B", "Quitar el nombre no da permiso."),
      ("Completa la ficha: Lucía contó una anécdota a su curso el viernes y permitió escribirla. ¿Quiénes son los oyentes?", "Su curso", "Es el público presente.")),
  Z=S(('Hernán contó su relato en voz alta. ¿Qué se pierde si solo se escriben las palabras? A) la entonación y los gestos B) el orden de los hechos C) el título con que se conoce el relato', 'A', 'El papel no conserva la voz ni el cuerpo.'),
      ("Alguien afirma: «Como es oral, no tiene autor ni dueño y lo uso como quiera». ¿Qué falla?", "Hay personas y comunidades que deciden sobre sus relatos", "Oral no significa sin derechos.")),
  D=S(('Quieres recrear fuera de clase el relato de Hernán. ¿Qué debes preguntarle primero? A) cuánto cuesta el pan B) cuánto dura su audio C) si autoriza contarlo ante ese público', 'C', 'La ficha solo autorizaba escucharlo en clase.'),
      ("Decide: tienes el relato autorizado de Hernán y uno inventado por ti. Para un festival abierto, ¿cuál puedes usar sin pedir nada más? Explica.", "El inventado por mí, porque el de Hernán no está autorizado para difusión", "La ficha limita su uso.")),
  context=S(("Una apoderada pide copia del audio para enviarlo al grupo familiar. ¿Qué respondes según la ficha?", "Que no está autorizado difundirlo", "Enviarlo sería difusión.")),
  selfcheck=S(('La ficha dice «Hernán, en la fila de la panadería, a vecinos». ¿Cuál de esos datos indica los oyentes?', 'Los vecinos', 'Son quienes escuchaban el relato.'),
              ("¿Una grabación fija para siempre el relato?", "No", "Guarda una sola ocasión."),
              ("Un relato reservado de una comunidad, ¿lo recreo igual?", "No", "Se respeta su contexto.")),
  task=T("Inventa un relato corto de una radio, una feria o una biblioteca y llena su ficha: quién cuenta, escenario, oyentes, registro, usos permitidos y no permitidos. Rotúlalo «inventado».",
         "Cuenta: yo. Oyentes: mi curso. Permitido: escuchar en clase.",
         ["Ficha completa.", "Usos claros.", "Rótulo de invención."], "Relato y ficha.",
         ["Atribuirlo a un pueblo.", "Dejar permisos vagos."], "Preguntar qué uso quedaría fuera."),
  reinforce="Cuenta tu relato a dos personas y anota un cambio entre una vez y otra.",
  extend="Compara qué guarda un audio y qué guarda un texto.")

# --- clase 2
G2 = ("Transcripción inventada de Hernán: «Bueno... ustedes saben que a las siete sale el pan, ¿cierto? [pausa] Una mañana, nada. ¡Ni una marraqueta! "
      "[la gente ríe] Y yo mirando el horno... que estaba desenchufado».")
L(OA, 2, materials=MAT,
  use="Aprenderé a escuchar o leer un relato oral transcrito, reconociendo sus marcas y los límites de lo que puedo saber.",
  prior=["Sé situar un relato oral.", "Sé distinguir lo explícito de lo inferido."],
  explain=[
      "Una transcripción intenta anotar lo dicho. Los puntos suspensivos o la marca [pausa] señalan silencios; los corchetes anotan lo que pasa alrededor, como risas; las preguntas al público muestran que quien cuenta busca compañía.",
      "Esas marcas ayudan a entender el efecto: una pausa antes de la sorpresa crea expectativa. Pero no permiten saber el tono exacto, la velocidad ni los gestos si no están anotados.",
      "Escuchar con límites es también saber cuándo no completar. Si una parte del audio no se entiende, se escribe [no se entiende]. En una lengua que no conoces, no se adivina la palabra ni se escribe «como suena»: se pide ayuda a quien sabe y tiene disposición de enseñarla.",
  ],
  vocab=[("transcripción", "escrito de lo que se dijo"), ("pausa", "silencio breve con intención o duda"), ("acotación", "nota entre corchetes sobre lo que ocurre"), ("interpelar", "dirigirse al público"), ("expectativa", "ganas de saber qué sigue")],
  worked=[
      W("Leer marcas", G2 + " ¿Para qué sirve la pausa?", ["Va después de recordar la hora del pan.", "Luego viene el problema."], "Prepara la sorpresa."),
      W("Anotar lo inaudible", "En un audio se oye «fuimos a la...» y un camión tapa el resto.", ["No se sabe la palabra.", "Adivinarla falsearía el registro."], "Se anota «fuimos a la [no se entiende]»."),
  ],
  mistakes=[
      M("Borrar las preguntas al público porque «no son parte de la historia».", "Muestran cómo se relaciona quien cuenta con quienes escuchan.", "Consérvalas en la transcripción."),
      M("Completar lo inaudible con lo más probable.", "Inventa palabras ajenas.", "Usa [no se entiende] y pregunta."),
  ],
  R=S((G2 + " ¿Qué reacción de la gente está anotada?", "Que ríe", "La acotación entre corchetes lo dice."),
      ("En el relato de Hernán, ¿por qué no había pan?", "Porque el horno estaba desenchufado", "Lo revela el final."),
      ("¿Qué indica «[pausa]»? A) una risa B) un silencio C) un grito", "B", "Marca una detención breve.")),
  C=S(("«¿Cierto?» en boca de Hernán sirve para: A) pedir la hora B) incluir al público C) avisar que el relato terminó", "B", "Busca que los oyentes asientan."),
      ("Verdadero o falso: la transcripción permite saber a qué velocidad habló Hernán.", "Falso", "No hay ninguna anotación de ritmo."),
      ("¿Qué signo de la transcripción refuerza la exclamación «Ni una marraqueta»?", "Los signos de exclamación", "Indican énfasis al decirlo.")),
  A=S(("Agrega una acotación para indicar que Hernán abre los brazos al decir «nada», si lo viste.", "[abre los brazos]", "Los gestos observados van entre corchetes."),
      ("¿Cómo transcribes una duda en «el martes, no, el jueves»?", "El martes... no, el jueves", "Conserva la autocorrección de lo oído."),
      ("No viste el gesto y solo tienes el audio. ¿Puedes anotar [mueve las manos]?", "No", "Solo se anota lo que consta.")),
  Z=S(("¿Qué efecto cambia si el final se cuenta al principio: «El horno estaba desenchufado y no hubo pan»?", "Se pierde la sorpresa", "El público ya conoce la causa."),
      ("Escuchas una palabra que no conoces en otra lengua. ¿Qué es correcto? A) escribirla como me suena y darla por buena B) marcar que no la sé y preguntar C) reemplazarla por una parecida", "B", "Así no se inventa lengua ni grafía.")),
  D=S(('Se reescribe el comienzo de Hernán así: «A las siete salía el pan». ¿Qué marca oral se perdió? A) la pregunta «¿cierto?» al público B) la hora del pan C) la mención del pan', 'A', 'Desaparece el diálogo con quienes escuchan.'),
      ('¿Qué transcripción pone bien una pausa y una acotación observada? A) «Abrí el cajón mira al público pausa y estaba la llave» B) «Abrí el cajón... [mira al público] y estaba la llave» C) «Abrí el cajón (y estaba la llave) [pausa final del relato]»', 'B', 'Los puntos marcan la pausa y los corchetes el gesto.')),
  context=S(("Una compañera leerá el relato en voz alta. ¿Dónde le aconsejas detenerse para crear expectativa?", "En la marca [pausa], antes de «Una mañana, nada»", "Ahí empieza el problema.")),
  selfcheck=S(('¿Se puede anotar una risa que nadie oyó para animar la transcripción?', 'No', 'El registro solo anota lo que consta.'),
              ("¿Para qué sirven los corchetes?", "Para anotar lo que ocurre alrededor", "Distinguen acotaciones de lo dicho."),
              ("¿Qué hago con un tramo inaudible?", "Lo marco como no entendido", "No debo adivinarlo.")),
  task=T("Lee en voz alta la transcripción de Hernán dos veces (una sin pausas y otra respetándolas) y escribe qué cambió. Luego transcribe cinco líneas inventadas por ti con tres marcas.",
         "Sin pausas la sorpresa casi no se nota.",
         ["Describe un efecto concreto.", "Usa tres marcas.", "No agrega contenido a Hernán."], "Comentario y transcripción.",
         ["Confundir acotación con diálogo.", "Imitar burlonamente un acento."], "Preguntar qué marca produce cada efecto."),
  reinforce="Subraya las marcas orales de la transcripción.",
  extend="Graba a alguien que acepte y transcribe diez segundos.")

# --- clase 3
R3 = ("Relato inventado: «Cada tarde, la señora Olga avisaba por la ventana que venía el camión del agua. Los vecinos salían con baldes. Un día ella estaba afónica "
      "y golpeó una tapa; solo salió Dani, que conocía la señal. Dani corrió de puerta en puerta».")
L(OA, 3, materials=MAT,
  use="Aprenderé a reconocer las relaciones que sostienen un relato, para decidir qué conservar y qué cambiar al recrearlo.",
  prior=["Sé leer marcas de oralidad.", "Sé identificar problema y desenlace."],
  explain=[
      "Un relato se mantiene por sus relaciones: entre personajes, entre una acción y su efecto, entre lo que alguien sabe y otro ignora. Si al recrearlo se corta una de ellas, la historia puede dejar de funcionar.",
      "Por eso conviene separar el núcleo, aquello sin lo cual ya no es esa historia, de los detalles que pueden variar, como la hora o el color de un objeto. También sirven las repeticiones: fórmulas o acciones que vuelven y ayudan a recordar.",
      "Decidir qué es núcleo en un relato de una comunidad no le toca a quien lo escucha por primera vez. Se pregunta. En los relatos inventados de este cuaderno puedes practicar esa decisión y justificarla.",
  ],
  vocab=[("núcleo", "lo que no puede faltar en la historia"), ("detalle variable", "elemento que puede cambiar"), ("repetición", "algo que vuelve a ocurrir o decirse"), ("complicidad", "saber compartido entre personajes"), ("señal", "gesto o sonido con un significado acordado")],
  worked=[
      W("Separar núcleo y detalle", R3 + " ¿La tapa es núcleo o detalle?", ["Importa que haya una señal distinta a la voz.", "Podría ser un silbato."], "La señal es núcleo; que sea una tapa es un detalle."),
      W("Seguir la relación", "¿Por qué solo salió Dani?", ["Los demás esperaban el aviso de voz.", "Dani conocía la señal."], "Porque compartía ese saber con Olga."),
  ],
  mistakes=[
      M("Recrear el relato quitando que Olga está afónica.", "Sin eso no hay razón para golpear la tapa.", "Conserva la causa del cambio."),
      M("Creer que cualquier detalle es intocable.", "Contar de nuevo permite variar.", "Pregunta qué efecto tiene cambiarlo."),
  ],
  R=S((R3 + " ¿Qué avisaba Olga cada tarde?", "Que venía el camión del agua", "Es la costumbre inicial."),
      ("En el relato del camión, ¿quién corrió de puerta en puerta?", "Dani", "Es la acción final."),
      ("¿Qué le pasó a Olga? A) estaba afónica B) estaba de viaje C) perdió un balde", "A", "Por eso no pudo gritar.")),
  C=S(("¿Qué relación hay entre la afonía y la tapa? A) causa y respuesta B) ninguna C) la tapa produjo la afonía", "A", "Golpea porque no puede hablar."),
      ("Verdadero o falso: el color de los baldes sería un detalle variable.", "Verdadero", "No altera lo que ocurre."),
      ("¿Qué acción repetida al comienzo del relato ayuda a entender el cambio?", "El aviso por la ventana cada tarde", "La costumbre hace notoria su falta.")),
  A=S(('¿Qué cambio al relato del camión del agua toca un detalle y no el núcleo? A) que Olga pueda gritar como siempre B) que nadie conozca ninguna señal C) que Olga toque una campanita en vez de la tapa', 'C', 'Sigue habiendo una señal en lugar de la voz.'),
      ("¿Cuál cambio rompe el núcleo? A) que sea de mañana B) que todos conozcan la señal C) que Dani se llame Alex y viva al frente", "B", "Ya no habría por qué ir de puerta en puerta."),
      ('¿Cuál sirve como fórmula que Olga repita cada tarde y que haga notar su silencio? A) «¡Baldes, que ya dobló la esquina!» B) «Hoy, solo por hoy, tengo visitas» C) «Mañana les cuento otra cosa»', 'A', 'Es un aviso que puede volver cada día.')),
  Z=S(('Si Dani no existiera y nadie más conociera la señal, ¿qué es lo más coherente? A) todos saldrían igual al oír la tapa B) los vecinos no se enterarían de que llegó el camión C) Olga recuperaría la voz sin motivo', 'B', 'El desenlace depende de que alguien entienda la señal.'),
      ("¿Por qué no deberías decidir solo cuál es el núcleo de un relato de una comunidad que escuchaste una vez?", "Porque no conoces lo que sus personas consideran esencial", "Ese juicio les corresponde.")),
  D=S(('¿Qué cadena representa bien las relaciones del relato del camión? A) Dani → afonía → tapa → vecinos B) vecinos → tapa → Dani → afonía C) afonía → tapa → Dani entiende → avisa a los vecinos', 'C', 'Cada elemento provoca el siguiente.'),
      ('¿Qué final alternativo conserva la señal como centro? A) al día siguiente los vecinos aprenden la señal de la tapa B) el camión cambia de color C) Dani se muda y nadie habla más del aviso', 'A', 'La señal sigue resolviendo el problema.')),
  context=S(("Recrearás el relato para niños de 2.º básico en un minuto. ¿Qué tres cosas no pueden faltar?", "Que Olga no puede avisar con voz, que usa una señal y que Dani la entiende", "Forman el núcleo.")),
  selfcheck=S(('En el relato del camión, ¿es núcleo que alguien entienda la señal?', 'Sí', 'Sin eso no se resuelve el problema.'),
              ("¿Toda variación daña la historia?", "No", "Los detalles pueden cambiar."),
              ('¿Cuál es la causa de que Olga golpee una tapa?', 'Que estaba afónica', 'No podía avisar con la voz.')),
  task=T("Recrea el relato del camión del agua cambiando lugar, señal y personajes, pero conservando el núcleo. Entrega una tabla: conservé / cambié / por qué.",
         "Conservé: alguien no puede avisar. Cambié: puerto en vez de calle.",
         ["Núcleo reconocible.", "Tres cambios.", "Razones claras."], "Relato y tabla.",
         ["Quitar la causa.", "Presentarlo como relato de un pueblo."], "Preguntar qué pasaría sin cada elemento conservado."),
  reinforce="Cuenta el relato en cuatro frases con los dedos.",
  extend="Cuéntalo con una fórmula repetida e invita a que la respondan.")

# --- clase 4
R4 = "Base inventada, contada por Julio (autorizó recrearla en clase nombrándolo): «Mi bicicleta tenía el timbre malo, así que yo avisaba cantando. En la esquina del correo ya sabían que venía»."
L(OA, 4, materials=MAT,
  use="Aprenderé a recrear un relato oral respondiendo con mi propia versión, con atribución y cambios declarados.",
  prior=["Sé separar núcleo y detalles.", "Sé escribir una nota de fuente."],
  explain=[
      "Recrear es volver a contar tomando algo de otra voz y aportando la tuya. Se puede cambiar el narrador, el público, la duración o el medio. Para que sea honesto, se dice de quién es la base, qué conservaste y qué cambiaste.",
      "Una buena recreación oral se prepara: se fija el orden con pocas palabras clave, se decide dónde pausar, cómo dirigirse al público y cómo cerrar. No hace falta memorizar cada frase.",
      "Un diccionario escolar registra, por ejemplo, " + cita(8, "quechua", "Willana") + ". Esa fila no permite decir qué relatos reciben ese nombre ni cómo se cuentan. Recrear relatos reales de un pueblo requiere su autorización y su guía, que este cuaderno no reemplaza.",
  ],
  vocab=[("recreación", "nueva versión basada en otra"), ("palabras clave", "pocas palabras que recuerdan el orden"), ("público", "quienes escuchan"), ("atribución", "indicar de quién es la base"), ("cierre", "forma de terminar de contar")],
  worked=[
      W("Atribuir al abrir", R4 + " Escribe tu frase de apertura.", ["Nombra a Julio.", "Avisa que es tu versión."], "«Esto se lo escuché a Julio; ahora va mi versión»."),
      W("Hacer palabras clave", "Convierte la base de Julio en tres claves.", ["Busca los tres momentos.", "Usa una o dos palabras por momento."], "Timbre malo, canto, esquina del correo."),
  ],
  mistakes=[
      M("Decir «esto me pasó a mí» al contar la base de Julio.", "Se apropia de una experiencia ajena.", "Di que se la escuchaste a él."),
      M("Leer un texto largo sin mirar a nadie.", "Deja de ser un relato compartido.", "Usa palabras clave y mira al público."),
  ],
  R=S((R4 + " ¿Cómo avisaba Julio que venía?", "Cantando", "El timbre estaba malo."),
      ("¿Con qué condición autorizó Julio recrear su base?", "En clase y nombrándolo", "Son los dos límites que puso."),
      ("¿Qué son las palabras clave? A) el título completo del relato B) apuntes mínimos para recordar el orden C) palabras difíciles", "B", "Sirven de guía al contar.")),
  C=S(("¿Cuál es una recreación honesta? A) contar lo de Julio como propio B) contarlo en tercera persona y nombrarlo C) cambiar todos los hechos y decir que él los contó así", "B", "Declara la fuente y no le atribuye lo nuevo."),
      ("Verdadero o falso: cambiar el narrador es una forma de recrear.", "Verdadero", "La misma base se cuenta desde otra voz."),
      (cita(8, "quechua", "Willana") + ". ¿Qué afirmación se sostiene? A) significa «Cuento» según la fuente citada B) nombra solo relatos de bicicletas C) todos los pueblos usan esa palabra", "A", "Solo se afirma lo que dice la fila.")),
  A=S(('¿Qué frase recrea el comienzo desde el cartero y declara que es un aporte tuyo? A) «Julio dijo: yo soy el cartero» B) «(Mi versión) Yo, en el correo, sabía que venía cuando oía cantar» C) «Mi bicicleta tenía el timbre malo»', 'B', 'Cambia la voz y marca la parte agregada.'),
      ("Tu público es de 1.º básico. ¿Qué ajustas? A) más corto y con una repetición para participar B) agregar más datos, fechas y explicaciones sobre el correo C) hablar más rápido", "A", "Facilita seguir el relato."),
      ('¿Qué cierre invita al público a responder? A) «Y eso fue todo» B) «El correo cierra a las seis» C) «¿Y ustedes, cómo avisan que llegan?»', 'C', 'Es una pregunta dirigida a quienes escuchan.')),
  Z=S(("Si en tu versión agregas que Julio cayó de la bicicleta, ¿cómo evitas que se crea que él lo contó?", "Aclarando que esa parte la inventé yo", "Separa base e invención."),
      ("¿Por qué una recreación para un video requiere preguntar de nuevo a Julio?", "Porque autorizó solo recrearla en clase", "El video cambia el alcance.")),
  D=S(('¿Qué plan de un minuto para la base de Julio está completo? A) atribución; timbre, canto, correo; pausa antes del canto; pregunta final B) texto largo leído sin pausas ni nombre de Julio C) canto; despedida; sin decir de quién es', 'A', 'Tiene atribución, claves, pausa y cierre.'),
      ('¿Qué cambio de medio mantiene la idea de avisar de un modo propio? A) un bus que se queda en el taller B) un carro de feria sin campana cuyo dueño silba C) una moto nueva con la bocina de fábrica', 'B', 'Conserva un aviso alternativo inventado por quien llega.')),
  context=S(("En la actividad de aniversario habrá visitas externas. ¿Puedes presentar la base de Julio?", "Solo si pregunto y él autoriza ese público", "La autorización era para la clase.")),
  selfcheck=S(('¿A quién nombras al contar la base del timbre malo?', 'A Julio', 'Él contó la experiencia original.'),
              ('Agregas una lluvia a la base de Julio. ¿Cómo la presentas: como suya o como tuya?', 'Como mía', 'Julio no contó ninguna lluvia.'),
              ('Para contar mirando al público, ¿llevas el texto completo o pocas palabras clave?', 'Pocas palabras clave', 'Recuerdan el orden sin obligar a leer.')),
  task=T("Prepara y cuenta una recreación de un minuto de la base de Julio. Entrega las claves, la frase de atribución y la lista de cambios.",
         "Cambios: narra el cartero; agregué el final.",
         ["Atribuye.", "Cambios declarados.", "Se dirige al público."], "Guía de claves y relato contado.",
         ["Apropiarse de la experiencia.", "Imitar burlándose de la voz de alguien."], "Pedir al oyente que diga qué parte era de la base."),
  reinforce="Cuéntalo frente a un familiar usando solo las tres claves.",
  extend="Haz una segunda versión para otro público y anota diferencias.")

# --- clase 5
V5 = ("Dos recreaciones inventadas de la misma base «El timbre malo». Versión de Amparo: dura 30 segundos, narra en primera persona del cartero y termina con una pregunta. "
      "Versión de Bastián: dura 2 minutos, narra en tercera persona, repite tres veces el canto y termina con el ciclista comprando un timbre.")
L(OA, 5, materials=MAT,
  use="Aprenderé a contrastar recreaciones de un mismo relato explicando sus decisiones, sin ordenarlas de mejor a peor.",
  prior=["Sé recrear con atribución.", "Sé reconocer el núcleo."],
  explain=[
      "Dos recreaciones de una base pueden ser muy distintas y válidas. Para contrastarlas se miran los mismos aspectos: narrador, duración, recursos, final y público al que parecen dirigirse.",
      "Después se explica el efecto de cada decisión. Una pregunta final invita a conversar; un final que resuelve el problema deja una sensación de cierre; una repetición permite que el público anticipe y participe.",
      "Opinar «me gustó más» está permitido si se presenta como preferencia propia. Otra cosa es sentenciar que una forma de contar es superior, o que un pueblo narra mejor que otro. En relatos reales con varias versiones, la autoridad sobre ellas es de quienes las cuentan y de su comunidad.",
  ],
  vocab=[("contrastar", "comparar para ver diferencias y semejanzas"), ("recurso", "medio para lograr un efecto"), ("anticipar", "adivinar lo que viene"), ("preferencia", "gusto personal"), ("criterio", "aspecto que se usa para comparar")],
  worked=[
      W("Comparar por criterio", V5 + " Compara el final.", ["Amparo pregunta al público.", "Bastián resuelve con una compra."], "Uno deja la conversación abierta; el otro cierra el problema."),
      W("Preferencia no es jerarquía", "Dices «la de Bastián es la buena». Reformula.", ["Habla desde ti.", "Da una razón."], "«Prefiero la de Bastián porque pude anticipar el canto»."),
  ],
  mistakes=[
      M("Comparar la duración de una con el final de otra y declarar ganadora.", "No usa el mismo criterio.", "Compara aspecto por aspecto."),
      M("Decir que la versión corta «perdió» el relato.", "Puede conservar el núcleo.", "Revisa si el núcleo está, no solo la extensión."),
  ],
  R=S((V5 + " ¿Quién repite tres veces el canto?", "Bastián", "Su versión lo indica."),
      ("En las recreaciones del timbre, ¿cuánto dura la de Amparo?", "30 segundos", "Es el dato de su duración."),
      ("¿Desde qué voz narra Amparo? A) del ciclista B) del cartero C) de una voz externa", "B", "Usa la primera persona del cartero.")),
  C=S(("¿Qué efecto puede tener repetir el canto? A) que el público lo anticipe y participe B) que cambie el autor C) que el relato se vuelva más verdadero", "A", "La repetición crea expectativa compartida."),
      ("Verdadero o falso: la versión más larga es necesariamente la más fiel.", "Falso", "La fidelidad depende de lo que conserva."),
      ("¿Cuál es un criterio de comparación? A) quién es más popular B) el tipo de final C) la letra del apunte", "B", "Es un aspecto de la recreación.")),
  A=S(("Elige versión para un acto con solo un minuto disponible y justifica.", "La de Amparo, porque dura 30 segundos y cabe", "El criterio es el tiempo disponible."),
      ('¿Qué comentario sobre el final de Bastián es respetuoso y útil? A) «Tu final es peor» B) «Está bien, supongo» C) «Tu final cierra el problema; ¿probaste dejarlo abierto?»', 'C', 'Describe un efecto y abre una posibilidad.'),
      ("¿Cuál de las dos busca más respuesta del público al terminar?", "La de Amparo", "Termina con una pregunta.")),
  Z=S(('Si el ciclista compra un timbre, ¿qué deja de ser necesario? A) avisar cantando B) pasar por una esquina C) que exista un correo', 'A', 'El canto reemplazaba al timbre malo.'),
      ("Alguien dice: «Los relatos contados corto son de gente que sabe menos». ¿Qué error hay?", "Convierte una decisión de duración en juicio sobre las personas", "Es jerarquizar sin fundamento.")),
  D=S(('¿Qué tercera versión combina brevedad y repetición declarando préstamos? A) 3 minutos, sin repetir; «es toda mía» B) 40 segundos con el canto dos veces; «la brevedad es de Amparo y la repetición de Bastián» C) 30 segundos copiados de Amparo, sin nombrarla', 'B', 'Une ambos recursos y reconoce a cada autor.'),
      ('¿Cuál es un criterio nuevo que permite mirar ambas recreaciones? A) cuál merece ganar B) quién de los dos es más simpático con el público C) en qué momento participa el público', 'C', 'Es un aspecto observable en las dos.')),
  context=S(("El curso votará cuál va a la radio. ¿Qué pregunta de votación evita jerarquizar el valor de las versiones? A) cuál es superior B) cuál se ajusta mejor a un espacio de 30 segundos C) quién cuenta mejor en general", "B", "Elige según una condición concreta.")),
  selfcheck=S(('Comparas el final de una versión con la duración de otra. ¿Es una comparación justa?', 'No', 'Hay que usar el mismo criterio.'),
              ('«Prefiero la breve». ¿Es una preferencia o una verdad general?', 'Una preferencia', 'Habla desde quien la dice.'),
              ('Usas la repetición del canto de Bastián. ¿Qué agregas a tu versión?', 'Que tomé ese recurso de él', 'Cada préstamo se reconoce.')),
  task=T("Haz un cuadro de Amparo y Bastián con cinco criterios y escribe un comentario de seis líneas con efectos y una preferencia declarada como tuya.",
         "Prefiero la breve porque la pregunta me hizo hablar.",
         ["Cinco criterios.", "Efectos explicados.", "Sin ranking de personas."], "Cuadro y comentario.",
         ["Calificar sin razones.", "Mezclar criterios."], "Pedir un efecto concreto por cada diferencia."),
  reinforce="Marca semejanzas con un color y diferencias con otro.",
  extend="Compara dos formas en que tú contarías la misma anécdota.")

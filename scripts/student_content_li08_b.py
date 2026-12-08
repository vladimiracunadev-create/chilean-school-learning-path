"""Cuaderno del estudiante, 8.º básico, Lengua Indígena, OF B: interacción en espacios formales, informales y rituales.

No describe normas ni ritos de ningún pueblo: las situaciones y sus acuerdos son inventados y escolares.
"""
from __future__ import annotations

from li_common import L, M, T, W, cita, ex

OA = "LI08 OF B"
MAT = "Lápiz y hojas. Las situaciones y sus acuerdos están escritos aquí y son inventados."


def S(*items):
    return [ex(*item) for item in items]


# --- clase 1
E1 = ("Tres situaciones inventadas. S1: la presidenta del centro de estudiantes expone ante el consejo escolar. S2: dos amigas conversan en el recreo. "
      "S3: una comunidad invita al curso a una actividad que sus anfitriones consideran ceremonial y entregará sus propias indicaciones.")
L(OA, 1, materials=MAT,
  use="Aprenderé a situar una interacción antes de participar: quiénes están, dónde, con qué propósito, qué grado de formalidad tiene y quién puede decir las normas.",
  prior=["Sé que hablo distinto según con quién estoy.", "Sé identificar el propósito de una conversación."],
  explain=[
      "Cada situación de comunicación tiene participantes, lugar, momento y propósito. Una situación formal suele tener turnos, trato más cuidado y un fin definido, como una reunión. Una informal es más libre, como conversar en el recreo. Entre ambas hay muchos grados.",
      "Los espacios rituales o ceremoniales son distintos: sus normas las fija la comunidad que los realiza y pueden incluir quién participa, cuándo se habla, dónde se está y qué no se registra. No se puede suponer que sean iguales entre pueblos, territorios o comunidades.",
      "Este cuaderno no enseña ninguna ceremonia ni sus reglas, y tampoco te prepara para participar en una. Lo que sí practicas es reconocer que no sabes, preguntar a la persona indicada, escuchar las indicaciones y respetar un no.",
  ],
  vocab=[("formal", "con turnos, cuidado y propósito definido"), ("informal", "libre y cercano"), ("anfitrión", "quien recibe e invita"), ("norma", "acuerdo sobre cómo actuar"), ("ritual", "relativo a una ceremonia, con reglas propias de quienes la realizan")],
  worked=[
      W("Clasificar", E1 + " ¿Qué tipo es S1 y S2?", ["S1 es ante un consejo, con un fin definido.", "S2 es conversación libre entre amigas."], "S1 formal; S2 informal."),
      W("Decidir qué hacer en S3", "No conoces las normas de la actividad de S3.", ["No las puedes adivinar.", "Los anfitriones entregarán indicaciones."], "Esperar y preguntar a los anfitriones o a quien ellos designen."),
  ],
  mistakes=[
      M("Aplicar en una ceremonia lo que viste en una película.", "No es una fuente sobre esa comunidad.", "Pregunta a los anfitriones."),
      M("Creer que informal significa sin respeto.", "También entre amigos hay acuerdos.", "Escucha y cuida a la otra persona en cualquier registro."),
  ],
  R=S((E1 + " ¿Cuál de las tres es informal?", "S2", "Es una charla de recreo."),
      ("En la situación S3 del curso invitado, ¿quién entregará las indicaciones?", "Los anfitriones", "Así lo dice la situación."),
      ("Una reunión con tabla de temas y turnos es: A) informal B) formal C) ritual", "B", "Tiene orden y propósito definido.")),
  C=S(("¿Quién puede decir qué está permitido en un espacio ceremonial? A) un visitante entusiasta B) la comunidad que lo realiza C) cualquier página que aparezca en un buscador", "B", "Las normas son propias de ella."),
      ("Verdadero o falso: las normas de una ceremonia de un lugar sirven para todos los pueblos.", "Falso", "Varían entre pueblos y territorios."),
      ("Hablar con la directora para pedir una sala, ¿pide trato formal o informal?", "Formal", "Es una petición a una autoridad escolar.")),
  A=S(('¿Cómo pides la sala a la directora? A) «Oye, préstame la sala» B) «Directora, ¿podría facilitarnos una sala el viernes?» C) «Necesito la sala ya, gracias»', 'B', 'Usa trato cuidado y precisa el pedido.'),
      ("Antes de la actividad de S3, ¿qué haces? A) pregunto qué indicaciones debemos seguir B) llevo la cámara encendida C) preparo un discurso para sorprender a los anfitriones al llegar", "A", "Se consulta antes de actuar."),
      ("Anota participantes y propósito de S1.", "La presidenta y el consejo escolar; exponer ante el consejo", "Son los datos de la situación.")),
  Z=S(("Dos amigas deben acordar un trabajo y una es además delegada en una reunión. ¿Por qué cambia su forma de hablar entre ambos momentos?", "Porque cambian el rol, el público y el propósito", "El registro depende de la situación, no solo de las personas."),
      ("Un compañero dice: «Yo ya fui a una ceremonia, así que sé cómo son todas». ¿Qué le respondes?", "Que su experiencia vale para esa y no permite generalizar", "Cada comunidad fija las suyas.")),
  D=S(('¿Qué pregunta a los anfitriones de S3 conviene hacer antes de ir? A) ¿qué indicaciones debemos seguir al llegar? B) ¿podemos cambiar el horario a nuestro gusto? C) ¿verdad que es igual a otras ceremonias?', 'A', 'Pregunta antes, sin suponer ni imponer.'),
      ('Un estudiante prefiere no asistir a S3. ¿Qué respeta su decisión? A) pedirle que explique sus motivos ante el curso B) bajarle la nota si no va C) ofrecerle una tarea escolar alternativa sin pedirle razones', 'C', 'Participar en un espacio ritual no se obliga.')),
  context=S(("El curso quiere publicar fotos de la visita. No se preguntó nada sobre fotos. ¿Qué corresponde?", "No tomar ni publicar fotos sin autorización de los anfitriones", "El silencio no es permiso.")),
  selfcheck=S(('En S1, ¿quiénes participan: dos amigas o la presidenta y el consejo escolar?', 'La presidenta y el consejo escolar', 'S1 es la exposición ante el consejo.'),
              ("¿Sé las normas de un rito que no me explicaron?", "No", "Debo preguntar o abstenerme."),
              ("¿Quién fija las normas ceremoniales?", "La comunidad que realiza el espacio", "Son propias de ella.")),
  task=T("Haz una ficha de dos situaciones escolares (una formal y una informal) con participantes, lugar, propósito y dos normas, y una tercera ficha de «invitación a un espacio que no conozco» que contenga solo preguntas.",
         "Formal: consejo de curso; normas: pedir la palabra, tratar el tema.",
         ["Tres fichas.", "La tercera no inventa normas.", "Preguntas pertinentes."], "Las tres fichas.",
         ["Describir ritos de memoria.", "Confundir informal con grosero."], "Revisar que la tercera ficha solo pregunte."),
  reinforce="Anota tres situaciones de hoy y clasifícalas.",
  extend="Ubica cinco situaciones en una línea de menos a más formal.")

# --- clase 2
A2 = ("Acuerdos inventados que la sede vecinal de Los Boldos envió para su reunión con el curso: 1) Llegar a las 18:00. 2) La coordinadora, Gladys, da la palabra. "
      "3) No grabar. 4) Las preguntas van al final. No dice nada sobre tomar apuntes.")
L(OA, 2, materials=MAT,
  use="Aprenderé a leer y escuchar indicaciones de un espacio, cumpliendo lo que dicen y preguntando lo que no dicen.",
  prior=["Sé situar una interacción.", "Sé seguir instrucciones escritas."],
  explain=[
      "Las normas de un espacio pueden decirse en voz alta, enviarse por escrito o mostrarse en la práctica. Escuchar con atención es registrar qué se pide, quién lo pide y para qué ocasión vale.",
      "Lo que no está dicho no queda automáticamente permitido ni prohibido. Ante la duda se pregunta antes, a la persona encargada. También se observa sin imitar a ciegas: copiar un gesto que no entiendes puede ser inapropiado.",
      "Escuchar también es dejar terminar. Una palabra como " + cita(8, "mapuzugun", "Allkütuwün") + " puede citarse con su fuente, pero la fila no describe normas de conversación de nadie. Las de un espacio ritual solo las entrega la comunidad, y aquí no se enseñan.",
  ],
  vocab=[("indicación", "instrucción sobre cómo actuar"), ("turno", "momento de cada persona para hablar"), ("vacío", "lo que las indicaciones no dicen"), ("escucha atenta", "oír completo antes de responder"), ("coordinar", "ordenar la participación")],
  worked=[
      W("Cumplir lo escrito", A2 + " Un estudiante quiere preguntar apenas empieza.", ["El acuerdo 4 pone las preguntas al final.", "El 2 dice que Gladys da la palabra."], "Anota su pregunta y la hace al final cuando Gladys se la dé."),
      W("Tratar un vacío", "¿Se pueden tomar apuntes?", ["Ningún acuerdo lo menciona.", "No grabar no es lo mismo que no escribir."], "Preguntar a Gladys antes de empezar."),
  ],
  mistakes=[
      M("Grabar solo audio porque «no es video».", "El acuerdo dice no grabar.", "Cumple la norma completa."),
      M("Suponer que apuntar está permitido porque nadie lo prohibió.", "Es un vacío.", "Consulta antes."),
  ],
  R=S((A2 + " ¿A qué hora hay que llegar?", "A las 18:00", "Es el primer acuerdo."),
      ("En la reunión de Los Boldos, ¿quién da la palabra?", "Gladys, la coordinadora", "Lo indica el acuerdo 2."),
      ("¿Cuándo van las preguntas en Los Boldos? A) al inicio B) en cualquier momento C) al final", "C", "El acuerdo 4 las ubica ahí.")),
  C=S(("¿Qué es un vacío en esos acuerdos? A) grabar B) tomar apuntes C) la hora a la que hay que llegar", "B", "No se menciona."),
      ("Verdadero o falso: los acuerdos de la sede de Los Boldos valen para cualquier reunión del país.", "Falso", "Son para esa ocasión y lugar."),
      (cita(8, "mapuzugun", "Allkütuwün") + ". ¿La fila te dice quién habla primero en una reunión? Sí o No.", "No", "Solo entrega un significado.")),
  A=S(('¿Cómo consultas sobre los apuntes en la reunión de Los Boldos? A) «Señora Gladys, ¿podemos tomar apuntes?» B) «Voy a anotar igual, ¿ya?» C) «¿Alguien sabe si importa?»', 'A', 'Es concreta y va a quien coordina.'),
      ("Llegas a las 18:10. ¿Qué haces? A) entro en silencio y me ubico, y luego me disculpo si corresponde B) interrumpo para explicar C) pido con amabilidad que empiecen la reunión de nuevo para no perderme nada", "A", "Evita cortar a quien habla."),
      ("Una persona está hablando y se te ocurre una objeción. ¿Qué haces según los acuerdos?", "La anoto si se permite o la recuerdo, y la planteo al final", "Respeta turnos y momento.")),
  Z=S(("¿Por qué imitar sin entender lo que hacen otros puede ser un problema?", "Porque algunos gestos pueden estar reservados a ciertas personas", "Observar no autoriza a repetir."),
      ("Gladys cambia una norma al comenzar: preguntas después de cada tema. ¿Cuál rige?", "La indicación nueva de quien coordina", "Las normas dichas en la ocasión actualizan lo enviado.")),
  D=S(("Resume los cuatro acuerdos para un compañero ausente y marca el vacío.", "Llegar 18:00, Gladys da la palabra, no grabar, preguntas al final; falta saber de apuntes", "Reúne lo dicho y lo no dicho."),
      ('Llegó el turno de preguntas y no oíste el horario. ¿Qué dices? A) «No se entendió nada» B) «Disculpe, ¿podría repetir la idea sobre el horario?» C) «Repitan todo desde el principio»', 'B', 'Pide con precisión y cortesía.')),
  context=S(("Tu familia pide que grabes la reunión para verla. ¿Qué contestas?", "Que se acordó no grabar", "La norma de la sede se respeta.")),
  selfcheck=S(('En Los Boldos, ¿«no grabar» está pedido o es un vacío?', 'Está pedido', 'Es el tercer acuerdo escrito.'),
              ("¿Los acuerdos de un lugar se generalizan?", "No", "Valen para su contexto."),
              ('Gladys está hablando y quieres preguntar. ¿Interrumpes o esperas?', 'Esperas', 'Las preguntas van al final.')),
  task=T("Representa con alguien la reunión de Los Boldos (5 minutos): una persona coordina y otra participa. Luego escribe qué norma costó más y qué preguntaste.",
         "Me costó esperar el final para preguntar.",
         ["Respeta los cuatro acuerdos.", "Hace una consulta.", "Reflexiona con un ejemplo."], "Relato breve de la práctica.",
         ["Presentarlo como una ceremonia.", "Inventar normas de un pueblo."], "Preguntar cómo trató el vacío."),
  reinforce="Escribe los acuerdos de tu sala y marca un vacío.",
  extend="Redacta acuerdos para una reunión de curso con visitas.")

# --- clase 3
C3 = ("Caso inventado: en la radio escolar hay tres acuerdos: apagar los teléfonos (porque interfieren el sonido), hablar por turnos (para que se entienda) "
      "y no decir apellidos al aire (para cuidar a las personas). Hoy habrá una entrevista informal en el patio y una al aire.")
L(OA, 3, materials=MAT,
  use="Aprenderé a relacionar cada norma con su motivo y su situación, sin suponer motivos para las normas de otros.",
  prior=["Sé seguir indicaciones.", "Sé distinguir formal e informal."],
  explain=[
      "Muchas normas protegen algo: que se entienda, que nadie quede fuera, que se cuide a una persona o que se respete un momento. Relacionar norma y motivo ayuda a aplicarla con criterio.",
      "La misma conducta puede ser adecuada en un lugar e inadecuada en otro. Bromear fuerte puede estar bien entre amigos y molestar durante una exposición. También el silencio cambia de sentido según la situación; no siempre significa desinterés ni acuerdo.",
      "Cuando una norma es de una comunidad, quizá no te expliquen su motivo, o no corresponda preguntarlo. Se puede respetar sin conocerlo. Inventar una explicación, sobre todo espiritual, es un error: solo se informa lo que las personas autorizadas decidieron compartir.",
  ],
  vocab=[("motivo", "razón de una norma"), ("adecuado", "que conviene a la situación"), ("registro", "forma de hablar según la situación"), ("cuidar", "evitar un daño a alguien"), ("criterio", "capacidad de decidir con razones")],
  worked=[
      W("Unir norma y motivo", C3 + " ¿Qué protege la norma de los apellidos?", ["Se refiere a lo que sale al aire.", "El motivo escrito es cuidar a las personas."], "Protege la identidad de las personas."),
      W("Aplicar según situación", "En la entrevista del patio, que no se emite, ¿hace falta apagar el teléfono por interferencia?", ["El motivo es el sonido de la transmisión.", "En el patio no se transmite."], "Ese motivo no aplica, aunque silenciarlo sigue siendo atento."),
  ],
  mistakes=[
      M("Pensar que el silencio de alguien significa que está de acuerdo.", "Puede tener muchos sentidos.", "Pregunta si corresponde."),
      M("Explicar a otros por qué una comunidad tiene una norma sin que te lo hayan dicho.", "Se inventa un motivo.", "Di que es su norma y que no conoces la razón."),
  ],
  R=S((C3 + " ¿Para qué se habla por turnos?", "Para que se entienda", "Es el motivo escrito."),
      ("En la radio escolar, ¿qué aparato hay que apagar?", "El teléfono", "Interfiere el sonido."),
      ("¿Qué no se dice al aire en la radio del caso? A) nombres de canciones B) apellidos C) la hora", "B", "El acuerdo protege a las personas.")),
  C=S(("«Habla Camila Soto, de 8.º B», dice un alumno al aire. ¿Qué motivo se afecta? A) el cuidado de las personas B) la interferencia C) los turnos", "A", "Entrega un apellido."),
      ("Verdadero o falso: se puede respetar una norma aunque no se conozca su motivo.", "Verdadero", "El respeto no exige explicación."),
      ("Dos personas hablan encima en el estudio. ¿Qué norma se rompe?", "Hablar por turnos", "Impide entender a ambas.")),
  A=S(("Corrige la presentación al aire de «Camila Soto».", "Habla Camila", "Omite el apellido."),
      ("Suena un teléfono al aire. ¿Qué acuerdo recordarías y con qué motivo?", "Apagar teléfonos porque interfieren el sonido", "Une norma y razón."),
      ("En una asamblea, ¿conviene el mismo chiste que contaste en el recreo? A) sí siempre B) depende del momento, el público y el propósito C) nunca, porque en una asamblea no se permite reír", "B", "La adecuación depende de la situación.")),
  Z=S(("Un entrevistado guarda silencio ante una pregunta. ¿Cómo actúas sin interpretar de más?", "Espero y le ofrezco pasar a otra pregunta", "No atribuye intención al silencio."),
      ("Visitando una sede te piden sentarte en cierto sector y no explican por qué. ¿Qué haces? A) exijo la razón B) lo cumplo y no invento explicaciones C) me siento ahí un rato y me cambio cuando no miran", "B", "La norma es de quienes reciben.")),
  D=S(('Norma escolar inventada: «hablar bajo en la biblioteca, para no distraer». ¿En qué caso ese motivo no se aplica? A) hay un curso leyendo B) alguien estudia para una prueba C) está cerrada y un equipo ordena libros sin nadie leyendo', 'C', 'Sin personas concentradas no hay a quién distraer.'),
      ("Clasifica estas razones como conocida o supuesta: a) «apagar porque lo dice el cartel: interfiere»; b) «piden silencio seguramente por algo sagrado».", "a conocida, b supuesta", "La segunda no tiene fuente.")),
  context=S(("La entrevista al aire es a un adulto mayor del barrio que prefiere trato de usted. ¿Cómo lo saludas y presentas?", "Con usted y solo por su nombre", "Respeta su preferencia y la norma de apellidos.")),
  selfcheck=S(('¿Cuál es el motivo escrito de apagar los teléfonos en la radio?', 'Que interfieren el sonido', 'El caso lo dice entre paréntesis.'),
              ("¿Invento motivos para normas ajenas?", "No", "Sería información falsa."),
              ("¿Un mismo modo de hablar sirve siempre?", "No", "Depende de la situación.")),
  task=T("Haz una tabla de cuatro normas de dos espacios escolares: norma, motivo, qué pasa si se rompe. Agrega una fila «norma de un lugar que visito» con motivo «no lo sé; pregunto si corresponde».",
         "Norma: pedir la palabra. Motivo: que todos puedan hablar.",
         ["Motivos pertinentes.", "Consecuencias concretas.", "No inventa en la última fila."], "La tabla.",
         ["Poner «porque sí».", "Atribuir motivos a una comunidad."], "Preguntar cuándo no aplicaría cada norma."),
  reinforce="Observa una conversación familiar y anota una norma implícita sin datos privados.",
  extend="Escribe un saludo formal y otro informal para la misma persona.")

# --- clase 4
I4 = ("Encargo inventado: debes intervenir en el consejo escolar para pedir un bebedero en el patio. Tienes un minuto. Dato propio: contaste dos bebederos, uno sin agua. "
      "Dato de la auxiliar Norma (autorizó citarla): «En los recreos se hace fila».")
L(OA, 4, materials=MAT,
  use="Aprenderé a preparar una intervención respetuosa, atribuida y ajustada a la situación.",
  prior=["Sé relacionar normas y motivos.", "Sé atribuir datos."],
  explain=[
      "Una intervención formal se prepara: saludo, quién soy y a quién represento, qué pido, con qué datos, y agradecimiento. Cada dato se atribuye: lo que vi, lo que me dijeron y quién me autorizó a repetirlo.",
      "No se habla por otros sin encargo. Decir «todo el curso quiere» exige haber preguntado. Y después de intervenir, se escucha la respuesta sin interrumpir.",
      "Estas habilidades sirven en muchos espacios, pero no alcanzan para participar en uno ritual: ahí pueden regir otros turnos, personas autorizadas y silencios que solo la comunidad enseña. Si te invitan, tu mejor intervención puede ser preguntar antes y seguir las indicaciones que te den.",
  ],
  vocab=[("intervención", "participación hablada en una instancia"), ("representar", "hablar por otros con su encargo"), ("petición", "lo que se solicita"), ("fundamento", "dato o razón que apoya"), ("réplica", "respuesta a lo dicho")],
  worked=[
      W("Armar la estructura", I4 + " Escribe saludo y petición.", ["Saluda al consejo y preséntate.", "Di la petición en una frase."], "«Buenas tardes, soy Matías, de 8.º. Pido revisar la instalación de un bebedero en el patio»."),
      W("Atribuir los datos", "Incorpora los dos datos.", ["Uno es observación propia.", "El otro es de Norma."], "«Conté dos bebederos y uno no tiene agua. La señora Norma señala que en los recreos se hace fila»."),
  ],
  mistakes=[
      M("Decir «todos los estudiantes exigen un bebedero».", "No consultaste a todos.", "Habla de tus datos y de quienes sí te encargaron algo."),
      M("Empezar reclamando contra alguien.", "Cierra la conversación.", "Presenta la petición y los hechos."),
  ],
  R=S((I4 + " ¿Cuánto tiempo tienes?", "Un minuto", "El encargo lo fija."),
      ("En el encargo del bebedero, ¿qué dijo la auxiliar Norma?", "Que en los recreos se hace fila", "Es su cita autorizada."),
      ("¿Qué va primero en una intervención formal? A) el agradecimiento por haber escuchado B) el saludo y presentación C) la réplica", "B", "Abre la participación.")),
  C=S(("¿Cuál es un fundamento? A) «Uno de los dos bebederos no tiene agua» B) «Buenas tardes a todas las personas del consejo escolar» C) «Gracias»", "A", "Es un dato que apoya la petición."),
      ("Verdadero o falso: puedo hablar en nombre del curso aunque no le haya preguntado.", "Falso", "Representar requiere encargo."),
      ("¿Qué haces cuando la directora responde? Escoge: interrumpir o escuchar hasta el final.", "Escuchar hasta el final", "La réplica viene después.")),
  A=S(('¿Qué frase reemplaza «Los bebederos son un desastre» por un fundamento? A) «De los dos bebederos que conté, uno no tiene agua» B) «Los bebederos dan vergüenza» C) «Nadie en la escuela puede tomar agua»', 'A', 'Entrega un hecho verificable sin exagerar.'),
      ("Ordena: a) datos, b) agradecimiento, c) saludo, d) petición.", "c, d, a, b", "Sigue la estructura preparada."),
      ("Te preguntan cuántos alumnos hacen la fila y no los contaste. ¿Qué respondes?", "No tengo ese número; puedo contarlo y traerlo", "No inventa un dato.")),
  Z=S(("¿Qué fortalece más la petición: agregar «es muy urgente» tres veces o llevar el conteo de la fila? Explica.", "El conteo, porque es un dato comprobable", "La repetición no demuestra nada."),
      ("¿Sirve esta misma estructura para tomar la palabra en una ceremonia a la que te invitaron? A) sí, siempre B) no necesariamente: allí rigen las indicaciones de la comunidad C) sí, siempre que dure un minuto y se saluda primero", "B", "Los espacios rituales tienen normas propias.")),
  D=S(('¿Qué intervención está completa y bien atribuida? A) «Todos exigimos un bebedero ya» B) «Soy Matías. La señora Norma cuenta que ella midió que no alcanza» C) «Buenas tardes, soy Matías, de 8.º. Pido revisar un bebedero: conté dos y uno no tiene agua; la señora Norma señala que hay fila. Gracias»', 'C', 'Tiene saludo, petición, datos atribuidos y cierre.'),
      ('Responden: «No hay presupuesto este año». ¿Qué réplica es respetuosa y concreta? A) «Siempre dicen lo mismo» B) «Entiendo; ¿se podría reparar el que no tiene agua mientras tanto?» C) «Entonces no hay nada más que hablar»', 'B', 'Reconoce la respuesta y propone una alternativa.')),
  context=S(("Un minuto antes, Norma te dice que prefiere no ser nombrada. ¿Qué haces con su dato?", "No la nombro y consulto si puedo usar el dato; si no, lo omito", "Puede retirar su autorización.")),
  selfcheck=S(('«Uno no tiene agua» es de tu conteo. ¿Y quién dijo que se hace fila?', 'La auxiliar Norma', 'El encargo le atribuye esa frase.'),
              ('No consultaste al curso. ¿Puedes decir «mi curso pide»?', 'No', 'Representar exige un encargo.'),
              ('Terminaste de hablar y responde la directora. ¿Qué haces?', 'La escucho sin interrumpir', 'Interactuar incluye oír la respuesta.')),
  task=T("Practica en voz alta la intervención del bebedero cronometrando un minuto; entrega el guion y una autoevaluación con dos mejoras.",
         "Mejora: hablar más lento y mirar al consejo.",
         ["Cabe en un minuto.", "Datos atribuidos.", "Dos mejoras concretas."], "Guion y autoevaluación.",
         ["Exagerar cifras.", "Hablar por quienes no consultaste."], "Preguntar qué haría ante una negativa."),
  reinforce="Escribe la petición en una sola frase.",
  extend="Adapta la intervención para contársela a un amigo y compara registros.")

"""Cuaderno del estudiante, 8.º básico, Lengua Indígena, OF C: expresión oral en diversas situaciones.

No enseña a hablar una lengua originaria: practica en castellano la habilidad de preparar y ajustar lo que se dice.
"""
from __future__ import annotations

from li_common import L, M, T, W, cita, ex

OA = "LI08 OF C"
MAT = "Lápiz, hojas y tu voz. Los guiones y las situaciones están escritos aquí y son inventados."


def S(*items):
    return [ex(*item) for item in items]


# --- clase 1
E1 = ("Cuatro encargos inventados: E1 avisar por parlante que la feria cambia al gimnasio; E2 contar a un amigo una película que inventaste; "
      "E3 explicar a 2.º básico cómo cuidar un libro; E4 pedir al director permiso para un mural.")
L(OA, 1, materials=MAT,
  use="Aprenderé a situar un acto de habla antes de decirlo: propósito, oyentes, canal y tiempo.",
  prior=["Sé hablar frente a otros.", "Sé distinguir situaciones formales e informales."],
  explain=[
      "Hablar bien no es hablar siempre igual. Antes de abrir la boca conviene preguntarse para qué voy a hablar, quién me escucha, por qué canal y cuánto tiempo tengo. Esas cuatro respuestas deciden qué decir primero y con qué palabras.",
      "Un aviso por parlante debe ser corto y repetir lo esencial, porque nadie puede preguntar. Una explicación a niños pequeños usa pasos y ejemplos. Una petición necesita razones.",
      "Hablar una lengua originaria en situaciones reales se aprende con hablantes, no en este cuaderno. Se puede citar una palabra con su fuente, como " + cita(8, "rapa-nui", "Vānaŋa") + ", sin pretender saber pronunciarla ni usarla. Aquí entrenamos la preparación en castellano.",
  ],
  vocab=[("propósito", "para qué se habla"), ("oyentes", "quienes escuchan"), ("canal", "medio por el que llega la voz"), ("avisar", "informar algo breve y útil"), ("persuadir", "lograr que otro acepte o haga algo")],
  worked=[
      W("Analizar E1", E1 + " Propósito, oyentes y canal de E1.", ["Se informa un cambio.", "Escucha quien esté en la escuela.", "Sale por parlante."], "Informar; la comunidad presente; parlante."),
      W("Elegir lo primero", "En E1, ¿empiezas por la historia de la feria o por el cambio de lugar?", ["El oyente puede oír solo un trozo.", "Lo urgente es dónde ir."], "Por el cambio: la feria es en el gimnasio."),
  ],
  mistakes=[
      M("Preparar lo mismo para el director y para un amigo.", "Cambian la relación y el propósito.", "Ajusta trato y razones."),
      M("Creer que hablar fuerte basta para que se entienda.", "También importan orden y pausas.", "Di una idea por frase."),
  ],
  R=S((E1 + " ¿Cuál encargo busca pedir un permiso?", "E4", "Solicita autorización para un mural."),
      ("En el encargo E3, ¿quiénes escuchan?", "Niños de 2.º básico", "El encargo lo dice."),
      ("¿Qué es el canal? A) el tema B) el medio por el que llega la voz C) el tiempo que dura el mensaje completo", "B", "Por ejemplo, un parlante.")),
  C=S(("¿Qué encargo necesita razones para convencer? A) E4 B) E2 C) E1", "A", "El director decide si autoriza."),
      ("Verdadero o falso: en un aviso por parlante los oyentes pueden interrumpir para preguntar.", "Falso", "La voz llega en un solo sentido."),
      (cita(8, "rapa-nui", "Vānaŋa") + ". ¿Aprendiste con esta fila a pronunciar la palabra?", "No", "La fila no entrega pronunciación.")),
  A=S(('¿Qué aviso de E1 sirve para el parlante? A) «Atención: la feria se hará en el gimnasio. Repito: en el gimnasio» B) «Como saben, la feria tiene una larga historia que les voy a contar» C) «Hubo un cambio, después les digo cuál»', 'A', 'Es breve y repite lo esencial.'),
      ("Para E3, elige la mejor primera frase: A) «La conservación bibliográfica exige protocolos» B) «Primero, lávate las manos antes de abrir el libro» C) «Como todos saben ya»", "B", "Es un paso claro para su edad."),
      ('En E4 pides permiso para un mural. ¿Qué frase es una razón? A) «Buenos días, director» B) «El muro está rayado y un mural lo mejoraría» C) «¿Nos da permiso, por favor?»', 'B', 'Entrega un motivo que apoya la petición.')),
  Z=S(("¿Por qué E2 permite más pausas, risas y desvíos que E1?", "Porque es una conversación cercana donde el otro puede intervenir", "La situación informal lo admite."),
      ("Tienes 20 segundos para E4. ¿Qué dejas y qué quitas entre: saludo, historia de tu afición al dibujo, petición, una razón?", "Dejo saludo, petición y razón; quito la historia", "Lo esencial cabe en el tiempo.")),
  D=S(('¿Qué mensaje de voz ajusta E1 para una sola amiga? A) «Atención, comunidad escolar: repito, gimnasio» B) «Estimada: se informa un cambio de recinto» C) «Oye, la feria ahora es en el gimnasio, nos vemos ahí»', 'C', 'El trato es cercano y dirigido a ella.'),
      ('Vas a felicitar a un equipo del colegio en un acto. ¿Qué ficha corresponde? A) felicitar; estudiantes y familias; micrófono; un minuto B) pedir permiso; el director; carta; sin límite C) avisar un cambio; un amigo; mensaje; diez segundos', 'A', 'Responde propósito, oyentes, canal y tiempo.')),
  context=S(("El parlante falla y debes avisar sala por sala. ¿Qué puedes agregar al aviso que antes no podías?", "Preguntar si hay dudas y responderlas", "Ahora el canal permite ida y vuelta.")),
  selfcheck=S(('Antes de pedir el permiso del mural, ¿cuál es tu propósito: pedir o entretener?', 'Pedir', 'E4 solicita una autorización.'),
              ('Explicas a 2.º básico cómo cuidar un libro. ¿Usas pasos simples o términos técnicos?', 'Pasos simples', 'Calzan con la edad de los oyentes.'),
              ("¿Este cuaderno me enseña a hablar una lengua originaria?", "No", "Eso se aprende con hablantes.")),
  task=T("Elige dos encargos de E1 a E4, haz su ficha y dilos en voz alta. Escribe tres diferencias entre cómo los dijiste.",
         "E1 más corto y lento; E2 con más gestos.",
         ["Dos fichas completas.", "Diferencias concretas.", "Ajuste al propósito."], "Fichas y comparación.",
         ["Leer igual ambos.", "Imitar burlonamente una forma de hablar."], "Preguntar qué decidió primero."),
  reinforce="Responde las cuatro preguntas antes de tu próximo recado.",
  extend="Prepara el mismo aviso para 20 y para 60 segundos.")

# --- clase 2
G2 = ("Guion inventado de un aviso radial: «Atención, vecinos de Villa Estación. [pausa] Este jueves, no el miércoles, habrá cambio de libros en la plaza. "
      "Lleven uno y tomen otro. [pausa] Repito: jueves, en la plaza, desde las cinco».")
L(OA, 2, materials=MAT,
  use="Aprenderé a escuchar un mensaje oral para captar lo esencial, tomar notas y reconocer lo que no se dijo.",
  prior=["Sé situar un mensaje oral.", "Sé anotar datos breves."],
  explain=[
      "Escuchar para comprender pide un plan: antes, saber qué dato busco; durante, anotar palabras clave sin querer copiar todo; después, revisar y preguntar lo que faltó.",
      "Los hablantes ayudan con señales: repiten, corrigen («este jueves, no el miércoles»), hacen pausas y elevan la voz en lo importante. Esas señales indican qué conviene retener y merecen quedar en tus apuntes.",
      "Si no escuché algo, lo marco con un signo de pregunta. No relleno. En una lengua que estoy aprendiendo pasa lo mismo: reconocer una palabra suelta no permite asegurar qué dijo la frase completa.",
  ],
  vocab=[("palabra clave", "término que resume un dato"), ("repetición", "decir otra vez para reforzar"), ("autocorrección", "enmienda de quien habla"), ("nota", "apunte breve"), ("confirmar", "verificar que entendí")],
  worked=[
      W("Tomar notas", G2 + " Anota en palabras clave.", ["Busca qué, cuándo, dónde.", "Copia solo lo esencial."], "Cambio libros / jueves 5 / plaza / llevar 1."),
      W("Aprovechar una señal", "¿Por qué dice «no el miércoles»?", ["Previene una confusión.", "Subraya el día correcto."], "Para destacar que el día es jueves."),
  ],
  mistakes=[
      M("Anotar «miércoles» porque se oyó esa palabra.", "Se dijo para descartarlo.", "Atiende a la frase completa."),
      M("Escribir la dirección exacta de la plaza.", "El mensaje no la dio.", "Márcala como pregunta pendiente."),
  ],
  R=S((G2 + " ¿Qué día es el cambio de libros?", "Jueves", "Se dice y se repite."),
      ("En el aviso radial de Villa Estación, ¿dónde será la actividad?", "En la plaza", "El guion lo menciona dos veces."),
      ("¿Desde qué hora es el cambio de libros? A) las tres B) las cinco C) las siete", "B", "Lo indica la repetición final.")),
  C=S(("¿Qué señal usa el guion para destacar lo importante? A) la repetición B) un chiste C) una pregunta sin respuesta", "A", "Vuelve sobre día, lugar y hora."),
      ("Verdadero o falso: el aviso dice a qué hora termina la actividad.", "Falso", "Solo informa desde cuándo."),
      ("¿Qué hay que llevar al cambio de libros?", "Un libro", "Se lleva uno y se toma otro.")),
  A=S(('¿Qué mensaje a tu familia transmite el aviso radial sin agregar datos? A) «El miércoles venden libros en la plaza» B) «Jueves desde las cinco, en la plaza, cambio de libros: lleven uno» C) «Jueves de cinco a siete, en la sede, cambio de libros»', 'B', 'Conserva día, hora, lugar y condición.'),
      ("Oíste mal la hora. ¿Qué anotas? A) la hora que me parece más probable B) «hora: ?» y la confirmo C) nada del aviso", "B", "Marca lo dudoso y busca verificarlo."),
      ('¿Cuál de estas preguntas NO responde el aviso radial? A) ¿qué día es? B) ¿qué hay que llevar? C) ¿qué pasa si llueve?', 'C', 'El guion no dice nada sobre la lluvia.')),
  Z=S(("¿Por qué anotar cada palabra puede hacerte perder información?", "Porque mientras copio dejo de escuchar lo que sigue", "La nota breve libera atención."),
      ("Alguien resume: «La radio invita a vender libros el jueves». ¿Qué está mal?", "Se trata de intercambiar, no de vender", "Cambia el sentido del mensaje.")),
  D=S(("Pide a alguien que lea el guion una sola vez y diseña antes una tabla de qué, cuándo, dónde, qué llevar. Escribe cómo quedaría bien llena.", "Cambio de libros; jueves desde las cinco; plaza; un libro", "La tabla guía la escucha."),
      ('¿Cómo confirmas los datos con la radio sin darlos por seguros? A) «¿El cambio es el jueves desde las cinco en la plaza?» B) «Ya sé todo, solo aviso que iré» C) «El miércoles estaré allí»', 'A', 'Verifica en forma de pregunta.')),
  context=S(('Tu vecino dice que oyó «miércoles». ¿Qué respondes con respeto? A) «No escuchas nada» B) «Creo que dijeron jueves, no miércoles; confirmémoslo» C) «Está bien, vayamos el miércoles»', 'B', 'Corrige con el dato y propone verificar.')),
  selfcheck=S(('Quieres saber cuándo es la actividad. ¿Qué dos datos buscas en el aviso?', 'El día y la hora', 'Juntos responden la pregunta cuándo.'),
              ('Si no oíste la hora, ¿qué signo la marca en tus notas?', 'Un signo de pregunta', 'Así queda pendiente de confirmar.'),
              ("¿Reconocer una palabra basta para entender todo?", "No", "Falta el resto del mensaje.")),
  task=T("Escucha el guion leído por otra persona (o grábalo tú), toma notas en un minuto y compara con el texto: qué acertaste, qué faltó y qué agregaste.",
         "Me faltó «lleven uno».",
         ["Notas breves.", "Comparación honesta.", "Una estrategia para mejorar."], "Notas y comparación.",
         ["Copiar del texto como si lo hubiera oído.", "No marcar dudas."], "Preguntar qué señal le ayudó más."),
  reinforce="Anota qué, cuándo y dónde de un aviso inventado por un familiar.",
  extend="Escribe un aviso con una autocorrección y pruébalo con alguien.")

# --- clase 3
C3 = ("Borrador oral inventado: «Eh, bueno, la huerta... hay lechugas. Se riega los lunes. El sol les pega fuerte. Por eso pusimos malla. Ah, y empezamos en marzo».")
L(OA, 3, materials=MAT,
  use="Aprenderé a relacionar contenido, orden, registro y recursos de la voz para que lo que digo se entienda.",
  prior=["Sé captar lo esencial de un mensaje.", "Sé usar conectores."],
  explain=[
      "Al hablar se combinan varias cosas: qué se dice, en qué orden, con qué palabras y cómo suena. Si el orden salta, el oyente se pierde aunque cada dato sea correcto.",
      "Los conectores orales («primero», «además», «por eso», «para terminar») avisan cómo se unen las ideas. La voz también relaciona: una pausa separa temas, el volumen destaca y la mirada comprueba si siguen.",
      "Las muletillas, como «eh» o «bueno», no son un delito; solo estorban si son muchas. Y las formas de pausar, mirar o tomar turnos varían entre personas y comunidades: no se debe juzgar a nadie por no usar las de la escuela.",
  ],
  vocab=[("orden", "secuencia de las ideas"), ("conector oral", "palabra que anuncia la relación entre ideas"), ("muletilla", "expresión repetida sin aporte"), ("volumen", "intensidad de la voz"), ("énfasis", "destacar algo al hablar")],
  worked=[
      W("Reordenar", C3 + " ¿Qué dato conviene primero?", ["«Empezamos en marzo» sitúa la historia.", "Debe abrir."], "«Empezamos la huerta en marzo»."),
      W("Relacionar causa", "Une el sol con la malla.", ["El sol es la causa.", "La malla es la respuesta."], "«Como el sol pega fuerte, pusimos una malla»."),
  ],
  mistakes=[
      M("Soltar datos en el orden en que se recuerdan.", "Se pierden las relaciones.", "Ordena: inicio, cultivo, problema, solución."),
      M("Subir la voz en cada palabra.", "Si todo destaca, nada destaca.", "Reserva el énfasis para una o dos ideas."),
  ],
  R=S((C3 + " ¿Qué día se riega?", "Los lunes", "El borrador lo dice."),
      ("En el borrador de la huerta, ¿por qué pusieron malla?", "Porque el sol pega fuerte", "Es la causa que se menciona."),
      ("¿Cuál es una muletilla? A) lechugas B) eh C) marzo", "B", "No aporta contenido.")),
  C=S(("¿Qué conector anuncia el cierre? A) para terminar B) además de eso C) porque", "A", "Avisa que viene lo último."),
      ("Verdadero o falso: una pausa puede ayudar a separar dos temas.", "Verdadero", "El silencio marca el cambio."),
      ("¿Qué recurso sirve para saber si te están siguiendo: la mirada o el título?", "La mirada", "Permite observar las reacciones.")),
  A=S(("Ordena: a) por eso pusimos malla; b) empezamos en marzo; c) el sol pega fuerte; d) hay lechugas que regamos los lunes.", "b, d, c, a", "Va de origen a cultivo, problema y solución."),
      ('¿Qué versión de «Eh, bueno, la huerta... hay lechugas» quita las muletillas sin cambiar el contenido? A) «En nuestra huerta hay lechugas» B) «Eh, en la huerta, bueno, hay lechugas» C) «En nuestra huerta hay muchas lechugas gigantes»', 'A', 'Dice lo mismo con claridad.'),
      ('Quieres destacar la solución al problema de la huerta. ¿Dónde pones el énfasis? A) en «eh, bueno» B) en la malla C) en el día de riego', 'B', 'La malla responde al sol fuerte.')),
  Z=S(("Un expositor habla bajo y mira poco, pero su contenido está claro y ordenado. ¿Qué observación es justa? A) no sabe nada B) podría subir el volumen para que llegue al fondo C) debe aprender a hablar igual que yo, con los mismos gestos", "B", "Se centra en una conducta mejorable."),
      ("¿Qué cambia si dices «pusimos malla, por eso el sol pega fuerte»?", "Invierte causa y consecuencia", "El conector queda mal usado.")),
  D=S(('¿Qué versión de la huerta está bien ordenada y enlazada? A) «Pusimos malla; por eso el sol pega. Marzo. Lechugas» B) «El sol pega fuerte. Además, marzo. Para terminar, hay lechugas» C) «En marzo empezamos. Hoy hay lechugas que regamos los lunes. Como el sol pega fuerte, pusimos malla»', 'C', 'Sigue origen, cultivo, problema y solución.'),
      ('En «Como el sol pega fuerte, pusimos malla», ¿dónde va la pausa que separa causa y solución? A) después de «fuerte» B) después de «Como» C) después de «pusimos»', 'A', 'Ahí termina la causa y empieza la respuesta.')),
  context=S(('Expones en un patio con ruido. ¿Qué ajuste ayuda? A) hablar más rápido para terminar B) hablar más fuerte y lento, señalando lo que nombras C) mirar la hoja y bajar la voz', 'B', 'Compensa el ruido del lugar.')),
  selfcheck=S(('¿Qué dato de la huerta va primero para situar al oyente?', 'Que empezamos en marzo', 'Marca el origen de la historia.'),
              ('Si destacas todas las palabras, ¿el oyente distingue lo principal?', 'No', 'Nada sobresale sobre el resto.'),
              ("¿Juzgo a otros por pausar distinto?", "No", "Las formas varían.")),
  task=T("Di la versión mejorada de la huerta en 40 segundos, grábala o dísela a alguien y anota dos aciertos y un ajuste.",
         "Acierto: orden claro. Ajuste: menos «eh».",
         ["Orden reconocible.", "Conectores correctos.", "Autoevaluación concreta."], "Guion y observaciones.",
         ["Leer sin mirar.", "Evaluar la voz como defecto personal."], "Preguntar qué relación quiso marcar."),
  reinforce="Cuenta tu mañana usando primero, después y al final.",
  extend="Presenta el mismo contenido empezando por el problema.")

# --- clase 4
N4 = ("Material inventado: ficha sobre la biblioteca del barrio El Faro. Dato de la ficha: abre martes y viernes. Dicho por Rebeca, encargada (autorizó citarla): "
      "«Los viernes llega más gente». Tu observación: viste un estante de revistas.")
L(OA, 4, materials=MAT,
  use="Aprenderé a preparar y decir una exposición breve que atribuya sus fuentes y deje espacio a preguntas.",
  prior=["Sé ordenar ideas orales.", "Sé atribuir datos."],
  explain=[
      "En una exposición oral no hay comillas visibles: la atribución se dice. «Según la ficha», «Rebeca, la encargada, nos contó» o «yo observé» permiten que el público sepa de dónde viene cada cosa.",
      "La estructura puede ser: anunciar el tema, entregar dos o tres ideas con su fuente, cerrar y abrir preguntas. Ante una pregunta que no sé responder, lo digo y ofrezco averiguar.",
      "Si quisiera incluir una palabra de una lengua originaria, tendría que decir su fuente y no inventar su pronunciación. Es preferible invitar a un hablante a enseñarla que repetirla mal ante un público.",
  ],
  vocab=[("exposición", "presentación oral de un tema"), ("atribución oral", "decir en voz alta la fuente"), ("anuncio", "frase que presenta el tema"), ("ronda de preguntas", "momento para consultas"), ("tarjeta de apoyo", "apunte breve para guiarse")],
  worked=[
      W("Atribuir hablando", N4 + " Di los tres datos con su fuente.", ["Ficha para los días.", "Rebeca para el viernes.", "Tú para el estante."], "«Según la ficha, abre martes y viernes. Rebeca cuenta que los viernes llega más gente. Yo vi un estante de revistas»."),
      W("Responder sin saber", "Preguntan cuántos libros hay.", ["No está en el material.", "No se debe adivinar."], "«No lo sé; puedo preguntar a Rebeca»."),
  ],
  mistakes=[
      M("Decir «los viernes va todo el barrio».", "Rebeca solo dijo que llega más gente.", "Repite el dato en su medida."),
      M("Leer la ficha completa palabra por palabra.", "Pierdes al público.", "Usa una tarjeta con claves."),
  ],
  R=S((N4 + " ¿Qué días abre la biblioteca?", "Martes y viernes", "Lo dice la ficha."),
      ("En el material de El Faro, ¿quién es Rebeca?", "La encargada de la biblioteca", "Así se presenta."),
      ("¿Qué dato es observación tuya? A) los horarios B) el estante de revistas C) que los viernes llega más gente", "B", "El material lo marca como visto por ti.")),
  C=S(("¿Cuál es una atribución oral? A) «Rebeca nos contó que...» B) «Es evidente que...» C) «Todo el mundo sabe muy bien que...»", "A", "Nombra la fuente."),
      ("Verdadero o falso: admitir que no sabes una respuesta arruina la exposición.", "Falso", "Es honesto y se puede averiguar."),
      ("Al exponer sobre la biblioteca, ¿qué utilidad tiene llevar una tarjeta de apoyo?", "Para recordar el orden sin leer todo", "Libera la mirada hacia el público.")),
  A=S(('¿Qué frase sirve para anunciar la exposición sobre la biblioteca? A) «Y eso sería todo» B) «¿Alguna pregunta?» C) «Hoy les contaré tres cosas sobre la biblioteca de El Faro»', 'C', 'Presenta el tema y prepara al público.'),
      ('¿Cuál es una buena tarjeta de apoyo para exponer? A) martes y viernes / Rebeca: viernes, más gente / yo: revistas B) la exposición entera copiada palabra por palabra C) biblioteca', 'A', 'Guarda claves y fuentes sin ser un texto para leer.'),
      ("Corrige: «Los viernes está llenísimo, lo vi», cuando solo lo oíste de Rebeca.", "Rebeca nos contó que los viernes llega más gente", "Devuelve el dato a su fuente.")),
  Z=S(("¿Por qué conviene decir la fuente antes del dato y no solo al final de todo?", "Para que el oyente sepa de quién es cada dato mientras escucha", "Oralmente no puede volver atrás."),
      ("Alguien del público corrige un horario. ¿Qué respondes? A) insisto en mi dato para no mostrar dudas frente al público presente B) agradezco y digo que lo verificaré con la encargada C) me enojo", "B", "La corrección se comprueba.")),
  D=S(('¿Qué exposición atribuye bien los tres datos? A) «Abre martes y viernes, todos saben que se llena y hay revistas» B) «Según la ficha, abre martes y viernes; Rebeca cuenta que los viernes llega más gente; yo vi un estante de revistas» C) «Rebeca dice que abre; yo oí que los viernes hay revistas»', 'B', 'Cada dato queda unido a su fuente real.'),
      ('Preguntan: «¿abre los sábados?». ¿Qué respondes usando solo el material? A) «Sí, seguro» B) «No abre, porque ninguna biblioteca de barrio atiende un día sábado» C) «La ficha menciona martes y viernes, no sábados; puedo confirmarlo»', 'C', 'No afirma más de lo que consta.')),
  context=S(("Presentas ante familias y Rebeca está presente. ¿Qué le preguntas antes?", "Si sigue autorizando que cite lo que dijo", "El público cambió y conviene confirmar.")),
  selfcheck=S(('¿De quién es el dato «los viernes llega más gente»?', 'De Rebeca', 'El material cita sus palabras.'),
              ('¿En qué momento de la exposición se abren las preguntas?', 'Al final', 'La estructura las pone tras el cierre.'),
              ("¿Puedo inventar cómo suena una palabra que solo leí?", "No", "Pediría ayuda a un hablante.")),
  task=T("Expón un minuto sobre la biblioteca de El Faro con tarjeta de apoyo y una pregunta de tu oyente. Entrega la tarjeta y la respuesta que diste.",
         "Pregunta: ¿hay revistas? Respuesta: vi un estante.",
         ["Tres datos atribuidos.", "No lee.", "Responde sin inventar."], "Tarjeta y respuesta.",
         ["Exagerar datos.", "Omitir la fuente."], "Pedir al oyente que diga de quién era cada dato."),
  reinforce="Cuenta un dato diciendo siempre quién te lo dio.",
  extend="Adapta la exposición a niños pequeños sin perder las fuentes.")

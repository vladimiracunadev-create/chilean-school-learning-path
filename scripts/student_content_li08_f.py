"""Cuaderno, 8.º básico, Lengua Indígena. OF F: lectura comprensiva de textos sobre el contexto social indígena actual.

Todos los textos (noticia, aviso, carta, entrevista, columna) son inventados.
"""
from __future__ import annotations

from li_common import L, T, W, M, ex, arith, cita

OA = "LI08 OF F"
MAT = "Lápiz y hojas. Los textos que se leen están completos en este cuaderno."

NOTICIA = ("Noticia (inventada). Boletín del barrio El Mirador, 12 de mayo (fecha de ejemplo), firmada por Rocío Andrade: «La asociación indígena Raíz de Barrio (inventada) pidió al municipio una sala para su taller de lengua. "
           "Hoy se reúne en casas. El municipio respondió que revisará la disponibilidad en junio. La asociación señala que el taller tiene 25 inscritos.»")

# ---------------------------------------------------------------- 1
L(
    OA, 1, materials=MAT,
    use="Aprenderé a situar un texto sobre un tema social actual antes de interpretarlo: tipo de texto, autoría, fecha, lugar, voces y permiso.",
    prior=["Sé que un texto lo escribe alguien con un propósito.", "Sé reconocer una noticia y un aviso."],
    explain=[
        "El contexto social actual de los pueblos originarios incluye asuntos de hoy: dónde reunirse, cómo enseñar la lengua, trabajo, estudio, vivienda, medios y tecnología, en el campo y en la ciudad. Esos asuntos aparecen en textos distintos: noticias, avisos, cartas, entrevistas, publicaciones en redes.",
        "Situar un texto es responder antes de leer a fondo: ¿qué tipo de texto es?, ¿quién lo firma?, ¿cuándo y dónde se publicó?, ¿qué voces aparecen dentro?, ¿puedo compartirlo? La fecha es clave, porque una situación actual cambia: lo que era un pedido en mayo puede estar resuelto o rechazado meses después.",
        "También hay que distinguir al autor del texto de las voces citadas. Una periodista puede firmar la noticia y reproducir lo que dice una asociación y lo que responde un municipio. Cada afirmación pertenece a quien la hace; la firma no convierte todo en comprobado.",
    ],
    vocab=[("contexto social", "situaciones que viven las personas en un tiempo y lugar"), ("voz citada", "persona o grupo cuyas palabras reproduce el texto"), ("vigencia", "si lo dicho sigue siendo cierto al leerlo"), ("propósito", "para qué se escribió el texto")],
    worked=[
        W("Situar la noticia", NOTICIA, ["Tipo: noticia de un boletín de barrio.", "Autora y fecha: Rocío Andrade, 12 de mayo.", "Voces: la asociación y el municipio."], "Noticia de Rocío Andrade (12 de mayo) con dos voces: la asociación Raíz de Barrio y el municipio."),
        W("Vigencia", "Lees esa noticia en septiembre. ¿Puedes decir que el municipio está revisando la sala?", ["La noticia anunció una revisión para junio.", "En septiembre ese plazo ya pasó.", "Hace falta una fuente más reciente."], "No. Solo puedo decir que en mayo anunció que revisaría en junio."),
    ],
    mistakes=[
        M("Atribuir a la periodista lo que dijo la asociación.", "La autora informa palabras de otros, no necesariamente las sostiene.", "Escribe «la asociación señala, según la noticia»."),
        M("Leer una noticia antigua como si fuera de hoy.", "Las situaciones sociales cambian y el texto no se actualiza solo.", "Anota la fecha antes de usar la información."),
    ],
    R=[
        ex("¿Quién firma la noticia del boletín El Mirador?", "Rocío Andrade", "Su nombre aparece como firmante."),
        ex("La asociación pidió: A) dinero B) una sala C) un bus", "B", "Necesita un lugar para el taller."),
        ex("¿Dónde se reúne hoy el taller según el texto?", "En casas", "La noticia lo dice antes de la respuesta municipal."),
    ],
    C=[
        ex("La cifra de 25 inscritos la entrega: A) el municipio B) la asociación C) un conteo de la periodista", "B", "El texto dice que la asociación lo señala."),
        ex("¿Cuál es el propósito principal de la noticia?", "Informar un pedido y su respuesta", "No convence ni invita: da cuenta de hechos."),
        ex("Verdadero o falso: la noticia afirma que la sala ya fue entregada.", "Falso", "Solo habla de revisar la disponibilidad."),
    ],
    A=[
        ex("Aviso inventado: «Taller de lengua, sábados 10:00, sede El Roble. Inscripciones con Elsa Mora». Indica tipo de texto y propósito.", "Aviso; invitar a inscribirse", "Entrega horario, lugar y contacto."),
        ex("Una publicación sin fecha dice «mañana habrá reunión por la sala». ¿Qué problema tiene?", "No se sabe a qué día corresponde «mañana»", "Sin fecha no hay vigencia comprobable."),
        ex("¿Qué fuente sirve mejor para saber qué pasó en junio? A) la misma noticia de mayo, que ya anunciaba la revisión B) un comunicado municipal de julio C) un mensaje reenviado en julio que asegura saber lo ocurrido", "B", "Es posterior, fechada e identificable."),
    ],
    Z=[
        ex("¿Por qué una firma no basta para dar por cierta la cifra de inscritos?", "La autora la recoge de la asociación y no dice haberla comprobado", "La cifra depende de quien la entrega."),
        ex("Alguien comenta: «El municipio se negó». ¿Qué dice realmente la noticia?", "Que revisará la disponibilidad en junio", "Revisar no equivale a negar."),
    ],
    D=[
        ex("¿Qué titular es fiel a la noticia y no adelanta el resultado? A) Municipio niega sala a taller de lengua del barrio B) Piden sala para taller y municipio anuncia revisión C) Taller de lengua consigue por fin una sala propia", "B", "Refleja el pedido y la respuesta pendiente."),
        ex("¿Qué dos datos actualizan directamente la noticia en septiembre? A) cuántos inscritos tenía el taller en mayo y quién firmó la nota B) qué resolvió el municipio y dónde se reúne hoy C) qué opina la autora sobre la lengua y dónde vive actualmente", "B", "Son lo que pudo cambiar desde mayo."),
    ],
    context=[ex("Te llega por mensajería una foto del recorte sin la fecha. Antes de reenviarlo conviene: A) reenviarlo como novedad B) buscar de cuándo es y decirlo C) borrar la firma", "B", "Evita presentar algo antiguo como actual.")],
    selfcheck=[
        ex("¿Qué cinco cosas miro al situar un texto?", "Tipo, autoría, fecha y lugar, voces, permiso para compartir", "Son las preguntas de la explicación."),
        ex("¿Autor y voz citada son siempre lo mismo?", "No", "Un texto puede reproducir voces ajenas."),
        ex("¿Los temas actuales de los pueblos ocurren solo en el campo?", "No", "También se viven en las ciudades."),
    ],
    task=T("Sitúa este texto inventado en una ficha: «Carta al diario escolar La Chispa, 3 de abril, de Joaquín Vidal: Pido que la biblioteca tenga horario hasta las 17:00 para que el grupo de lengua pueda usarla. La encargada me dijo que lo conversará». Incluye tipo, autoría, fecha, voces, propósito y qué habría que averiguar después. Alternativa: haz lo mismo con la noticia de El Mirador.", "Carta de Joaquín Vidal, 3 de abril; voces: él y la encargada; falta saber qué se resolvió.", ["Identifica tipo, autoría y fecha.", "Separa las voces.", "Señala qué puede haber cambiado."], "Ficha de seis datos.", "Dar por aprobado lo que solo se conversará.", "Pedir que ubique en el texto el verbo que muestra que está pendiente."),
    reinforce="Subraya en la noticia quién dice cada afirmación.",
    extend="Imagina el titular de la noticia de seguimiento y anota qué fuente necesitarías para escribirla.",
)

# ---------------------------------------------------------------- 2
ENTREVISTA = ("Entrevista (inventada) publicada en la revista escolar La Chispa. Marcela Pino, técnica en redes, de una asociación indígena de la ciudad (inventada): "
              "«Trabajo instalando internet. Los fines de semana grabo cápsulas de audio con hablantes que aceptan. No publicamos todo: algunas grabaciones quedan solo para la asociación. "
              "Me preocupa que la gente joven crea que la lengua no sirve para hablar de computadores.»")

L(
    OA, 2, materials=MAT,
    use="Aprenderé a leer comprendiendo lo explícito y lo implícito, y a reconocer lo que una entrevista no dice o no entrega.",
    prior=["Sé situar un texto por autoría, fecha y propósito.", "Sé que una inferencia se apoya en pistas."],
    explain=[
        "Comprender un texto tiene niveles. Lo literal es lo que está escrito: se puede señalar con el dedo. Lo inferencial se deduce uniendo pistas. Lo crítico evalúa: ¿es suficiente la información?, ¿quién falta?, ¿qué intención hay?",
        "Un texto sobre la vida actual puede romper ideas que el lector traía. Si alguien cree que las personas de pueblos originarios no trabajan con tecnología, la entrevista muestra un caso que no calza con esa idea. Eso no autoriza la idea contraria, que todos trabajen en redes: es una persona con su propio oficio.",
        "Leer con límites incluye aceptar lo que el texto reserva. Cuando una fuente dice que algunas grabaciones no se publican, no es un vacío que el lector deba llenar ni un secreto que investigar. Es una decisión de quienes las guardan, y se informa tal cual.",
    ],
    vocab=[("literal", "lo que el texto dice expresamente"), ("implícito", "lo que se deduce de pistas"), ("cápsula", "grabación breve sobre un tema"), ("prejuicio", "idea formada antes de conocer el caso")],
    worked=[
        W("Tres niveles de lectura", ENTREVISTA + " Responde: ¿cuál es el oficio de Marcela?, ¿por qué podría grabar cápsulas?, ¿qué voz falta?", ["Literal: instala internet.", "Inferencial: le interesa que la lengua se escuche y se use.", "Crítico: no habla ninguna persona joven aunque se opina sobre ellas."], "Instala internet; probablemente para apoyar el uso de la lengua; falta la voz de jóvenes."),
        W("Una idea previa", "Un lector pensaba que hablar una lengua originaria es «cosa del pasado». ¿Qué parte de la entrevista lo cuestiona?", ["Marcela trabaja con internet.", "Graba cápsulas hoy.", "Le preocupa que se use para hablar de computadores."], "La lengua aparece ligada a actividades y temas actuales."),
    ],
    mistakes=[
        M("Responder una pregunta literal con una suposición.", "Si el dato está escrito, hay que tomarlo del texto.", "Vuelve a la frase exacta antes de contestar."),
        M("Querer averiguar qué dicen las grabaciones reservadas.", "La asociación decidió no publicarlas.", "Informa que existe una reserva y respétala."),
    ],
    R=[
        ex("¿En qué trabaja Marcela Pino?", "Instalando internet", "Es lo primero que cuenta."),
        ex("¿Cuándo graba las cápsulas?", "Los fines de semana", "La entrevista fija ese momento."),
        ex("Las grabaciones reservadas quedan: A) en una red pública B) solo para la asociación C) en el diario", "B", "Ella dice que no se publica todo."),
    ],
    C=[
        ex("«Marcela cree que la lengua puede servir para hablar de computadores» es una lectura: A) literal B) inferencial C) imposible", "B", "Se deduce de su preocupación."),
        ex("¿Qué le preocupa a Marcela?", "Que los jóvenes crean que la lengua no sirve para hablar de computadores", "Es la frase final de la entrevista."),
        ex("Verdadero o falso: la entrevista demuestra que los jóvenes piensan eso.", "Falso", "Expresa una preocupación, sin datos de jóvenes."),
    ],
    A=[
        ex("Mensaje inventado de Raúl Cea: «Estudio enfermería en la ciudad y escucho cápsulas de lengua en el metro». ¿Cuál es una inferencia prudente? A) Raúl estudia una carrera de salud en la ciudad donde vive B) Raúl busca tener contacto con la lengua en su rutina C) Raúl habla la lengua con soltura desde que era un niño", "B", "La rutina de escucha sugiere interés, sin que él lo declare."),
        ex("Un resumen dice: «Marcela publica todas las grabaciones». Corrígelo.", "Marcela explica que algunas quedan solo para la asociación", "El resumen contradecía el texto."),
        ex("¿Qué pregunta apunta a lo crítico? A) ¿Qué instala Marcela durante su trabajo de la semana? B) ¿Quién falta para saber qué piensan los jóvenes? C) ¿Qué días de la semana graba Marcela sus cápsulas?", "B", "Evalúa si la información alcanza."),
    ],
    Z=[
        ex("¿Por qué este caso no permite decir que las asociaciones urbanas se dedican a la tecnología?", "Es una persona de una asociación inventada contando su actividad", "Un caso no describe a todas."),
        ex("La entrevistada dice «hablantes que aceptan». ¿Qué se infiere sobre cómo graban?", "Que piden consentimiento y no graban a quien no quiere", "La condición está en la palabra aceptan."),
    ],
    D=[
        ex("¿Qué pregunta podría hacer la revista a una persona joven para contrastar la preocupación, sin sugerir la respuesta? A) ¿Verdad que la lengua no te sirve para hablar de computadores? B) ¿En qué temas usas o te gustaría usar la lengua? C) ¿No crees que deberías usar la lengua para hablar de computadores?", "B", "Es abierta y no empuja una opinión."),
        ex(f"Al margen de la entrevista alguien anota {cita(8, 'quechua', 'Ñawinchay')}. ¿Autoriza esa anotación a decir que Marcela habla quechua?", "No", "La entrevista no nombra su lengua."),
    ],
    context=[ex("Quieres compartir la entrevista en el curso. Un compañero pide «los audios secretos». ¿Qué respondes? A) que los buscaremos en la red para escucharlos solo en la sala B) que la asociación los reservó y no se buscan C) que Marcela seguramente los enviará si no mencionamos su nombre", "B", "Respeta la decisión de la fuente.")],
    selfcheck=[
        ex("¿Puedo señalar en el texto una respuesta literal?", "Sí", "Está escrita expresamente."),
        ex("Al leer sobre la vida social actual, ¿una inferencia tuya necesita pistas del texto?", "Sí", "Sin pistas sería invento."),
        ex("¿Un caso distinto a mi idea previa prueba la idea contraria para todos?", "No", "Sigue siendo un solo caso."),
    ],
    task=T("Lee este texto inventado, publicado con permiso en La Chispa: «Soy Pilar Neira, panadera. En la panadería pusimos los nombres de los panes en dos lenguas porque una clienta se ofreció a escribirlos. Hay palabras que ella prefirió no poner». Escribe dos preguntas literales, una inferencial y una crítica, con sus respuestas. Alternativa: usa la entrevista de Marcela.", "Crítica: ¿qué dicen los otros clientes? El texto no lo cuenta.", ["Las preguntas corresponden a su nivel.", "Las respuestas se apoyan en el texto.", "Respeta lo que quedó fuera."], "Cuatro preguntas con respuesta.", "Rellenar lo que la fuente reservó.", "Preguntar para cada respuesta dónde está la pista."),
    reinforce="Marca en la entrevista con L lo literal y escribe al margen una I donde infieras.",
    extend="Anota una idea que tenías antes de leer y explica si el texto la confirma, la cuestiona o no la toca.",
)

# ---------------------------------------------------------------- 3
CARTA = ("Texto (inventado), carta abierta de la asociación Puente Sur (inventada): «Muchas familias llegamos a la ciudad buscando estudio y trabajo. Los arriendos son caros y vivimos lejos unas de otras. "
         "Por eso cuesta juntarnos y los niños oyen poco la lengua. Hace un año abrimos un grupo de mensajes y una reunión mensual; desde entonces nos coordinamos mejor.»")

L(
    OA, 3, materials=MAT,
    use="Aprenderé a reconocer relaciones de causa, consecuencia y respuesta en un texto social, sin agregar causas que no aparecen.",
    prior=["Sé identificar quién firma un texto.", "Sé diferenciar dato e inferencia."],
    explain=[
        "Los textos sobre la vida social suelen encadenar ideas: una situación, sus causas, sus consecuencias y las respuestas de las personas. Hay palabras que ayudan a verlo: «porque», «por eso», «desde entonces», «así que». Se llaman conectores.",
        "Dibujar la cadena permite comprobar la comprensión. Si en el texto la distancia dificulta juntarse y eso hace que los niños oigan poco la lengua, hay dos eslabones seguidos. Cambiar el orden o saltarse uno cambia la explicación.",
        "Las relaciones valen dentro del texto. Una carta cuenta cómo lo viven quienes la firman; puede haber familias con otra historia, personas que nacieron en la ciudad o comunidades rurales con problemas distintos. Además, las comunidades no solo sufren situaciones: también organizan respuestas, y esas acciones forman parte de la lectura.",
    ],
    vocab=[("causa", "lo que produce una situación"), ("consecuencia", "lo que se produce a partir de ella"), ("conector", "palabra que une ideas y muestra su relación"), ("respuesta", "acción para enfrentar una situación")],
    worked=[
        W("La cadena de la carta", CARTA, ["Situación: familias que llegaron a la ciudad.", "Cadena: arriendos caros y distancia → cuesta juntarse → los niños oyen poco la lengua.", "Respuesta: grupo de mensajes y reunión mensual."], "La distancia dificulta el encuentro y eso reduce lo que oyen los niños; la asociación responde organizándose."),
        W("Seguir los conectores", "«Cerró la sede, así que el taller se hace por videollamada; por eso participan personas que viven lejos». Identifica los eslabones.", ["«Así que» une cierre con cambio de formato.", "«Por eso» une el formato con la participación.", "Hay una causa, un cambio y un efecto."], "Cierre → videollamada → participan quienes viven lejos."),
    ],
    mistakes=[
        M("Agregar «porque no les importa la lengua» a la cadena.", "La carta atribuye la dificultad a la distancia y los arriendos.", "Usa solo las causas que el texto entrega."),
        M("Leer a la comunidad solo como víctima.", "El texto también cuenta lo que hicieron para organizarse.", "Incluye las respuestas en tu esquema."),
    ],
    R=[
        ex("Según la carta, ¿qué buscaban las familias al llegar a la ciudad?", "Estudio y trabajo", "La primera oración lo declara."),
        ex("¿Qué dos medidas tomó la asociación Puente Sur?", "Un grupo de mensajes y una reunión mensual", "Aparecen al final de la carta."),
        ex("El conector que abre la consecuencia sobre juntarse es: A) «Por eso» B) «Pero» C) «Aunque»", "A", "Introduce lo que resulta de vivir lejos."),
    ],
    C=[
        ex("¿Cuál es causa de que cueste juntarse? A) la reunión mensual B) vivir lejos unas de otras C) el grupo de mensajes", "B", "La carta lo presenta antes de «por eso»."),
        ex("«Los niños oyen poco la lengua» es en la cadena una: A) respuesta B) consecuencia C) firma", "B", "Resulta de la dificultad de reunirse."),
        ex("Verdadero o falso: la carta dice que desde el grupo los niños ya hablan la lengua.", "Falso", "Dice que se coordinan mejor, nada más."),
    ],
    A=[
        ex("Ordena la cadena: (1) se arma un turno para llevar a los niños (2) el taller queda lejos (3) varios niños dejan de ir. Escribe los números.", "2, 3, 1", "Va causa, consecuencia y respuesta."),
        ex("Completa con un conector: «El bus no pasa los domingos, ___ cambiamos la reunión al sábado». A) aunque B) por eso C) sin embargo", "B", "El cambio es efecto de no haber bus."),
        ex("De la oración «Como subió el arriendo de la sede, ahora nos prestan una sala en la biblioteca», escribe causa y respuesta.", "Causa: subió el arriendo; respuesta: usar una sala de la biblioteca", "«Como» introduce el motivo."),
    ],
    Z=[
        ex("¿Por qué no se puede afirmar que todas las familias indígenas de la ciudad viven lejos unas de otras?", "La carta habla de las familias que firman en esa asociación", "No hay datos sobre las demás."),
        ex("La reunión es mensual y se coordinan mejor desde hace un año. ¿Qué relación es prudente? A) las medidas solucionaron la distancia entre las casas B) las medidas ayudaron a coordinarse C) la carta no establece relación entre medidas y coordinación", "B", "La carta une las medidas con la coordinación."),
    ],
    D=[
        ex("¿Qué parte del problema queda sin respuesta en la carta?", "Los arriendos caros y la distancia", "Las medidas ayudan a coordinar, no acercan viviendas."),
        arith("Una reunión mensual se hizo los 12 meses del año, salvo 2 suspendidas. ¿Cuántas reuniones hubo?", "12-2", "Se restan las suspendidas a las programadas."),
    ],
    context=[ex("En tu barrio inventado cerró la única sala y el grupo de estudio deja de reunirse. ¿Qué respuesta sigue la lógica de la carta? A) concluir que a sus integrantes ya no les interesa estudiar juntos B) acordar otro lugar o forma de coordinarse C) esperar sin avisar a nadie hasta que la sala vuelva a abrir", "B", "Atiende la causa con una acción.")],
    selfcheck=[
        ex("¿Qué conector indica causa?", "«Porque»", "Presenta el motivo de algo."),
        ex("¿Puedo sumar causas que no están en el texto como si fueran del autor?", "No", "Sería atribuirle algo ajeno."),
        ex("¿Las respuestas de la comunidad forman parte de la comprensión?", "Sí", "Muestran que actúan ante la situación."),
    ],
    task=T("Dibuja un esquema de causa, consecuencia y respuesta con este texto inventado de la agrupación Los Robles: «La radio comunitaria donde grabábamos subió sus tarifas. Dejamos de grabar dos meses y algunos mayores preguntaban por los programas. Entonces aprendimos a grabar con un teléfono». Usa flechas y copia los conectores. Alternativa: haz el esquema de la carta de Puente Sur.", "Subida de tarifas → dos meses sin grabar → preguntas por los programas; respuesta: grabar con teléfono.", ["Los eslabones salen del texto.", "El orden respeta los conectores.", "Distingue la respuesta."], "Esquema con flechas.", "Inventar causas o saltar eslabones.", "Pedir que lea el esquema en voz alta con «por eso»."),
    reinforce="Encierra los conectores de la carta y di qué une cada uno.",
    extend="Escribe una pregunta sobre una consecuencia que la carta no menciona y di cómo la averiguarías con respeto.",
)

# ---------------------------------------------------------------- 4
DEBATE = ("Columna (inventada) de Andrés Soto en el boletín El Mirador: «Pienso que el municipio debe prestar la sala. El taller reúne a personas de distintas edades y la sede está desocupada los martes, según el calendario publicado. "
          "Quien no quiera aprender no pierde nada con que otros lo hagan.»")

L(
    OA, 4, materials=MAT,
    use="Aprenderé a responder por escrito a un texto sobre un tema actual, distinguiendo hecho y opinión y atribuyendo cada apoyo.",
    prior=["Sé reconocer causas y consecuencias.", "Sé citar con autoría."],
    explain=[
        "Un texto de opinión, como una columna o una carta, defiende una idea. Para responderle primero hay que identificar su tesis (lo que sostiene), sus argumentos (las razones) y los datos que usa. Un hecho se puede comprobar; una opinión se puede discutir.",
        "Responder no es repetir ni atacar a la persona. Se puede apoyar, matizar o discrepar, siempre sobre las ideas: «Coincido con Soto en que..., pero falta saber...». Cada vez que uso algo del texto digo de quién es.",
        "Una buena respuesta reconoce qué habría que verificar. Si un autor dice «según el calendario», el lector puede pedir ese calendario antes de repetir el dato como seguro. Y en temas que afectan a una comunidad, conviene preguntar qué dicen las personas involucradas, en vez de hablar en su lugar.",
    ],
    vocab=[("tesis", "idea principal que defiende un texto"), ("hecho", "afirmación que se puede comprobar"), ("opinión", "juicio que se puede discutir"), ("matizar", "aceptar una idea agregando condiciones")],
    worked=[
        W("Desarmar la columna", DEBATE, ["Tesis: el municipio debe prestar la sala.", "Argumentos: reúne distintas edades; la sede está libre los martes; no perjudica a otros.", "Verificable: el calendario."], "Tesis clara con tres razones, una de ellas comprobable en el calendario."),
        W("Escribir una respuesta", "Responde a Soto matizando.", ["Se parte de lo que se comparte.", "Se agrega lo que falta saber.", "Se atribuye."], "Coincido con Andrés Soto en que una sede desocupada puede aprovecharse; antes revisaría el calendario y preguntaría a la asociación si los martes le sirven."),
    ],
    mistakes=[
        M("Responder «Soto no sabe nada».", "Ataca a la persona y no discute ningún argumento.", "Elige una razón del texto y di qué piensas de ella."),
        M("Repetir como comprobado un dato que solo leíste en la columna.", "No lo has verificado.", "Escribe «según Soto» o revisa la fuente que cita."),
    ],
    R=[
        ex("¿Cuál es la tesis de Andrés Soto?", "Que el municipio debe prestar la sala", "Es la idea que abre la columna."),
        ex("¿Qué día estaría desocupada la sede?", "Los martes", "Lo señala citando el calendario."),
        ex("El texto de Soto es principalmente: A) una noticia sin postura B) una opinión argumentada C) un aviso de inscripción", "B", "Defiende una postura con razones."),
    ],
    C=[
        ex("¿Cuál se puede comprobar? A) «El municipio tiene el deber de prestar la sala» B) «La sede está desocupada los martes» C) «Sería justo que otros aprendan en esa sede»", "B", "Basta revisar el calendario."),
        ex("«Quien no quiera aprender no pierde nada» es: A) un argumento de Soto B) la fecha C) la voz del municipio", "A", "Responde a una posible objeción."),
        ex("¿Qué es matizar?", "Aceptar una idea agregando condiciones", "No es ni aceptar todo ni rechazarlo."),
    ],
    A=[
        ex("Convierte en respuesta atribuida: «La sede está libre los martes».", "Según Andrés Soto, que cita el calendario, la sede está libre los martes", "Muestra de quién viene el dato."),
        ex("Un lector escribe: «No estoy de acuerdo porque la sede los martes la usa el club de adultos». ¿Qué debería adjuntar o indicar?", "La fuente que muestra ese uso", "Su objeción es un hecho comprobable."),
        ex("¿Qué respuesta discute ideas y no personas? A) «Es típico de Soto opinar sin pensar en los demás» B) «Falta saber si ese horario le sirve al taller» C) «Soto debería dedicarse a otra cosa y no escribir»", "B", "Señala un vacío del argumento."),
    ],
    Z=[
        ex("¿Por qué conviene preguntar a la asociación antes de proponer el martes?", "Ella sabe si puede reunirse ese día", "No corresponde decidir en su lugar."),
        ex("¿Qué argumento de Soto responde a quien teme que el préstamo lo perjudique?", "Que quien no quiera aprender no pierde nada", "Anticipa esa objeción."),
    ],
    D=[
        ex("¿Cuál es una objeción respetuosa a la propuesta de Soto, sin menospreciar la lengua? A) Esa lengua no justifica que se ocupe una sede municipal B) Otros grupos podrían pedir la sede: habría que acordar turnos C) Quienes quieren el taller solo buscan quedarse con la sede", "B", "Discute el uso del espacio y no a las personas ni a la lengua."),
        arith("La sede abre 4 martes al mes y el taller pide 2 horas cada martes. ¿Cuántas horas al mes pide?", "4*2", "Se multiplican los martes por las horas."),
    ],
    context=[ex("Tu curso enviará una carta de apoyo. ¿Qué frase es honesta? A) «Todo el barrio exige que el municipio entregue la sala al taller» B) «En el 8.º A leímos la columna y apoyamos que se estudie» C) «La asociación nos pidió hablar en su nombre ante el municipio»", "B", "Dice quién opina y qué apoya.")],
    selfcheck=[
        ex("¿Qué identifico antes de responder una columna?", "Tesis, argumentos y datos", "Así respondo a lo que dice."),
        ex("¿Puedo discrepar con respeto?", "Sí", "Se discuten ideas con razones."),
        ex("¿Un dato citado por otro queda verificado por mí?", "No", "Debo revisar la fuente para afirmarlo."),
    ],
    task=T("Escribe una carta breve (80 a 120 palabras) respondiendo a una de estas columnas inventadas: (a) la de Andrés Soto; (b) Ester Ríos: «La feria cultural debería durar dos días, porque en uno no alcanzan a presentarse los talleres». Incluye la tesis ajena atribuida, tu postura, una razón y algo que habría que verificar.", "Ester Ríos propone dos días porque no alcanzan los talleres; la apoyo si se confirma cuántos talleres quieren presentarse.", ["Atribuye la tesis.", "Da una postura con razón.", "Nombra un dato por verificar."], "Carta con cuatro elementos.", "Atacar a quien escribe.", "Pedir que subraye la razón y compruebe que responde al argumento."),
    reinforce="Clasifica tres frases de la columna en hecho u opinión.",
    extend="Reescribe tu respuesta como si tuvieras que decirla ante el concejo en cuatro oraciones.",
)

# ---------------------------------------------------------------- 5
DOS = ("Dos textos inventados sobre las clases en línea de lengua. Texto A, de Violeta Campos, que vive en la ciudad: «Sin las clases por videollamada no podría participar; salgo tarde del trabajo». "
       "Texto B, de Eduardo Lagos, de una zona rural: «Aquí la señal se corta. Prefiero que nos juntemos en la sede».")

L(
    OA, 5, materials=MAT,
    use="Aprenderé a contrastar dos textos sobre un mismo tema sin decidir que una experiencia vale más que otra.",
    prior=["Sé identificar tesis y argumentos.", "Sé atribuir una opinión."],
    explain=[
        "Contrastar es poner dos textos frente a frente con los mismos criterios: tema, quién habla, desde qué situación, qué propone y por qué. Primero se anota en qué coinciden y después en qué difieren.",
        "Contrastar no es hacer competir. Que dos personas prefieran cosas distintas no significa que una esté equivocada ni que sea «más auténtica». Muchas veces las diferencias se explican por condiciones: horarios, distancia, señal, edad. Dentro de un mismo pueblo hay posturas diversas, y en este caso ni siquiera se afirma que ambos pertenezcan al mismo.",
        "Una buena síntesis cuenta las dos posiciones con la misma justicia, evita adjetivos que premien a una y propone, si corresponde, una salida que atienda las dos necesidades. También dice lo que los textos no permiten saber.",
    ],
    vocab=[("contrastar", "comparar para ver semejanzas y diferencias"), ("jerarquizar", "ordenar poniendo a uno por encima de otro"), ("criterio", "aspecto con el que se comparan los textos"), ("síntesis", "texto breve que reúne lo central de varios")],
    worked=[
        W("Comparar con criterios", DOS, ["Tema común: cómo asistir a clases de lengua.", "Violeta: ciudad, horario laboral, pide videollamada.", "Eduardo: zona rural, señal inestable, prefiere la sede."], "Coinciden en querer clases; difieren en el medio por sus condiciones."),
        W("Evitar la jerarquía", "Un borrador dice: «Eduardo defiende la forma verdadera y Violeta la cómoda». Corrígelo.", ["«Verdadera» y «cómoda» premian a uno.", "Se reemplazan por las razones de cada cual.", "Se mantiene la atribución."], "Eduardo prefiere la sede porque la señal se corta; Violeta, la videollamada porque sale tarde."),
    ],
    mistakes=[
        M("Concluir que quien vive en la ciudad pertenece menos a su pueblo.", "El lugar de vida no mide la pertenencia y el texto no habla de eso.", "Compara solo las necesidades que cada uno declara."),
        M("Comparar un texto por su razón y el otro por su ortografía.", "Se usan criterios distintos y la comparación queda sesgada.", "Aplica las mismas preguntas a ambos."),
    ],
    R=[
        ex("¿Quién menciona problemas de señal?", "Eduardo Lagos", "Su texto dice que se corta."),
        ex("Violeta no podría participar sin videollamada porque: A) sale tarde del trabajo B) no hay sede C) no le gusta la gente", "A", "Es la razón que entrega."),
        ex("¿Sobre qué tema opinan ambos textos?", "Las clases de lengua y cómo asistir", "Es el asunto común."),
    ],
    C=[
        ex("¿Cuál es una coincidencia? A) ambos viven en una zona rural B) ambos quieren poder participar C) ambos rechazan ir a la sede", "B", "Cada uno propone un medio para asistir."),
        ex("¿Qué explica principalmente su diferencia?", "Sus condiciones: horario y señal", "Cada preferencia nace de una situación."),
        ex("Verdadero o falso: contrastar obliga a elegir un ganador.", "Falso", "Se pueden mostrar razones sin premiar."),
    ],
    A=[
        ex("Completa la tabla con el criterio «propuesta» para Violeta y Eduardo.", "Violeta: videollamada; Eduardo: reunirse en la sede", "Se usa el mismo criterio para los dos."),
        ex("¿Qué adjetivo introduce jerarquía? A) «virtual» B) «auténtica» C) «mensual»", "B", "Sugiere que la otra opción es falsa."),
        ex("Violeta y Eduardo podrían estar en lugares distintos. ¿Qué propuesta atiende las dos necesidades declaradas? A) que todas las clases sean solo por videollamada y a la misma hora B) clases presenciales en cada zona o por videollamada, a elección C) que todas las clases sean en una sede y se supriman las conexiones", "B", "Permite conectarse a quien sale tarde y juntarse a quien tiene mala señal."),
    ],
    Z=[
        ex("¿Se puede concluir que en la ciudad todos prefieren clases en línea? Justifica.", "No, solo habla una persona", "Una voz no representa a la ciudad."),
        ex("Según el texto B, ¿qué problema tendría Eduardo si solo hubiera clases por videollamada?", "Que la señal se corta", "Es la dificultad que él declara."),
    ],
    D=[
        ex("¿Qué síntesis presenta ambas posturas sin premiar a nadie? A) Violeta Campos pide la comodidad de la videollamada, mientras Eduardo Lagos defiende el encuentro verdadero. B) Violeta Campos necesita la videollamada por su horario; Eduardo Lagos prefiere la sede porque la señal se corta. C) Violeta Campos y Eduardo Lagos coinciden en que las clases por videollamada son la mejor solución para todos.", "B", "Presenta ambas con razón y autoría."),
        ex("¿Cuál de estos datos NO entregan los textos A y B y serviría para decidir? A) por qué Eduardo prefiere juntarse en la sede B) cuántas personas están en cada situación C) por qué Violeta necesita la videollamada", "B", "Los otros dos sí aparecen escritos."),
    ],
    context=[ex("En tu curso, unos prefieren estudiar con audios y otros leyendo. ¿Cómo informarlo sin jerarquizar? A) «Quienes leen estudian en serio; los demás prefieren escuchar» B) «Hay quienes usan audios y quienes leen: ofrezcamos ambos» C) «Los audios son más modernos, así que leer ya no hace falta»", "B", "Describe y busca atender las dos formas.")],
    selfcheck=[
        ex("Al contrastar dos textos, ¿se usan los mismos criterios para ambos o criterios distintos?", "Los mismos", "Así la comparación es justa."),
        ex("¿Anoté coincidencias además de diferencias?", "Sí, ambas", "Contrastar incluye las dos cosas."),
        ex("¿Hay posturas distintas dentro de un mismo pueblo?", "Sí", "Ningún grupo piensa todo igual."),
    ],
    task=T("Compara en una tabla estos textos inventados con permiso de aula: Texto C, de Rosario Peña: «Los letreros nuevos deben ser grandes para que se vean desde la calle». Texto D, de Mario Fuentes: «Prefiero letreros pequeños dentro de la sede, primero revisados por hablantes». Usa cuatro criterios y escribe una síntesis. Alternativa: usa los textos A y B.", "Coinciden en querer letreros; difieren en tamaño, lugar y en el paso previo de revisión.", ["Cuatro criterios iguales para ambos.", "Incluye una coincidencia.", "Síntesis sin adjetivos que premien."], "Tabla y síntesis.", "Declarar una opinión como la correcta sin pedirlo la tarea.", "Pedir que busque palabras que suenen a premio o castigo."),
    reinforce="Anota una coincidencia y una diferencia entre A y B.",
    extend="Agrega un tercer texto breve inventado por ti, rotulado como inventado, con otra necesidad y ajusta la síntesis.",
)

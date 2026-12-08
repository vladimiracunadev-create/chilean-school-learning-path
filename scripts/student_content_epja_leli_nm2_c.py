"""Lengua y Literatura EPJA Media Nivel 2, módulo 3: OAD-09, analizar textos de diversos géneros según los contextos de enunciador y audiencia. Textos inventados."""
from __future__ import annotations

from epja_leli_nm2_c_common import build

O = "EPJA-LELI-NM2-OAD-09"

F1 = ("Tres mensajes (inventados) sobre el mismo corte de agua. Texto 1, audio de Rosa a su hermano (transcrito): «Oye, mañana cortan el agua, junta en las ollas, porfa». "
      "Texto 2, aviso de la empresa sanitaria ficticia Aguas del Valle: «Estimados clientes: el martes, de 09:00 a 17:00, se suspenderá el suministro en el sector norte por reposición de matrices. Lamentamos las molestias». "
      "Texto 3, publicación de la junta de vecinos: «Vecinas y vecinos: otra vez nos cortan el agua en pleno día. Revisemos juntos a las personas mayores del pasaje y pidamos un estanque de apoyo».")

F2 = ("Discurso (inventado) de Julia Cárcamo, presidenta del sindicato de una panificadora ficticia, en la asamblea de socios: «Compañeras y compañeros: llevo doce años entrando de madrugada, igual que ustedes. "
      "La nueva planilla de turnos nos quita el domingo libre cada tres semanas. No vengo a pelear: vengo a proponer que pidamos una reunión con la gerencia y llevemos una alternativa escrita».")

F3 = ("Cuña radial (inventada, descrita por escrito). Sonido: despertador y bostezo. Voz joven y alegre: «¿Otra vez sin desayuno? Con Avena Amanecer (marca ficticia) tu mañana rinde el doble». "
      "Voz grave y rápida al final: «El rendimiento depende de varios factores». Se transmite a las 06:30 en una radio que escuchan sobre todo personas camino al trabajo.")

F4 = ("Dos avisos (inventados). Aviso 1, en un local: «Se busca persona joven, con buena presencia y total disponibilidad. Excelente ambiente. Sueldo conversable». "
      "Aviso 2, en la oficina municipal de empleo: «Se requiere atendedor o atendedora de local. Jornada de lunes a viernes, de 10:00 a 19:00, con una hora de colación. Sueldo indicado en la oferta adjunta. Postula con tu currículum hasta completar las dos vacantes».")

F5 = ("Dos textos (inventados) sobre el traslado de la feria libre del barrio Los Aromos. Texto A, columna del comerciante establecido Iván Soto en el boletín de la cámara de comercio local: «Por fin se ordenará el caos. La feria ensucia la avenida y espanta a los clientes de verdad». "
      "Texto B, carta de la feriante Nelly Paz al periódico vecinal: «Quieren esconder la feria en un sitio sin micros. Somos cuarenta puestos que damos comida fresca y barata al barrio».")

F6 = ("Tres textos (inventados) de Marcos Ulloa, conductor de bus. Texto 1, mensaje al grupo de la familia: «Llego tarde, no me esperen, besos». Texto 2, informe a su jefatura: «Informo que a las 18:40 el bus presentó una falla en la puerta trasera. Detuve el recorrido y avisé a la central». "
      "Texto 3, intervención en un cabildo de transporte: «Quienes manejamos sabemos que los paraderos sin luz ponen en riesgo a pasajeros y conductores. Pido que el municipio los priorice».")

build(
    O, 1, F1,
    use="Hoy parto de lo que ya hago: noto que cambio mi forma de hablar según quién me escucha, y lo observo en textos sobre un mismo hecho.",
    prior=["Envío mensajes a personas distintas.", "Leo avisos de servicios en mi vida diaria.", "Distingo cuando alguien informa de cuando alguien reclama."],
    explain=[
        "Tú no le hablas igual a un hermano que a una jefatura. Esa decisión la toman todas las personas que producen un texto. Quien habla o escribe se llama enunciador; quienes reciben el mensaje forman la audiencia.",
        "El género discursivo es el tipo de texto que se usa en una situación: un audio familiar, un aviso de empresa, una publicación vecinal, una carta o una noticia. Cada género tiene costumbres: saludo, extensión, palabras y tono.",
        "El contexto sociocultural es todo lo que rodea al mensaje: la relación entre las personas, el lugar donde circula, lo que viven y lo que esperan. Para analizar un texto pregunta: ¿quién habla?, ¿a quién?, ¿en qué situación? y ¿para qué?",
    ],
    vocab=[("enunciador", "persona o institución que dice o escribe el mensaje"), ("audiencia", "personas a quienes va dirigido"), ("género discursivo", "tipo de texto propio de una situación"), ("contexto", "circunstancias que rodean al mensaje")],
    worked=[
        ("Reconocer la situación", "«Estimados socios: la oficina atenderá solo en la mañana».", ["Busco quién habla: una organización con socios.", "Busco a quién: a sus socios; el saludo es formal.", "Busco para qué: informar un cambio de horario."], "Aviso formal de una organización a sus socios para informar"),
        ("Comparar dos tonos", "«Avísame si llegas» y «Se ruega confirmar su asistencia».", ["Ambos piden una respuesta.", "El primero usa «tú» y palabras de confianza.", "El segundo usa una fórmula impersonal propia de una invitación formal."], "Piden lo mismo, pero a audiencias con distinta cercanía"),
    ],
    mistakes=[("Contar de qué trata el texto y darlo por analizado.", "El resumen dice el tema, no por qué se dijo así.", "Agrega quién habla, a quién, para qué y qué palabras lo muestran."),
              ("Creer que el texto informal está mal escrito.", "Un audio entre hermanos no necesita fórmulas de oficina.", "Evalúa si el tono sirve a esa audiencia y situación.")],
    T=[
        ("abc", "{F} ¿Quién es el enunciador del texto 2?", "La empresa sanitaria", "La junta de vecinos", "El hermano de Rosa", "El aviso lo firma la empresa que presta el servicio de agua."),
        ("{F} ¿A quién se dirige el audio de Rosa? Responde en una o dos palabras.", "A su hermano", "El texto 1 se presenta como un audio de Rosa a su hermano."),
        ("abc", "{F} ¿Qué expresión muestra la confianza del texto 1?", "«Oye… porfa»", "«Estimados clientes»", "«Vecinas y vecinos»", "«Oye» y «porfa» se usan entre personas cercanas, no con clientes."),
        ("abc", "{F} ¿Cuál es el propósito principal del texto 2?", "Informar el horario y el motivo de la suspensión", "Convocar a revisar a las personas mayores", "Contar una anécdota de la familia", "Entrega día, horas, sector y motivo, que son datos informativos."),
        ("abc", "{F} ¿Qué texto busca que la audiencia actúe en grupo?", "El texto 3", "El texto 2", "El texto 1", "La publicación vecinal usa «revisemos» y «pidamos», que invitan a actuar juntos."),
        ("ab", "{F} ¿Qué revela «otra vez» en el texto 3?", "Que el enunciador considera el problema repetido y le molesta", "Que es la primera vez que la empresa corta el agua en todo ese sector", "«Otra vez» da por hecho que ya pasó antes y expresa fastidio."),
        ("{F} Según el texto 2, ¿cuántas horas durará la suspensión? Escribe el número.", "8", "De las 09:00 a las 17:00 transcurren ocho horas completas."),
        ("abc", "Debes avisar a tu jefatura que no habrá agua en el local. ¿Qué mensaje se adecua mejor?", "«Don Raúl: mañana habrá corte de agua de 09:00 a 17:00. ¿Cómo organizamos el turno?»", "«Oye, Raúl, junta agua en lo que pilles, porfa, porque mañana lo cortan todo el día y quedamos secos»", "«Otra vez nos hacen lo mismo, qué rabia, que alguien haga algo»", "Saluda, entrega el dato y consulta con el respeto que pide una jefatura."),
        ("abc", "{F} ¿Por qué el texto 2 usa «Lamentamos las molestias»?", "Porque una empresa cuida su relación con los clientes", "Porque quiere organizar a los vecinos del pasaje", "Porque habla con alguien de su propia familia", "Es una fórmula de cortesía propia de una institución ante sus usuarios."),
        ("abc", "{F} Alguien afirma: «Los tres textos dicen lo mismo, así que da igual cuál leer». ¿Qué respuesta es mejor?", "Comparten el hecho, pero difieren en enunciador, audiencia y propósito", "Es correcto, porque todos mencionan el agua y por eso cumplen exactamente la misma función", "No tienen nada en común, porque son géneros diferentes", "El hecho es el mismo, mientras la situación de cada mensaje cambia."),
        ("ab", "{F} ¿Cuál de las dos ideas se infiere del texto 3, aunque no esté escrita tal cual?", "Que algunas personas mayores podrían necesitar ayuda durante el corte", "Que la empresa ya prometió a la junta instalar un estanque de apoyo en el pasaje", "Si pide revisarlas, supone que el corte puede afectarlas más."),
        ("abc", "{F} La empresa publica el texto 1 como aviso oficial. ¿Cuál sería el principal problema?", "No entrega horario ni sector y usa un tono que no corresponde a clientes", "Sería demasiado extenso y detallado para que los clientes alcancen a leerlo completo", "Convencería a los vecinos de pedir un estanque", "Un aviso a clientes necesita datos precisos y trato formal."),
        ("{F} La junta quiere que el municipio reciba su pedido. ¿Qué género conviene más: carta formal o audio a un familiar?", "Carta formal", "La carta formal llega a una institución y deja registro del pedido."),
    ],
    ctx=("abc", "En tu turno recibes un cartel: «Prohibido dejar loza sucia. Gracias». ¿Qué analiza mejor la situación?", "Lo escribe quien administra el espacio, para quienes lo usan, y busca regular una conducta", "Trata de loza y suciedad, temas de cualquier cocina, así que su análisis consiste en resumir esos dos asuntos", "Es un mal texto porque es corto y no saluda a nadie por su nombre", "Identifica enunciador, audiencia y propósito, no solamente el tema."),
    sc=[("En Lengua y Literatura: ¿a qué llamamos enunciador?", "A quien dice o escribe el mensaje", "El enunciador es la voz responsable de lo que se comunica."),
        ("En Lengua y Literatura: nombra dos preguntas para reconocer la situación de un texto.", "¿Quién habla? y ¿a quién?", "Esas preguntas ubican al enunciador y a la audiencia del mensaje."),
        ("En Lengua y Literatura: ¿qué es un género discursivo?", "Un tipo de texto propio de una situación", "Cada situación tiene tipos de texto con costumbres reconocibles.")],
    op=("{F} Elige dos de los tres textos y compáralos en cinco a siete líneas: enunciador, audiencia, propósito y una expresión que lo demuestre en cada uno.",
        "El texto 2 lo emite una empresa para clientes y busca informar («se suspenderá el suministro»). El texto 3 lo emite la junta para vecinos y busca organizarlos («revisemos juntos»).",
        ["compara los cuatro aspectos", "copia una expresión de cada texto", "explica la diferencia según la audiencia"],
        ["párrafo comparativo escrito"], ["resumir sin comparar", "afirmar sin copiar expresiones"],
        "Subraya en tu párrafo las expresiones copiadas. Si no hay dos, agrégalas."),
    reinforce="Escribe el mismo aviso («llegaré 20 minutos tarde») para un familiar y para una jefatura, y marca tres diferencias.",
    extend="Recuerda un cartel o aviso que conozcas, sin datos personales, e indica quién habla, a quién y qué esperaba lograr.",
)

build(
    O, 2, F2,
    use="Hoy nombro con precisión lo que observo: posicionamiento, propósito, identidad discursiva e idea implícita.",
    prior=["Reconozco enunciador y audiencia.", "Sé que cada género tiene sus costumbres.", "He escuchado intervenciones en reuniones."],
    explain=[
        "El posicionamiento es el lugar desde donde alguien habla sobre un tema: a favor, en contra, con dudas o proponiendo. También muestra qué relación quiere tener con quienes escuchan: como par, como experto o como autoridad.",
        "La identidad discursiva es la imagen de sí mismo que el enunciador construye con sus palabras. Decir «llevo doce años entrando de madrugada» presenta a alguien con experiencia y semejante a su audiencia. No es toda la persona: es cómo se muestra en ese texto.",
        "El propósito es lo que se quiere lograr: informar, convencer, pedir, advertir o entretener. Una idea implícita no está escrita, pero se deduce de lo dicho. Para sostenerla, siempre señala las palabras que te llevaron a ella.",
    ],
    vocab=[("posicionamiento", "lugar o postura desde donde se habla"), ("identidad discursiva", "imagen de sí que el enunciador construye al hablar"), ("propósito", "lo que el enunciador quiere lograr"), ("idea implícita", "idea que se deduce sin estar escrita")],
    worked=[
        ("Hallar la identidad discursiva", "«Como enfermera de este consultorio, veo cada día las filas».", ["Copio la pista: «como enfermera», «veo cada día».", "Pregunto cómo se presenta: alguien que conoce el problema de cerca."], "Se muestra como testigo con experiencia directa"),
        ("Deducir una idea implícita", "«Esta vez sí vamos a leer el acta antes de firmar».", ["«Esta vez sí» alude a una ocasión anterior.", "Deduzco que antes se firmó sin leer."], "Implícito: en otra ocasión no se leyó el acta"),
    ],
    mistakes=[("Confundir tema con posicionamiento.", "«Los turnos» es el tema, no lo que se opina de ellos.", "Escribe qué sostiene el enunciador sobre el tema."),
              ("Inventar una idea implícita sin pista en el texto.", "Sin apoyo, es una suposición tuya.", "Copia la palabra o frase que permite deducirla.")],
    T=[
        ("abc", "{F} ¿Cuál es el tema del discurso?", "La nueva planilla de turnos", "Los precios del pan en el barrio", "La historia de la panificadora", "Julia habla de la planilla que cambia el descanso dominical."),
        ("{F} ¿Qué cargo tiene la enunciadora?", "Presidenta del sindicato", "El texto la presenta como presidenta del sindicato de la panificadora."),
        ("abc", "{F} ¿Quiénes forman la audiencia?", "Los socios del sindicato reunidos en asamblea", "Los clientes que compran pan cada mañana", "Los dueños de otras empresas del sector", "Se pronuncia en la asamblea y saluda a compañeras y compañeros."),
        ("abc", "{F} ¿Qué frase construye una identidad de igual a igual?", "«Llevo doce años entrando de madrugada, igual que ustedes»", "«La nueva planilla de turnos nos quita el domingo libre»", "«Llevemos una alternativa escrita a la gerencia»", "«Igual que ustedes» la presenta como una más del grupo."),
        ("abc", "{F} ¿Cuál es su posicionamiento frente a la planilla?", "La rechaza tal como está y propone conversar", "La apoya porque ordena mejor los turnos", "No tiene opinión y pide que otros decidan", "Señala una pérdida y propone una reunión con una alternativa."),
        ("ab", "{F} ¿Qué se infiere de «No vengo a pelear»?", "Que algunas personas podrían esperar una confrontación", "Que en la asamblea hubo una pelea esa misma mañana", "Niega una expectativa posible; no cuenta que haya ocurrido una pelea."),
        ("abc", "{F} ¿Cuál es el propósito principal del discurso?", "Convencer de pedir una reunión con una propuesta escrita", "Informar cómo se hace el pan de madrugada", "Entretener con recuerdos de doce años de trabajo", "Todo conduce a la propuesta final de reunirse con la gerencia."),
        ("{F} La palabra «nos» en «nos quita», ¿incluye o excluye a la enunciadora?", "La incluye", "La primera persona plural la pone entre las personas afectadas."),
        ("abc", "{F} Si Julia hablara ante la gerencia, ¿qué cambio sería más adecuado?", "Reemplazar «compañeras y compañeros» por un saludo formal a la gerencia", "Mantener el mismo saludo, porque un discurso bien escrito sirve igual ante cualquier audiencia", "Eliminar toda mención de la planilla de turnos", "Una audiencia distinta pide otra forma de dirigirse a ella."),
        ("abc", "{F} ¿Por qué mencionar sus doce años puede influir en la audiencia?", "Porque muestra que conoce el trabajo y comparte sus efectos", "Porque prueba que la propuesta no puede ser rechazada", "Porque demuestra que la gerencia actúa de mala fe", "La experiencia compartida genera confianza, aunque no prueba todo."),
        ("ab", "{F} Un socio dice: «Julia afirma que la gerencia quiere perjudicarnos». ¿Está en el texto?", "No: describe un efecto de la planilla, sin atribuir intención", "Sí: lo afirma cuando dice que la planilla les quita el domingo libre", "Señalar una consecuencia no equivale a acusar una intención."),
        ("abc", "{F} Alguien quiere reforzar el discurso sin cambiar su identidad ni su propósito. ¿Qué agregaría?", "«Revisé la planilla: en un mes, varios perderíamos un domingo»", "«La gerencia nunca ha respetado a nadie y hay que castigarla»", "«Yo no conozco los turnos, pero me dijeron que son malos»", "Suma un dato revisado y mantiene el tono propositivo."),
        ("{F} Escribe la palabra del vocabulario que nombra la imagen de sí que Julia construye al hablar (dos palabras).", "Identidad discursiva", "La imagen de sí construida en el texto es la identidad discursiva."),
    ],
    ctx=("abc", "Un técnico de ascensores explica a la comunidad: «En quince años reparando equipos, esta falla se previene con mantención». ¿Qué identidad construye?", "La de alguien con experiencia técnica que aconseja", "La de un vecino que desconoce el problema y pide que otro lo explique", "La de un vendedor que no explica nada", "Apela a quince años de oficio para presentarse como conocedor."),
    sc=[("En Lengua y Literatura: ¿qué diferencia hay entre tema y posicionamiento?", "El tema es de qué se habla; el posicionamiento, qué se sostiene", "Un mismo tema admite posicionamientos distintos y hasta opuestos."),
        ("En Lengua y Literatura: define identidad discursiva.", "La imagen de sí que el enunciador construye al hablar", "Se reconoce en las palabras con que alguien se presenta."),
        ("En Lengua y Literatura: ¿qué necesita una inferencia para sostenerse?", "Una pista del texto", "Sin pista textual la inferencia es solo una suposición.")],
    op=("{F} Analiza en seis a ocho líneas la identidad discursiva y el posicionamiento de Julia. Copia dos pistas y agrega una idea implícita.",
        "Julia se presenta como trabajadora con experiencia («doce años») y como alguien que busca acuerdos («no vengo a pelear»). Rechaza la planilla actual. Implícito: algunos esperaban un conflicto.",
        ["describe la identidad y el posicionamiento", "copia dos pistas", "la idea implícita se deduce de una pista"],
        ["análisis escrito con citas del discurso"], ["describir a la persona real en vez de su imagen en el texto", "inventar intenciones"],
        "Comprueba cada afirmación señalando con el dedo la frase que la apoya."),
    reinforce="Escribe dos presentaciones de tres líneas para la misma persona: como experta y como vecina. Compara las palabras.",
    extend="Reescribe el discurso de Julia para una carta a la gerencia y explica qué cambiaste y qué conservaste.",
)

build(
    O, 3, F3,
    use="Hoy sigo una secuencia de análisis paso a paso con un texto audiovisual descrito por escrito.",
    prior=["Reconozco propósito y audiencia.", "Sé buscar pistas en las palabras.", "Escucho publicidad en la vida diaria."],
    explain=[
        "Para analizar un texto sigue cinco pasos. Primero, identifica el texto y el tema. Segundo, reconoce la situación: quién emite, a quién y por qué medio. Tercero, mira los recursos: palabras, imágenes, sonidos y tono.",
        "Cuarto, explica el efecto de cada recurso en la audiencia. Un despertador recuerda el apuro de la mañana; una voz alegre asocia el producto con ánimo. En lo oral y audiovisual, el sonido también comunica.",
        "Quinto, evalúa: ¿el mensaje cumple su propósito?, ¿es confiable lo que promete?, ¿qué queda poco claro? Evaluar no es decir «me gustó», sino emitir un juicio con razones tomadas del texto y de su contexto.",
    ],
    vocab=[("recurso", "elemento elegido para producir un efecto"), ("medio", "canal por donde circula el mensaje"), ("efecto", "lo que el recurso provoca en quien recibe"), ("evaluar", "emitir un juicio apoyado en razones")],
    worked=[
        ("Recurso y efecto", "Un aviso de televisión muestra una mesa familiar y música suave para vender té.", ["Recursos: mesa compartida y música suave.", "Efecto: asociar el té con calma y compañía."], "Los recursos unen el producto a un momento grato, sin hablar de sus características"),
        ("Evaluar una promesa", "«Con este curso conseguirás trabajo».", ["La frase promete un resultado seguro.", "No dice en qué condiciones ni con qué datos."], "La promesa es poco confiable porque no entrega respaldo"),
    ],
    mistakes=[("Enumerar recursos sin explicar su efecto.", "Una lista no muestra cómo influye el texto.", "Escribe «usa X para provocar Y»."),
              ("Evaluar solo con gusto personal.", "«Es entretenido» no dice si informa o convence bien.", "Da una razón ligada al propósito y la audiencia.")],
    T=[
        ("abc", "{F} ¿Qué tipo de texto es?", "Un anuncio publicitario sonoro", "Una noticia sobre el desayuno", "Una receta de cocina leída", "Promociona un producto por radio con sonidos y voces."),
        ("{F} ¿Cuál es el medio por el que circula?", "La radio", "Es una cuña radial transmitida en la mañana."),
        ("abc", "{F} ¿A qué audiencia apunta sobre todo?", "Personas que escuchan camino al trabajo", "Estudiantes que escuchan de noche", "Agricultores que siembran avena", "La hora y la radio descritas apuntan a quienes van a trabajar."),
        ("abc", "{F} ¿Qué efecto busca el despertador?", "Recordar el apuro de la mañana", "Anunciar que terminó el programa", "Enseñar a programar la alarma", "El sonido sitúa a quien escucha en su propia mañana."),
        ("ab", "{F} ¿Para qué sirve la pregunta «¿Otra vez sin desayuno?»?", "Para que la audiencia se sienta aludida", "Para pedir que alguien llame y responda", "La pregunta no espera respuesta: busca que cada oyente se reconozca."),
        ("abc", "{F} ¿Qué idea implícita contiene «Otra vez»?", "Que quien escucha suele saltarse el desayuno", "Que quien escucha nunca ha comido avena", "Que la radio repite el programa del día anterior", "«Otra vez» presenta el hecho como una costumbre del oyente."),
        ("abc", "{F} ¿Por qué «tu mañana rinde el doble» es una promesa ambigua?", "Porque no dice qué rinde ni con respecto a qué", "Porque menciona un número que es muy pequeño", "Porque está dicha por una voz joven", "Falta el término de comparación y qué se mide."),
        ("abc", "{F} ¿Qué función cumple la voz grave y rápida?", "Advertir que la promesa no es segura, sin destacarlo", "Reforzar con entusiasmo que siempre rinde el doble", "Dar el precio y el lugar donde comprar", "Relativiza lo prometido y la rapidez hace que se note menos."),
        ("{F} ¿Qué voz transmite la advertencia: la joven o la grave?", "La grave", "La advertencia final la dice la voz grave y rápida."),
        ("abc", "{F} ¿Cuál es la mejor evaluación del anuncio?", "Capta la atención de su audiencia, pero promete algo que no respalda", "Es excelente porque usa sonidos y dos voces, y todo anuncio con esos recursos logra convencer", "Es malo porque no me gusta la avena en el desayuno", "Juzga eficacia y confiabilidad con razones tomadas del texto."),
        ("ab", "{F} Si la cuña se transmitiera a las 23:00, ¿qué recurso perdería fuerza?", "El despertador con el bostezo", "El nombre del producto", "De noche, el apuro de la mañana no coincide con la situación del oyente."),
        ("abc", "{F} Quieren dirigirla a personas con turno de noche. ¿Qué cambio es coherente?", "«¿Sales del turno con hambre?» con sonido de reloj control", "«¿Listo para el recreo?» con sonido de campana escolar", "Mantener el despertador y la hora sin modificar nada", "Adapta la pregunta y el sonido a la vida de la nueva audiencia."),
        ("{F} Completa con una palabra: la cuña quiere ___ al oyente de comprar (informar, convencer o narrar).", "Convencer", "La publicidad busca persuadir a la audiencia de adquirir algo."),
    ],
    ctx=("abc", "En el consultorio, un video sin sonido muestra paso a paso el lavado de manos con texto grande. ¿Por qué esos recursos sirven?", "Porque se entienden en una sala ruidosa y por personas diversas", "Porque un video sin sonido siempre convence más que una explicación hablada", "Porque así nadie necesita mirar la pantalla", "Imagen y texto grande se adecuan al lugar y a la audiencia."),
    sc=[("En Lengua y Literatura: ¿cuál es el primer paso del análisis?", "Identificar el texto y su tema", "Sin saber qué se analiza no se puede seguir la secuencia."),
        ("En Lengua y Literatura: ¿cómo se explica un recurso?", "Diciendo qué efecto busca en la audiencia", "El recurso se entiende por lo que provoca en quien recibe."),
        ("En Lengua y Literatura: ¿evaluar es lo mismo que decir si me gustó?", "No, es juzgar con razones", "Un juicio crítico se sostiene en razones y evidencias.")],
    op=("{F} Aplica los cinco pasos a la cuña. Escribe una línea por paso y termina con tu evaluación en dos líneas.",
        "1) Anuncio de avena. 2) Marca a personas que van al trabajo, por radio. 3) Despertador, pregunta, dos voces. 4) Identificación y ánimo. 5) Atrae, pero «rinde el doble» no tiene respaldo.",
        ["completa los cinco pasos", "une cada recurso con un efecto", "la evaluación tiene razones"],
        ["pauta de cinco líneas más evaluación"], ["saltar el contexto", "opinar sin evidencia"],
        "Revisa si cada recurso tiene su efecto escrito al lado."),
    reinforce="Elige tres recursos de la cuña y completa la frase «usa ___ para ___».",
    extend="Escribe una cuña de cuatro líneas para un servicio comunitario ficticio, sin promesas que no puedas respaldar.",
)

build(
    O, 4, F4,
    use="Hoy practico con apoyo: detecto ambigüedades, ideas implícitas y sesgos en avisos de empleo de ejemplo.",
    prior=["Sigo la secuencia de análisis.", "Reconozco promesas poco claras.", "He leído avisos de trabajo."],
    explain=[
        "Una expresión es ambigua cuando se puede entender de más de una manera o no precisa lo necesario. «Total disponibilidad» puede significar fines de semana, noches o cambios sin aviso. Ante la ambigüedad, lo prudente es preguntar.",
        "Un sesgo es una inclinación que favorece o perjudica a ciertas personas o ideas, a veces sin decirlo. Pedir «persona joven» o «buena presencia» deja fuera a gente por rasgos que no demuestran cómo trabaja.",
        "Analizar un aviso no reemplaza una asesoría. Si algo parece injusto, las condiciones se verifican según la norma vigente y con la institución que corresponda. Aquí practicas leer qué dice, qué calla y qué da por supuesto.",
    ],
    vocab=[("ambigüedad", "expresión que admite varias lecturas o no precisa"), ("sesgo", "inclinación que favorece o perjudica"), ("omisión", "información necesaria que no aparece"), ("requisito", "condición que se pide para postular")],
    worked=[
        ("Aclarar una ambigüedad", "«Pago al día».", ["Puede ser pago puntual o pago diario.", "La pregunta útil: «¿Cada cuánto se paga?»."], "Es ambigua porque admite dos lecturas"),
        ("Reconocer un sesgo", "«Buscamos un hombre fuerte para ordenar archivos».", ["Ordenar archivos no depende del sexo.", "El aviso excluye a muchas personas sin razón del cargo."], "Hay un sesgo que no se relaciona con la tarea"),
    ],
    mistakes=[("Rellenar lo que el aviso no dice con lo que uno quisiera.", "«Excelente ambiente» no informa horario ni pago.", "Anota la omisión y formula una pregunta."),
              ("Ver sesgo en cualquier requisito.", "Pedir licencia para conducir se relaciona con la tarea de conducir.", "Pregunta si el requisito tiene relación con el trabajo.")],
    T=[
        ("abc", "{F} ¿Qué expresión del aviso 1 es ambigua respecto del horario?", "«Total disponibilidad»", "«Se busca persona»", "«En un local»", "No indica días ni horas, así que admite muchas lecturas."),
        ("{F} ¿Qué aviso indica el horario exacto? Responde 1 o 2.", "2", "Solo el segundo aviso señala días, horas y colación."),
        ("abc", "{F} ¿Qué requisito del aviso 1 muestra un sesgo por edad?", "«Persona joven»", "«Excelente ambiente»", "«Sueldo conversable»", "Limita la postulación por edad y no por capacidad."),
        ("ab", "{F} ¿«Buena presencia» describe una habilidad del cargo?", "No, es vago y se presta para juzgar la apariencia", "Sí, porque indica con precisión qué tareas sabrá hacer", "No dice nada observable sobre cómo se atiende un local."),
        ("abc", "{F} ¿Qué calla «Sueldo conversable»?", "Cuánto se ofrece pagar", "Dónde queda el local", "Quién publica el aviso", "La frase aplaza el dato del monto que interesa al postulante."),
        ("abc", "{F} ¿Qué pregunta resolvería la ambigüedad del horario?", "«¿Qué días y entre qué horas se trabaja?»", "«¿Hay un excelente ambiente?»", "«¿Les gustan las personas jóvenes?»", "Pide los datos concretos que la expresión no entrega."),
        ("abc", "{F} ¿Qué diferencia de enunciador puede explicar el cuidado del aviso 2?", "Una oficina pública de empleo suele pedir datos completos y trato inclusivo", "No hay diferencia de enunciador, porque ambos buscan personal y por eso redactan con igual cuidado", "El aviso 1 es más cuidado porque lo escribe quien conoce el local", "El papel de la oficina ante la comunidad influye en cómo redacta."),
        ("{F} ¿Qué expresión del aviso 2 incluye a hombres y mujeres?", "«atendedor o atendedora»", "Nombra ambas formas y no restringe quién puede postular."),
        ("=", "{F} ¿Cuántas horas de trabajo hay al día en el aviso 2, descontada la colación?", "9 - 1", "De 10 a 19 hay nueve horas y se resta una de colación.", " horas"),
        ("abc", "{F} ¿Qué idea implícita puede leerse en «persona joven… total disponibilidad»?", "Que se supone que alguien joven no tiene otras obligaciones", "Que el local atiende solamente a un público joven y quiere parecerse a sus clientes", "Que el sueldo es mayor que en otros locales", "Une juventud con tiempo libre, un supuesto no demostrado."),
        ("ab", "{F} ¿Se puede concluir que el aviso 2 ofrece un sueldo alto?", "No: remite a la oferta adjunta, que aquí no se muestra", "Sí: porque un aviso escrito de forma tan ordenada suele ofrecer buenos sueldos", "El orden de un texto no informa el monto del pago."),
        ("abc", "{F} ¿Cuál reescritura del aviso 1 elimina el sesgo y la ambigüedad?", "«Se busca vendedor o vendedora, martes a sábado, de 11:00 a 19:00, sueldo informado por escrito antes de la entrevista»", "«Se busca persona joven y simpática, con muchas ganas, total entrega al local y disposición a conversar el sueldo y el horario después»", "«Se busca alguien con buena presencia, horario a convenir y sueldo según actitud»", "Quita edad y apariencia, fija horario y compromete informar por escrito."),
        ("{F} Escribe el nombre de la falta: el aviso 1 no dice qué tareas se harán (ambigüedad, omisión o rima).", "Omisión", "Falta por completo un dato necesario para decidir."),
    ],
    ctx=("abc", "Un aviso de arriendo dice: «Pieza para persona tranquila, gastos aparte». ¿Qué lectura crítica es adecuada?", "Preguntar qué gastos son y qué entiende por «tranquila»", "Suponer que los gastos son bajos, porque si fueran altos el aviso lo diría", "Aceptar sin preguntar porque el aviso es corto", "Las dos expresiones son imprecisas y conviene aclararlas antes."),
    sc=[("En Lengua y Literatura: ¿cuándo es ambigua una expresión?", "Cuando admite varias lecturas o no precisa", "La ambigüedad deja a la audiencia sin saber qué se quiso decir."),
        ("En Lengua y Literatura: ¿qué es un sesgo?", "Una inclinación que favorece o perjudica", "Puede estar en lo que se pide, se destaca o se omite."),
        ("En Lengua y Literatura: ¿qué haces ante una omisión importante?", "Preguntar por el dato que falta", "Preguntar evita rellenar el vacío con suposiciones.")],
    op=("{F} Haz una tabla con tres columnas (frase del aviso 1, problema, pregunta o mejora) y completa tres filas. Luego redacta un aviso corregido.",
        "«Total disponibilidad» / ambigua / «¿qué días y horas?». «Persona joven» / sesgo / quitar la edad. «Sueldo conversable» / omisión / informar el monto.",
        ["clasifica bien cada problema", "propone una mejora para cada uno", "el aviso nuevo no excluye sin razón"],
        ["tabla y aviso corregido"], ["cambiar palabras sin precisar", "dejar el requisito de edad"],
        "Lee tu aviso como postulante: ¿puedes decidir si te sirve? Si no, falta información."),
    reinforce="Escribe dos expresiones ambiguas de avisos de ejemplo y una pregunta para cada una.",
    extend="Compara los dos avisos en un párrafo sobre qué imagen de empleador construye cada uno.",
)

build(
    O, 5, F5,
    use="Hoy aplico el análisis a un conflicto comunitario con dos posturas y reconozco sesgos en ambas.",
    prior=["Distingo posicionamiento y propósito.", "Reconozco sesgos y omisiones.", "He opinado sobre asuntos del barrio."],
    explain=[
        "El lugar social del enunciador influye en lo que ve y destaca. Un comerciante con local y una feriante viven el mismo traslado de forma distinta. Eso no vuelve falsa su opinión, pero ayuda a entenderla.",
        "Las palabras valorativas muestran el juicio de quien habla: «caos», «esconder», «de verdad». Si las quitas, queda el hecho: se propone trasladar la feria. Distingue siempre hechos, que se pueden comprobar, de valoraciones.",
        "El medio también orienta: un boletín de comerciantes o un periódico vecinal tienen lectores distintos. Leer ambos textos permite ver qué calla cada uno y formarse una postura propia con más información.",
    ],
    vocab=[("palabra valorativa", "palabra que juzga, no solo nombra"), ("hecho", "algo que se puede comprobar"), ("valoración", "juicio sobre algo"), ("contexto sociocultural", "condiciones sociales desde las que se habla y se escucha")],
    worked=[
        ("Separar hecho y valoración", "«El desastroso nuevo horario empieza el lunes».", ["Hecho: hay un horario nuevo que empieza el lunes.", "Valoración: «desastroso»."], "El juicio está en el adjetivo; el hecho se puede comprobar"),
        ("Leer desde dónde habla", "Una arrendataria escribe que subir los arriendos es abusivo.", ["Su situación: paga arriendo.", "Su juicio puede estar influido por ese gasto."], "El contexto explica su interés sin invalidar su argumento"),
    ],
    mistakes=[("Concluir que quien tiene interés miente.", "Tener interés no prueba que los datos sean falsos.", "Revisa los datos y busca otras fuentes."),
              ("Ver sesgo solo en la postura que no compartes.", "La lectura crítica se aplica a todas por igual.", "Haz las mismas preguntas a los dos textos.")],
    T=[
        ("abc", "{F} ¿Cuál es el hecho que ambos textos suponen?", "Se plantea trasladar la feria", "La feria ensucia toda la comuna", "El nuevo sitio es excelente", "Ambos reaccionan al traslado; lo demás son juicios."),
        ("{F} ¿En qué medio publica Nelly Paz?", "En el periódico vecinal", "El texto B es una carta enviada a ese periódico."),
        ("abc", "{F} ¿Qué palabra del texto A valora negativamente la feria?", "«Caos»", "«Avenida»", "«Clientes»", "«Caos» juzga la situación como desorden grave."),
        ("abc", "{F} ¿Qué sugiere «clientes de verdad»?", "Que quienes compran en la feria valen menos como clientes", "Que la feria ya no recibe compradores y por eso conviene retirarla pronto", "Que todos los clientes compran en ambos lugares", "La expresión separa clientes legítimos de otros sin decirlo."),
        ("abc", "{F} ¿Qué verbo del texto B atribuye una mala intención?", "«Esconder»", "«Damos»", "«Somos»", "«Esconder» supone que se quiere ocultar a los feriantes."),
        ("ab", "{F} ¿Qué dato del texto B se podría comprobar contando?", "Que hay cuarenta puestos", "Que quieren esconder la feria", "El número de puestos se verifica; la intención es una interpretación."),
        ("abc", "{F} ¿Qué omite el texto A?", "Lo que la feria aporta al barrio y a quienes venden", "Que la feria funciona en la avenida y que existe un plan de trasladarla", "Que él opina sobre el traslado", "No menciona alimentos, precios ni el trabajo de los feriantes."),
        ("abc", "{F} ¿Qué omite el texto B?", "Los problemas de limpieza que otros reclaman", "La falta de micros en el sitio propuesto", "La cantidad de puestos de la feria", "No responde a la queja sobre la suciedad."),
        ("{F} ¿Qué enunciador tiene un local establecido? Escribe su nombre.", "Iván Soto", "El texto A lo presenta como comerciante establecido."),
        ("abc", "{F} ¿Cómo influye el contexto de Iván en su postura?", "Su local puede verse afectado por la feria, y eso orienta lo que destaca", "Su contexto demuestra que lo que dice es inventado, porque defiende únicamente su propio negocio", "No influye, porque escribir en un boletín borra los intereses", "El interés ayuda a comprender el énfasis, sin probar falsedad."),
        ("abc", "{F} ¿Qué información ayudaría más a evaluar ambas posturas?", "Registro de aseo de la avenida y recorrido de micros al nuevo sitio", "La cantidad de comentarios y reacciones favorables que recibió cada autor", "Cuál de los dos escribe con palabras más fuertes", "Permite comprobar las dos quejas centrales con datos."),
        ("abc", "{F} Escribe un titular neutral para el periódico municipal. ¿Cuál corresponde?", "«Municipio evalúa trasladar la feria de Los Aromos»", "«Al fin acaba el desorden de la feria»", "«Quieren hacer desaparecer a los feriantes»", "Nombra el hecho sin palabras que juzguen a ninguna parte."),
        ("{F} La frase «damos comida fresca y barata» ¿es un argumento de qué texto, A o B?", "B", "Es la razón que Nelly entrega para defender la feria."),
    ],
    ctx=("abc", "En tu edificio, un aviso dice: «Los irresponsables de siempre dejan la basura abierta». ¿Cómo reescribirlo para lograr cooperación?", "«Vecinos: por favor cerremos las bolsas y la tapa del contenedor»", "«Todos sabemos quiénes dejan siempre la basura abierta, así que háganse cargo»", "«Si no entienden, es porque no quieren entender»", "Quita la etiqueta ofensiva y pide una acción concreta."),
    sc=[("En Lengua y Literatura: ¿qué distingue un hecho de una valoración?", "El hecho se puede comprobar; la valoración juzga", "Separarlos permite saber qué está demostrado."),
        ("En Lengua y Literatura: ¿tener un interés invalida una opinión?", "No, pero ayuda a entenderla", "La validez depende de las razones y los datos."),
        ("En Lengua y Literatura: ¿para qué comparar dos textos opuestos?", "Para ver qué destaca y qué calla cada uno", "La comparación hace visibles las omisiones de cada postura.")],
    op=("{F} Escribe un análisis de ocho a diez líneas: enunciador, medio, postura, una palabra valorativa y una omisión de cada texto. Cierra indicando qué dato buscarías.",
        "Iván, comerciante, en un boletín gremial, apoya el traslado («caos») y calla el aporte de la feria. Nelly, feriante, en un periódico vecinal, lo rechaza («esconder») y calla el aseo. Buscaría el recorrido de las micros.",
        ["analiza ambos textos con los mismos criterios", "cita palabras de cada uno", "propone un dato comprobable"],
        ["análisis comparado escrito"], ["tomar partido sin analizar", "ver sesgo en un solo texto"],
        "Cuenta cuántas líneas dedicaste a cada texto y equilibra."),
    reinforce="Subraya en los dos textos las palabras valorativas y reemplázalas por otras neutrales.",
    extend="Escribe una tercera voz (una compradora del barrio) con su postura, y anota desde qué contexto habla.",
)

build(
    O, 6, F6,
    use="Hoy reviso lo logrado: comparo cómo una misma persona construye distintas identidades según el género y la audiencia, y decido qué repasar.",
    prior=["Analizo enunciador, audiencia y propósito.", "Detecto ambigüedades y sesgos.", "Reconozco la identidad discursiva."],
    explain=[
        "Una misma persona cambia su identidad discursiva según la situación. Marcos puede ser familiar cariñoso, trabajador que informa o ciudadano que propone. No finge: elige qué parte de su experiencia pone adelante.",
        "El registro es el grado de formalidad del lenguaje. El género, la audiencia y el propósito orientan el registro: un informe pide hora, hecho y acción; un mensaje familiar admite abreviar; una intervención pública pide razones.",
        "Una evaluación completa responde cinco puntos: quién habla y desde dónde, a quién, para qué, con qué recursos y si lo logra. Revisa cuál de esos puntos te cuesta más; ese será tu siguiente paso.",
    ],
    vocab=[("registro", "grado de formalidad del lenguaje"), ("informe", "texto que da cuenta de hechos a una instancia responsable"), ("cabildo", "reunión ciudadana para conversar asuntos comunes"), ("adecuación", "ajuste del texto a la situación y la audiencia")],
    worked=[
        ("Evaluar la adecuación", "Un informe de trabajo que dice: «Se echó a perder la cosa esa».", ["Un informe necesita precisar qué falló y cuándo.", "«La cosa esa» no identifica nada."], "No es adecuado: falta precisión y registro formal"),
        ("Reconocer identidad", "«Como madre y usuaria del consultorio, pido más horas».", ["Pistas: «como madre y usuaria».", "Habla desde su experiencia de uso."], "Se presenta como usuaria con una necesidad directa"),
    ],
    mistakes=[("Creer que la identidad discursiva es fija.", "La misma persona se presenta distinto según la situación.", "Describe la imagen que aparece en ese texto concreto."),
              ("Medir todos los textos con la vara formal.", "La formalidad no es calidad en un mensaje familiar.", "Pregunta si el registro sirve a esa audiencia.")],
    T=[
        ("abc", "{F} ¿Qué texto tiene registro más informal?", "El mensaje a la familia", "El informe a la jefatura", "La intervención en el cabildo", "Usa despedida afectuosa y frases muy breves."),
        ("{F} ¿A qué hora ocurrió la falla informada?", "18:40", "El informe registra la hora exacta de la falla."),
        ("abc", "{F} ¿Cuál es el propósito del texto 2?", "Dejar constancia de una falla y de lo que hizo", "Pedir al municipio paraderos iluminados", "Avisar a la familia que no lo esperen", "Informa el hecho y las acciones a quien es responsable."),
        ("abc", "{F} ¿Qué identidad construye Marcos en el texto 3?", "La de un conductor que aporta su experiencia como ciudadano", "La de un pasajero molesto que reclama porque nunca consigue asiento en el bus", "La de un jefe que da órdenes al municipio", "«Quienes manejamos sabemos» lo presenta como conocedor desde el oficio."),
        ("ab", "{F} ¿Qué texto contiene una petición?", "El texto 3", "El texto 2", "«Pido que el municipio los priorice» formula una solicitud explícita."),
        ("abc", "{F} ¿Por qué el texto 2 no incluye opiniones?", "Porque un informe a la jefatura se centra en hechos y acciones", "Porque a Marcos no le importa lo ocurrido y solo quiere cumplir rápido el trámite", "Porque los informes nunca se leen completos", "El género y la audiencia piden datos verificables."),
        ("abc", "{F} ¿Qué idea implícita hay en el texto 3?", "Que hoy existen paraderos sin iluminación suficiente", "Que todos los paraderos de la comuna están iluminados", "Que el municipio no tiene ningún conductor", "Pedir que se prioricen supone que el problema existe."),
        ("{F} ¿Qué palabra del texto 3 muestra que habla por un grupo? Copia la primera.", "«Quienes»", "«Quienes manejamos» incluye a un colectivo de conductores."),
        ("abc", "{F} Marcos envía el texto 1 como informe. ¿Qué evaluación es correcta?", "No cumple: falta hora, hecho y acción realizada", "Cumple: es breve y eso basta en cualquier género", "Cumple: la despedida afectuosa reemplaza los datos", "El informe requiere información que el mensaje no contiene."),
        ("abc", "{F} ¿Qué agregaría fuerza al texto 3 sin cambiar su propósito?", "Un ejemplo observado: un paradero sin luz de su recorrido", "Un insulto contra quienes diseñaron los paraderos", "Un saludo cariñoso a su familia", "Un caso concreto respalda la petición ante la audiencia."),
        ("abc", "Una persona analiza: «El texto habla de buses». ¿Qué le falta para evaluarlo?", "Quién habla, a quién, para qué, cómo y si lo logra", "Contar las palabras y los párrafos para saber si está completo", "Decir si le gusta viajar en bus", "Nombrar el tema es solo el comienzo del análisis."),
        ("abc", "{F} ¿Qué ejercicio entregaría evidencia de que el contexto cambia la forma?", "Comparar el texto 1 con el texto 2, ambos sobre un contratiempo", "Leer solo el texto 3 varias veces hasta reconocer todas sus palabras difíciles", "Contar cuántas letras tiene el nombre de Marcos", "La comparación muestra formas distintas según la audiencia."),
        ("{F} ¿Qué término nombra el grado de formalidad del lenguaje?", "Registro", "El registro indica cuán formal o informal es el lenguaje."),
    ],
    ctx=("abc", "Debes avisar un accidente leve en la bodega: a tu pareja y a la prevencionista. ¿Qué cambia?", "A la prevencionista entregas hora, lugar y hechos; a tu pareja, tranquilidad y lo esencial", "Nada: se copia el mismo mensaje, porque un accidente se informa igual a cualquier persona que pregunte", "A la prevencionista le escribes con emoticones y sin datos", "Cada audiencia necesita información y trato distintos."),
    sc=[("En Lengua y Literatura: nombra los cinco puntos de una evaluación completa.", "Enunciador, audiencia, propósito, recursos y logro", "Esos cinco puntos reúnen lo trabajado en el desempeño."),
        ("En Lengua y Literatura: ¿qué es el registro?", "El grado de formalidad del lenguaje", "Se elige según la audiencia y la situación."),
        ("En Lengua y Literatura: ¿puede una persona tener varias identidades discursivas?", "Sí, según la situación y el texto", "En cada texto destaca una parte distinta de sí.")],
    op=("{F} Evalúa uno de los tres textos con los cinco puntos. Termina escribiendo cuál punto te costó más y cómo lo repasarás.",
        "Texto 3: Marcos, conductor, habla al cabildo para pedir luz en paraderos; usa «quienes manejamos» y logra mostrarse informado, aunque faltan lugares. Me cuesta evaluar el logro: practicaré con otra carta.",
        ["responde los cinco puntos", "cita al menos una expresión", "define un paso de repaso"],
        ["evaluación escrita y plan de repaso"], ["resumir sin evaluar", "no justificar el juicio"],
        "Marca con un visto cada uno de los cinco puntos presentes en tu texto."),
    reinforce="Haz un cuadro de los tres textos con audiencia, propósito y registro.",
    extend="Escribe un cuarto texto de Marcos para otra audiencia y explica qué identidad construye.",
)

"""Lengua y Literatura EPJA Media Nivel 2, módulo 4: OAD-16, participar en un panel de conversación sobre el uso de la información en redes sociales. Publicaciones, datos y guiones inventados."""
from __future__ import annotations

from epja_leli_nm2_d_common import build

O = "EPJA-LELI-NM2-OAD-16"

# ============================================================ clase 1
F1 = ("Publicaciones de ejemplo en una red social inventada. P1: «¡Comparte antes de que lo borren! Hay un nuevo cobro secreto en los consultorios» (sin autor). "
      "P2: «El consultorio de ejemplo informa en su cartel: desde el lunes cambia el horario de toma de muestras». "
      "P3: foto de una vecina en la fila, subida por otra persona sin preguntarle, con la frase «Miren quién anda enferma».")

build(
    O, 1, F1,
    use="Hoy parto de lo que ya veo en las redes y me preparo para conversar sobre ello en un panel.",
    prior=["Recibo publicaciones y mensajes reenviados.", "Sé evaluar quién dice algo y cuándo.", "He escuchado opiniones distintas sobre las redes."],
    explain=[
        "En las redes cualquier persona puede publicar y reenviar. Eso permite avisar y ayudar, pero también extender rumores o exponer a alguien. Antes de compartir conviene preguntar quién lo dice, si es vigente y si puede dañar.",
        "Un panel es una conversación organizada ante un público. Varias personas exponen su mirada sobre un tema, alguien modera los turnos y al final suele haber preguntas. No es una pelea para declarar un ganador.",
        "Para participar bien no necesitas saberlo todo. Necesitas una idea clara, un ejemplo, disposición a escuchar y decir con honestidad cuando no tienes un dato.",
    ],
    vocab=[("publicación", "mensaje, imagen o video puesto en una red"), ("reenviar", "mandar a otros lo que se recibió"), ("panel", "conversación organizada ante un público"), ("exponer", "dejar a la vista algo de una persona")],
    worked=[
        ("Decidir antes de compartir", "Publicación (inventada): «Dicen que cierran el puente. Pásalo».", ["Quién lo dice: no se sabe.", "Vigencia: no hay fecha.", "Posible daño: alarma y desvíos inútiles."], "No la reenvío; reviso el aviso de la autoridad correspondiente"),
        ("Cuidar a quien aparece", "Alguien quiere subir una foto de un compañero durmiendo en la colación.", ["La persona no dio permiso.", "La imagen puede avergonzarla."], "No se publica sin su consentimiento"),
    ],
    mistakes=[("Compartir para que otros comprueben.", "El rumor sigue circulando mientras nadie comprueba.", "Comprueba primero o no lo envíes."),
              ("Creer que si algo está en internet es público para usarlo.", "Las personas conservan su derecho a la privacidad.", "Pide permiso y piensa en el daño.")],
    T=[
        ("abc", "{F} ¿Qué publicación identifica quién informa?", "P2", "P1", "P3", "Menciona el cartel del consultorio como origen."),
        ("abc", "{F} ¿Cuál presiona para reenviar de inmediato?", "P1", "P2", "Ninguna", "La frase de que lo borrarán busca apurar al lector."),
        ("abc", "{F} ¿Cuál afecta la privacidad de una persona?", "P3", "P1", "P2", "Muestra a la vecina y sugiere algo sobre su salud sin permiso."),
        ("abc", "{F} ¿Qué harías con P1?", "No reenviar y preguntar en el consultorio", "Mandarla a los grupos para que otros averigüen", "Reenviarla con una nota que diga «por si acaso»", "Sin autor ni apoyo, se comprueba antes de difundir."),
        ("abc", "{F} ¿Qué harías con P3?", "No compartirla y pedir que la retiren", "Comentar para preguntar qué le pasa", "Reenviarla solo a personas conocidas", "Cada reenvío aumenta el daño a quien no consintió."),
        ("abc", "{F} ¿Qué publicación puede ser útil compartir con quien se atiende ahí, verificada su vigencia?", "P2", "P1", "P3", "Informa un cambio de horario con origen identificable."),
        ("abc", "En Lengua y Literatura: ¿qué es un panel?", "Una conversación organizada ante un público", "Una competencia con un ganador y un perdedor", "Un mensaje que se reenvía a muchas personas", "Reúne panelistas, moderación y preguntas del público."),
        ("abc", "{F} Un panelista quiere usar P1 como ejemplo. ¿Cómo debe presentarlo?", "Como un mensaje sin comprobar que muestra cómo opera un rumor", "Como la prueba de que el consultorio está haciendo un cobro que quiere esconder", "Como noticia oficial del consultorio", "Se puede analizar sin darlo por cierto."),
        ("abc", "{F} ¿Qué pregunta abriría bien un panel con estos ejemplos?", "¿Qué responsabilidad tiene quien reenvía información?", "¿Alguien sabe quién es la vecina que aparece en la foto?", "¿No es cierto que las redes solo sirven para hacer daño?", "Es abierta, invita a razonar y no expone a nadie."),
        ("abc", "{F} ¿Qué razón apoya no reenviar P1?", "Puede alarmar a personas que dejen de atenderse por un cobro no comprobado", "Está escrita con signos de exclamación y eso demuestra por sí solo que su contenido es falso", "Es demasiado corta", "Señala un daño posible de difundir lo falso."),
        ("abc", "Alguien dice: «Yo solo reenvié, no es mi culpa». ¿Qué respuesta es razonada?", "Reenviar ayuda a que llegue más lejos, así que también hay responsabilidad", "Eres una mala persona por haber reenviado eso, y no hay nada más que conversar sobre el asunto", "Nadie es responsable de nada en redes", "Responde a la idea con una razón y sin atacar."),
        ("abc", "{F} ¿Qué diferencia relevante hay entre P2 y P1?", "P2 se puede verificar en un lugar concreto", "P2 usa más signos de exclamación que P1", "P1 indica con claridad su fecha y su autor", "La posibilidad de comprobar es lo que las separa."),
        ("abc", "Si en el panel te preguntan algo que no sabes, ¿qué dices?", "No tengo ese dato; puedo decir cómo lo buscaría", "Digo una cifra aproximada que suene convincente para el público", "Cambio de tema sin avisar", "La honestidad mantiene la confianza del público."),
    ],
    ctx=("abc", "En el grupo de tu trabajo llega una lista de nombres de supuestos deudores. ¿Qué corresponde?", "No reenviarla y avisar a quien administra el grupo", "Compartirla de inmediato con otros grupos para prevenir a más personas", "Agregar nombres que conozcas", "Expone a personas con información no comprobada."),
    sc=[("¿Qué preguntas haces antes de compartir?", "Quién lo dice, si es vigente y si daña", "Revisan origen, actualidad y efecto en otros."),
        ("En Lengua y Literatura: ¿quién ordena los turnos en un panel?", "La persona que modera", "Así todas las personas pueden participar."),
        ("¿Se puede publicar la foto de otra persona sin permiso?", "No corresponde hacerlo", "Su privacidad se respeta también en las redes.")],
    op=("Prepara una intervención de tres oraciones sobre una de las publicaciones: qué ocurre, por qué importa y qué propones. {F}",
        "P3 muestra a una vecina sin su permiso y sugiere que está enferma. Importa porque puede avergonzarla y exponer algo privado. Propongo no reenviarla y pedir que la borren.",
        ["describe sin agregar datos", "da una razón", "propone una acción respetuosa"],
        ["tres oraciones"],
        ["nombrar o juzgar a la persona", "dar por cierto el rumor"],
        "Pregunta: «¿A quién afecta lo que propones?»."),
    reinforce="Anota dos usos útiles y dos riesgos de reenviar avisos, sin usar nombres reales.",
    extend="Escribe tres preguntas abiertas para un panel sobre redes.",
)

# ============================================================ clase 2
F2 = ("Programa de un panel de ejemplo: «Información en redes: ¿qué compartimos?». Modera: Lidia. Panelistas: Omar (conductor), Teresa (encargada de una biblioteca) y Wilson (comerciante). "
      "Cada panelista tiene 3 minutos de apertura. Luego hay 15 minutos de conversación y 10 minutos de preguntas del público.")

build(
    O, 2, F2,
    use="Hoy aprendo el vocabulario del panel y de la información que circula en redes.",
    prior=["Sé qué es una publicación.", "Distingo rumor de aviso.", "Entiendo que compartir tiene efectos."],
    explain=[
        "En un panel, quien modera presenta el tema, da la palabra, cuida el tiempo y resume. Cada panelista aporta una mirada y responde a las demás. El público escucha y al final pregunta.",
        "La desinformación es información falsa o engañosa que circula; a veces se crea a propósito. Quien la reenvía puede hacerlo de buena fe. Un titular engañoso exagera o no corresponde con el contenido.",
        "La huella digital es el rastro que queda de lo que hacemos en internet. El algoritmo es el conjunto de reglas con que una plataforma ordena lo que muestra; suele priorizar lo que genera reacciones, por eso lo que vemos no es toda la realidad.",
    ],
    vocab=[("moderador", "persona que conduce el panel y da la palabra"), ("panelista", "quien expone y conversa en el panel"), ("desinformación", "información falsa o engañosa que circula"), ("huella digital", "rastro de lo que se hace en internet"), ("algoritmo", "reglas con que una plataforma ordena lo que muestra")],
    worked=[
        ("Reconocer un titular engañoso", "Titular (inventado): «¡Cierran todas las ferias!». Texto: una feria cambia de calle por un mes.", ["Comparo titular y contenido.", "El titular dice cierre total y el texto, un traslado."], "El titular engaña porque no corresponde al contenido"),
        ("Repartir funciones", "En un panel, alguien se pasa del tiempo.", ["La función de cuidar tiempos es de quien modera.", "Lo hace con respeto."], "Quien modera pide cerrar la idea y pasa la palabra"),
    ],
    mistakes=[("Creer que lo primero que muestra la pantalla es lo más importante.", "El orden depende de reglas de la plataforma y de las reacciones.", "Busca también fuera de lo que aparece primero."),
              ("Pensar que quien modera debe imponer su opinión.", "Su tarea es ordenar la conversación.", "Que dé la palabra y resuma con equilibrio.")],
    T=[
        ("abc", "{F} ¿Quién modera el panel?", "Lidia", "Omar", "Teresa", "El programa la nombra en esa función."),
        ("=", "{F} ¿Cuántos minutos suman las tres aperturas?", "3 * 3", "Son tres panelistas con tres minutos cada uno.", " minutos"),
        ("=", "{F} ¿Cuánto dura el panel si se suman aperturas, conversación y preguntas?", "9 + 15 + 10", "Se suman los tres bloques del programa.", " minutos"),
        ("abc", "En Lengua y Literatura: ¿qué hace quien modera?", "Da la palabra, cuida el tiempo y resume", "Defiende una sola postura hasta ganar", "Responde todas las preguntas solo", "Su función es conducir la conversación."),
        ("abc", "¿Qué es la desinformación?", "Información falsa o engañosa que circula", "Cualquier opinión distinta a la mía", "Un aviso con fecha y firma", "No es lo mismo que discrepar: se trata de engaño o falsedad."),
        ("abc", "¿Qué es la huella digital en este contexto?", "El rastro de lo que se hace en internet", "El dibujo del dedo en la cédula", "Una clave para entrar a una cuenta", "Aquí se usa para nombrar el registro de la actividad en línea."),
        ("abc", "Alguien ve solo noticias de choques tras mirar varias. ¿Qué concepto lo explica?", "El algoritmo que ordena lo que se muestra", "La moderación que ordena los turnos", "La huella digital de otras personas", "La plataforma tiende a ofrecer contenidos parecidos a los vistos."),
        ("abc", "{F} ¿Qué mirada podría aportar Teresa?", "Cómo ayudar a las personas a revisar fuentes", "Cómo cuidar el descanso al manejar en carretera", "Cómo fijar el precio de la fruta en un local", "Su trabajo en la biblioteca se relaciona con buscar información."),
        ("abc", "Un titular dice «Nadie podrá circular» y el texto habla de una calle cerrada un día. ¿Qué es?", "Un titular engañoso", "Una cita fiel", "Un panel", "Exagera mucho lo que el contenido informa."),
        ("abc", "{F} Omar habla 6 minutos en la apertura. ¿Cuál es la mejor intervención de Lidia?", "Omar, cierre su idea en una frase para que siga Teresa", "Siga con calma, Omar, los demás pueden hablar menos tiempo", "Omar, se acabó: ya no podrá hablar en el resto del panel", "Cuida el tiempo de todos con respeto."),
        ("abc", "¿Por qué lo que muestra una red no basta para saber qué opina «la gente»?", "Porque se ve una selección, no a todas las personas", "Porque en las redes nadie publica lo que de verdad piensa", "Porque todo lo publicado es falso", "La selección puede dar una impresión parcial."),
        ("abc", "¿Una persona que reenvía algo falso creyéndolo cierto miente a propósito?", "No necesariamente, aunque ayuda a difundirlo", "Sí, siempre quiere engañar", "No, porque entonces deja de ser falso", "La intención y el efecto son cosas distintas."),
        ("abc", "{F} ¿En qué bloque corresponde que el público pregunte?", "En los 10 minutos finales", "Durante la apertura de Omar", "Antes de presentar el tema", "El programa reserva el cierre para las preguntas."),
    ],
    ctx=("abc", "Te invitan como panelista a una conversación de la junta de vecinos. ¿Qué preguntas primero?", "El tema, el tiempo disponible y quién modera", "Quién creen que va a ganar la discusión de esa tarde", "Si puedo hablar toda la hora", "Con esos datos se prepara una participación adecuada."),
    sc=[("¿Qué diferencia moderador de panelista?", "Uno conduce; el otro expone y conversa", "Son funciones distintas dentro del panel."),
        ("En Lengua y Literatura: ¿qué es un titular engañoso?", "El que no corresponde con el contenido", "Atrae exagerando o cambiando lo informado."),
        ("¿Qué hace un algoritmo en una red?", "Ordena lo que se muestra", "Por eso cada persona puede ver cosas diferentes.")],
    op=("Escribe la presentación de Lidia: tema, panelistas, reglas de tiempo y una primera pregunta abierta. {F}",
        "Hoy conversaremos sobre qué compartimos en redes. Nos acompañan Omar, Teresa y Wilson. Cada uno tendrá tres minutos. Primera pregunta: ¿qué revisan antes de reenviar un aviso?",
        ["nombra tema y panelistas", "indica el tiempo correcto", "pregunta abierta y neutral"],
        ["texto de cuatro oraciones"],
        ["dar su propia opinión como regla", "pregunta de sí o no"],
        "Pregunta: «¿Tu pregunta permite respuestas distintas?»."),
    reinforce="Explica con tus palabras desinformación, huella digital y algoritmo a una persona cercana.",
    extend="Diseña las reglas de convivencia de un panel en cuatro puntos.",
)

# ============================================================ clase 3
F3 = ("Material para preparar la apertura (inventado). Tema: ¿conviene que el barrio use un grupo de mensajería para alertas? "
      "Dato 1: registro del grupo de ejemplo en un mes: 40 alertas, 10 resultaron no comprobadas. Dato 2: dos adultos mayores se enteraron a tiempo de un corte de luz. "
      "Dato 3: una alerta mostró la patente y la cara de una persona que no había hecho nada.")

build(
    O, 3, F3,
    use="Hoy veo paso a paso cómo preparar una intervención breve y bien apoyada.",
    prior=["Sé armar tesis, razones y objeciones.", "Conozco las funciones del panel.", "Proceso datos con su origen."],
    explain=[
        "Paso 1: define tu idea central en una oración. Paso 2: elige uno o dos datos que la apoyen. Paso 3: agrega un ejemplo cercano. Paso 4: reconoce una objeción. Paso 5: cierra con una propuesta o una pregunta para los demás.",
        "Un guion no es un texto para leer sin mirar. Conviene anotar palabras clave en una tarjeta y practicar en voz alta, calculando el tiempo. Hablar claro y a ritmo tranquilo ayuda más que usar palabras difíciles.",
        "Usa la información con ética: di de dónde salen los datos y no repitas nombres, patentes ni rostros. Se puede contar que hubo una exposición sin volver a exponer.",
    ],
    vocab=[("apertura", "primera intervención de cada panelista"), ("guion", "plan breve de lo que se va a decir"), ("palabra clave", "palabra que recuerda una idea completa"), ("cierre", "frase final que resume o invita a seguir")],
    worked=[
        ("Ordenar una apertura", "Tema (inventado): pagos con teléfono en la feria.", ["Idea: conviene tenerlo como opción.", "Dato: varios clientes lo piden.", "Objeción: no siempre hay señal.", "Cierre: mantener el efectivo."], "Conviene como opción, no como única forma, porque la señal puede fallar"),
        ("Citar el origen al hablar", "Dato de un registro de la junta.", ["Antes del número digo de dónde viene.", "Indico el período."], "Según el registro de la junta, el mes pasado hubo tres cortes"),
    ],
    mistakes=[("Querer decir todo en la apertura.", "El público no retiene y se pasa el tiempo.", "Una idea, dos apoyos y un cierre."),
              ("Mostrar como ejemplo la publicación que expuso a alguien.", "Se repite el daño ante más personas.", "Descríbela sin datos que identifiquen.")],
    T=[
        ("=", "{F} ¿Cuántas alertas del mes sí resultaron comprobadas?", "40 - 10", "Se restan las no comprobadas del total."),
        ("=", "{F} ¿Qué porcentaje de las alertas no resultó comprobado?", "10 * 100 / 40", "Diez de cuarenta es la cuarta parte.", "%"),
        ("abc", "{F} ¿Qué dato apoya la utilidad del grupo?", "El Dato 2", "El Dato 1, sobre las no comprobadas", "El Dato 3", "Muestra un beneficio concreto ante un corte de luz."),
        ("abc", "{F} ¿Qué dato muestra un riesgo para la privacidad?", "El Dato 3", "El Dato 2", "Ninguno de ellos", "Se difundió la imagen y patente de alguien inocente."),
        ("abc", "{F} ¿Cuál idea central es clara y equilibrada?", "El grupo conviene si tiene reglas para comprobar y cuidar a las personas", "Los grupos tienen cosas buenas y cosas malas, así que cada persona verá qué hace con ellos", "El grupo es perfecto", "Afirma una postura con su condición."),
        ("abc", "{F} ¿Qué regla responde al Dato 3?", "No publicar rostros ni patentes en las alertas", "Publicar más fotos para estar seguros", "Poner el nombre completo", "Evita señalar a personas sin comprobación."),
        ("abc", "{F} ¿Qué regla responde al Dato 1?", "Indicar quién vio el hecho y a qué hora antes de reenviar", "Reenviar cada alerta de inmediato y revisar después solo si alguien reclama", "Prohibir hablar de cortes de luz", "Ayuda a distinguir lo observado del rumor."),
        ("abc", "{F} ¿Cómo presentarías el Dato 3 en el panel?", "Una vez se difundió la imagen de alguien que no había hecho nada", "Mostrar la foto original con la patente para que se entienda el caso", "Todos saben quién fue", "Cuenta el hecho sin identificar a nadie."),
        ("abc", "{F} ¿Qué objeción puede plantear otra persona?", "Con reglas, las alertas urgentes podrían demorarse", "Que el grupo de mensajería tiene muchas personas participando desde sus casas", "Hubo un mes de registro", "Es un reparo real a la propuesta de comprobar antes."),
        ("abc", "{F} ¿Qué respuesta concede y propone?", "Es cierto que revisar toma tiempo; en urgencias se avisa primero a los servicios de emergencia y se informa lo visto", "Revisar no tomará ningún tiempo si todas las personas del grupo prometen escribir siempre con mucho cuidado y buena intención", "Entonces que no haya reglas", "Reconoce la demora y ofrece una salida responsable."),
        ("abc", "{F} ¿Qué cierre invita a seguir conversando?", "¿Qué regla creen que sería más fácil de cumplir?", "Y con esto queda cerrado el tema, no hay más que hablar", "Creo que nadie podría estar en desacuerdo, ¿cierto?", "Abre la palabra a los demás panelistas."),
        ("abc", "Tienes 3 minutos y tu práctica dura 5. ¿Qué haces?", "Dejo la idea, el apoyo principal y el cierre", "Digo todo el texto muy rápido para que alcance completo en los tres minutos", "Pido que otros no hablen", "Recortar lo secundario conserva la claridad del mensaje."),
        ("abc", "¿Qué conviene anotar en la tarjeta de apoyo?", "Palabras clave y los datos con su origen", "El discurso completo en letra pequeña", "Datos personales del público", "Permite recordar sin leer todo el tiempo."),
    ],
    ctx=("abc", "En una reunión de apoderados te dan un minuto para opinar sobre fotos en el grupo del curso. ¿Qué estructura usas?", "Idea, una razón y una propuesta", "Historia larga sin conclusión", "Reproches a quienes publicaron", "Es breve y completa para el tiempo disponible."),
    sc=[("¿Cuáles son los pasos para preparar la apertura?", "Idea, datos, ejemplo, objeción y cierre", "Ordenan la intervención de principio a fin."),
        ("En Lengua y Literatura: ¿para qué una tarjeta con palabras clave?", "Para recordar sin leer todo", "Así se puede mirar al público mientras se habla."),
        ("¿Cómo se cuida a quien fue expuesto al contar el caso?", "Sin nombre, rostro ni patente", "Se informa el hecho sin repetir el daño.")],
    op=("Escribe tu apertura de cinco oraciones sobre el grupo de alertas, usando dos datos y una objeción. {F}",
        "Creo que el grupo conviene si tiene reglas. Según el registro, 10 de 40 alertas no se comprobaron. También sirvió para avisar un corte a dos adultos mayores. Es cierto que revisar toma tiempo, pero evita daños. Propongo anotar quién vio el hecho y no subir rostros.",
        ["cinco oraciones ordenadas", "dos datos correctos con su origen", "reconoce una objeción"],
        ["apertura escrita"],
        ["identificar a la persona expuesta", "dar cifras que no están"],
        "Pregunta: «¿Cuál es tu idea en una sola oración?»."),
    reinforce="Reduce tu apertura a cinco palabras clave y repítela en voz alta mirando solo esas palabras.",
    extend="Prepara la apertura de la postura contraria con los mismos datos.",
)

# ============================================================ clase 4
F4 = ("Guion de práctica (inventado). Moderadora: «Sofía, ¿qué piensa de reenviar ofertas de trabajo?». "
      "Sofía: «Ayudan, pero antes miro si nombran a la empresa». Moderadora: «Raúl, ¿qué agrega?». "
      "Raúl: «Retomo lo que dijo Sofía: además, desconfío si piden pagar para postular». Público: «¿Y si la oferta la manda un amigo?». "
      "Sofía: «El amigo puede creer que es buena, así que igual reviso».")

build(
    O, 4, F4,
    use="Hoy practico con apoyo cómo intervenir, conectar con otros y responder al público.",
    prior=["Sé preparar una apertura.", "Parafraseo y amplío ideas.", "Evalúo fuentes antes de creer."],
    explain=[
        "En la conversación del panel no basta repetir tu apertura. Hay que enlazar con lo que otros dicen: «retomo lo que dijo…», «coincido en… y agrego…», «lo veo distinto porque…».",
        "Una pregunta del público se escucha completa, se resume si es larga y se responde breve. Si no la sabes, dilo e indica dónde se podría averiguar.",
        "En una oferta de trabajo que circula por redes conviene revisar quién la publica, por qué canal se postula y si pide dinero o claves. Ante una sospecha, no entregues datos y consulta a una institución competente.",
    ],
    vocab=[("retomar", "volver a una idea dicha por otra persona"), ("enlazar", "unir la intervención con lo anterior"), ("canal oficial", "medio que la propia entidad reconoce como suyo"), ("estafa", "engaño para obtener dinero o datos")],
    worked=[
        ("Enlazar con otro panelista", "Otro dijo (inventado): «Las fotos viejas engañan».", ["Retomo su idea.", "Agrego un modo de comprobar."], "Retomo lo de las fotos viejas y agrego que conviene mirar la fecha"),
        ("Responder sin saber", "Pregunta: «¿Cuántas estafas hay al año?».", ["No tengo la cifra.", "Digo dónde buscarla."], "No manejo ese número; lo buscaría en la institución que registra denuncias"),
    ],
    mistakes=[("Responder al público con una nueva exposición larga.", "Se pierde la pregunta y el tiempo de otros.", "Contesta primero y brevemente."),
              ("Decir «estoy de acuerdo» sin agregar nada.", "La conversación no avanza.", "Agrega razón, ejemplo o matiz.")],
    T=[
        ("abc", "{F} ¿Qué revisa Sofía antes de reenviar una oferta?", "Si nombra a la empresa", "Si trae muchas imágenes", "Si llegó de noche", "Así lo dice en su primera intervención."),
        ("abc", "{F} ¿Qué señal de alerta agrega Raúl?", "Que pidan pagar para postular", "Que la empresa tenga nombre", "Que la mande un amigo", "Raúl desconfía de los cobros para postular."),
        ("abc", "{F} ¿Con qué palabras Raúl enlaza su intervención?", "Retomo lo que dijo Sofía", "Cambiando de tema", "Nadie ha dicho nada", "Menciona expresamente la idea que se dijo antes."),
        ("abc", "{F} ¿Qué hace Raúl respecto de la idea de Sofía?", "La amplía con otro criterio", "La refuta por completo", "La repite sin cambios", "Suma una señal distinta a la que ella dio."),
        ("abc", "{F} ¿Qué responde Sofía a la pregunta del público?", "Que revisa igual, aunque la envíe un amigo", "Que lo de un amigo siempre es seguro", "Que no se debe tener amigos", "Su confianza en la persona no reemplaza la comprobación."),
        ("abc", "{F} ¿Qué razonamiento hay en la respuesta de Sofía?", "Quien reenvía puede equivocarse, por eso se revisa el contenido", "Los amigos suelen mentir a propósito, por eso nada de lo que envían merece ser leído ni revisado", "Lo que llega primero es cierto", "Une una premisa sobre el error posible con una conducta."),
        ("abc", "{F} ¿Qué intervención tuya enlazaría y matizaría?", "Coincido con Raúl y agrego que tampoco entregaría claves", "Yo prefiero hablar de otro asunto, porque lo que dijo Raúl ya dejó todo completamente resuelto", "Todo es estafa y punto", "Retoma lo dicho y suma un criterio sin exagerar."),
        ("abc", "{F} Una persona del público pregunta por la ley que castiga esto y no la conoces. ¿Qué dices?", "No tengo ese dato; conviene consultar a la institución competente según la norma vigente", "La ley castiga esto con la misma pena en todos los casos, así que no hace falta preguntar a ninguna institución", "No existe ninguna norma", "No se inventan cifras ni normas."),
        ("abc", "{F} ¿Qué pregunta haría la moderadora para seguir?", "¿Qué haría alguien que ya entregó datos y sospecha?", "¿Verdad que la culpa es siempre de quien entrega datos?", "¿Las ofertas en redes son malas, sí o no?", "Es abierta y lleva la conversación a una acción."),
        ("abc", "{F} ¿Por qué no basta que la oferta nombre una empresa?", "Alguien puede usar el nombre sin ser la empresa", "Las empresas serias nunca publican ofertas de trabajo en redes", "El nombre siempre es falso", "Hay que confirmar por un canal que la empresa reconozca."),
        ("abc", "{F} ¿Cómo comprobarías que la oferta es de la empresa?", "Buscando su canal oficial por mi cuenta", "Respondiendo al mismo mensaje con mis datos", "Pulsando cualquier enlace del mensaje", "Se evita confiar en el medio que se quiere comprobar."),
        ("abc", "Dos panelistas discrepan con fuerza. ¿Qué dice quien modera?", "Veamos en qué coinciden y qué dato falta", "Que gane quien hable más fuerte", "Se acabó el panel", "Reorienta hacia las razones sin tomar partido."),
        ("abc", "Alguien en el panel cuenta el caso de un conocido con su nombre. ¿Qué es lo adecuado?", "Pedir que lo cuente sin identificar a la persona", "Preguntar la dirección del conocido para confirmar la historia", "Anotar el nombre para publicarlo", "Se protege a quien no está ni consintió."),
    ],
    ctx=("abc", "Recibes un mensaje que ofrece un empleo y pide la clave de tu cuenta. ¿Qué haces?", "No la entrego y compruebo por el canal oficial de la entidad", "La envío ahora y compruebo después quién ofrece el empleo", "Respondo al mismo mensaje para preguntar si es verdadero", "Una clave no se comparte y el mensaje es sospechoso."),
    sc=[("¿Cómo enlazas con otro panelista?", "Retomando su idea y agregando algo", "Muestra escucha y hace avanzar la conversación."),
        ("En Lengua y Literatura: ¿cómo se responde una pregunta que no sabes?", "Reconociéndolo y diciendo dónde averiguar", "Es honesto y orienta a quien pregunta."),
        ("¿Qué no se entrega ante una oferta dudosa?", "Claves, dinero ni datos personales", "Son lo que busca obtener un engaño.")],
    op=("Continúa el guion con cuatro intervenciones: la moderadora, dos panelistas que se enlacen y una pregunta del público respondida. {F}",
        "Moderadora: ¿Qué hacer si ya enviamos datos? Raúl: Retomo lo de comprobar y avisaría a la entidad. Sofía: Agrego guardar el mensaje. Público: ¿Se denuncia? Sofía: Consultaría a la institución competente.",
        ["cuatro intervenciones conectadas", "al menos una fórmula de enlace", "sin datos inventados como ciertos"],
        ["guion escrito"],
        ["intervenciones sueltas", "prometer resultados"],
        "Pregunta: «¿A qué intervención anterior responde cada una?»."),
    reinforce="Escribe tres fórmulas propias para retomar, coincidir y discrepar.",
    extend="Representa el guion con otras personas o léelo en voz alta cambiando de voz, y anota qué costó.",
)

# ============================================================ clase 5
F5 = ("Dossier del panel (inventado): «Redes y comunidad». Documento A, biblioteca de ejemplo: de 50 personas encuestadas, 30 dicen informarse primero por redes y 12 dicen revisar la fuente antes de compartir. "
      "Documento B, testimonio de una feriante: «Por redes aviso mis ofertas y vendo más los sábados». "
      "Documento C, testimonio: «Compartieron que mi negocio había cerrado y perdí clientes una semana».")

build(
    O, 5, F5,
    use="Hoy aplico todo en un panel de comunidad: uso el dossier para argumentar y responder.",
    prior=["Preparo aperturas con datos.", "Enlazo con otros panelistas.", "Comunico cifras con su alcance."],
    explain=[
        "Un dossier reúne los documentos que sirven de base. Antes del panel se lee completo, se marca lo útil para cada postura y se anota qué no permite saber.",
        "Una postura equilibrada no significa quedarse en el medio sin decir nada. Se puede afirmar que las redes ayudan a la comunidad y a la vez exigir cuidados, siempre que ambas ideas tengan apoyo.",
        "Los testimonios hacen visible lo que pasa a las personas; las cifras muestran cuántas respondieron algo. Al combinarlos, di cuál es cuál. Y recuerda que una encuesta de 50 personas no habla por todo el país.",
    ],
    vocab=[("dossier", "conjunto de documentos sobre un tema"), ("postura equilibrada", "la que reconoce beneficios y riesgos con apoyo"), ("rectificación", "corrección pública de una información errada"), ("alcance de un dato", "hasta dónde vale lo que muestra")],
    worked=[
        ("Combinar cifra y testimonio", "Datos (inventados): 8 de 20 usan avisos digitales; una persona cuenta que así encontró empleo.", ["La cifra dice cuántos los usan.", "El testimonio muestra un beneficio en un caso."], "8 de 20 los usan, y una persona relata que le ayudaron a encontrar empleo"),
        ("Proponer una rectificación", "Se compartió que una posta cerró y era falso.", ["Se aclara por el mismo grupo.", "Se indica la información correcta y su fuente.", "No se culpa a nadie con nombre."], "Aclaración: la posta atiende normalmente, según su aviso de hoy"),
    ],
    mistakes=[("Presentar un testimonio como si fuera una cifra.", "Una experiencia no mide cuántas personas viven lo mismo.", "Di «una persona cuenta»."),
              ("Creer que borrar un mensaje falso repara todo.", "Quienes ya lo leyeron siguen creyéndolo.", "Agrega una rectificación clara.")],
    T=[
        ("=", "{F} ¿Qué porcentaje de las encuestadas se informa primero por redes?", "30 * 100 / 50", "Treinta de cincuenta equivalen a seis de cada diez.", "%"),
        ("=", "{F} ¿Qué porcentaje dice revisar la fuente antes de compartir?", "12 * 100 / 50", "Doce de cincuenta equivalen a veinticuatro de cada cien.", "%"),
        ("=", "{F} ¿Cuántas encuestadas no dijeron revisar la fuente?", "50 - 12", "Se restan del total quienes dijeron hacerlo."),
        ("abc", "{F} ¿Qué documento muestra un beneficio?", "El Documento B", "El Documento C", "Ninguno", "La feriante relata que vende más los sábados."),
        ("abc", "{F} ¿Qué documento muestra un daño por información falsa?", "El Documento C", "El Documento B", "El Documento A", "Se difundió un cierre que le quitó clientes."),
        ("abc", "{F} ¿Qué tipo de apoyo es el Documento A?", "Una encuesta con cifras", "Un testimonio de una persona", "Una opinión de la moderadora", "Entrega cantidades de las respuestas que se recogieron."),
        ("abc", "{F} ¿Qué tesis equilibrada se puede defender?", "Las redes ayudan a la comunidad, pero requieren revisar antes de compartir", "Las redes solo sirven para vender productos, así que los rumores no tienen importancia para la comunidad", "Las redes deben desaparecer", "Integra el beneficio y el daño documentados."),
        ("abc", "{F} ¿Cuál afirmación respeta el alcance del Documento A?", "En esta encuesta, 30 de 50 se informan primero por redes", "Seis de cada diez chilenos se informan por redes", "Nadie lee otros medios", "Limita la cifra a quienes respondieron."),
        ("abc", "{F} ¿Qué respondes si alguien dice: «Con una sola feriante queda probado que las redes suben las ventas»?", "Es un caso valioso, pero no prueba lo que pasa en otros negocios", "Tiene razón, porque si a una feriante le funciona, a cualquier negocio le pasará exactamente lo mismo", "La feriante seguramente miente", "Reconoce el testimonio y marca su límite."),
        ("abc", "{F} ¿Qué rectificación ayudaría al negocio del Documento C?", "Un mensaje claro de que sigue abierto, con fecha, en los mismos grupos", "Un mensaje en los mismos grupos que insulte y nombre a quien compartió primero la noticia", "Esperar sin decir nada", "Llega a quienes leyeron el error sin atacar a nadie."),
        ("abc", "{F} Quien revisa la fuente es una minoría. ¿Qué propuesta se desprende?", "Un taller breve sobre cómo comprobar antes de reenviar", "Cerrar la biblioteca y dejar que cada persona se informe solamente por las redes", "Prohibir las ofertas de la feria", "Atiende la debilidad que muestra la encuesta."),
        ("abc", "{F} ¿Qué falta saber sobre la encuesta para valorarla mejor?", "Cuándo se hizo y cómo se eligió a las personas", "El color de las hojas en que se imprimieron las preguntas", "El nombre de cada persona", "Fecha y muestra permiten juzgar su alcance."),
        ("abc", "Un panelista dice que revisar «es obvio que todos lo hacen». ¿Qué dato del dossier lo discute?", "Solo 12 de 50 dijeron hacerlo", "30 de 50 usan redes primero", "La feriante vende los sábados", "La cifra contradice directamente la afirmación."),
    ],
    ctx=("abc", "En el panel de tu curso, alguien relata que le suplantaron el perfil. ¿Qué aporte es cuidadoso?", "Gracias por contarlo; se puede avisar a los contactos y reportar en la plataforma", "Eso te pasó por no cuidar tus datos, así que conviene que la próxima vez no abras ningún perfil", "Muestra tus claves para ver qué falló", "Acoge sin culpar ni pedir datos sensibles."),
    sc=[("¿Qué es un dossier?", "Un conjunto de documentos sobre un tema", "Sirve de base común para argumentar."),
        ("En Lengua y Literatura: ¿qué es una rectificación?", "La corrección pública de un error", "Llega a quienes recibieron la información equivocada."),
        ("¿Una encuesta pequeña habla por todo el país?", "No, solo por quienes respondieron", "El alcance de un dato depende de la muestra.")],
    op=("Escribe tu participación completa: apertura de cuatro oraciones y una respuesta a la pregunta «¿Debemos desconfiar de todo?». {F}",
        "Las redes ayudan, pero hay que revisar. En la encuesta, 30 de 50 se informan primero así. Una feriante vende más los sábados, y otra persona perdió clientes por un rumor. Propongo comprobar antes de reenviar. Respuesta: no de todo; conviene preguntar quién lo dice y cómo se sabe.",
        ["apertura con cifra y testimonios bien distinguidos", "respuesta razonada", "sin exagerar el alcance"],
        ["participación escrita o dicha"],
        ["generalizar al país", "responder solo sí o no"],
        "Pregunta: «¿Qué parte es dato y cuál tu opinión?»."),
    reinforce="Redacta una rectificación de dos oraciones para un aviso falso inventado sobre un horario.",
    extend="Si puedes, ensaya el panel con dos personas, repartiendo moderación y posturas; si no, escribe sus tres voces.",
)

# ============================================================ clase 6
F6 = ("Registro de observación de un panel de ensayo (inventado). Ximena: expuso 3 minutos, citó el origen de sus datos, no interrumpió, pero leyó todo sin mirar. "
      "Pedro: dio opinión sin apoyo, interrumpió 4 veces y nombró a una persona expuesta en una publicación. "
      "Moderador: repartió turnos, pero no resumió al final.")

build(
    O, 6, F6,
    use="Hoy reviso una participación en panel, evalúo lo que logro y decido los pasos siguientes.",
    prior=["Preparo y expongo una postura.", "Enlazo y respondo preguntas.", "Cuido la privacidad al informar."],
    explain=[
        "Evaluar un panel es observar conductas concretas y compararlas con criterios: claridad de la postura, apoyo de las ideas, escucha, respeto de turnos, uso ético de la información y cumplimiento del tiempo.",
        "Una buena retroalimentación nombra algo logrado, algo por mejorar y una sugerencia posible. Habla de lo que la persona hizo, no de cómo es.",
        "La metacognición es pensar sobre cómo aprendo. Después de participar, pregúntate qué te resultó, qué te costó y qué harás distinto. Hablar en público se aprende con práctica constante y cada pequeño avance también cuenta.",
    ],
    vocab=[("retroalimentación", "comentario que ayuda a mejorar"), ("criterio de evaluación", "aspecto observable con que se valora"), ("metacognición", "pensar sobre la propia forma de aprender"), ("síntesis", "resumen final de las ideas conversadas")],
    worked=[
        ("Dar retroalimentación", "Observación: habló claro, pero se pasó dos minutos.", ["Nombro el logro: claridad.", "Nombro la mejora: tiempo.", "Sugiero: practicar con reloj."], "Se te entendió muy bien; para ajustar el tiempo, prueba ensayar con reloj"),
        ("Hacer una síntesis", "Dos ideas: las redes avisan rápido; los avisos pueden ser falsos.", ["Reúno ambas.", "No agrego mi opinión."], "Coincidimos en que avisan rápido y en que hay que comprobar"),
    ],
    mistakes=[("Comentar sobre la persona: «eres tímido».", "No indica qué hacer y puede herir.", "Describe la conducta y sugiere un paso."),
              ("Cerrar el panel sin síntesis.", "El público no sabe qué quedó acordado o abierto.", "Resume coincidencias y pendientes.")],
    T=[
        ("abc", "{F} ¿Qué logró Ximena en el uso de la información?", "Citó el origen de sus datos", "Nombró a una persona expuesta", "Interrumpió para aclarar", "El registro lo anota como un logro suyo."),
        ("abc", "{F} ¿Qué puede mejorar Ximena?", "Mirar al público en vez de leer todo", "Dejar de citar el origen de sus datos", "Interrumpir para aclarar sus ideas", "Es la única dificultad que se registra."),
        ("{F} ¿Cuántas veces interrumpió Pedro? Escribe el número.", "4", "El registro de observación anota cuatro interrupciones."),
        ("abc", "{F} ¿Qué falta de ética cometió Pedro?", "Nombrar a una persona expuesta", "Dar una opinión", "Participar en el panel", "Volvió a exponer a quien ya había sido afectado."),
        ("abc", "{F} ¿Qué le faltó al moderador?", "Hacer una síntesis final", "Repartir los turnos", "Asistir al panel", "El registro indica que no resumió."),
        ("abc", "{F} ¿Qué comentario a Ximena es útil?", "Citaste bien; prueba usar una tarjeta con palabras clave para mirar al público", "Se notó que eres una persona que se aburre al hablar y que por eso prefiere esconderse detrás de la hoja", "Todo perfecto, no cambies nada", "Combina logro, mejora y sugerencia concreta."),
        ("abc", "{F} ¿Qué comentario a Pedro es respetuoso y claro?", "Apoya tu opinión con un dato y espera a que terminen antes de hablar", "Eres de esas personas que no saben esperar, así que conviene que en el próximo panel solo escuches", "Mejor no vuelvas a opinar", "Describe conductas concretas que él puede cambiar."),
        ("abc", "{F} ¿Qué criterio se relaciona con las interrupciones?", "Respeto de turnos y escucha", "Origen de los datos", "Duración de la apertura", "Interrumpir impide escuchar y rompe el orden."),
        ("abc", "{F} ¿Qué meta es observable para Pedro?", "Anotar su idea y decirla cuando reciba la palabra", "Ser una persona más amable y tranquila en todas las situaciones de su vida", "Opinar con más ganas", "Se puede comprobar en el próximo panel."),
        ("abc", "{F} ¿Se puede afirmar que Ximena no preparó su intervención?", "No: citó fuentes, y leer todo no prueba falta de preparación", "Sí, porque quien lee todo su texto en un panel demuestra que no entendió lo que iba a decir", "Sí: el moderador no resumió", "El registro no permite sacar esa conclusión."),
        ("abc", "{F} ¿Qué síntesis sería neutral?", "Se habló de datos y de cuidar a las personas; queda pendiente cómo comprobar avisos urgentes", "Ximena ganó el ensayo porque citó sus datos, y Pedro quedó eliminado porque interrumpió demasiadas veces a las demás personas", "Yo tenía razón desde el principio", "Recoge temas y pendientes sin declarar ganadores."),
        ("abc", "¿Qué pregunta ayuda a la metacognición?", "¿Qué hice cuando me costó responder?", "¿Quién habló peor que yo en el panel?", "¿Cuánta gente escuchó la conversación?", "Dirige la atención a la propia estrategia."),
        ("abc", "Alguien siente nervios al hablar en público. ¿Qué paso siguiente es razonable?", "Practicar una idea corta ante una persona de confianza", "Evitar desde ahora cualquier actividad en que haya que hablar", "Aprender de memoria una hora de texto", "Avanza de a poco en una situación manejable."),
    ],
    ctx=("abc", "En una reunión de trabajo te pidieron cerrar la conversación. ¿Qué haces?", "Resumo acuerdos, pendientes y quién hará cada cosa", "Agrego un discurso nuevo para defender mi opinión", "Doy por terminada la reunión sin repasar lo hablado", "La síntesis deja claro lo avanzado y lo que sigue."),
    sc=[("¿Qué incluye una buena retroalimentación?", "Un logro, una mejora y una sugerencia", "Orienta el próximo paso sin juzgar a la persona."),
        ("En Lengua y Literatura: ¿qué es la síntesis de un panel?", "El resumen final de las ideas conversadas", "Ordena las coincidencias y los asuntos que quedan pendientes."),
        ("¿Qué es la metacognición?", "Pensar sobre la propia forma de aprender", "Permite decidir qué mantener y qué cambiar.")],
    op=("Autoevalúa una participación tuya (de este módulo, escrita o hablada) con tres criterios y define un paso siguiente. Si no participaste en voz alta, usa tu apertura escrita.",
        "Postura clara: logrado, la dije en una oración. Apoyo: logrado en parte, faltó el origen de un dato. Tiempo: por practicar. Paso: ensayar con reloj y anotar la fuente en la tarjeta.",
        ["tres criterios con ejemplo", "un paso concreto", "tono respetuoso consigo y con otros"],
        ["autoevaluación escrita"],
        ["usar solo «bien» o «mal»", "proponer una meta vaga"],
        "Pregunta: «¿Qué ejemplo muestra ese nivel de logro?»."),
    reinforce="Escribe una retroalimentación de tres partes para el moderador del ensayo.",
    extend="Elabora tu pauta personal para participar en reuniones fuera de la escuela.",
)

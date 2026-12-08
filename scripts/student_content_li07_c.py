"""Cuaderno del estudiante, 7.º básico, Lengua Indígena. OF C: expresión oral según la situación comunicativa."""
from __future__ import annotations

import itertools

from li_common import L, M, T, W, cita, ex

OA = "LI07 OF C"
MAT = "Lápiz, hojas y tu voz. Las situaciones (inventadas) están escritas en este cuaderno."


_LETRAS = itertools.cycle("ACBCBABACCAB")


def mc(q, ok, x, y, why):
    letra = next(_LETRAS)
    opciones = [x, y]
    opciones.insert("ABC".index(letra), ok)
    texto = " ".join(f"{k}) {o}" if o.endswith("?") else f"{k}) {o.rstrip('.')}." for k, o in zip("ABC", opciones))
    return ex(f"{q} {texto}", letra, why)


S1 = ("Situación (inventada): Dana debe avisar por los parlantes de la escuela Mirador que la feria de libros cambia del patio al gimnasio el jueves a las 10:00. "
      "Público: estudiantes de 1.º a 8.º y apoderados. Fuente del aviso: la bibliotecaria Olga.")
S2 = ("Situación (inventada): Benja cuenta a su grupo de amigos que la feria de libros se cambió; están comiendo en el recreo.")
AU = ("Audio transcrito (inventado) de Olga: «Eh… buenas, a ver, les quería contar que, bueno, la feria, la del jueves, ya no es en el patio, porque parece que va a llover, "
      "así que, eso, en el gimnasio, a las diez.»")

L(
    OA, 1, materials=MAT,
    use="Aprenderé a analizar la situación antes de hablar: quién habla, a quién, dónde, para qué y con qué fuente. Sirve para elegir cómo decirlo.",
    prior=["Distingo registro formal e informal.", "Sé atribuir un dato a una fuente."],
    explain=[
        "Hablar bien no es hablar siempre igual. Es ajustar lo que dices a la situación comunicativa: las personas que escuchan, su edad y conocimiento, el lugar, el canal (en vivo, parlante, audio) y el propósito (informar, invitar, convencer, contar).",
        "Cuando el mensaje habla de un pueblo, territorio o comunidad, la situación incluye además de dónde viene la información y quién autorizó contarla. No es lo mismo hablar por una comunidad que informar lo que alguien de ella dijo.",
        "Antes de abrir la boca, respóndete cinco preguntas: quién, a quién, dónde, para qué y según quién. El objetivo oficial pide expresarse oralmente; en este cuaderno lo practicas en castellano. La expresión en una lengua originaria necesita hablantes que te escuchen y orienten.",
    ],
    vocab=[("situación comunicativa", "conjunto de quién, a quién, dónde, cuándo y para qué se habla"), ("audiencia", "personas que escuchan"), ("canal", "medio por el que llega la voz"), ("propósito", "lo que se busca lograr")],
    worked=[
        W("Analizar la situación", S1, ["Habla Dana; escuchan estudiantes y apoderados.", "Canal: parlantes; propósito: avisar el cambio; fuente: Olga."], "Es un aviso informativo, formal y breve, para un público amplio."),
        W("Decidir qué incluir", S1 + " ¿Qué datos no pueden faltar?", ["Pregunta qué necesita saber quien escucha para llegar.", "Evento, día, hora y lugar nuevo."], "Feria de libros, jueves, 10:00, gimnasio."),
    ],
    mistakes=[
        M("Hablar al parlante como si fuera a un amigo.", "No se piensa en el público amplio.", "Usa saludo general y datos claros."),
        M("Omitir la fuente de un cambio.", "Se cree que basta con decirlo.", "Agrega «informa la bibliotecaria»."),
    ],
    R=[
        ex(S1 + " ¿Quién entrega la información a Dana?", "La bibliotecaria Olga", "Es la fuente del aviso."),
        ex(S1 + " ¿Cuál es el canal?", "Los parlantes de la escuela", "Así llega la voz al público."),
        ex(S2 + " ¿Quiénes son la audiencia?", "Sus amigos", "Son quienes escuchan a Benja."),
    ],
    C=[
        mc("¿Qué cambia más entre las situaciones de Dana y Benja?", "La audiencia y el canal", "El tema del mensaje", "El día de la feria", "El tema es el mismo, pero escuchan otras personas por otro medio."),
        mc("¿Cuál es el propósito de Dana?", "Informar un cambio de lugar", "Convencer de comprar libros caros", "Contar un chiste", "El aviso busca que la gente llegue al lugar correcto."),
        mc("¿Por qué importa pensar en los niños de 1.º?", "Porque conviene usar palabras que puedan entender", "Porque no deben escuchar avisos", "Porque ellos solamente entienden si el aviso se grita varias veces", "La audiencia incluye distintas edades."),
    ],
    A=[
        mc("Situación (inventada): Sara lee en la reunión una carta que invita a abuelas, abuelos y vecinos a una muestra del curso. ¿Qué opción da audiencia y propósito?", "Abuelos y vecinos; invitar", "Sara y su curso; informar notas", "Vecinos; pedir silencio", "Audiencia es quien escucha y propósito, lo que se busca."),
        mc(S1 + " ¿Cuál es la mejor primera frase del aviso?", "Atención, comunidad escolar: informa la biblioteca", "Oye, ¿cachaste lo que pasó con la feria?", "Como todos saben, no hace falta explicar nada", "Llama a un público amplio y nombra la fuente."),
        mc("Situación (inventada): explicas a un compañero nuevo, de tu edad, dónde queda el gimnasio. ¿Qué forma conviene?", "Cercana y clara, con referencias del camino", "Solemne, como un discurso ante autoridades", "Muy rápida y usando apodos de lugares que no conoce", "Se ajusta a un par que necesita orientarse."),
    ],
    Z=[
        mc("Un mismo aviso se da por parlante y cara a cara. ¿Cuál necesita más repetir los datos clave y por qué?", "El del parlante, porque quien oye no puede preguntar", "El cara a cara, porque la persona ve tus gestos", "El cara a cara, porque siempre hay más ruido", "El canal condiciona la forma del mensaje."),
        ex("Verdadero o falso: «Decir “yo sé que así lo hacen” sobre una comunidad que no es la mía es suficiente fuente».", "Falso", "Sería hablar por otros sin fuente ni permiso."),
    ],
    D=[
        ex("Aviso (inventado): «El conserje dice a quienes están en el patio: no corran, el piso está mojado, lo acabo de ver». Une 1) el conserje; 2) quienes están en el patio; 3) que no corran; 4) que él lo vio, con: a) para qué; b) según quién; c) quién; d) a quién.", "1-c; 2-d; 3-a; 4-b", "Son preguntas previas que describen la situación."),
        mc("Hablarás ante un grupo que no conoces. ¿Qué conjunto de preguntas previas permite ajustar el mensaje?", "Quiénes son, qué saben del tema y cuánto tiempo hay", "De qué color es la sala, qué día es y quién la pintó", "Si me van a aplaudir, si soy mejor que otros y cuánto", "Apuntan a la audiencia y a las condiciones."),
    ],
    context=[
        mc("Debes avisar el cambio de la feria a un apoderado sordo (caso inventado). ¿Qué ajuste es adecuado?", "Preguntarle qué medio prefiere y entregarlo así", "Repetirle el aviso hablando mucho más fuerte", "Pedir a un niño que se lo cuente cuando pueda", "La situación incluye cómo puede recibirlo la persona."),
    ],
    selfcheck=[
        mc("¿Qué lista contiene las cinco preguntas previas?", "quién, a quién, dónde, para qué y según quién", "quién, cuánto pesa, dónde, de qué color y cuál", "qué nota, qué premio, quién gana, cuándo y cuánto", "Describen la situación comunicativa."),
        ex("Verdadero o falso: «La forma de decir un aviso puede cambiar según el público, sin cambiar los datos».", "Verdadero", "Se ajusta la forma y se conserva la información."),
        mc("Al hablar de lo que ocurre en una comunidad ajena conviene:", "informar lo que dijo una fuente, nombrándola", "hablar como si fueras parte de ella", "completar lo que falte con suposiciones", "La voz de otros no se reemplaza."),
    ],
    task=T("Analiza con las cinco preguntas una de estas situaciones: (1) presentar el huerto a visitantes; (2) pedir a un grupo que baje la música. Luego anota dos decisiones sobre cómo hablarás.",
           "(2) Yo, a un grupo de 8.º, en el patio, para pedir silencio, según el horario de pruebas. Decisiones: saludar y explicar el motivo.",
           ["responde las cinco preguntas", "decisiones coherentes", "atribuye si corresponde"], ["ficha y decisiones"], ["ignorar la audiencia"], "Preguntar cómo cambiaría con otro público."),
    reinforce="Responde las cinco preguntas para la situación de Benja.",
    extend="Compara tu análisis con el de un compañero y revisen en qué difieren.",
)

L(
    OA, 2, materials=MAT,
    use="Aprenderé a escuchar un mensaje oral para mejorarlo, reconociendo muletillas, orden y datos faltantes. Sirve para expresarme mejor sin despreciar la forma de hablar de nadie.",
    prior=["Sé analizar la situación comunicativa.", "Sé identificar datos clave."],
    explain=[
        "Escuchar antes de hablar mejor incluye atender al orden de las ideas, las repeticiones, las muletillas, las pausas y la información que falta. El diccionario registra " + cita(7, "rapa-nui", "Haka roŋo") + "; citamos la fila tal cual.",
        "Una muletilla o una pausa no son un defecto de la persona. En una charla cotidiana son normales y ayudan a pensar. En un aviso formal conviene reducirlas para que el mensaje sea claro. El criterio es la situación, no el juicio sobre el hablante.",
        "Tampoco se corrige el acento ni la forma de hablar castellano de quienes crecieron con otra lengua o en otro territorio. Distintas maneras de hablar son parte de la diversidad. Cuando escuches, declara tu límite: qué oíste bien y qué no alcanzaste a entender.",
    ],
    vocab=[("muletilla", "palabra que se repite sin aportar información"), ("pausa", "silencio breve al hablar"), ("claridad", "facilidad para entender el mensaje"), ("acento", "manera propia de pronunciar de un lugar o persona")],
    worked=[
        W("Detectar muletillas", AU, ["Mira palabras que no añaden datos.", "«Eh», «a ver», «bueno», «eso»."], "Se repiten expresiones que pueden quitarse en el aviso formal."),
        W("Rescatar lo esencial", AU + " Escribe los datos.", ["Evento: feria del jueves.", "Cambio: al gimnasio, a las diez, por posible lluvia."], "La feria del jueves pasa al gimnasio a las 10:00 por posible lluvia."),
    ],
    mistakes=[
        M("Burlarse del acento de alguien al escucharlo.", "Se cree que hay una sola forma correcta de pronunciar.", "Evalúa la claridad del mensaje, no a la persona."),
        M("Agregar que lloverá con seguridad.", "Se convierte «parece que» en certeza.", "Conserva la duda de la fuente."),
    ],
    R=[
        ex(AU + " ¿Dónde será la feria?", "En el gimnasio", "Es el nuevo lugar."),
        ex(AU + " ¿A qué hora?", "A las diez", "Aparece al final."),
        ex(AU + " Escribe las dos primeras muletillas que aparecen.", "«Eh» y «a ver»", "Abren el audio sin aportar información."),
    ],
    C=[
        mc(AU + " ¿Cuál es la razón dada para el cambio?", "Que parece que va a llover", "Que el patio está en obras", "Que no hay libros", "La fuente da esa razón como posibilidad."),
        mc("¿Cuándo importa más reducir muletillas?", "En un aviso formal a mucha gente", "Al conversar con un amigo", "Al pensar en voz alta solo", "Allí la claridad es prioritaria."),
        mc("¿Cuál es una retroalimentación respetuosa?", "El lugar quedó al final; si lo dices antes, se entiende rápido", "Se nota que no sabes dar avisos; deberías pedirle a otra persona que lo haga", "Mejor que no hables", "Apunta al mensaje y propone una mejora."),
    ],
    A=[
        mc("¿Cuál versión quita las muletillas y conserva el dato de: «O sea, este, como que mañana, ¿ya?, hay ensayo»?", "Mañana hay ensayo", "O sea, mañana, ya", "Hoy hay ensayo general", "Queda solo la información, sin cambiar el día."),
        mc("Audio (inventado): «Trae el cuaderno y… lo otro, el martes a la sala 3». ¿Qué dato falta?", "Qué es «lo otro»", "El día en que hay que llevarlo", "La sala a la que hay que ir", "La audiencia no puede saber qué traer."),
        mc("Audio (inventado): «A las cinco, en la sede, la reunión del huerto». ¿Qué reordenamiento dice primero el tema y mantiene los datos?", "La reunión del huerto es a las cinco en la sede", "A las cinco es la reunión del huerto en la sede", "La reunión del huerto es en la sala a las cinco", "Parte por el tema sin alterar hora ni lugar."),
    ],
    Z=[
        ex("Verdadero o falso: «Toda pausa larga en una exposición es un error».", "Falso", "Puede servir para pensar o destacar una idea."),
        mc("Oíste un aviso con ruido y no captaste la hora. ¿Qué haces?", "Digo que no la oí y la confirmo antes de repetirlo", "Digo la hora habitual, que seguramente es correcta", "Repito el aviso sin hora y sin avisar que falta", "Adivinar podría difundir un dato falso."),
    ],
    D=[
        mc(AU + " ¿Cuál versión formal conserva los datos y la duda sobre la lluvia?", "La feria del jueves será en el gimnasio a las 10:00, porque podría llover", "La feria del jueves será en el gimnasio a las 10:00, porque va a llover", "La feria del jueves quizá sea en el gimnasio a las 10:00, porque llovió", "«Podría» mantiene la incertidumbre sin dudar del cambio."),
        ex("Clasifica como pregunta sobre el MENSAJE o sobre la PERSONA: 1) ¿faltan datos?; 2) ¿habla raro?; 3) ¿el orden ayuda?; 4) ¿es poco inteligente?", "1 y 3 mensaje; 2 y 4 persona", "Una pauta de claridad evalúa el mensaje."),
    ],
    context=[
        mc("Una compañera con un acento distinto al tuyo ensaya un aviso y te pide opinión. ¿Qué comentario corresponde?", "Di la hora antes: así se recuerda mejor", "Trata de hablar como yo para que se entienda", "Tu forma de pronunciar suena rara en los avisos", "Comenta el orden del mensaje y no su acento."),
    ],
    selfcheck=[
        ex("Verdadero o falso: «Al escuchar conviene marcar lo que no se alcanzó a oír».", "Verdadero", "Se declara el límite de la escucha."),
        mc("Un comentario respetuoso se dirige:", "al mensaje y a cómo mejorarlo", "a la manera de ser de la persona", "al lugar donde creció", "Así ayuda sin ofender."),
        mc("Las muletillas en una charla cotidiana:", "son normales y ayudan a pensar", "prueban que no se sabe del tema", "deben corregirse en el momento", "El criterio depende de la situación."),
    ],
    task=T("Reescribe el audio de Olga como aviso de parlante y léelo en voz alta dos veces. Anota qué cambiaste.",
           "Atención: por posible lluvia, la feria de libros del jueves se traslada al gimnasio, a las 10:00. Cambios: quité muletillas y puse la razón primero.",
           ["conserva datos y duda", "ordena", "explica los cambios"], ["texto y lectura"], ["transformar la posibilidad en certeza"], "Comparar el aviso con el audio dato por dato."),
    reinforce="Marca con una línea las muletillas del audio.",
    extend="Escucha tu propia explicación de un juego y anota una mejora.",
)

L(
    OA, 3, materials=MAT,
    use="Aprenderé a relacionar volumen, ritmo, vocabulario y gestos con el público y el propósito. Sirve para adaptar la voz sin perder la identidad.",
    prior=["Sé reducir muletillas cuando conviene.", "Sé analizar la audiencia."],
    explain=[
        "La voz comunica además de las palabras. Volumen, velocidad, pausas, entonación, mirada y gestos se relacionan con el lugar y el público. Un aviso por parlante pide ritmo lento; una conversación permite respuestas rápidas.",
        "El vocabulario también se ajusta. A niños pequeños se les explica una palabra difícil; a un grupo que conoce el tema no hace falta. Adaptarse no es fingir ser otra persona ni abandonar la forma de hablar propia.",
        "Los significados de los gestos y de la mirada varían entre personas y grupos. Antes de decidir que un gesto es respetuoso o descortés en una comunidad, se pregunta. Aquí practicas con situaciones escolares inventadas.",
    ],
    vocab=[("volumen", "intensidad de la voz"), ("ritmo", "velocidad y pausas al hablar"), ("entonación", "subidas y bajadas de la voz"), ("adaptar", "ajustar a la situación")],
    worked=[
        W("Ajustar para 1.º básico", "Debes explicar «traslado de la feria» a niños de 1.º.", ["«Traslado» puede ser difícil.", "Usa palabras corrientes y frases cortas."], "La feria de libros se cambia: ahora es en el gimnasio."),
        W("Elegir volumen y ritmo", "Habrás de hablar en un patio ruidoso sin micrófono.", ["Se necesita llegar a quienes están lejos.", "Ritmo lento y repetir el dato clave."], "Volumen alto sin gritar, pausas y repetición del lugar."),
    ],
    mistakes=[
        M("Hablar rápido para terminar pronto.", "Los nervios aceleran.", "Haz una pausa después de cada dato."),
        M("Creer que adaptarse es esconder el propio acento.", "Se confunde ajuste con imitación.", "Ajusta claridad y vocabulario, conserva tu voz."),
    ],
    R=[
        ex("¿Qué nombre recibe la velocidad y las pausas al hablar?", "Ritmo", "Es uno de los recursos de la voz."),
        ex("¿Qué recurso ajustas si te escuchan desde lejos?", "El volumen", "Permite que llegue la voz."),
        ex("¿Qué haces con una palabra difícil para niños pequeños?", "La cambio o la explico", "Así pueden comprender el mensaje."),
    ],
    C=[
        mc("¿Qué ritmo conviene al dictar un número de teléfono ficticio de una obra?", "Lento y agrupando las cifras", "De corrido y sin pausas, para no aburrir", "Susurrado", "La audiencia debe poder anotarlo."),
        mc("Presentas a un público que conoce el huerto. ¿Qué puedes hacer?", "Omitir explicaciones básicas y centrarte en lo nuevo", "Explicar qué es una planta durante diez minutos", "Usar un idioma que nadie entiende", "Se ajusta a lo que ya saben."),
        mc("¿Cómo saber si un gesto es adecuado en un grupo que no conoces?", "Preguntando a quien pertenece a él", "Suponiendo que es igual que en mi casa", "Copiando una serie de televisión", "Los gestos no significan lo mismo en todas partes."),
    ],
    A=[
        mc("¿Cuál versión de «Se suspende la actividad por condiciones meteorológicas» sirve para niñas y niños de 6 años?", "Hoy no habrá juego porque va a llover", "La actividad se reprograma por el clima adverso", "Hoy habrá juego aunque esté lloviendo mucho", "Usa palabras cercanas sin cambiar el mensaje."),
        mc("¿Dónde ayudan las pausas (/) en «La feria es el jueves a las diez en el gimnasio»?", "La feria es el jueves / a las diez / en el gimnasio", "La feria es / el jueves a las / diez en el / gimnasio", "La / feria es el jueves a las diez en el gimnasio", "Cada pausa separa un dato completo."),
        mc("Situación (inventada): quieres acompañar a un amigo que está triste porque perdió un juego. ¿Qué voz es adecuada?", "Volumen suave y ritmo tranquilo", "Volumen alto y ritmo de arenga", "Susurro muy rápido y sin pausas", "El propósito es acompañar y que se entienda."),
    ],
    Z=[
        mc("La frase «qué buena idea» puede sonar sincera o burlona. ¿Qué recurso explica la diferencia?", "La entonación", "El número de palabras", "La ortografía", "Las palabras no cambian; cambia cómo se dicen."),
        ex("Un compañero habla muy bajo porque se pone nervioso. Verdadero o falso: «Un buen apoyo es exigirle que grite delante de todos».", "Falso", "Sirve más ensayar en grupo pequeño o usar micrófono."),
    ],
    D=[
        ex("Clasifica cada decisión como propia de un aviso por PARLANTE o de una charla con un AMIGO: 1) ritmo lento y dato repetido; 2) respuestas rápidas de ida y vuelta; 3) saludo a toda la comunidad.", "1 y 3 parlante; 2 amigo", "El público y el canal piden recursos distintos."),
        mc("Tiendes a acelerarte al exponer. ¿Qué apoyo te ayuda a controlar el ritmo?", "Marcar en el guion dónde hacer cada pausa", "Escribir el texto completo en letra pequeña", "Memorizarlo para decirlo de una sola vez", "La marca recuerda detenerse entre ideas."),
    ],
    context=[
        mc("Presentarás en una sala con eco. ¿Qué ajuste ayuda a que se entienda?", "Hablar más lento y con pausas entre ideas", "Hablar más rápido para evitar el eco", "Gritar sin hacer ninguna pausa", "El eco hace que las palabras se superpongan."),
    ],
    selfcheck=[
        mc("Ante un público que no conoce una palabra, conviene:", "explicarla o usar otra más conocida", "repetirla varias veces con voz más fuerte", "decirla más rápido", "Así pueden comprender el mensaje."),
        ex("Verdadero o falso: «Las pausas entre datos ayudan a que el público los recuerde».", "Verdadero", "Dan tiempo para procesar cada dato."),
        mc("Adaptar la voz a la situación significa:", "ajustar claridad y recursos sin dejar de ser uno", "ocultar el propio acento para sonar igual que la mayoría", "imitar a otra persona", "Solo cambia el modo según el contexto."),
    ],
    task=T("Prepara una explicación de 40 segundos sobre cómo cuidar los libros, en dos versiones: para 1.º básico y para apoderados. Marca pausas y anota cambios de vocabulario.",
           "1.º: Los libros se toman / con las manos limpias. Apoderados: Pedimos devolverlos / en el plazo y sin rayas.",
           ["vocabulario ajustado", "pausas marcadas", "propósito claro"], ["dos guiones y lectura"], ["usar la misma versión para ambos"], "Escuchar y preguntar qué dato se recordó."),
    reinforce="Di una oración lenta y luego rápida y compara cuál se entiende.",
    extend="Anota qué recurso de voz te cuesta más y cómo lo practicarás.",
)

L(
    OA, 4, materials=MAT,
    use="Aprenderé a construir y decir una presentación breve atribuyendo las ideas ajenas. Sirve para informar con voz propia y fuentes claras.",
    prior=["Sé ajustar voz y vocabulario.", "Sé citar una fuente."],
    explain=[
        "Una presentación oral breve se organiza en tres partes: inicio (tema y por qué importa), desarrollo (dos ideas con apoyo) y cierre (síntesis y agradecimiento). Un guion con palabras clave ayuda más que leer todo.",
        "Cuando una idea no es tuya, se dice en voz alta de quién es: «según la bibliotecaria», «como explicó mi compañero». La atribución oral reemplaza las notas al pie.",
        "Si una persona te autorizó a repetir algo, respeta el límite que puso. Si es un saber propio de un pueblo o de una familia y no hay permiso, no se incluye. El diccionario registra " + cita(7, "quechua", "Uyariy") + "; quien escucha una presentación puede ayudar a mejorarla con preguntas.",
    ],
    vocab=[("guion", "apunte de apoyo con ideas ordenadas"), ("atribución oral", "decir en voz alta de quién es una idea"), ("síntesis", "resumen de lo principal"), ("retroalimentación", "comentario para mejorar")],
    worked=[
        W("Armar un guion", "Tema: la radio escolar de Mirador (inventada).", ["Inicio: qué es y por qué importa.", "Desarrollo: horario y turnos; cierre: invitación."], "Radio Mirador / lunes en el recreo / turnos por curso / ven a participar."),
        W("Atribuir al hablar", "Dato: «La radio nació para dar avisos», dicho por el profesor Raúl (inventado).", ["Identifica quién lo dijo.", "Inserta la fuente antes del dato."], "Según el profesor Raúl, la radio nació para dar avisos."),
    ],
    mistakes=[
        M("Leer el texto completo sin mirar al público.", "Se teme olvidar.", "Usa palabras clave y ensaya."),
        M("Decir «dicen que» para todo.", "Parece una forma de citar.", "Nombra a la persona o admite que no sabes la fuente."),
    ],
    R=[
        ex("¿Cuáles son las tres partes de la presentación?", "Inicio, desarrollo y cierre", "Ordenan lo que se dice."),
        ex("¿Qué es una atribución oral?", "Decir de quién es una idea mientras hablo", "Reconoce la fuente."),
        ex("¿Qué se pone en un guion útil?", "Palabras clave ordenadas", "Apoya sin obligar a leer."),
    ],
    C=[
        mc("¿Cuál inicio es mejor?", "Hoy les contaré cómo funciona la radio y cómo participar", "Bueno, tengo muchas cosas que contar y no sé bien por cuál de ellas empezar", "Gracias y chao", "Presenta el tema y orienta al público."),
        mc("¿Cómo citas bien al hablar?", "La bibliotecaria Olga explicó que la sala se abre a las nueve", "Como todo el mundo sabe en la escuela, la sala siempre abre a las nueve", "Yo descubrí que la sala abre a las nueve", "Nombra la fuente real del dato."),
        mc("Tu fuente pidió no mencionar su apellido. ¿Qué haces?", "Uso solo su nombre", "Lo digo igual para ser preciso", "Invento otro apellido", "Se respeta el límite sin falsear."),
    ],
    A=[
        mc("¿Qué palabras clave sirven de guion para: «La radio transmite los lunes durante el recreo largo»?", "Radio: lunes, recreo largo", "La radio transmite los, durante", "Radio: todos los días, almuerzo", "Conserva lo necesario sin cambiar los datos."),
        ex("Ordena: x) «Gracias»; y) «Hablaré del huerto»; z) «Se riega por turnos y se cosecha en grupo».", "y, z, x", "Sigue inicio, desarrollo y cierre."),
        mc("La coordinadora Pía (inventada) informó que el taller empieza en marzo. ¿Cómo lo dices atribuyendo?", "Según la coordinadora Pía, el taller empieza en marzo", "Se dice por ahí que el taller empieza en marzo", "Yo decidí que el taller empieza en marzo", "La fuente queda dentro de la oración."),
    ],
    Z=[
        mc("¿Por qué no conviene presentar como propia la idea de un compañero?", "Borra su aporte y confunde al público", "Alarga mucho la presentación", "Obliga a usar un guion más extenso", "Atribuir es una forma de honestidad."),
        ex("Verdadero o falso: «En un minuto, cinco ideas se comprenden mejor que dos bien desarrolladas».", "Falso", "El público no alcanza a seguir tantas."),
    ],
    D=[
        mc("¿Qué cierre resume lo dicho sobre una radio escolar e invita?", "La radio informa y reúne cursos: ven el lunes con un tema", "Bueno, eso sería todo lo que tenía, no sé si se entendió", "Además, la radio tiene otra historia que ahora comienzo a contar", "Sintetiza y mueve a participar sin abrir un tema nuevo."),
        mc("Te preguntan: «¿Quién elige los temas de la radio?» y solo sabes lo que dijo la encargada: «los eligen por curso». ¿Qué respondes?", "Según la encargada, los eligen por curso", "Los elige el director, con toda seguridad", "Siempre se eligen así en todas las radios", "Usa el dato disponible y su fuente."),
    ],
    context=[
        mc("En tu presentación te preguntan algo que no sabes. ¿Qué dices?", "No lo sé; lo consultaré con la fuente", "Contesto lo que suena más probable", "Cambio de tema sin responder nada", "Reconocer el límite es mejor que inventar."),
    ],
    selfcheck=[
        ex("Verdadero o falso: «Un buen guion obliga a leer el texto completo sin mirar al público».", "Falso", "Las palabras clave apoyan y dejan mirar al público."),
        mc("La atribución oral se hace:", "nombrando la fuente mientras se habla", "con una nota al pie que nadie oye", "diciendo «dicen que» siempre", "El público necesita oír de quién es la idea."),
        mc("Un saber que alguien compartió sin autorizar que se difunda:", "se deja fuera de la presentación", "se incluye sin nombrar a la persona", "se incluye al final, en voz baja", "Quitar el nombre no equivale a tener permiso."),
    ],
    task=T("Prepara y di una presentación de un minuto sobre una de estas actividades inventadas: huerto, radio o biblioteca. Incluye una fuente inventada rotulada y pide a alguien que te diga una cosa lograda y una por mejorar.",
           "Hoy hablo de la biblioteca. Según la encargada Olga (inventada), abre a las nueve. Presta libros y organiza lectura. Los invito. Gracias.",
           ["tres partes", "fuente atribuida", "voz adaptada"], ["guion y ensayo"], ["leer sin mirar"], "Dar un comentario concreto sobre claridad y otro sobre fuentes."),
    reinforce="Ensaya solo el inicio.",
    extend="Repite la presentación para otro público y anota los cambios.",
)

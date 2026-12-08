"""Cuaderno del estudiante, 7.º básico, Lengua Indígena. OF B: prácticas discursivas formales e informales.

Las normas, comunidades y personas de los ejemplos son inventadas: no describen a ningún pueblo real.
"""
from __future__ import annotations

import itertools

from li_common import L, M, T, W, cita, ex

OA = "LI07 OF B"
MAT = "Lápiz y hojas. Las fichas, diálogos y normas (inventados) están escritos en este cuaderno."


_LETRAS = itertools.cycle("CABBCAACBCAB")


def mc(q, ok, x, y, why):
    letra = next(_LETRAS)
    opciones = [x, y]
    opciones.insert("ABC".index(letra), ok)
    texto = " ".join(f"{k}) {o}" if o.endswith("?") else f"{k}) {o.rstrip('.')}." for k, o in zip("ABC", opciones))
    return ex(f"{q} {texto}", letra, why)


FA = ("Ficha (inventada). Junta de vecinos de Loma Clara (no representa a ningún pueblo real). Norma acordada: en reuniones se pide la palabra levantando la mano "
      "y se saluda primero a quien preside; en la feria se conversa sin turnos fijos. Fuente: acta leída por Sofía Rojas. Límite: solo vale para esta junta.")
D1 = ("Diálogo (inventado) A: «Buenas tardes, señora presidenta. Quisiera pedir la palabra para informar sobre la sede.» "
      "Diálogo B: «¡Oye, Pato! ¿Cachaste que arreglaron la sede?»")
G1 = ("Guion (inventado), reunión de Loma Clara: Presidenta: «Abrimos la reunión.» Mauro: «Disculpe, ¿me da la palabra?» Presidenta: «Adelante.» "
      "Mauro: «Propongo turnos para la sede.» Nora (interrumpe): «¡No, eso nunca resulta!» Presidenta: «Nora, después de Mauro le toca a usted.»")

L(
    OA, 1, materials=MAT,
    use="Aprenderé a situar una práctica de habla: dónde ocurre, quiénes participan y de quién es la norma que la regula. Sirve para no aplicar las reglas de un lugar a todos los pueblos.",
    prior=["Sé que hablo distinto con un amigo y con una autoridad.", "Sé leer una ficha con fuente y límite."],
    explain=[
        "Una práctica discursiva es una forma de usar la palabra en una situación: saludar, pedir permiso, informar, conversar, discutir. Cada práctica tiene participantes, lugar, propósito y expectativas sobre quién habla y cuándo.",
        "Lo formal y lo informal no son «correcto» e «incorrecto». Son registros que responden a situaciones distintas. Una misma persona usa ambos en un día. Qué formas usa cada lengua originaria según la situación no se enseña aquí: se aprende con sus hablantes.",
        "Las normas sociales de una comunidad concreta las explica esa comunidad. Por eso, antes de describir una, se anota de quién es, quién la informó y hasta dónde vale. Las normas de los ejemplos son inventadas y solo sirven para practicar. Como dato citado, " + cita(7, "mapuzugun", "Gütxam") + ".",
    ],
    vocab=[("práctica discursiva", "forma de usar la palabra en una situación"), ("registro formal", "habla cuidada para situaciones protocolares o con distancia"), ("registro informal", "habla relajada entre personas cercanas"), ("norma social", "acuerdo sobre cómo actuar en un grupo")],
    worked=[
        W("Situar la norma", FA + " ¿Dónde se pide la palabra levantando la mano?", ["Busca la norma y su lugar.", "La ficha la asigna a las reuniones, no a la feria."], "En las reuniones de la junta de Loma Clara."),
        W("Declarar el alcance", FA + " ¿Se puede escribir «los pueblos piden la palabra con la mano»?", ["La fuente habla de una junta inventada.", "El límite dice que solo vale para ella."], "No: la norma es solo de esa junta."),
    ],
    mistakes=[
        M("Creer que informal es hablar mal.", "Se asocia formalidad con corrección.", "Evalúa si el registro sirve a la situación."),
        M("Generalizar una norma de un grupo.", "Se olvida la fuente.", "Escribe «en este grupo, según esta fuente»."),
    ],
    R=[
        ex(FA + " ¿A quién se saluda primero en la reunión?", "A quien preside", "La norma lo indica expresamente."),
        ex(FA + " ¿Quién leyó el acta?", "Sofía Rojas", "Aparece como fuente de la ficha."),
        ex(FA + " ¿Cómo se conversa en la feria?", "Sin turnos fijos", "Es la norma para ese lugar."),
    ],
    C=[
        mc("¿Cuál situación pide más formalidad?", "Exponer ante una asamblea de apoderados", "Comentar un partido con un primo", "Bromear en el recreo", "La asamblea tiene público amplio y reglas de turno."),
        mc("¿Qué datos sitúan una práctica de habla?", "Lugar, participantes, propósito y fuente de la norma", "El volumen de voz, la duración y la cantidad de palabras usadas", "Solo el volumen de voz", "Con ellos se sabe qué se espera y quién lo dice."),
        mc("¿Quién puede explicar las normas de habla de una comunidad?", "Personas de esa comunidad con saber para hacerlo", "Cualquier persona que haya visto un documental sobre el tema", "Un compañero que lo supone", "El saber sobre normas está en quienes las viven."),
    ],
    A=[
        mc(D1 + " ¿Qué opción identifica el diálogo formal con su pista?", "El A, porque trata por el cargo y pide la palabra", "El B, porque nombra a la persona y a la sede", "El A, porque usa menos palabras que el B", "El tratamiento y la petición cortés marcan la formalidad."),
        ex(D1 + " Clasifica como marca FORMAL o INFORMAL: 1) «señora presidenta»; 2) «¡Oye, Pato!»; 3) «Quisiera pedir la palabra»; 4) «¿Cachaste?».", "1 y 3 formales; 2 y 4 informales", "Cargo y petición cortés frente a apodo y jerga."),
        mc(FA + " Estás tomando apuntes. ¿Cuál registra la norma con lugar, fuente y alcance?", "En la junta de Loma Clara, según el acta, se pide la palabra con la mano", "En todas las juntas de vecinos, según el acta, se pide siempre la palabra levantando la mano", "Según Sofía Rojas, en la feria se pide la palabra con la mano", "Las otras amplían la norma o la cambian de lugar."),
    ],
    Z=[
        ex("Mauro conversa en la feria de Loma Clara sin levantar la mano. " + FA + " Verdadero o falso: «Mauro está incumpliendo la norma».", "Falso", "La norma de la mano es para las reuniones."),
        mc(FA + " ¿Por qué esta ficha no sirve para describir a otro grupo?", "Porque declara que solo vale para esta junta", "Porque las otras agrupaciones no tienen normas", "Porque el acta fue leída en voz alta", "No hay evidencia sobre otros grupos."),
    ],
    D=[
        mc("¿Cuál ficha de norma (inventada) tiene lugar, norma, fuente y alcance?", "Biblioteca Norte: voz baja; informa Ana, encargada; vale solo allí", "En las bibliotecas se habla bajo; es algo que sabe cualquiera", "Biblioteca Norte: voz baja; vale para todas las bibliotecas", "Solo la primera identifica quién informa y hasta dónde llega."),
        mc("Visitarás una organización cuyas normas de saludo desconoces. ¿Qué pregunta evita suponerlas?", "¿Cómo prefieren que salude y hay algo que deba evitar?", "Saludan dando la mano, como en todas partes, ¿cierto?", "¿Les parece bien que no salude para no equivocarme?", "Es abierta y deja que ellos informen su norma."),
    ],
    context=[
        mc("Visitarás la junta inventada para presentar tu proyecto en la reunión. " + FA + " ¿Qué haces si quieres hablar?", "Saludar a quien preside y luego levantar la mano", "Hablar apenas llegues, como se hace en la feria", "Levantar la mano y saludar al final a quien preside", "Aplica la norma del lugar y la situación que visitas."),
    ],
    selfcheck=[
        mc("Un registro es:", "una forma de hablar ajustada a la situación", "la lista de asistentes a la reunión", "la manera única y correcta de hablar", "Cambia con el público y el propósito."),
        ex("Verdadero o falso: «Se puede describir una norma como de un grupo sin saber quién la informó».", "Falso", "Sin fuente sería una suposición."),
        mc("¿Dónde se aprenden los saludos propios de una lengua originaria?", "Con hablantes y educadores tradicionales", "En este cuaderno, con las fichas inventadas", "Imitando videos sin autor", "Aquí solo se trabaja cómo situar la práctica."),
    ],
    task=T("Observa estas dos escenas inventadas y sitúa cada práctica (lugar, participantes, propósito, registro): (1) una niña pide a la directora usar el gimnasio; (2) dos amigos planean una tarde de juegos.",
           "Escena 1: oficina, estudiante y directora, pedir permiso, formal. Escena 2: patio, amigos, planear, informal.",
           ["identifica los cuatro datos", "justifica el registro", "no generaliza normas"], ["tabla de dos escenas"], ["llamar incorrecto al registro informal"], "Pedir una marca del habla que justifique cada registro."),
    reinforce="Di en voz alta una petición formal y la misma de manera informal.",
    extend="Anota tres momentos de un día en que cambias de registro.",
)

L(
    OA, 2, materials=MAT,
    use="Aprenderé a escuchar un intercambio con atención a turnos, tratamientos y tono, diciendo qué no puedo concluir. Sirve para comprender antes de juzgar.",
    prior=["Distingo registro formal e informal.", "Sé separar dato e inferencia."],
    explain=[
        "Escuchar una práctica discursiva es atender no solo a lo que se dice, sino a cómo se organiza: quién abre, cómo se pide la palabra, quién interrumpe, cómo se responde. Son datos que se pueden anotar.",
        "El tono y los silencios dan pistas, pero no certezas. Un silencio puede ser reflexión, desacuerdo o costumbre del grupo. En vez de decidirlo, se anota lo observado y se pregunta. Interpretar los gestos de otra cultura con las reglas propias produce errores.",
        "Los límites de tu escucha se declaran: cuánto escuchaste, si fue en persona o grabado y qué partes no entendiste. Si escuchas un discurso en una lengua que no manejas, no lo traduzcas por intuición: pide ayuda a quien la habla.",
    ],
    vocab=[("turno", "momento en que a alguien le corresponde hablar"), ("tratamiento", "forma de dirigirse a otra persona"), ("tono", "actitud que se percibe en la voz"), ("observación", "lo que se vio u oyó, sin interpretarlo")],
    worked=[
        W("Registrar turnos", G1 + " ¿Quién pide la palabra y quién la da?", ["Mauro pregunta si puede hablar.", "La presidenta responde «Adelante»."], "Mauro la pide y la presidenta la concede."),
        W("Observación frente a juicio", "«Nora estaba furiosa». Reescribe como observación.", ["Vuelve al guion: Nora interrumpe y exclama.", "«Furiosa» es una interpretación."], "Nora interrumpió y dijo con exclamación que eso nunca resulta."),
    ],
    mistakes=[
        M("Interpretar un silencio como acuerdo.", "Se aplica la costumbre propia.", "Anota el silencio y pregunta."),
        M("Traducir por adivinación lo que no entiendes.", "Se quiere completar el apunte.", "Marca «no comprendido» y consulta a un hablante."),
    ],
    R=[
        ex(G1 + " ¿Quién abre la reunión?", "La presidenta", "Es la primera intervención."),
        ex(G1 + " ¿Qué propone Mauro?", "Turnos para la sede", "Lo dice después de recibir la palabra."),
        ex(G1 + " ¿Quién interrumpe?", "Nora", "El guion lo marca entre paréntesis."),
    ],
    C=[
        mc(G1 + " ¿Qué hace la presidenta ante la interrupción?", "Ordena el turno sin negar que Nora pueda hablar", "Expulsa a Nora", "Retira la propuesta de Mauro para evitar que siga la discusión", "Le asigna el turno siguiente."),
        mc("¿Cuál es una observación?", "La persona bajó la voz al responder", "La persona es tímida", "La persona no se siente segura del tema", "Solo describe algo que se puede oír."),
        mc("Escuchaste solo el final de una reunión. ¿Cómo lo declaras?", "Mi registro cubre solo la parte final", "Resumo toda la reunión como si la hubiera oído", "Pido que otros no lean mi apunte", "El límite de la escucha debe quedar visible."),
    ],
    A=[
        mc("Intercambio (inventado): «¿Puedo agregar algo, por favor?» «Claro, don Luis, adelante». ¿Cuál es el tratamiento usado?", "«don Luis»", "«por favor»", "«adelante»", "Tratamiento es la forma de dirigirse a la persona."),
        mc("Intercambio (inventado): «Ya, dale, habla tú nomás». ¿Qué opción da registro y pista correctos?", "Informal, por «dale» y «nomás»", "Formal, porque cede el turno", "Formal, porque no hay gritos", "Las expresiones muestran confianza."),
        mc("En un audio (inventado) hay una pausa de varios segundos antes de una respuesta. ¿Qué apunte no interpreta?", "Hay una pausa antes de responder", "La persona duda de lo que va a decir", "La persona está molesta y calla", "Solo registra lo que se oye."),
    ],
    Z=[
        ex(G1 + " Verdadero o falso: «Este guion permite concluir que Nora tiene mal carácter».", "Falso", "Solo muestra que interrumpió una vez."),
        mc("Alguien no mira a los ojos mientras escucha. ¿Qué afirmación es prudente?", "No basta para saber si atiende: la mirada se usa de distintas maneras", "No está atendiendo, porque quien escucha siempre mira de frente", "Está mostrando respeto, porque bajar la vista significa eso", "Las dos incorrectas asignan un significado único al gesto."),
    ],
    D=[
        ex("Para una pauta de escucha, clasifica como OBSERVABLE o JUICIO: 1) quién abre la reunión; 2) quién es más simpático; 3) cómo se pide la palabra; 4) quién tiene mala intención.", "1 y 3 observables; 2 y 4 juicios", "Una pauta anota acciones que se pueden ver u oír."),
        mc(G1 + " ¿Qué resumen informa las acciones en orden y sin calificar?", "Mauro pidió la palabra y propuso turnos; Nora interrumpió y recibió el turno siguiente", "Mauro propuso con respeto; Nora, molesta, arruinó la idea y fue retada por la presidenta", "Nora rechazó la idea; después Mauro pidió la palabra y la presidenta aprobó los turnos", "No usa adjetivos ni inventa un resultado o cambia el orden."),
    ],
    context=[
        mc("Tomas nota de una reunión grabada y el audio se corta antes del acuerdo. " + G1 + " ¿Qué escribes sobre el resultado?", "No se escucha el acuerdo; hay que consultarlo", "Se rechazaron los turnos, como dijo Nora", "Se aprobaron los turnos propuestos por Mauro", "No se inventa un final que no se oyó."),
    ],
    selfcheck=[
        mc("En un registro de escucha, primero se anota:", "lo que se vio u oyó", "la opinión sobre cada persona", "lo que probablemente sentían", "Las interpretaciones vienen después y marcadas."),
        ex("Verdadero o falso: «Lo que no se entendió se puede traducir por intuición para completar el apunte».", "Falso", "Se marca como no comprendido y se consulta."),
        mc("Interrumpir una intervención:", "puede valorarse distinto según las normas del lugar", "es aceptable en cualquier situación", "significa una falta de respeto igual de grave en todos los grupos", "Cada grupo regula sus turnos."),
    ],
    task=T("Con el guion de Loma Clara haz un registro de turnos en tabla (quién, qué hace, cómo lo hace) y escribe una cosa que no puedas concluir.",
           "Mauro, pide palabra, con disculpa; Nora, interrumpe, con exclamación. No puedo concluir si la propuesta se aprobó.",
           ["registra en orden", "usa descripciones", "declara un límite"], ["tabla y límite"], ["juzgar intenciones"], "Convertir cada juicio en una descripción comprobable."),
    reinforce="Subraya los verbos que muestran acciones de habla en el guion.",
    extend="Observa una conversación televisiva ficticia que tú mismo escribas de seis líneas y marca sus turnos.",
)

L(
    OA, 3, materials=MAT,
    use="Aprenderé a relacionar la forma de hablar con las relaciones entre las personas y el propósito. Sirve para entender por qué una norma de habla importa a un grupo.",
    prior=["Sé registrar turnos y tratamientos.", "Sé situar una norma."],
    explain=[
        "La forma de dirigirse a alguien expresa una relación: confianza, respeto, distancia, cargo, edad o urgencia. Cambiar el registro cambia cómo se entiende el mensaje, incluso si la información es la misma.",
        "Las normas de habla cumplen funciones: ordenar los turnos, mostrar reconocimiento, cuidar a quien es nuevo, permitir el desacuerdo sin romper el grupo. Para saber qué función tiene una norma en una comunidad real, hay que preguntarle a ella.",
        "No hay que suponer que las comunidades indígenas hablan siempre de manera solemne ni que solo lo hacen en el campo. Conversan en casas, oficinas, buses y chats. También difieren entre sí. El diccionario registra " + cita(7, "quechua", "Rimanakuy") + "; la fila no dice cómo ni cuándo se usa.",
    ],
    vocab=[("propósito", "para qué se habla"), ("relación social", "vínculo entre quienes hablan"), ("función de una norma", "lo que la norma ayuda a lograr"), ("estereotipo", "idea simplificada atribuida a todo un grupo")],
    worked=[
        W("Misma información, distinta relación", D1 + " ¿Qué cambia?", ["Ambos hablan de la sede.", "El primero trata por cargo; el segundo por apodo."], "La información es parecida; la relación expresada es distinta."),
        W("Función de una norma", FA + " ¿Para qué puede servir levantar la mano?", ["La norma regula quién habla.", "Con turnos, evita que se hable a la vez."], "Ayuda a ordenar la participación; es una interpretación que se puede confirmar con la junta."),
    ],
    mistakes=[
        M("Pensar que el habla respetuosa es siempre larga.", "Se confunde cortesía con extensión.", "Mira el tratamiento y el ajuste a la situación."),
        M("Imaginar que todo pueblo indígena habla ceremonialmente.", "Es un estereotipo.", "Considera conversaciones cotidianas y diversas."),
    ],
    R=[
        ex("¿Qué expresa el tratamiento «señora presidenta»?", "Reconocimiento de un cargo", "Nombra el rol en la reunión."),
        ex("¿Qué expresa un apodo entre amigos?", "Confianza", "Se usa entre personas cercanas."),
        ex("¿Cómo se llama una idea simplificada sobre todo un grupo?", "Estereotipo", "Ignora la diversidad."),
    ],
    C=[
        mc("Un alumno saluda a una autoridad invitada con «¡Qué onda, compa!». ¿Qué problema aparece?", "El registro no coincide con la relación y la situación", "Las palabras son demasiado cortas", "La autoridad visitante no entiende las expresiones que usan los jóvenes", "El tratamiento informal supone una confianza que no existe."),
        mc("¿Cuál es una función posible de pedir la palabra?", "Ordenar la participación", "Impedir que otros opinen siempre", "Hacer más larga la reunión sin fin", "Los turnos permiten que cada voz se escuche."),
        mc("¿Qué afirmación evita el estereotipo?", "En esta junta se acordó cierta norma; otras pueden tener otras", "Las comunidades siempre hablan igual", "Las normas de habla que importan son las que se siguen fuera de la ciudad", "Reconoce la diversidad y limita la afirmación."),
    ],
    A=[
        mc("¿Cuál versión sirve para pedir por carta una sala a la dirección?", "Estimada directora: ¿podría facilitarnos la sala?", "Señora directora, necesitamos que nos pase la sala hoy mismo", "¡Hola! ¿Nos pasas la sala, porfa?", "Usa tratamiento formal y pide sin ordenar."),
        mc("Tienes que avisar a un amigo cercano que llegarás tarde. ¿Qué mensaje ajusta el registro?", "¡Hola! Voy a llegar un poco tarde", "Estimado señor: le informo mi atraso", "Comunico a usted que me retrasaré", "Es cercano y conserva la información."),
        mc("Norma (inventada): «En el taller, quien llega nuevo se presenta primero». ¿Qué frase propone una función sin darla por segura?", "Quizá sirve para que el grupo lo conozca; habría que confirmarlo", "Sirve para poner a prueba a quien llega, como es evidente", "No tiene ninguna función: es solo una costumbre sin sentido", "Una función se plantea como hipótesis."),
    ],
    Z=[
        mc("Dos personas dicen las mismas palabras, una en voz tranquila y otra gritando. ¿Por qué puede cambiar la relación percibida?", "Porque volumen y tono también comunican actitud", "Porque las palabras cambian de significado en el diccionario", "Porque quien grita siempre tiene un cargo más alto", "La forma de decir completa el mensaje."),
        ex("Verdadero o falso: «Como en la reunión de Loma Clara se levanta la mano y en la feria no, la gente es más respetuosa en la reunión».", "Falso", "Son situaciones con normas distintas; la norma no mide respeto."),
    ],
    D=[
        mc("¿En cuál situación el cambio de registro se explica por la llegada de una nueva persona?", "Dos amigos bromean y, al llegar la directora, pasan al trato formal", "Dos amigos bromean y, al sonar el timbre, siguen bromeando igual", "Una directora lee un informe y luego lee otro con el mismo trato", "El nuevo participante modifica la relación y el habla."),
        ex("Une cada norma (inventada) de una radio escolar con su función: normas 1) presentarse antes de hablar; 2) hablar de a uno; 3) saludar al invitado. Funciones a) que no se crucen las voces; b) mostrar reconocimiento; c) que se sepa quién habla.", "1-c; 2-a; 3-b", "Cada norma ayuda a lograr algo distinto."),
    ],
    context=[
        mc("En un chat, alguien escribe a un adulto invitado: «MANDE LA FOTO YA». ¿Qué reescritura mejora la relación sin cambiar el pedido?", "Buenas tardes, ¿podría enviarnos la foto, por favor?", "Foto, porfa, que estamos esperando hace rato.", "Buenas tardes, gracias por visitar nuestro chat.", "Es cortés y mantiene la petición de la foto."),
    ],
    selfcheck=[
        ex("Verdadero o falso: «La forma de saludar puede mostrar confianza, distancia o reconocimiento de un cargo».", "Verdadero", "El tratamiento expresa la relación."),
        mc("¿Cuál es una función posible de una norma de habla?", "ordenar los turnos", "adornar sin ningún efecto", "demostrar quién vale más", "Las normas ayudan a lograr algo."),
        mc("¿Qué afirmación sobre la manera de hablar de un pueblo es prudente?", "Hay variación según personas y situaciones", "Todas las personas de un pueblo hablan de modo solemne", "Solo en el campo se conversa", "Dentro de cada pueblo hay diversidad."),
    ],
    task=T("Toma el mensaje «necesitamos un parlante para la actividad» y dilo de dos modos: a un encargado de bodega y a un amigo. Explica la relación que expresa cada uno.",
           "A la encargada: «Buenos días, ¿podría prestarnos un parlante?» (distancia respetuosa). A un amigo: «¿Me prestas tu parlante?» (confianza).",
           ["ajusta cada versión", "explica la relación", "conserva la información"], ["dos mensajes comentados"], ["cambiar el contenido del pedido"], "Preguntar qué palabra delata la relación."),
    reinforce="Une cada tratamiento con una persona: apodo, amigo; «señora», autoridad.",
    extend="Pregunta a un adulto qué saludo usaba con sus profesores, si desea contarlo.",
)

L(
    OA, 4, materials=MAT,
    use="Aprenderé a preparar una intervención formal o informal atribuyendo de dónde sale la norma que sigo. Sirve para participar con respeto sin imitar formas que no conozco.",
    prior=["Sé reconocer registros.", "Sé explicar la función de una norma."],
    explain=[
        "Una intervención formal suele tener cuatro momentos: saludo, presentación del propósito, desarrollo breve y cierre con agradecimiento. Una informal es más flexible, pero también cuida a la otra persona.",
        "Atribuir la norma es decir de dónde sacaste lo que haces: «como acordamos en el curso», «como nos pidió la encargada». Así queda claro que no es una regla universal.",
        "El objetivo oficial habla de reproducir prácticas discursivas de un pueblo. Los discursos propios de un pueblo, sobre todo los ceremoniales, no se aprenden ni se imitan desde este cuaderno. Aquí practicas la habilidad en castellano; las formas en lengua originaria se aprenden con la educadora o el educador tradicional.",
    ],
    vocab=[("intervención", "turno en que alguien dice algo con propósito"), ("apertura", "saludo y presentación inicial"), ("cierre", "agradecimiento y despedida"), ("imitar", "copiar la forma sin tener el saber ni el permiso")],
    worked=[
        W("Armar la intervención", "Debes pedir una sala para el taller de radio (caso inventado).", ["Saluda y preséntate.", "Di el pedido y el motivo; cierra agradeciendo."], "Buenos días, soy Elena, del taller de radio. Pido la sala los viernes para grabar. Muchas gracias."),
        W("Agregar la atribución", FA + " Escribe cómo explicas que levantas la mano.", ["Identifica la norma y su fuente.", "Dilo como acuerdo local."], "Levanto la mano porque así lo acordó esta junta, según el acta."),
    ],
    mistakes=[
        M("Imitar un discurso ceremonial visto en un video.", "Se cree que repetir sonidos es respetar.", "No lo imites; pregunta qué sí puede hacer un visitante."),
        M("Olvidar decir el propósito.", "Se alarga el saludo.", "Declara pronto qué necesitas."),
    ],
    R=[
        ex("¿Qué va al comienzo de una intervención formal?", "El saludo y la presentación", "Abren la comunicación."),
        ex("¿Con qué se suele cerrar?", "Con agradecimiento o despedida", "Indica que terminó el turno."),
        ex("¿Qué significa atribuir una norma?", "Decir de quién o de dónde viene", "Evita presentarla como universal."),
    ],
    C=[
        mc("¿Qué intervención está completa para pedir ayuda a la encargada?", "Buenas tardes, soy Iván; necesito una extensión para la radio; gracias", "Extensión, rápido", "Buenas tardes, soy Iván y quería saludarla y desearle que tenga un muy lindo día", "Incluye saludo, identificación, pedido y cierre."),
        mc("¿Qué respuesta es adecuada si no conoces la forma de saludar de una organización que visitas?", "Preguntar cómo prefieren ser saludados", "Copiar un saludo que encuentres en internet", "No saludar", "Preguntar respeta a quienes reciben."),
        mc("¿Cuál frase atribuye la norma?", "La encargada nos pidió hablar de a uno", "Todo el mundo habla de a uno", "Siempre ha sido así en todas partes", "Señala quién estableció la regla."),
    ],
    A=[
        ex("Ordena la intervención: p) «Gracias por escuchar»; q) «Soy Paz, de 7.º»; r) «Buenos días»; s) «Vengo a invitarlos a la feria».", "r, q, s, p", "Sigue apertura, identificación, propósito y cierre."),
        mc("¿Cuál invitación a un compañero es informal y mantiene el propósito?", "Oye, ¿vamos el viernes a la feria?", "Estimado compañero: le invito a la feria.", "Oye, ¿viste el partido del viernes?", "Es cercana y sigue invitando a la feria."),
        mc("La moderadora (inventada) fijó dos minutos por persona. ¿Qué frase atribuye la regla?", "Hablaré dos minutos porque así lo fijó la moderadora", "Hablaré dos minutos porque es lo que se hace en todo el mundo", "Hablaré dos minutos porque siempre ha sido de esa manera", "Dice de quién viene la regla seguida."),
    ],
    Z=[
        mc("Alguien memoriza sonidos de un discurso en una lengua que no entiende. ¿Por qué eso no es participar en la práctica?", "Faltan el sentido, la situación y la autorización", "Faltan solo más horas de ensayo frente al espejo", "El discurso debería ser más corto para recordarlo", "Repetir sonidos no entrega el saber ni el permiso."),
        ex("Verdadero o falso: «Una petición de un lápiz es más adecuada cuanto más larga y solemne sea».", "Falso", "La forma se ajusta al propósito; formalidad no es extensión."),
    ],
    D=[
        mc("Debes agradecer a una vecina (inventada), doña Celia, el préstamo de herramientas. ¿Qué intervención está completa y en orden?", "Buenas tardes, señora Celia. Soy Bruno. Gracias por las herramientas. Hasta pronto.", "Señora Celia, hasta pronto. Gracias por las herramientas. Soy Bruno. Buenas tardes.", "Buenas tardes, señora Celia. Soy Bruno, del curso de 7.º. Hasta pronto.", "Tiene saludo, identificación, propósito y cierre."),
        mc("Alguien te corrige: «No me diga “tía”». ¿Qué respuesta acepta la corrección?", "Disculpe, ¿cómo prefiere que la llame?", "Es que yo le digo así a todas, no se enoje.", "Bueno, entonces mejor no le hablo más.", "Reconoce el límite y pregunta la preferencia."),
    ],
    context=[
        mc("La radio escolar entrevistará a una invitada (inventada) que pidió ser tratada de «señora Elsa». ¿Cómo abres?", "Buenos días, señora Elsa, gracias por venir", "Hola, Elsita, cuéntanos algo", "Buenos días, abuelita Elsa, qué bueno que haya venido", "Respeta la preferencia que ella declaró."),
    ],
    selfcheck=[
        ex("Verdadero o falso: «Una intervención formal puede omitir el propósito si el saludo es largo».", "Falso", "El propósito es lo que da sentido al turno."),
        mc("Atribuir una norma consiste en:", "decir de quién o de dónde viene", "repetirla con voz firme", "aplicarla en cualquier lugar", "Evita presentarla como universal."),
        mc("Los discursos propios de un pueblo:", "se aprenden con quienes tienen ese saber", "se aprenden imitando varias veces un video", "se aprenden en este cuaderno", "Aquí se practica la habilidad en castellano."),
    ],
    task=T("Ensaya una de estas situaciones inventadas: (1) pedir a la directora el patio para una muestra; (2) invitar a un amigo a ayudar en ella. Escribe la intervención, di a quién se dirige y qué norma sigues.",
           "(1) Buenos días, directora. Soy Lía de 7.º. Pedimos el patio el viernes para una muestra. Muchas gracias. Norma: pedir con anticipación, como indicó la inspectora.",
           ["registro ajustado", "estructura clara", "norma atribuida"], ["intervención escrita o dicha"], ["usar frases ceremoniales imitadas"], "Escuchar y señalar saludo, propósito y cierre."),
    reinforce="Di solo la apertura de la intervención.",
    extend="Graba, con permiso de quien aparezca, o ensaya ambas versiones y compáralas.",
)

L(
    OA, 5, materials=MAT,
    use="Aprenderé a comparar normas de habla de situaciones distintas sin poner unas sobre otras. Sirve para convivir cuando las costumbres no coinciden.",
    prior=["Sé preparar intervenciones.", "Sé describir sin juzgar."],
    explain=[
        "Dos grupos pueden resolver lo mismo de maneras diferentes: uno pide la palabra con la mano, otro sigue un orden de asiento, otro deja que la conversación fluya. Todas son formas de organizarse.",
        "Contrastar sin jerarquizar es comparar con los mismos criterios: quién habla, cuándo, cómo se muestra respeto, qué pasa si hay desacuerdo. Palabras como «mejor», «atrasado» o «civilizado» no describen: ordenan.",
        "Cuando las normas chocan, se conversa y se acuerda, escuchando a quien podría quedar en desventaja. Comparar también incluye reconocer que la escuela tiene sus propias costumbres, que a veces se toman por naturales sin serlo.",
    ],
    vocab=[("criterio", "aspecto común con que se compara"), ("desencuentro", "choque de expectativas entre personas"), ("acuerdo", "decisión compartida para convivir"), ("jerarquía", "orden de superior a inferior")],
    worked=[
        W("Comparar con un criterio", "Taller Sur (inventado): habla quien tiene un objeto en la mano. Club Río (inventado): se levanta la mano.", ["Criterio: cómo se asigna el turno.", "Describe cada forma sin calificar."], "Ambos regulan el turno: uno con un objeto, otro con un gesto."),
        W("Resolver un desencuentro", "Una persona del Club Río levanta la mano en Taller Sur y nadie responde.", ["No hay mala voluntad: esperan el objeto.", "Se explica la norma local."], "Conviene explicar cómo se pide turno allí y acordar con los visitantes."),
    ],
    mistakes=[
        M("Decir que la norma de la escuela es la normal y las demás raras.", "La costumbre propia parece invisible.", "Describe también la norma escolar como una entre varias."),
        M("Comparar cosas distintas en cada grupo.", "No se fijan criterios.", "Usa las mismas preguntas para todos."),
    ],
    R=[
        ex("Taller Sur (inventado): habla quien sostiene un lápiz grande. ¿Qué indica el turno?", "Tener el lápiz", "Es la regla descrita."),
        ex("¿Qué palabra de esta lista jerarquiza: «distinto», «superior», «diferente»?", "Superior", "Pone una cosa sobre otra."),
        ex("Al comparar dos prácticas de habla, ¿a qué llamamos criterio de comparación?", "Un aspecto que se mira en ambos casos", "Permite comparar con equidad."),
    ],
    C=[
        mc("¿Cuál comparación no jerarquiza?", "Un grupo usa turnos fijos y otro conversación abierta", "El grupo con turnos es más educado", "El grupo de conversación abierta todavía no aprende a ordenarse", "Solo describe diferencias observables."),
        mc("Dos grupos se juntan y tienen normas distintas. ¿Qué conviene?", "Explicar ambas y acordar cómo hablar juntos", "Usar siempre la norma del grupo más numeroso", "Evitar que se hablen", "El acuerdo cuida la participación de todos."),
        mc("¿Qué criterio permite comparar «pedir la palabra»?", "Cómo se indica que alguien quiere hablar", "Cuál de los dos grupos habla de modo más educado", "Quién tiene la ropa más nueva", "Se refiere a la práctica comparada."),
    ],
    A=[
        mc("¿Cuál reescritura de «En el Club Río (inventado) hablan de manera más correcta» describe sin jerarquizar?", "En el Club Río se levanta la mano para hablar", "En el Club Río hablan mejor que en otros grupos", "En el Club Río sí saben conversar con orden", "Cambia el juicio por una acción observable."),
        mc("Casa de Juegos (inventada): se discute de pie. Sala de Lectura (inventada): sentados. ¿Qué criterio permite comparar estos datos?", "La posición del cuerpo al conversar", "El grupo que se comporta mejor", "La cantidad de libros disponibles", "Es un aspecto presente en ambos casos."),
        mc("Taller Sur (inventado) da el turno a quien tiene un lápiz y Club Río a quien levanta la mano. ¿Qué acuerdo integra ambas formas?", "Pedir turno con la mano y hablar al recibir el lápiz", "Usar solo la mano, porque se ve desde más lejos", "Usar solo el lápiz, porque Taller Sur llegó primero", "Mantiene los dos gestos sin borrar ninguno."),
    ],
    Z=[
        ex("Verdadero o falso: «Un acuerdo que decide solo quien manda considera siempre a quienes siguen otras normas».", "Falso", "Sin escuchar a los afectados pueden quedar en desventaja."),
        mc("Un visitante dice: «Esa conversación sin turnos es puro desorden». ¿Qué respuesta es adecuada?", "Es un juicio: conviene observar si tiene un orden que no se ve", "Es un dato comprobado: sin turnos fijos nunca puede haber ninguna clase de orden", "Es un dato: lo confirma que él no logró intervenir", "Antes de calificar se observa y se pregunta."),
    ],
    D=[
        ex("Compara tu sala (se levanta la mano; se usa el nombre) con un chat inventado de amigos (se escribe cuando se quiere; se usa apodo). Une cada par con su criterio: 1) mano / escribir libremente; 2) nombre / apodo.", "1 turno; 2 tratamiento", "El mismo criterio se aplica a los dos espacios."),
        mc("¿Qué le dices a un visitante que no conoce una norma de tu curso, sin hacerlo sentir mal?", "Aquí levantamos la mano; te lo cuento para que participes", "¿No sabes que primero se levanta la mano? Qué raro", "Mejor escucha callado hasta que aprendas a portarte", "Explica la norma local sin reprochar."),
    ],
    context=[
        mc("En una feria conjunta, un grupo inventado se presenta antes de vender y otro vende de inmediato. ¿Cómo organizarse?", "Conversar ambas costumbres y pactar cómo abrir", "Obligar a todos a presentarse, porque es más educado", "Suprimir las presentaciones, porque es más rápido", "La solución nace del acuerdo y no de la superioridad."),
    ],
    selfcheck=[
        mc("Comparar con equidad exige:", "las mismas preguntas para cada caso", "preguntas distintas según el grupo", "elegir primero el mejor grupo", "Los criterios comunes evitan sesgos."),
        ex("Verdadero o falso: «La palabra “atrasado” sirve para describir una norma sin jerarquizar».", "Falso", "Ordena de inferior a superior en vez de describir."),
        mc("Las costumbres de habla de la escuela son:", "acuerdos de un grupo, entre otros posibles", "la forma natural que todos deberían seguir", "las únicas que no tienen cultura", "Lo propio también es particular."),
    ],
    task=T("Compara la norma de la junta de Loma Clara (mano en alto) con la de Taller Sur (lápiz) usando tres criterios, y propone un acuerdo para una reunión común.",
           "Turno: mano / lápiz. Saludo: a quien preside / no se informa. Desacuerdo: no se informa. Acuerdo: pedir turno con la mano y pasar el lápiz.",
           ["criterios comunes", "marca lo que no se informa", "acuerdo inclusivo"], ["tabla y acuerdo"], ["completar datos que no existen"], "Verificar que las celdas vacías queden como no informadas."),
    reinforce="Cambia una frase con «mejor» por una descripción.",
    extend="Imagina una tercera norma y agrégala a la tabla rotulándola inventada.",
)

"""Cuaderno del estudiante, 7.º básico, Lengua Indígena. OF D: situaciones interculturales.

Los casos, comunidades y personas son inventados y no describen a ningún pueblo real.
"""
from __future__ import annotations

import itertools

from li_common import L, M, T, W, cita, ex

OA = "LI07 OF D"
MAT = "Lápiz y hojas. Los casos (inventados) están escritos en este cuaderno."


_LETRAS = itertools.cycle("BACACBCBAABC")


def mc(q, ok, x, y, why):
    letra = next(_LETRAS)
    opciones = [x, y]
    opciones.insert("ABC".index(letra), ok)
    texto = " ".join(f"{k}) {o}" if o.endswith("?") else f"{k}) {o.rstrip('.')}." for k, o in zip("ABC", opciones))
    return ex(f"{q} {texto}", letra, why)


K1 = ("Caso 1 (inventado). En el consultorio de un barrio, la señora Herminia, de una comunidad indígena que el caso no nombra, pide explicar su molestia con calma y acompañada de su hija. "
      "El funcionario, con diez minutos por persona, le pide: «Respóndame solo sí o no».")
K2 = ("Caso 2 (inventado). La escuela Los Robles programa un acto. Integran la comisión apoderados de dos pueblos originarios que el caso no nombra y apoderados sin pertenencia indígena. "
      "La dirección ya imprimió el programa e invita a «poner algo indígena» al final.")
K3 = ("Caso 3 (inventado). En un equipo de ciudad, Iker publica un video donde su compañera Ximena ensaya un canto que ella pidió no difundir. Iker dice: «Es para mostrar con orgullo su cultura».")
K4 = ("Caso 4 (inventado). En una feria, dos puestos vecinos discuten por la música alta. Uno es atendido por una familia indígena y otro por una familia que no lo es. "
      "Un transeúnte comenta: «Siempre hay problemas con esa gente».")

L(
    OA, 1, materials=MAT,
    use="Aprenderé a situar un encuentro intercultural: quiénes participan, dónde, qué se necesita y quién cuenta el caso. Sirve para no analizarlo desde suposiciones.",
    prior=["Sé situar un relato y una práctica de habla.", "Sé leer un caso."],
    explain=[
        "Una situación intercultural ocurre cuando personas con referentes culturales distintos se encuentran y necesitan entenderse. Sucede en el campo y en la ciudad, en la escuela, el consultorio, el trabajo o las redes.",
        "Situar el caso es identificar participantes, lugar, propósito del encuentro, relaciones de poder y quién lo narra. Relación de poder significa que no todos pueden decidir lo mismo: un funcionario fija tiempos que una paciente no fija.",
        "No toda persona indígena actúa igual, y ser parte de un pueblo no define todo lo que alguien quiere o hace. Si el caso no nombra el pueblo, no lo completes. Y nadie en la sala tiene que declarar su pertenencia para analizarlo.",
    ],
    vocab=[("intercultural", "relación entre personas o grupos de culturas distintas"), ("contexto", "circunstancias que rodean la situación"), ("relación de poder", "diferencia en la capacidad de decidir"), ("narrador del caso", "quien cuenta lo ocurrido")],
    worked=[
        W("Situar el caso 1", K1, ["Participantes: Herminia, su hija y el funcionario.", "Lugar: consultorio; poder: el funcionario controla el tiempo."], "Encuentro de atención en un consultorio, con desigual capacidad de decidir."),
        W("Qué no se sabe", K1 + " ¿De qué pueblo es Herminia?", ["Lee: el caso no nombra el pueblo.", "No se completa por apellido ni apariencia."], "No se sabe; así se anota."),
    ],
    mistakes=[
        M("Pensar que intercultural es solo una fiesta o muestra.", "Se asocia cultura con espectáculo.", "Mira encuentros cotidianos como una consulta."),
        M("Asignar un pueblo a quien el caso no lo asigna.", "Se quiere completar la historia.", "Escribe «no informado»."),
    ],
    R=[
        ex(K1 + " ¿Dónde ocurre?", "En un consultorio de barrio", "El caso lo dice al comienzo."),
        ex(K1 + " ¿Quién acompaña a Herminia?", "Su hija", "Ella pide ir acompañada."),
        ex(K2 + " ¿Quiénes integran la comisión?", "Apoderados de dos pueblos originarios no nombrados y otros sin pertenencia indígena", "El caso enumera su composición."),
    ],
    C=[
        mc(K1 + " ¿Quién tiene más capacidad de fijar cómo se conversa?", "El funcionario", "La hija", "Las personas de la sala de espera", "Él impone el formato de respuesta y el tiempo."),
        mc("¿Cuál de estos es un encuentro intercultural cotidiano?", "Una reunión de apoderados con familias de distintas culturas", "Una persona que lee sola un libro sobre las costumbres de otros lugares", "Un cálculo en el cuaderno", "Hay personas distintas que necesitan entenderse."),
        mc("¿Qué dato falta pedir antes de generalizar sobre un caso?", "Quién lo cuenta y qué vio", "El color de las paredes", "La marca del reloj", "El punto de vista condiciona el relato."),
    ],
    A=[
        mc(K2 + " ¿Qué opción da lugar y propósito del encuentro?", "Escuela Los Robles; organizar un acto", "Un consultorio; atender a una paciente", "Una feria; vender sin molestarse", "Son los datos de contexto del caso 2."),
        mc(K3 + " ¿Quiénes participan directamente en lo narrado?", "Iker y Ximena", "Iker y la dirección", "Ximena y un transeúnte", "Uno publica el video y la otra había puesto el límite."),
        mc(K4 + " ¿Cuál de estos datos NO entrega el caso?", "Quién subió primero la música", "Que hay dos puestos vecinos", "Que un transeúnte hace un comentario", "El texto no dice quién comenzó."),
    ],
    Z=[
        ex("Verdadero o falso: «Una persona indígena deja de serlo si vive en la ciudad».", "Falso", "La pertenencia no depende de vivir en el campo."),
        mc(K2 + " ¿Qué relación de poder se observa?", "La dirección fija el programa antes de consultar", "La comisión impide que se haga el acto", "Los apoderados imprimen sin avisar a la dirección", "La capacidad de decidir no está repartida por igual."),
    ],
    D=[
        ex(K4 + " Clasifica como DATO del caso o NO INFORMADO: 1) la discusión es por música alta; 2) quién tiene la razón; 3) hay un puesto atendido por una familia indígena; 4) el pueblo de esa familia.", "1 y 3 datos; 2 y 4 no informados", "La ficha de situación no agrega lo que falta."),
        mc("¿Qué reformulación de «un indígena tuvo un problema» sitúa mejor el caso 1 sin inventar?", "Una paciente pidió en un consultorio explicar con calma", "Una indígena del campo no supo responder en el consultorio", "Un pueblo entero tiene problemas con los consultorios", "Describe persona, lugar y acción sin generalizar."),
    ],
    context=[
        mc("Debes contar el caso 1 al curso. " + K1 + " ¿Qué conviene decir primero?", "Dónde ocurre, quiénes participan y qué pide ella", "Quién tiene la culpa y qué castigo corresponde", "De qué pueblo parece ser y cómo viste", "Primero se sitúa; luego se opina."),
    ],
    selfcheck=[
        mc("En un caso, la relación de poder se refiere a:", "quién puede decidir más y sobre qué", "quién habla más fuerte siempre", "quién es más simpático", "Ayuda a entender qué está en juego."),
        ex("Verdadero o falso: «Si el caso no nombra un pueblo, puedo deducirlo por el nombre de la persona».", "Falso", "Se anota como no informado."),
        mc("Para analizar los casos, tu pertenencia:", "no necesitas declararla", "debes informarla al curso", "debes demostrarla con tu familia", "El análisis usa casos escolares inventados."),
    ],
    task=T("Sitúa el caso 3 o el caso 4 en una tabla: participantes, lugar, propósito, relación de poder, lo que no se sabe.",
           "Caso 3: Iker y Ximena; redes y equipo; mostrar un video; Iker controla la publicación; no se sabe quién lo vio.",
           ["usa solo datos del caso", "marca vacíos", "identifica el poder"], ["tabla"], ["agregar pertenencias no dichas"], "Preguntar en qué frase está cada dato."),
    reinforce="Nombra participantes y lugar del caso 2.",
    extend="Anota un encuentro cotidiano, real o inventado, sin nombres de personas.",
)

L(
    OA, 2, materials=MAT,
    use="Aprenderé a escuchar las distintas voces de un caso distinguiendo lo que cada quien dijo, hizo o necesita. Sirve para entender antes de tomar partido.",
    prior=["Sé situar un caso.", "Distingo dato e inferencia."],
    explain=[
        "En un caso hay voces que hablan y voces que no aparecen. Escuchar con límites es separar lo dicho (palabras), lo hecho (acciones), lo que se infiere (posibles necesidades) y lo que no se sabe.",
        "Una posición es lo que alguien exige; una necesidad es lo que hay detrás. «Respóndame sí o no» es una posición; detrás puede haber falta de tiempo. Las necesidades se proponen como hipótesis y se confirman preguntando.",
        "Para escuchar «con respeto» se puede buscar la frase en que cada persona habla por sí misma. El diccionario registra " + cita(7, "rapa-nui", "Hai mo'a") + "; la fila no explica prácticas, así que no le agregamos ninguna.",
    ],
    vocab=[("posición", "lo que una persona exige o sostiene"), ("necesidad", "lo que busca resolver detrás de su posición"), ("hipótesis", "idea posible que falta confirmar"), ("voz ausente", "quien está afectado pero no habla en el relato")],
    worked=[
        W("Posición y necesidad", K1, ["Posición del funcionario: respuestas de sí o no.", "Posible necesidad: cumplir los tiempos."], "Su posición es acortar; la necesidad probable es atender a más personas."),
        W("La voz ausente", K3 + " ¿Qué sabemos que quería Ximena?", ["Pidió no difundir el canto.", "No tenemos sus palabras después de la publicación."], "Sabemos su límite previo; su reacción posterior no está."),
    ],
    mistakes=[
        M("Inventar lo que siente cada persona como si fuera dato.", "Uno se imagina en su lugar.", "Marca «posiblemente» y pregunta."),
        M("Escuchar solo a quien habla más.", "La voz más fuerte ocupa el relato.", "Pregunta por las voces que faltan."),
    ],
    R=[
        ex(K3 + " ¿Qué pidió Ximena?", "Que no se difundiera el canto", "Es su límite explícito."),
        ex(K3 + " ¿Qué razón da Iker?", "Mostrar con orgullo la cultura de ella", "Es lo que él dice."),
        ex(K4 + " ¿Qué dijo el transeúnte?", "«Siempre hay problemas con esa gente»", "Es su frase textual."),
    ],
    C=[
        mc(K1 + " ¿Cuál es una necesidad probable de Herminia?", "Explicar su molestia de modo que se entienda", "Terminar sin hablar", "Que su hija responda todo en su lugar sin consultarle", "Su pedido de calma apunta a ser comprendida."),
        mc(K3 + " ¿Cuál es un hecho?", "Iker publicó el video", "Iker quiso humillarla", "Ximena dejó de querer su cultura", "La publicación está escrita; lo demás se supone."),
        mc(K4 + " ¿Qué voz está ausente?", "La de ambas familias sobre lo que ocurrió", "La del transeúnte que opina sobre el ruido de la feria", "La del narrador del caso", "El caso no recoge lo que dicen las familias."),
    ],
    A=[
        mc(K2 + " ¿Qué opción reúne solo acciones narradas de la dirección?", "Imprimió el programa e invitó a agregar algo al final", "Despreció a la comisión y quiso lucirse con el acto", "Preguntó a la comisión y luego imprimió el programa", "No añade intenciones ni cambia el orden de los hechos."),
        mc(K2 + " ¿Cuál es una necesidad de la comisión formulada como hipótesis?", "Quizá quiere participar desde el comienzo", "Exige que se cancele el acto", "Está furiosa porque nadie la respeta", "El «quizá» muestra que falta confirmar."),
        mc("¿Qué pregunta convierte bien la suposición «El funcionario no quiere escuchar»?", "¿Cuánto tiempo tiene y qué le ayudaría a escuchar?", "¿Por qué no le interesa escuchar a las pacientes?", "¿Verdad que prefiere que nadie le explique nada?", "Es abierta y no da la intención por probada."),
    ],
    Z=[
        ex(K3 + " Verdadero o falso: «La buena intención de Iker reemplaza el permiso de Ximena».", "Falso", "La intención no cambia que ella puso un límite."),
        mc("¿Para qué distinguir posición de necesidad antes de buscar una solución?", "Para hallar otras formas de cubrir la necesidad", "Para decidir quién gana la discusión", "Para demostrar que la posición de una de las partes es la correcta", "Una necesidad puede cubrirse de varias maneras."),
    ],
    D=[
        ex(K1 + " Clasifica como DICHO, HECHO, HIPÓTESIS o DESCONOCIDO: 1) «Respóndame solo sí o no»; 2) hay diez minutos por persona; 3) el funcionario quizá está presionado; 4) qué molestia tiene Herminia.", "1 dicho; 2 hecho; 3 hipótesis; 4 desconocido", "Cada tipo de información se trata distinto."),
        mc(K4 + " ¿Qué pregunta da voz a las familias sin culpar a ninguna?", "¿Qué pasó y qué necesita cada uno para atender?", "¿Por qué ustedes empezaron la discusión?", "¿Siempre pelean así con sus vecinos?", "Es abierta y se dirige a ambas partes."),
    ],
    context=[
        mc("Dos compañeros te cuentan el caso 4 de forma distinta. ¿Qué haces antes de opinar?", "Separo lo que vio cada uno y pregunto a los involucrados", "Creo la versión de quien conozco hace más tiempo", "Mezclo las dos versiones en una sola que suene creíble y opino sobre ella", "Así no se toma partido sobre suposiciones."),
    ],
    selfcheck=[
        mc("¿Cuál se puede observar?", "que alguien publicó un video", "que quiso humillar", "que no le importa nadie", "Las intenciones no se observan."),
        ex("Verdadero o falso: «Una voz ausente es la de alguien afectado que no habla en el relato».", "Verdadero", "Conviene señalarla para completar el cuadro."),
        mc("Una hipótesis es:", "una idea posible que falta confirmar", "un hecho que todos vieron", "una opinión que ya no necesita comprobarse", "Se revisa preguntando."),
    ],
    task=T("Escoge el caso 2 o 3 y escribe la voz de cada participante en tres líneas: qué dijo o hizo, qué podría necesitar (como hipótesis) y qué le preguntarías.",
           "Caso 3, Ximena: pidió no difundir; quizá necesita decidir sobre su canto; ¿qué quieres que se haga ahora?",
           ["distingue hecho e hipótesis", "incluye a todas las partes", "formula preguntas abiertas"], ["fichas por participante"], ["poner intenciones como hechos"], "Revisar cada verbo de intención y marcarlo como supuesto."),
    reinforce="Anota un hecho y una hipótesis del caso 1.",
    extend="Reescribe el caso 4 desde una de las familias, rotulándolo como versión imaginada.",
)

L(
    OA, 3, materials=MAT,
    use="Aprenderé a relacionar un conflicto con sus causas: expectativas, normas, tiempos, poder y prejuicios. Sirve para explicar sin culpar a «la cultura» de otros.",
    prior=["Sé distinguir posiciones y necesidades.", "Sé reconocer un estereotipo."],
    explain=[
        "Un desencuentro intercultural rara vez se explica por una sola causa. Pueden juntarse expectativas distintas sobre cómo conversar, reglas de una institución, falta de tiempo, desconocimiento de una lengua y prejuicios.",
        "Un prejuicio es juzgar antes de conocer. Un estereotipo atribuye un rasgo a todo un grupo. La discriminación es tratar de peor manera a alguien por pertenecer a él. Son distintos, y reconocerlos ayuda a responder.",
        "Explicar «es por su cultura» suele esconder otras causas, como una norma de la oficina o una desigualdad. También la institución y la mayoría tienen cultura, aunque no la noten. Mirar esas relaciones evita culpar solo a un lado.",
    ],
    vocab=[("causa", "razón por la que algo ocurre"), ("prejuicio", "juicio formado antes de conocer"), ("discriminación", "trato desigual que daña por pertenecer a un grupo"), ("norma institucional", "regla de un servicio o escuela")],
    worked=[
        W("Varias causas", K1, ["Norma: diez minutos por persona.", "Expectativa: ella necesita explicar con calma; formato de sí o no."], "Chocan una norma de tiempo y una necesidad de explicación."),
        W("Reconocer una generalización", K4 + " Analiza el comentario del transeúnte.", ["«Siempre» y «esa gente» abarcan a todos.", "No se basa en lo que pasó."], "Es un estereotipo con prejuicio."),
    ],
    mistakes=[
        M("Concluir que la causa es la cultura de la persona indígena.", "Es lo más visible como diferencia.", "Revisa normas, tiempos y poder de todas las partes."),
        M("Llamar igual a prejuicio y discriminación.", "Aparecen juntos.", "Pregunta: ¿es una idea o es un trato?"),
    ],
    R=[
        ex("¿Cómo se llama juzgar antes de conocer?", "Prejuicio", "Es una opinión sin base."),
        ex(K1 + " ¿Qué norma de tiempo aparece?", "Diez minutos por persona", "Condiciona la atención."),
        ex(K4 + " Escribe las palabras que generalizan.", "«Siempre» y «esa gente»", "Meten a todo un grupo."),
    ],
    C=[
        mc("¿Qué es discriminación?", "Atender peor a alguien por pertenecer a un grupo", "No conocer una palabra", "Preguntar con interés por una costumbre que no se conoce", "Implica un trato desigual que daña."),
        mc(K2 + " ¿Cuál es una causa del posible malestar?", "Se decide el programa antes de consultar", "La comisión tiene varias personas", "El acto es en la escuela", "Quedan fuera de la decisión."),
        mc(K1 + " ¿Qué cambio de la institución podría ayudar?", "Ofrecer un tiempo mayor o apoyo para explicar", "Pedir que no vuelva", "Pedir que los acompañantes respondan para terminar antes", "Atiende una causa institucional."),
    ],
    A=[
        mc(K3 + " ¿Qué opción señala dos causas apoyadas en el caso?", "Se ignoró un límite y se supuso que mostrar enorgullece", "Ximena canta mal y el equipo trabaja en la ciudad", "Iker odia su cultura y quiso hacerle daño a propósito", "Se apoyan en lo que pidió ella y en lo que dijo él."),
        mc("¿Cuál reescritura quita el estereotipo de «Los indígenas siempre llegan con la familia»?", "En el caso 1, Herminia pidió ir con su hija", "Los indígenas casi siempre llegan con la familia", "Las familias indígenas son muy unidas, a diferencia del resto", "Vuelve a la persona y al caso concreto."),
        mc("Caso (inventado): a un niño no lo eligen en un equipo «porque su apellido es raro». ¿Cómo se clasifica la exclusión?", "Discriminación, porque hay un trato que lo deja fuera", "Prejuicio solamente, porque no hubo ninguna acción", "Norma institucional, porque la decide un equipo", "La idea se convirtió en un trato desigual."),
    ],
    Z=[
        mc(K2 + " ¿Por qué «poner algo indígena al final» puede ser un problema?", "Reduce la participación a un agregado que otros ya definieron", "Alarga el acto y cansa a quienes asisten desde temprano", "Obliga a la dirección a gastar más en la impresión", "Quienes participan no entran en las decisiones."),
        ex("Verdadero o falso: «Las reglas de la escuela son neutras y no expresan costumbres de ningún grupo».", "Falso", "También son costumbres, aunque a veces no se noten."),
    ],
    D=[
        ex(K1 + " ¿Cuáles de estas causas se apoyan en el caso? 1) tiempo limitado; 2) formato de sí o no; 3) Herminia no habla castellano; 4) ella necesita explicar con calma. Escribe los números.", "1, 2 y 4", "El caso no dice nada sobre qué lenguas habla."),
        mc(K4 + " ¿Qué respuesta al transeúnte cuestiona la idea sin insultar?", "Eso generaliza: no sabemos qué pasó aquí", "Usted es un ignorante y mejor siga caminando", "Tiene razón, aunque no conviene decirlo fuerte", "Señala la generalización y pide evidencia."),
    ],
    context=[
        mc("Una compañera dice que el conflicto de la feria es «cosa de culturas». " + K4 + " ¿Qué respondes?", "Solo se sabe de una discusión por la música", "Es cierto: las culturas distintas chocan siempre", "La causa es la familia indígena, según el transeúnte", "No se agregan causas sin evidencia."),
    ],
    selfcheck=[
        ex("Verdadero o falso: «Al explicar un desencuentro conviene revisar normas y poder, además de costumbres».", "Verdadero", "Así no se reduce todo a la cultura de una persona."),
        mc("¿Qué palabras suelen delatar una generalización?", "«siempre» y «todos»", "«en este caso»", "«una persona dijo»", "Extienden algo a todo un grupo."),
        mc("Las causas de un conflicto:", "pueden ser varias y de distintas partes", "son siempre de un solo lado", "se explican solo por la cultura ajena", "Suelen juntarse varios factores."),
    ],
    task=T("Para el caso 2 o el caso 3, explica al menos tres relaciones de causa y efecto y señala si hay prejuicio, estereotipo o discriminación, con evidencia.",
           "Caso 3: Iker supuso que mostrar enorgullece (prejuicio sobre lo que ella quiere); publicó; ella pierde control del canto.",
           ["tres relaciones", "clasificación justificada", "sin generalizar"], ["esquema comentado"], ["etiquetar sin evidencia"], "Pedir la frase del caso que respalde cada etiqueta."),
    reinforce="Une: idea previa, prejuicio; trato injusto, discriminación.",
    extend="Busca en un caso inventado propio una causa institucional.",
)

L(
    OA, 4, materials=MAT,
    use="Aprenderé a proponer una respuesta a una situación intercultural, atribuyendo cada necesidad a quien la expresó. Sirve para actuar sin hablar por otros.",
    prior=["Sé analizar causas.", "Sé distinguir hipótesis de dato."],
    explain=[
        "Una respuesta atribuida dice en qué se basa: «según el caso, ella pidió…», «yo propongo…», «habría que preguntar…». Así se distingue lo que pidió la persona de lo que a mí me parece buena idea.",
        "Una buena propuesta tiene acción, responsable, plazo y forma de revisarla con los afectados. No decide por ellos: les ofrece opciones y acepta que digan que no.",
        "Cuando el daño ya ocurrió, como una publicación sin permiso, primero se detiene lo que daña, luego se reconoce sin excusas y después se pregunta qué quiere la persona. Las disculpas no obligan a perdonar.",
    ],
    vocab=[("propuesta", "acción concreta que se ofrece para resolver"), ("responsable", "quien debe realizar la acción"), ("reparar", "hacer algo para corregir un daño"), ("consultar", "preguntar antes de decidir")],
    worked=[
        W("Responder al caso 3", K3, ["Detener: bajar el video.", "Reconocer: ella pidió no difundirlo; preguntar qué desea."], "Iker baja el video, pide disculpas sin excusas y pregunta a Ximena cómo seguir."),
        W("Propuesta con responsable", K2, ["Acción: reunir a la comisión antes de cerrar el programa.", "Responsable: la dirección; plazo: antes de reimprimir."], "La dirección convoca a la comisión esta semana y acepta cambiar el programa."),
    ],
    mistakes=[
        M("Escribir «ellos quieren» sin que lo hayan dicho.", "Se mezcla la solución propia con su voluntad.", "Usa «propongo preguntar si…»."),
        M("Disculparse con «pero era por tu bien».", "Se busca justificar.", "Reconoce el hecho sin «pero»."),
    ],
    R=[
        ex("¿Qué cuatro elementos tiene una buena propuesta?", "Acción, responsable, plazo y revisión con los afectados", "La vuelven concreta y revisable."),
        ex(K3 + " ¿Qué se debe hacer primero?", "Bajar el video", "Detiene el daño."),
        ex("¿Qué frase marca que algo es opinión propia?", "«Yo propongo»", "Separa de lo que dijo la persona."),
    ],
    C=[
        mc("¿Cuál es una disculpa adecuada?", "Publiqué lo que pediste no difundir; lo bajé y quiero saber qué necesitas", "Perdón si te molestaste con el video, pero yo solo quería mostrar algo bonito de tu cultura", "No fue para tanto", "Reconoce el hecho y pregunta."),
        mc(K1 + " ¿Qué propuesta respeta mejor a Herminia?", "Preguntarle cómo prefiere explicar y ofrecer más tiempo si es posible", "Pedir a la hija que conteste todo, así la atención termina dentro de los diez minutos", "Decirle que traiga todo escrito o se vaya", "Le consulta y adapta el servicio."),
        mc("¿Cuál frase está atribuida?", "Según el caso, Ximena pidió no difundir el canto", "Obviamente a todos les molesta", "Es evidente que la cultura de Ximena exige guardar silencio", "Señala quién pidió qué."),
    ],
    A=[
        mc(K1 + " ¿Qué frase separa bien lo pedido de lo propuesto?", "Ella pidió calma y compañía; yo propongo ofrecer más tiempo", "Ella quiere más tiempo y yo opino que pidió calma", "Todos sabemos que ella pide calma porque prefiere que la atienda otro funcionario", "Atribuye el pedido y marca la idea propia."),
        mc(K4 + " ¿Cuál propuesta tiene acción, responsable y plazo?", "El encargado de la feria reúne a ambas familias antes de abrir mañana", "Habría que conversar de la música en algún momento", "Las dos familias deberían intentar ser mucho más tolerantes entre sí de ahora en adelante", "Dice quién hace qué y cuándo."),
        mc(K2 + " ¿Qué pregunta consulta de verdad a la comisión?", "¿Cómo quieren participar y qué cambiarían?", "¿Les parece bien el programa que ya cerramos?", "¿Pueden traer algo para el final del acto?", "Deja abierta la decisión."),
    ],
    Z=[
        ex("Verdadero o falso: «Quien pide disculpas tiene derecho a exigir que lo perdonen».", "Falso", "Reparar es responsabilidad de quien dañó y la otra persona decide."),
        mc("Una solución se aplica rápido, pero sin consultar a nadie. ¿Cuál es su riesgo principal?", "Que no responda a lo que necesitan los afectados", "Que se resuelva en menos tiempo del previsto", "Que el responsable tenga que anotar el plazo", "Falta la voz de las personas involucradas."),
    ],
    D=[
        ex(K3 + " Ordena la reparación: 1) preguntar a Ximena qué desea; 2) bajar el video; 3) reconocer sin excusas que ella había pedido no difundirlo.", "2, 3, 1", "Primero se detiene el daño, luego se reconoce y después se consulta."),
        mc("¿Cómo revisar una semana después si la solución del caso 4 funcionó?", "Preguntando a ambas familias si pueden atender sin molestias", "Preguntando al transeúnte si le gusta más la feria ahora", "Suponiendo que funcionó si nadie volvió a escribir", "La revisión usa la experiencia de los afectados."),
    ],
    context=[
        mc("Eres del curso de Iker y alguien vuelve a compartir el video. ¿Qué haces?", "No reenviarlo, pedir que lo borre y avisar a un adulto", "Reenviarlo solo a Ximena para que vea quién lo tiene", "Guardarlo como prueba y mostrarlo a otros cursos", "Se detiene la difusión no autorizada."),
    ],
    selfcheck=[
        ex("Verdadero o falso: «“Yo propongo” ayuda a separar mi idea de lo que pidió la persona».", "Verdadero", "Evita hablar por otros."),
        mc("Sin un responsable, una propuesta:", "puede quedar sin que nadie la cumpla", "se cumple sola", "obliga a todos a cumplirla por igual", "Alguien debe actuar."),
        mc("Una consulta es real cuando:", "se acepta que la respuesta pueda ser no", "la decisión ya está tomada", "se informa con amabilidad lo ya decidido", "Quien responde debe poder negarse."),
    ],
    task=T("Elige un caso (1 a 4) y escribe una respuesta de 6 a 8 líneas: lo que se sabe (atribuido), tu propuesta, responsable, plazo y pregunta de consulta.",
           "Según el caso 2, la dirección imprimió sin consultar. Propongo que convoque a la comisión antes del viernes. ¿Qué cambiarían?",
           ["atribuye", "propone acción concreta", "consulta"], ["texto de respuesta"], ["decidir por los afectados"], "Revisar si cada «quieren» está respaldado."),
    reinforce="Escribe solo la pregunta de consulta.",
    extend="Anticipa una respuesta negativa y escribe cómo la aceptarías.",
)

L(
    OA, 5, materials=MAT,
    use="Aprenderé a contrastar situaciones en contexto indígena y no indígena sin decidir qué cultura es mejor. Sirve para ver que todos tenemos costumbres y que los derechos de las personas importan en ambas.",
    prior=["Sé analizar causas y proponer.", "Sé comparar con criterios."],
    explain=[
        "El objetivo pide analizar situaciones en contexto indígena y no indígena. Esto no significa dos mundos separados: muchas personas se mueven entre ambos y los comparten en la misma calle, familia o curso.",
        "Se compara con criterios iguales: quién decide, cómo se pide permiso, cómo se trata a quien llega, qué pasa cuando hay desacuerdo. Después se describen semejanzas y diferencias, sin escala de superioridad.",
        "No jerarquizar no significa aceptar cualquier cosa. Un trato discriminatorio o una difusión sin permiso son problemas vengan de quien vengan. Lo que se evita es juzgar una cultura entera por la conducta de una persona.",
    ],
    vocab=[("contexto no indígena", "situación sin referencia a un pueblo indígena"), ("semejanza", "lo que dos casos comparten"), ("criterio común", "pregunta que se aplica por igual"), ("generalizar", "extender a todos lo visto en algunos")],
    worked=[
        W("Comparar permisos", K3 + " Caso 5 (inventado): Tomás publica una foto de su primo que pidió no aparecer.", ["Criterio: respeto al límite.", "En ambos se publica contra lo pedido."], "Ambos vulneran un límite; la razón dada puede diferir."),
        W("Evitar juicio global", "«Los no indígenas no respetan nada».", ["Extiende a todo un grupo.", "Solo hay evidencia sobre una persona."], "Mejor: en el caso, Tomás no respetó lo pedido."),
    ],
    mistakes=[
        M("Tratar «no indígena» como lo normal sin cultura.", "La mayoría se toma como referencia.", "Describe también sus costumbres."),
        M("Creer que no jerarquizar es no opinar sobre un daño.", "Se confunde cultura y conducta.", "Juzga la acción, no al pueblo."),
    ],
    R=[
        ex("Caso (inventado): en un club de ajedrez se saluda con la mano antes de jugar. ¿Es esto una costumbre?", "Sí, del club", "Los grupos no indígenas también tienen costumbres."),
        ex("En dos casos interculturales, ¿a qué llamamos criterio común?", "Una pregunta que se hace a ambos casos", "Permite comparar con equidad."),
        ex(K2 + " Escribe un grupo no indígena presente.", "Apoderados sin pertenencia indígena", "La comisión es mixta."),
    ],
    C=[
        mc("¿Cuál comparación es equilibrada?", "En ambos casos alguien decidió sin preguntar a los afectados", "El primer caso muestra una cultura más respetuosa de la convivencia que el segundo", "Solo el caso indígena tiene cultura", "Usa un criterio común sin jerarquía."),
        mc("¿Qué se puede juzgar sin jerarquizar culturas?", "Una acción que daña a alguien", "El valor de un pueblo entero", "Cuál idioma es superior", "La conducta es lo evaluable."),
        mc("Una persona vive entre la costumbre de su familia y la de su trabajo. ¿Qué muestra?", "Que alguien puede moverse en más de un contexto", "Que tarde o temprano deberá elegir solo una de las dos", "Que una de las dos es falsa", "Las pertenencias pueden convivir."),
    ],
    A=[
        mc("Casos (inventados): en la sede A se avisa a los vecinos antes de usar música; en la B no. ¿Qué frase compara con un criterio?", "Sobre el aviso previo, A avisa y B no", "La sede A es más educada que la B", "La sede B todavía no aprende a convivir", "Nombra el criterio y describe cada caso."),
        mc(K1 + " Caso paralelo (inventado): un adulto mayor sin pertenencia indígena pide que le expliquen lento. ¿Qué semejanza hay?", "Ambos piden que la atención se adapte para entenderse", "Ambos pertenecen al mismo pueblo", "A los dos los atiende el mismo funcionario con el mismo límite de tiempo", "La necesidad de comprender es común."),
        mc("Solo se sabe que en una reunión no hay turnos fijos y en otra sí. ¿Qué corrige «una es desordenada y la otra seria»?", "En una no hay turnos fijos y en la otra sí", "Una es menos seria que la otra", "Una cultura es ordenada y la otra no", "Se describe lo sabido sin valorar."),
    ],
    Z=[
        mc("¿Por qué es injusto medir todos los casos solo con las costumbres de la mayoría?", "Porque convierte una costumbre particular en la vara para todas", "Porque la mayoría no tiene ninguna costumbre que usar", "Porque las situaciones de culturas distintas no se pueden comparar de ninguna manera", "Los criterios deben poder aplicarse por igual."),
        ex("Verdadero o falso: «Si una persona indígena discrimina a otra, se puede concluir que su pueblo discrimina».", "Falso", "Es la conducta de una persona, no de un grupo."),
    ],
    D=[
        ex(K3 + " Compara con el de Tomás (inventado), que publicó una foto que su primo le pidió no mostrar. Clasifica como COMÚN o NO COMPARABLE por falta de dato: 1) se publicó contra lo pedido; 2) motivo para publicar.", "1 común; 2 no comparable", "El caso de Tomás no informa su motivo."),
        mc("¿Qué conclusión sobre esos dos casos evita «mejor», «peor» y «todos»?", "En ambos se publicó contra lo pedido y conviene bajarlo", "Iker actuó mejor porque tenía una buena razón cultural", "Todos los jóvenes publican sin preguntar a nadie", "Describe y propone sin jerarquizar."),
    ],
    context=[
        mc("Para un debate piden decidir «qué cultura cuida más la convivencia». ¿Cómo reformulas la pregunta?", "¿Qué acciones ayudan a convivir en cada caso?", "¿Qué cultura tiene menos conflictos que contar?", "¿Cuál de los dos grupos debería cambiar primero?", "Evalúa prácticas concretas y no grupos enteros."),
    ],
    selfcheck=[
        mc("Para comparar los casos 1 y 2 con equidad:", "aplico a ambos la misma pregunta", "uso un criterio distinto en cada uno", "elijo primero cuál me gusta", "Sin criterio común no hay comparación justa."),
        ex("Verdadero o falso: «No jerarquizar culturas permite igualmente decir que una acción dañó a alguien».", "Verdadero", "Se juzga la conducta, no a un pueblo."),
        mc("Las costumbres de un club de ajedrez sin relación con pueblos indígenas:", "también son costumbres de un grupo", "son la normalidad sin cultura", "no se pueden comparar", "Todos los grupos tienen costumbres."),
    ],
    task=T("Compara el caso 1 con este (inventado): «Don Aurelio, sin pertenencia indígena y con poca audición, pide que le hablen de frente; la funcionaria habla mirando la pantalla». Usa tres criterios y propone una mejora común.",
           "Necesidad: explicar o entender; tiempo: limitado en uno, no informado en otro; adaptación: ausente en ambos. Mejora: preguntar cómo comunicarse.",
           ["criterios comunes", "marca lo no informado", "mejora para ambos"], ["tabla y propuesta"], ["afirmar superioridad de un caso"], "Comprobar que cada celda venga del texto."),
    reinforce="Escribe una semejanza entre dos casos.",
    extend="Observa una costumbre de tu curso y descríbela como si fuera nueva para alguien.",
)

L(
    OA, 6, materials=MAT,
    use="Aprenderé a comunicar mi análisis de una situación intercultural y a validarlo con quien corresponda antes de difundirlo. Sirve para corregir errores y respetar límites.",
    prior=["Sé analizar y proponer.", "Sé atribuir y comparar."],
    explain=[
        "Comunicar con validación es mostrar tu trabajo a quien puede revisar si es justo: las personas involucradas, quien conoce el tema o la comunidad si se habla de ella. La validación se pide antes de publicar, no después.",
        "Quien valida puede pedir cambios, quitar un dato o decir que no se difunda. Se registra qué se revisó, quién lo hizo y qué quedó pendiente. Una aprobación de un docente no equivale a la de una comunidad.",
        "Los casos de este cuaderno son inventados: no hay comunidad que consultar sobre ellos, pero ensayas el procedimiento. Si trabajas con una situación real, anonimiza, pide permiso y acepta no contarla.",
    ],
    vocab=[("validación", "revisión por quien puede decir si es correcto y apropiado"), ("anonimizar", "quitar datos que identifiquen a alguien"), ("pendiente", "lo que aún falta confirmar"), ("difusión", "hacer llegar algo a más personas")],
    worked=[
        W("Anotar la validación", "Tu afiche sobre el caso 2 fue visto por tu profesora (inventado).", ["Registra quién revisó y qué miró.", "Aclara que no hubo revisión de una comunidad."], "Revisó la profesora la redacción; sin validación comunitaria."),
        W("Anonimizar", "«Doña Herminia Pérez, de calle Los Sauces 12, fue mal atendida» (inventado).", ["Quita nombre completo y dirección.", "Conserva lo necesario para entender."], "Una paciente de un consultorio no pudo explicar con calma."),
    ],
    mistakes=[
        M("Escribir «validado por la comunidad» porque un compañero indígena lo vio.", "Se trata a una persona como portavoz de todos.", "Escribe quién lo vio y en qué calidad."),
        M("Publicar y pedir permiso después.", "Se tiene apuro.", "Pide revisión antes de difundir."),
    ],
    R=[
        ex("¿Cuándo se pide la validación?", "Antes de difundir", "Así se puede corregir sin daño."),
        ex("¿Qué significa anonimizar?", "Quitar datos que identifiquen a alguien", "Protege a las personas."),
        ex("¿Puede quien valida decir que no se publique?", "Sí", "Es parte de su decisión."),
    ],
    C=[
        mc("Tu compañera de un pueblo indígena revisa tu texto. ¿Qué puedes escribir?", "Lo revisó una compañera, a título personal", "Validado por todo su pueblo", "Aprobado oficialmente por la comunidad", "Una persona no representa a todos."),
        mc("¿Qué se registra en una validación?", "Quién revisó, qué se revisó y qué quedó pendiente", "Solo la firma de quien revisó, sin fecha ni otro detalle", "Nada, basta recordarlo", "Permite saber el alcance real."),
        mc("¿Qué haces si piden quitar un dato?", "Lo quitas antes de difundir", "Lo dejas más pequeño", "Lo publicas en otro lugar", "El pedido es un límite."),
    ],
    A=[
        mc("¿Cuál versión anonimiza «Iker Soto, de 7.º B de la escuela Los Robles, subió el video» (inventado)?", "Un estudiante subió el video", "Iker S., de 7.º B, subió el video", "El alumno Soto, de Los Robles, subió el video", "Elimina nombre, apellido, curso y escuela."),
        mc("Una profesora (inventada) corrigió solo la ortografía de tu texto. ¿Qué registro es exacto?", "Revisó la profesora la ortografía; falta revisar el contenido", "Texto completamente validado por la profesora en todos y cada uno de sus aspectos", "Texto revisado y aprobado por la comunidad escolar", "Declara solo el alcance real de la revisión."),
        mc("¿Qué mensaje pide revisión a la comisión del caso 2 antes de exponer?", "Antes de exponer, ¿qué corregirían o quitarían?", "Ya expuse; ¿les gustó el resultado?", "Expondré el viernes; pueden ir a escuchar.", "Permite cambios antes de la difusión."),
    ],
    Z=[
        ex("Verdadero o falso: «La aprobación de un profesor garantiza que el contenido sobre un pueblo es correcto».", "Falso", "Puede no tener el saber ni la autoridad sobre ese pueblo."),
        mc("Decides no publicar un texto que no se pudo validar. ¿Qué balance es correcto?", "Pierdes difusión y evitas posibles errores o daños", "Ganas difusión y evitas posibles errores o daños", "No pierdes ni cuidas nada con esa decisión", "Es una decisión de responsabilidad con las personas."),
    ],
    D=[
        mc("¿Qué nota al pie es honesta para un afiche con casos inventados que solo vio la docente?", "Casos inventados; redacción revisada por la docente; sin revisión comunitaria", "Casos reales anonimizados y validados por las comunidades indígenas del país", "Casos inventados; contenido cultural aprobado por la docente y la comunidad", "Dice qué es el material y qué no se revisó."),
        ex("¿Qué preguntas pertenecen a la lista previa a difundir? 1) ¿Hay datos que identifiquen a alguien?; 2) ¿Tengo permiso?; 3) ¿Cuántas reacciones tendrá?; 4) ¿Quién revisó y qué miró? Escribe los números.", "1, 2 y 4", "Cubren protección, autorización y alcance de la revisión."),
    ],
    context=[
        mc("Quieres subir a la página del curso un análisis que se parece a algo que le pasó a una vecina. ¿Qué haces?", "No publicarlo sin su permiso o usar un caso inventado distinto", "Publicarlo quitando el apellido de la vecina, porque así ya nadie podría reconocerla", "Publicarlo y borrarlo si ella llega a reclamar", "Aun sin apellido podría ser identificada."),
    ],
    selfcheck=[
        mc("La validación se pide:", "antes de difundir", "después de publicar", "solo si alguien reclama", "Así se puede corregir sin daño."),
        ex("Verdadero o falso: «Quien valida puede pedir que algo no se difunda».", "Verdadero", "Es parte de su decisión."),
        mc("Anonimizar sirve para:", "que no se identifique a las personas", "que el texto parezca más serio", "no tener que pedir permisos", "Protege, pero no reemplaza el permiso."),
    ],
    task=T("Prepara un resumen comunicable (cinco líneas) del caso que elijas, con nota de validación y pendientes.",
           "En un consultorio una paciente pidió tiempo para explicar… Revisión: profesora, claridad. Pendiente: no revisado por comunidad.",
           ["sin datos identificables", "validación declarada con exactitud", "pendientes"], ["resumen y nota"], ["atribuir aprobación inexistente"], "Preguntar quién revisó y qué miró exactamente."),
    reinforce="Escribe solo la nota de validación.",
    extend="Intercambia resúmenes y haz de revisor señalando un dato que identifica.",
)

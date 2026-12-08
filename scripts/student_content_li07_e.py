"""Cuaderno del estudiante, 7.º básico, Lengua Indígena. OF E: la lengua indígena como expresión cultural viva.

No se enseña gramática ni pronunciación. Las voces se citan con `cita()`; personas y comunidades son inventadas.
"""
from __future__ import annotations

import itertools

from li_common import L, M, T, W, cita, ex, voz

OA = "LI07 OF E"
MAT = "Lápiz y hojas. Las fichas y testimonios (inventados) y las citas de diccionario están en este cuaderno."


_LETRAS = itertools.cycle("CBAABCBCACAB")


def mc(q, ok, x, y, why):
    letra = next(_LETRAS)
    opciones = [x, y]
    opciones.insert("ABC".index(letra), ok)
    texto = " ".join(f"{k}) {o}" if o.endswith("?") else f"{k}) {o.rstrip('.')}." for k, o in zip("ABC", opciones))
    return ex(f"{q} {texto}", letra, why)


Q = cita(7, "quechua", "Rimay")
RIMAY = voz(7, "quechua", "Rimay")[0]
MZ = cita(7, "mapuzugun", "Zugun")
RN = cita(7, "rapa-nui", "Haka 'ite")
T1 = ("Testimonio (inventado) de Gloria Paz, de Villa Faro (no representa a un pueblo real): «Escucho la lengua de mi abuelo en audios que me manda al teléfono. "
      "Entiendo algunas cosas y respondo en castellano. Quiero aprender más en el taller de los sábados.»")
T2 = ("Testimonio (inventado) de Darío Lagos: «En mi oficina de la ciudad hablo castellano. Con mi tía hablo la lengua de la casa. "
      "Cuando traduzco para ella, hay palabras que necesito explicar con una frase entera.»")

L(
    OA, 1, materials=MAT,
    use="Aprenderé a situar lo que se dice sobre una lengua: de qué lengua, quién habla de ella y desde dónde. Sirve para entender su importancia sin tratar a todas como una sola.",
    prior=["Sé situar una fuente.", "Sé que hay distintos pueblos originarios."],
    explain=[
        "No existe «la lengua indígena» en singular. Los programas de Lengua Indígena de 7.º básico se organizan para aymara, quechua, mapuzugun y rapa nui; son lenguas distintas entre sí. Cada una tiene sus hablantes, territorios y formas de uso.",
        "Una lengua es expresión de una cultura porque con ella las personas nombran, conversan, enseñan y se reconocen. Eso se vive hoy, en comunidades y en ciudades, por voz, escritura y medios digitales.",
        "Para hablar con cuidado, sitúa: qué lengua, quién lo dice y con qué fuente. Por ejemplo, " + Q + ". La fila pertenece al quechua; no se puede trasladar a otra lengua ni sirve para saber cómo se usa en una frase.",
    ],
    vocab=[("lengua", "sistema con el que una comunidad se comunica"), ("hablante", "persona que usa una lengua"), ("cultura", "formas de vida, saberes y expresión que un grupo crea y transforma"), ("fuente", "de dónde viene el dato")],
    worked=[
        W("Leer una cita", Q + " ¿Qué se puede afirmar?", ["La cita da palabra, lengua, significado y fuente.", "No informa pronunciación ni uso."], f"Que en el repertorio quechua citado, «{voz(7, 'quechua', 'Rimay')[0]}» se glosa como «{voz(7, 'quechua', 'Rimay')[1].rstrip('.')}»."),
        W("Situar un testimonio", T1, ["Habla Gloria, de una villa inventada.", "Cuenta su propia experiencia de escucha."], "Es la voz de una persona sobre su experiencia, no de todo un pueblo."),
    ],
    mistakes=[
        M("Decir «el idioma indígena».", "Se agrupa lo distinto.", "Nombra la lengua concreta."),
        M("Creer que una palabra de una lengua sirve en otra.", "Se las imagina como una sola.", "Mantén cada voz con su lengua."),
    ],
    R=[
        ex("Nombra las cuatro lenguas con programa de Lengua Indígena en 7.º básico.", "Aymara, quechua, mapuzugun y rapa nui", "Son las mencionadas en la explicación."),
        ex(Q + " ¿A qué lengua pertenece la palabra?", "Al quechua", "La cita lo indica entre paréntesis."),
        ex(MZ + " ¿Qué significado da la fuente?", "Acto de hablar", "Se copia lo que dice la cita."),
    ],
    C=[
        mc("¿Cuál afirmación está bien situada?", f"En el repertorio quechua citado, {RIMAY} significa hablar", f"En las distintas lenguas indígenas, la acción de hablar se dice {RIMAY}", f"{RIMAY} es la palabra que todos usan", "Limita la afirmación a la lengua y la fuente."),
        mc("¿Por qué se dice que una lengua es cultura viva?", "Porque las personas la usan, la enseñan y la transforman hoy", "Porque se conserva sin ningún cambio en grabaciones guardadas en museos", "Porque nunca cambia", "Vivir implica uso y cambio."),
        mc(T1 + " ¿Qué medio usa Gloria para escuchar la lengua?", "Audios en el teléfono", "Una tablilla antigua", "La radio de la capital", "Lo dice su testimonio."),
    ],
    A=[
        mc(RN + " ¿Qué oración atribuye correctamente?", "Según el programa de rapa nui citado, la expresión se glosa «Hacer saber, dar a conocer»", "En las lenguas indígenas esa expresión se usa para dar a conocer cualquier noticia", "Según el programa de quechua citado, la expresión se glosa «Hacer saber, dar a conocer»", "Mantiene la lengua, la fuente y el significado."),
        mc("¿Cuál corrección de «Los indígenas hablan su idioma solo en el campo» es prudente?", "Hay hablantes de distintas lenguas en campos y ciudades", "Los indígenas hablan su idioma solo en la ciudad", "Todos los indígenas hablan su idioma en cualquier parte", "Quita «solo» sin crear otra generalización."),
        mc(T2 + " ¿Qué lengua usa Darío con cada persona o lugar?", "Castellano en la oficina y la lengua de la casa con su tía", "La lengua de la casa en la oficina y castellano con su tía", "Castellano en ambos, porque solo traduce", "El testimonio distingue los dos espacios."),
    ],
    Z=[
        ex(T1 + " Verdadero o falso: «Como Gloria responde en castellano, no tiene ninguna relación con la lengua».", "Falso", "Entiende en parte, la escucha y quiere aprender más."),
        mc("¿Por qué una glosa no basta para conocer una palabra?", "No muestra cómo, cuándo ni con quién se usa", "No dice de qué lengua es la palabra citada", "No puede copiarse en un trabajo escolar", "El uso lo conocen quienes hablan la lengua."),
    ],
    D=[
        ex(Q + " Clasifica como SE SABE por la cita o NO SE SABE: 1) lengua; 2) pronunciación; 3) significado glosado; 4) en qué ocasiones se usa.", "1 y 3 se saben; 2 y 4 no", "La fila entrega palabra, lengua, significado y fuente."),
        mc("¿Qué frase habla de la importancia de una lengua sin generalizar?", "Para Gloria, escuchar esos audios se une a su deseo de aprender", "Para los pueblos, la lengua del abuelo es lo más importante", "Todas las personas jóvenes quieren aprender en talleres", "Parte de una voz concreta y no la extiende."),
    ],
    context=[
        mc("Un afiche dice «Aprende a saludar en indígena». ¿Cómo se corrige?", "Nombrando la lengua concreta y quién la enseña", "Escribiendo «en idioma originario» en su lugar", "Agregando un saludo copiado sin autor", "No existe una sola lengua llamada indígena."),
    ],
    selfcheck=[
        ex("Verdadero o falso: «Aymara, quechua, mapuzugun y rapa nui son nombres de una misma lengua».", "Falso", "Son lenguas distintas entre sí."),
        mc("Si una cita no informa pronunciación, yo:", "no la invento", "la deduzco de la escritura", "la copio de otra lengua", "La fuente no la entrega."),
        mc("Hoy las lenguas originarias:", "se usan, se aprenden y cambian", "existen solo en museos", "pertenecen solo al pasado", "Hay hablantes y aprendientes."),
    ],
    task=T("Haz una ficha de situación de una de las citas de esta clase (quechua, mapuzugun o rapa nui) o del testimonio de Darío: qué lengua, quién informa, qué se sabe y qué no.",
           "Mapuzugun: " + MZ + ". No sé su pronunciación ni sus usos.",
           ["lengua nombrada", "fuente", "vacíos declarados"], ["ficha"], ["agregar frases inventadas"], "Verificar que nada supere lo que dice la fila."),
    reinforce="Copia una cita con sus cuatro datos.",
    extend="Anota preguntas para una persona hablante, si la hay y acepta.",
)

L(
    OA, 2, materials=MAT,
    use="Aprenderé a leer testimonios y glosas con sus límites, para pensar por qué una lengua importa a quienes la usan. Sirve para no sustituir su experiencia por la mía.",
    prior=["Sé situar una cita.", "Sé separar dato e inferencia."],
    explain=[
        "Un testimonio muestra cómo una persona vive su lengua. Puede mencionar vínculos familiares, trabajo, aprendizaje o dificultades. Es valioso y a la vez parcial: otra persona del mismo pueblo puede vivirlo de otro modo.",
        "Una glosa de diccionario es una explicación breve. No es una traducción completa. Darío, en su testimonio inventado, necesita a veces una frase entera para explicar una palabra: las lenguas no calzan una a una.",
        "Leer con límites es no convertir la experiencia de una persona en regla ni la glosa en definición total. Y es recordar que algunas cosas que una lengua expresa solo las explican bien sus hablantes.",
    ],
    vocab=[("testimonio", "relato de una experiencia propia"), ("glosa", "explicación breve de una palabra"), ("parcial", "que muestra solo una parte"), ("equivalencia", "correspondencia entre palabras de dos lenguas")],
    worked=[
        W("Dato e inferencia", T1 + " «Su abuelo es importante para ella».", ["Dice que recibe sus audios y quiere aprender más.", "La importancia no se declara con esas palabras."], "Es una inferencia razonable, no una cita."),
        W("Límite de una glosa", MZ + " ¿Permite saber cómo se conversa en mapuzugun?", ["La glosa solo dice «Acto de hablar».", "No describe normas ni frases."], "No; para eso hay que consultar a hablantes."),
    ],
    mistakes=[
        M("Escribir «todos los jóvenes entienden pero no hablan».", "Un testimonio se vuelve regla.", "Di «Gloria cuenta que…»."),
        M("Armar frases uniendo glosas.", "Se cree que basta juntar palabras.", "No compongas oraciones sin hablantes."),
    ],
    R=[
        ex(T2 + " ¿Qué hace Darío para su tía?", "Traduce", "Lo cuenta en la última oración."),
        ex(T1 + " ¿Cuándo es el taller?", "Los sábados", "Está en el testimonio."),
        ex("¿Cómo se llama una explicación breve de una palabra?", "Glosa", "Es lo que ofrecen los diccionarios escolares."),
    ],
    C=[
        mc(T2 + " ¿Qué muestra que explique con una frase entera?", "Que no siempre hay una palabra equivalente en la otra lengua", "Que su tía no conoce bien las palabras de la lengua que usa en la casa", "Que el castellano no sirve", "La equivalencia no es uno a uno."),
        mc(T1 + " ¿Qué no se puede saber?", "Cuántas personas de su pueblo hablan la lengua", "Que escucha audios", "Que responde en castellano a los audios que recibe", "El testimonio no entrega cifras."),
        mc("¿Cuál forma de informar respeta el alcance de un testimonio?", "Darío cuenta que usa la lengua con su tía", "Las familias solo usan la lengua con las tías", "La lengua se usa únicamente en casa", "Se limita a la persona que habla."),
    ],
    A=[
        mc(T1 + " ¿Qué opción presenta primero un dato y luego una inferencia?", "Responde en castellano; quizá aún no se siente segura para hacerlo en la lengua", "Quizá su abuelo vive lejos; recibe audios en el teléfono de vez en cuando", "No le interesa la lengua; por eso responde en castellano a los audios", "Lo primero está escrito y lo segundo se marca como posible."),
        mc("¿Cuál reformula con alcance limitado «La lengua une a las familias»?", "Gloria (inventada) cuenta que recibe audios de su abuelo en esa lengua", "La lengua une a casi todas las familias de los pueblos, como se ve en el caso de Gloria", "Está probado que los audios unen a las familias", "Se limita a lo que una persona cuenta."),
        ex(RN + " ¿Cuáles de estos datos NO informa la cita? 1) la lengua; 2) cómo se pronuncia; 3) el significado glosado; 4) en qué situaciones se usa. Escribe los números.", "2 y 4", "La fila solo glosa el significado y da la fuente."),
    ],
    Z=[
        mc("Dos testimonios del mismo lugar dicen cosas opuestas sobre usar la lengua en la calle. ¿Qué concluyes?", "Hay experiencias distintas y se informan ambas", "Uno de los dos necesariamente está mintiendo", "Vale el de la persona de más edad", "Ningún testimonio representa a todos."),
        ex("Verdadero o falso: «Traducir palabra por palabra conserva siempre todo el sentido».", "Falso", "Las lenguas no calzan una a una."),
    ],
    D=[
        mc("¿Qué resumen de Gloria y Darío conserva de quién es cada experiencia?", "Gloria escucha audios y quiere aprender; Darío habla con su tía y traduce", "Gloria y Darío traducen para sus familias y quieren aprender en un taller", "Las personas jóvenes escuchan audios y traducen para sus parientes", "No mezcla ni generaliza las experiencias."),
        mc("¿Qué pregunta a Gloria le deja decidir qué contar?", "¿Quieres contar qué te gustaría aprender?", "¿Por qué todavía no hablas la lengua?", "¿Verdad que te da vergüenza responder?", "Es abierta y permite no responder."),
    ],
    context=[
        mc("Una página muestra «frases indígenas» sin autor ni lengua. ¿La usas en tu trabajo?", "No, porque no se puede verificar lengua, fuente ni permiso", "Sí, porque está publicada y varias personas la comparten", "Sí, si aclaro que las frases suenan auténticas", "Podrían ser erróneas o inventadas."),
    ],
    selfcheck=[
        ex("Verdadero o falso: «Un testimonio muestra la experiencia de quien lo cuenta, no la de todo un pueblo».", "Verdadero", "Su alcance es individual."),
        mc("Con glosas sueltas de un diccionario, componer oraciones:", "no corresponde sin hablantes", "es una buena forma de aprender solo", "da frases correctas", "Se necesita conocer la lengua en uso."),
        mc("Una glosa es:", "una explicación breve de una palabra", "una traducción completa de sus usos", "un testimonio personal", "No agota el sentido."),
    ],
    task=T("Con el testimonio de Gloria o de Darío, haz una tabla de tres columnas: dicho, inferencia, pregunta pendiente.",
           "Dicho: traduce para su tía. Inferencia: ella confía en él. Pendiente: ¿qué palabras le cuestan explicar?",
           ["separa columnas", "infiere con apoyo", "pregunta abierta"], ["tabla"], ["inventar palabras de la lengua de la casa"], "Comprobar la pista de cada inferencia."),
    reinforce="Anota dos datos del testimonio de Darío.",
    extend="Escribe un testimonio inventado sobre una palabra que solo se usa en un grupo tuyo, como un apodo de equipo.",
)

L(
    OA, 3, materials=MAT,
    use="Aprenderé a relacionar lengua, identidad, memoria y vida actual. Sirve para entender qué se pierde y qué se fortalece cuando una lengua se usa o deja de usarse.",
    prior=["Sé leer testimonios con límites.", "Distingo causa y consecuencia."],
    explain=[
        "Una lengua se relaciona con la identidad porque ayuda a reconocerse en un grupo; con la memoria porque guarda maneras de contar lo vivido; y con la vida actual porque sirve para saludar, bromear, enseñar o escribir un mensaje hoy.",
        "Cuando una lengua se usa poco, no es porque «valga menos». Suele haber causas sociales: falta de espacios, vergüenza provocada por discriminación, o ausencia en escuelas y medios. Cuando se abren espacios, se puede revitalizar.",
        "No hay que exigir a una persona que hable para reconocer su pertenencia. Hay quienes no la aprendieron y no por eso dejan de ser parte. Tampoco la escuela puede decidir quién es o no es de un pueblo.",
    ],
    vocab=[("identidad", "forma en que alguien se reconoce"), ("memoria", "lo que un grupo recuerda y transmite"), ("revitalización", "acciones para que una lengua se use más"), ("discriminación lingüística", "trato injusto por la forma o lengua que se habla")],
    worked=[
        W("Causa y efecto", "Caso (inventado): a un niño se le burlaban por hablar en su lengua y dejó de hacerlo en la escuela.", ["Causa: las burlas.", "Efecto: dejó de usarla en ese lugar."], "El menor uso se explica por discriminación, no por menor valor de la lengua."),
        W("Una acción de revitalización", T1, ["Hay un taller los sábados.", "Gloria quiere aprender más allí."], "El taller abre un espacio de aprendizaje."),
    ],
    mistakes=[
        M("Pensar que quien no habla la lengua ya no pertenece a su pueblo.", "Se iguala pertenencia con habla.", "La pertenencia no se mide con una prueba."),
        M("Decir que las lenguas desaparecen solas.", "No se miran las causas.", "Busca espacios, trato e instituciones."),
    ],
    R=[
        ex("¿Cómo se llama el conjunto de acciones para que una lengua se use más?", "Revitalización", "Busca aumentar su uso."),
        ex("¿Qué causa de menor uso aparece en el ejemplo de las burlas?", "La discriminación", "El niño dejó de hablar por las burlas."),
        ex(T1 + " ¿Qué espacio de aprendizaje menciona?", "El taller de los sábados", "Es donde quiere aprender."),
    ],
    C=[
        mc("¿Cuál relación entre lengua y memoria es correcta?", "Con la lengua se pueden contar y transmitir experiencias", "La lengua borra los recuerdos", "La memoria de un grupo se transmite sin que las palabras intervengan nunca", "Transmitir pasa en parte por hablar."),
        mc("¿Cuál acción favorece el uso de una lengua?", "Abrir espacios donde hablarla sea bienvenido", "Corregir en público cada error de quien la habla", "Prohibirla en el recreo", "Los espacios seguros animan a usarla."),
        mc("¿Una persona que no habla la lengua de su pueblo deja de pertenecer?", "No, la pertenencia no depende solo de hablarla", "Sí, de inmediato", "Sí, sobre todo si además vive en la ciudad y no en el campo", "Hay muchas historias por las que no se aprendió."),
    ],
    A=[
        mc("Caso (inventado): una radio agrega diez minutos semanales en una lengua originaria. ¿Qué efecto se puede plantear con prudencia?", "Podría dar más ocasiones de escucharla; habría que comprobarlo", "La lengua quedará revitalizada por completo en un año gracias a esos diez minutos", "Todos los oyentes aprenderán a hablarla", "Es un efecto posible, no una certeza."),
        mc("¿Cuál reemplaza «La lengua se perdió porque no sirve» por causas sociales?", "Su uso puede bajar por falta de espacios o por trato injusto", "Su uso baja porque otras lenguas son mejores", "Su uso baja porque sus propios hablantes no tienen interés en conservarla", "No culpa a la lengua ni a sus hablantes."),
        mc(T2 + " ¿Qué oración une lengua y vínculo familiar sin exceder el testimonio?", "Según el testimonio, usa esa lengua para conversar con su tía", "Según el testimonio, sin esa lengua no tendría familia", "Según el testimonio, toda su familia la habla siempre", "Se limita a lo que Darío cuenta."),
    ],
    Z=[
        mc("¿Por qué enseñar solo palabras sueltas no basta para revitalizar una lengua?", "Porque también hacen falta ocasiones de usarla para conversar", "Porque las palabras sueltas no se pueden recordar jamás", "Porque una lengua se aprende solo escribiéndola", "El vocabulario aislado no crea uso."),
        ex("Verdadero o falso: «Un joven que escribe mensajes de teléfono en su lengua originaria está abandonando su cultura».", "Falso", "Usa la lengua en un medio actual: eso muestra que está viva."),
    ],
    D=[
        ex("Caso (inventado) de burlas. Ordena la cadena: 1) se usa menos la lengua en la escuela; 2) hay burlas; 3) el niño prefiere callar. Luego elige la respuesta: a) reglas de respeto; b) prohibir la lengua.", "2, 3, 1; a", "La causa es la discriminación y se responde protegiendo el uso."),
        mc("¿Qué acción escolar no obliga a hablar ni a declarar el origen?", "Un rincón voluntario con audios autorizados para escuchar", "Una prueba oral para saber quién pertenece a un pueblo", "Pedir a quienes tienen apellidos indígenas que expongan", "Es voluntaria y respeta permisos e intimidad."),
    ],
    context=[
        mc("Alguien imita burlonamente una lengua en tu escuela. ¿Qué haces?", "Pido que se detenga y aviso a un adulto", "Me río bajito para no crear un problema", "Pido a un compañero indígena que se defienda", "La burla daña y desalienta el uso; no se le carga a la persona afectada."),
    ],
    selfcheck=[
        ex("Verdadero o falso: «Una lengua puede usarse hoy en mensajes, bromas y enseñanza».", "Verdadero", "No pertenece solo al pasado."),
        mc("El menor uso de una lengua se explica mejor por:", "causas sociales, como falta de espacios", "que vale menos que otras", "que sus hablantes dejaron de quererla por su cuenta", "Evita culpar a la lengua o a las personas."),
        mc("Quien no habla la lengua de su pueblo:", "no por eso deja de pertenecer", "queda fuera de él", "debe demostrar su origen", "La pertenencia no se mide con una prueba."),
    ],
    task=T("Crea un mapa que una la lengua con identidad, memoria y vida actual, usando los testimonios inventados y una causa de menor uso.",
           "Identidad: Gloria quiere aprender; memoria: audios del abuelo; actual: teléfono; causa: pocas ocasiones de hablarla (hipótesis).",
           ["tres relaciones", "causa social", "marca hipótesis"], ["mapa"], ["afirmar pertenencias o cifras"], "Pedir que distinga dato de hipótesis en el mapa."),
    reinforce="Une: burla con menor uso; taller con más uso.",
    extend="Piensa un espacio de tu escuela donde distintas lenguas serían bienvenidas.",
)

L(
    OA, 4, materials=MAT,
    use="Aprenderé a escribir una respuesta propia sobre la importancia de una lengua, apoyada en fuentes atribuidas. Sirve para opinar con evidencia y respeto.",
    prior=["Sé relacionar lengua, identidad y memoria.", "Sé citar."],
    explain=[
        "Una respuesta atribuida tiene una idea principal, evidencias con autor y fuente, tu explicación y un límite. «Mi idea es…», «según…», «esto muestra…», «no puedo saber…».",
        "Las evidencias pueden ser un testimonio o una glosa citada. Nunca inventes una frase en lengua originaria para adornar el texto: un adorno falso daña más que no poner nada.",
        "Tu opinión puede ser firme sin pretender hablar por un pueblo. Puedes decir por qué te parece importante que haya espacios para usar una lengua y dejar que sus hablantes digan qué significa para ellos.",
    ],
    vocab=[("idea principal", "lo que quieres sostener"), ("evidencia", "dato que apoya la idea"), ("límite", "lo que tu respuesta no puede afirmar"), ("adorno falso", "elemento inventado para que parezca auténtico")],
    worked=[
        W("Armar la respuesta", "Idea: importa abrir espacios de práctica. Evidencia: " + T1, ["Cita: Gloria quiere aprender en el taller.", "Explica: sin espacio no tendría dónde hacerlo."], "Importa abrir espacios: según Gloria (inventada), quiere aprender en el taller; sin él le costaría más."),
        W("Agregar un límite", "¿Qué no demuestra el testimonio?", ["Es una sola voz.", "No informa cuántos quieren lo mismo."], "No permite saber qué quiere todo su grupo."),
    ],
    mistakes=[
        M("Poner un saludo inventado al comienzo del texto.", "Se busca que suene auténtico.", "Escribe en castellano o cita una fuente."),
        M("Citar sin decir de quién.", "Se da por sabido.", "Agrega autor o fuente."),
    ],
    R=[
        ex("¿Qué cuatro partes tiene la respuesta atribuida?", "Idea, evidencia, explicación y límite", "Así se organiza el texto."),
        ex("Al explicar por qué importa una lengua, ¿qué cumple el papel de evidencia?", "Un dato que apoya la idea", "Sin ella queda solo opinión."),
        ex(MZ + " ¿Quién publica la fuente citada?", "El Mineduc", "Aparece en el paréntesis de la cita."),
    ],
    C=[
        mc("¿Cuál oración tiene idea y evidencia atribuida?", "Importa enseñar: según Gloria (inventada), quiere aprender más", "Todas las personas aman las lenguas y por eso es evidente que importa enseñarlas", "Las lenguas son lindas", "Une postura con una voz concreta."),
        mc("¿Cuál es un adorno falso?", "Una frase en una lengua inventada para el afiche", "Una cita con página del programa", "Un testimonio inventado que lleva un rótulo que dice que es inventado", "Se presenta como auténtico lo que no lo es."),
        mc("¿Qué frase marca un límite?", "Esto no permite saber lo que piensan otros hablantes", "Esto es evidente y vale para cualquier hablante de la lengua", "No hay duda posible", "Declara el alcance."),
    ],
    A=[
        mc("Idea: traducir exige explicar. ¿Qué evidencia atribuida la apoya?", "Darío (inventado) cuenta que a veces explica una palabra con una frase", "Todo el mundo sabe que traducir entre dos lenguas cualesquiera es siempre algo muy difícil", "Gloria (inventada) cuenta que asiste a un taller los sábados", "Es una voz concreta y se relaciona con la idea."),
        mc("¿Cuál corrige «Rimay demuestra que todos los pueblos valoran hablar»?", "La glosa solo informa que en quechua significa «" + voz(7, "quechua", "Rimay")[1].rstrip(".") + "»", "La glosa muestra que los pueblos quechuas valoran hablar más que otros", "La glosa prueba que en las lenguas originarias se usa la misma palabra", "La evidencia no alcanza para hablar de valores ni de todos."),
        mc("¿Qué idea principal sobre las lenguas originarias es una postura acotada?", "Abrir espacios de uso puede ayudar a quienes quieran hablarlas", "Todas las personas del país deben aprender a hablar obligatoriamente una lengua originaria", "Las lenguas originarias son las más bellas del mundo", "Es defendible con evidencia y no habla por todos."),
    ],
    Z=[
        ex("Verdadero o falso: «Un texto con muchas palabras originarias sin fuente es necesariamente más respetuoso que uno en castellano».", "Falso", "Podría difundir errores o apropiarse de lo que no entiende."),
        mc("¿Qué apoya mejor una respuesta sobre experiencias con la lengua?", "Dos testimonios distintos, cada uno atribuido", "Un mismo testimonio citado dos veces", "Una frase sin autor repetida en varias páginas", "Dos voces muestran más de una experiencia."),
    ],
    D=[
        ex("Ordena como idea, evidencia, explicación y límite: 1) «Sin el taller tendría menos ocasiones»; 2) «No sé si otras personas desean lo mismo»; 3) «Los espacios de práctica importan»; 4) «Gloria (inventada) quiere aprender en un taller».", "3, 4, 1, 2", "Cada oración cumple una parte de la respuesta atribuida."),
        mc("Alguien objeta: «Basta con el castellano». ¿Qué respuesta dialoga sin descalificar?", "Usar otra lengua no quita el castellano y puede importar a una familia", "Quien dice eso demuestra que no entiende nada del tema y que mejor no debería opinar", "Tiene razón, así que retiro mi idea sin explicar", "Responde con una razón y respeta a quien objeta."),
    ],
    context=[
        mc("Para un día de las lenguas te piden un cartel breve. ¿Cuál es respetuoso y no inventa nada?", "Hay programas escolares de aymara, quechua, mapuzugun y rapa nui", "El idioma indígena de nuestros antepasados vive todavía en cada corazón del país", "Saluda hoy en indígena con la frase que más te guste", "Nombra las lenguas y usa un hecho seguro."),
    ],
    selfcheck=[
        mc("La parte que dice lo que no puedo afirmar es:", "el límite", "la evidencia", "la idea principal", "Muestra honestidad sobre el alcance."),
        ex("Verdadero o falso: «Se puede inventar un saludo para que el texto parezca auténtico».", "Falso", "Un adorno falso difunde errores."),
        mc("Una opinión propia sobre una lengua:", "puede ser firme sin hablar por un pueblo", "debe presentarse como lo que piensan todos", "no necesita ninguna evidencia", "Se sostiene con razones y deja hablar a los hablantes."),
    ],
    task=T("Escribe una columna escolar de 6 a 10 líneas: ¿por qué importa una lengua para quienes la usan? Apóyate en un testimonio inventado o una cita, y cierra con un límite.",
           "Para Darío (inventado), la lengua es parte de su vida con su tía… No puedo afirmar que sea igual para todos.",
           ["idea clara", "evidencia atribuida", "límite", "sin inventar lengua"], ["columna"], ["generalizar a todos los pueblos"], "Subrayar la evidencia y verificar su fuente."),
    reinforce="Escribe solo la idea principal y una evidencia.",
    extend="Intercambia columnas y marca en la de tu compañero una afirmación sin respaldo.",
)

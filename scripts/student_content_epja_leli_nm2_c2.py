"""Lengua y Literatura EPJA Media Nivel 2, módulo 3: OAD-10, analizar críticamente una publicación de una red social. Publicaciones inventadas y descritas."""
from __future__ import annotations

from epja_leli_nm2_c_common import build

O = "EPJA-LELI-NM2-OAD-10"

F1 = ("Publicación (inventada) en una red social, cuenta «Barrio Despierto»: foto de una vereda con escombros y el texto «Así nos tiene el municipio. ¿Hasta cuándo? Comparte si te da rabia». "
      "La foto no tiene fecha ni calle. Marcas de la publicación: 340 «me gusta» y 120 compartidos. Primer comentario, de «Lalo_77»: «Esa foto es del año pasado, ya la limpiaron».")

F2 = ("Publicación (inventada) del perfil «Camila Ruiz · entrenadora»: «Mi rutina me cambió la vida y puede cambiar la tuya. #SinExcusas #Disciplina». Bajo el texto, en letra pequeña: «Publicidad pagada por Bebidas Brío (marca ficticia)». "
      "La foto muestra a Camila sonriendo, al amanecer, con una botella de la marca en la mano.")

F3 = ("Publicación (inventada) del medio digital «La Plaza»: imagen de una mujer de 58 años soldando, con casco levantado. Titular: «Nunca es tarde: rompiendo moldes en el taller». "
      "Texto: «“Me decían que esto no era para mí”, cuenta Olga Fuentes, quien terminó un curso de soldadura. Cada vez más mujeres desafían los viejos prejuicios». Etiquetas: #Oficios #SinMoldes.")

F4 = ("Publicación (inventada) de la cuenta «Pymes con Garra»: dibujo de dos relojes. Uno marca las 05:00 junto a una persona de traje y la palabra «ÉXITO»; el otro marca las 09:00 junto a una persona en pijama y la palabra «excusas». Texto: «Tú decides quién quieres ser». "
      "Comentarios: Rita: «Yo salgo del turno de noche a las 07:00, ¿soy una excusa?». Teo: «Totalmente de acuerdo, el que quiere puede».")

F5 = ("Mensaje reenviado (inventado) en un grupo de vecinos: «URGENTE!!! El agua de la llave está contaminada, un primo que trabaja allá lo confirmó. NO la tomen. Reenvía a todos antes de que lo borren». No indica fecha, comuna ni nombre. "
      "En la cuenta oficial de la empresa ficticia Aguas del Valle, con fecha de hoy: «No hay alertas vigentes en la comuna. Consultas en nuestro canal de atención».")

F6 = ("Publicación (inventada) de la cuenta «Ahorra Fácil Chile»: video descrito: un joven en un auto dice «Antes no llegaba a fin de mes; hoy gano desde el sillón. Cupos limitados, escribe QUIERO». Texto: «Método comprobado por miles». "
      "No muestra datos, nombre de la empresa ni condiciones. En comentarios, tres cuentas sin foto repiten: «A mí me funcionó».")

build(
    O, 1, F1,
    use="Hoy parto de mi experiencia con mensajes que circulan en el teléfono y observo qué muestra y qué calla una publicación.",
    prior=["Recibo mensajes y publicaciones.", "Sé que no todo lo que circula es cierto.", "Distingo hecho y valoración."],
    explain=[
        "Quizá usas redes sociales, o recibes lo que otros reenvían. En ambos casos eres audiencia. Una publicación combina texto, imagen, etiquetas, reacciones y comentarios, y todo eso influye en cómo se entiende.",
        "Analizar críticamente no es desconfiar de todo. Es detenerse antes de reaccionar y preguntar: ¿quién publica?, ¿qué quiere que sienta o haga?, ¿qué se puede comprobar?, ¿qué falta?",
        "Las cifras de «me gusta» y de compartidos indican cuánta gente reaccionó, no si el contenido es verdadero. Una foto sin fecha ni lugar puede ser real y, aun así, no mostrar lo que ocurre hoy.",
    ],
    vocab=[("publicación", "contenido que una cuenta muestra en una red"), ("reacción", "marca de respuesta, como «me gusta»"), ("compartir", "reenviar un contenido a otras personas"), ("lectura crítica", "leer preguntando quién, para qué y con qué respaldo")],
    worked=[
        ("Separar lo visible de lo afirmado", "Foto de una fila y el texto «Siempre es así».", ["La foto muestra una fila en un momento.", "«Siempre» afirma algo que una sola foto no prueba."], "La imagen no basta para sostener «siempre»"),
        ("Reconocer lo que se pide", "«Etiqueta a quien necesita ver esto».", ["El verbo pide una acción: etiquetar.", "Esa acción difunde la publicación."], "Busca que la audiencia amplíe su alcance"),
    ],
    mistakes=[("Creer que algo es cierto porque tiene muchas reacciones.", "La popularidad no comprueba los hechos.", "Busca fecha, lugar y una fuente identificable."),
              ("Reenviar antes de leer los comentarios o revisar la fecha.", "Puedes difundir algo antiguo o falso.", "Detente y revisa antes de compartir.")],
    T=[
        ("abc", "{F} ¿Qué cuenta publica?", "«Barrio Despierto»", "«Lalo_77»", "El municipio", "La publicación pertenece a esa cuenta; Lalo solo comenta."),
        ("{F} ¿Cuántas veces fue compartida? Escribe el número.", "120", "La publicación registra ciento veinte compartidos."),
        ("abc", "{F} ¿Qué emoción busca provocar el texto?", "Rabia", "Calma", "Nostalgia", "Pide compartir «si te da rabia», nombrando la emoción."),
        ("abc", "{F} ¿Qué dato falta para saber si el problema está ocurriendo?", "La fecha y la calle de la foto", "El color de los escombros", "El número de seguidores de Lalo", "Sin fecha ni lugar no se puede comprobar la situación actual."),
        ("ab", "{F} ¿Los 340 «me gusta» prueban que los escombros siguen allí?", "No, solo muestran que hubo reacciones", "Sí, porque son muchas personas de acuerdo", "Reaccionar no equivale a haber comprobado el hecho."),
        ("abc", "{F} ¿Qué aporta el comentario de Lalo_77?", "Una versión distinta que habría que verificar", "La prueba definitiva de que la foto es falsa", "Un apoyo a la rabia de la publicación", "Contradice la actualidad de la foto, pero tampoco entrega respaldo."),
        ("abc", "{F} ¿Qué idea implícita contiene «Así nos tiene el municipio»?", "Que el municipio es responsable de los escombros", "Que el municipio limpió la vereda ayer", "Que los escombros pertenecen a la cuenta", "La frase atribuye la situación al municipio sin demostrarlo."),
        ("{F} Copia el verbo con que la publicación pide una acción.", "Comparte", "El verbo en imperativo pide difundir el contenido."),
        ("abc", "{F} Antes de compartir, ¿qué conviene hacer?", "Verificar fecha y lugar o preguntar a la cuenta", "Compartir de inmediato y corregir mañana si alguien reclama", "Sumar un comentario con más rabia", "Comprobar primero evita difundir información desactualizada."),
        ("abc", "{F} ¿Cuál es la lectura más crítica?", "Puede haber un problema real, pero la publicación no permite saber si sigue ni quién responde", "Es mentira, porque un comentario asegura que ya limpiaron y quien comenta siempre sabe más que la cuenta", "Es verdad, porque se ve una foto y las fotos no engañan", "Distingue lo posible de lo comprobado sin aceptar ni rechazar de golpe."),
        ("ab", "{F} ¿Cuál reescritura informa mejor?", "«Escombros en calle Uno, foto de hoy; ¿alguien más los reportó?»", "«Qué vergüenza de municipio, así nos tiene todos los días, compartan todos»", "Agrega lugar y momento y reemplaza la rabia por una consulta."),
        ("abc", "{F} ¿Quién es probablemente la audiencia de «Barrio Despierto»?", "Vecinas y vecinos preocupados por su entorno", "Turistas que buscan hoteles", "Especialistas en construcción de otros países", "El nombre y el tema apuntan a la comunidad cercana."),
        ("{F} ¿La palabra «¿Hasta cuándo?» pide un dato o expresa un reclamo?", "Expresa un reclamo", "Es una pregunta retórica que manifiesta cansancio."),
    ],
    ctx=("abc", "Te llega la foto de un bus lleno con el texto «Así viajamos todos los días». ¿Qué te preguntas?", "Qué recorrido, qué hora y qué fecha tiene la foto", "Cuántos asientos y puertas suele tener un bus de ese tipo", "Si la persona que la envía es simpática", "Esos datos permiten saber si la foto sostiene el «todos los días»."),
    sc=[("En Lengua y Literatura: ¿qué miden los «me gusta»?", "Reacciones, no veracidad", "Cualquier contenido puede recibir apoyo sin ser cierto."),
        ("En Lengua y Literatura: nombra dos datos que revisar en una foto compartida.", "Fecha y lugar", "Ambos permiten situar y comprobar lo que se muestra."),
        ("En Lengua y Literatura: ¿qué partes puede tener una publicación?", "Texto, imagen, etiquetas, reacciones y comentarios", "Todas ellas influyen en la lectura del mensaje.")],
    op=("{F} Escribe en seis líneas qué se puede comprobar, qué no, qué emoción busca y qué harías antes de compartirla.",
        "Se puede ver que hay escombros en una foto. No se sabe dónde ni cuándo. Busca rabia. Antes de compartir preguntaría la fecha a la cuenta.",
        ["distingue lo comprobable de lo afirmado", "nombra la emoción buscada", "propone una verificación concreta"],
        ["respuesta escrita de seis líneas"], ["declararla falsa sin pruebas", "no decir qué falta"],
        "Pregúntate: ¿qué vi realmente y qué supuse?"),
    reinforce="Haz dos columnas, «se ve» y «se afirma», con la publicación.",
    extend="Inventa una publicación responsable sobre el mismo problema, con los datos que faltaban.",
)

build(
    O, 2, F2,
    use="Hoy aprendo palabras para analizar redes: emisor, voces, etiqueta, patrocinio e identidad digital.",
    prior=["Observo texto e imagen.", "Reconozco el propósito de un anuncio.", "Distingo identidad discursiva."],
    explain=[
        "En una red, el emisor construye una identidad con su nombre, su foto, sus palabras y sus etiquetas. «Camila Ruiz · entrenadora» se presenta como alguien que sabe de ejercicio. Esa presentación influye en la confianza.",
        "Una etiqueta o hashtag es una palabra precedida por # que agrupa publicaciones y resume una idea. A veces la etiqueta instala un juicio: #SinExcusas supone que quien no entrena se excusa.",
        "Contenido patrocinado es el que alguien paga para que se difunda. No es lo mismo recomendar por experiencia que recomendar por contrato. Saber quién paga ayuda a entender el propósito. Aquí no se evalúa la salud de ninguna rutina ni bebida.",
    ],
    vocab=[("emisor", "cuenta o persona que publica"), ("etiqueta (hashtag)", "palabra con # que agrupa y resume"), ("patrocinado", "contenido pagado por alguien para difundirlo"), ("identidad digital", "imagen de sí construida en la red")],
    worked=[
        ("Leer una etiqueta", "Foto de una bicicleta con #CiudadParaTodos.", ["La etiqueta agrupa la foto con una causa.", "Sugiere que usar bicicleta ayuda a todos."], "La etiqueta agrega una postura a la imagen"),
        ("Reconocer el patrocinio", "«Me encanta esta crema. Colaboración pagada».", ["Hay un pago declarado.", "La opinión tiene además un propósito comercial."], "Es una recomendación publicitaria"),
    ],
    mistakes=[("Leer una publicidad pagada como un consejo desinteresado.", "El aviso en letra pequeña cambia el propósito.", "Busca palabras como «publicidad» o «colaboración pagada»."),
              ("Tomar un título profesional escrito en el perfil como comprobado.", "Cualquiera puede escribirlo en su cuenta.", "Trátalo como presentación mientras no haya respaldo.")],
    T=[
        ("abc", "{F} ¿Quién paga la publicación?", "Bebidas Brío", "La audiencia", "Un gimnasio municipal", "La letra pequeña declara el pago de la marca."),
        ("{F} Copia la primera etiqueta de la publicación.", "#SinExcusas", "Es la primera palabra precedida del signo numeral."),
        ("abc", "{F} ¿Qué identidad digital construye Camila?", "La de una entrenadora disciplinada y entusiasta", "La de una vendedora de autos usados", "La de una periodista que investiga bebidas", "El nombre del perfil, la foto y las etiquetas apuntan a eso."),
        ("abc", "{F} ¿Cuál es el propósito comercial?", "Que la audiencia asocie la marca con una vida mejor", "Informar el horario de una clase gratuita al amanecer para el barrio", "Reclamar por el precio de las bebidas", "Muestra la botella junto a un relato de cambio positivo."),
        ("ab", "{F} ¿La botella en la foto es un detalle casual?", "No, es parte de la publicidad pagada", "Sí, porque Camila no la menciona en el texto", "Hay un pago declarado, así que su presencia tiene un propósito."),
        ("abc", "{F} ¿Qué idea implícita transmite #SinExcusas?", "Que quien no sigue una rutina está poniendo excusas", "Que las bebidas son indispensables solo para quienes entrenan de noche", "Que Camila no entrena en las mañanas", "Convierte cualquier razón para no hacerlo en una excusa."),
        ("abc", "{F} ¿Por qué «me cambió la vida» es vago?", "Porque no dice qué cambió ni cómo comprobarlo", "Porque usa un verbo en pasado y lo pasado no puede contarse", "Porque lo dice una persona sonriendo", "La frase no precisa ningún efecto observable."),
        ("{F} ¿Qué aparece en letra pequeña: la etiqueta o el aviso de pago?", "El aviso de pago", "El dato del patrocinio queda poco visible bajo el texto."),
        ("abc", "{F} ¿Qué recurso visual refuerza la idea de disciplina?", "La escena al amanecer", "El tamaño de la letra pequeña", "El nombre de la marca ficticia", "Madrugar se asocia con constancia y esfuerzo."),
        ("abc", "{F} ¿Por qué ubicar el pago en letra pequeña puede influir?", "Porque la audiencia puede leerlo como consejo personal sin notar el contrato", "Porque la letra pequeña vuelve falsa toda la foto y también lo que Camila cuenta de su rutina", "Porque nadie puede leer la publicación completa", "El orden visual deja en segundo plano el interés comercial."),
        ("abc", "{F} Alguien dice: «Es entrenadora, así que la bebida es buena para mí». ¿Qué respondes?", "Un perfil y un pago no prueban eso; si hay dudas de salud, se consulta a un profesional", "Tiene razón, porque una entrenadora no aceptaría publicidad de algo que no fuera bueno para cualquiera", "La bebida es mala, porque toda publicidad miente", "Ni la presentación ni el patrocinio demuestran un efecto en la salud."),
        ("ab", "{F} ¿Qué texto sería más transparente?", "«Publicidad pagada por Brío: esta es mi rutina»", "«No es publicidad, solo amo esta botella»", "Declara el pago al comienzo y no lo esconde."),
        ("{F} Escribe la palabra del vocabulario que nombra un contenido pagado.", "Patrocinado", "Así se llama el contenido difundido a cambio de pago."),
    ],
    ctx=("abc", "Un conocido publica «La mejor ferretería, vayan» y es su empleado. ¿Qué conviene saber al leerlo?", "Que trabaja allí, porque eso orienta su recomendación", "Que las ferreterías suelen abrir temprano en los barrios", "Que usó signos de exclamación", "El vínculo del emisor ayuda a entender su propósito."),
    sc=[("En Lengua y Literatura: ¿qué es un contenido patrocinado?", "El que alguien paga para difundir", "El pago agrega un propósito comercial al mensaje."),
        ("En Lengua y Literatura: ¿qué puede hacer una etiqueta?", "Agrupar y sumar un juicio al mensaje", "Resume una idea y puede orientar la lectura."),
        ("En Lengua y Literatura: ¿un perfil prueba lo que dice de sí?", "No, es una presentación", "Lo escrito por la propia cuenta necesita respaldo.")],
    op=("{F} Explica en cinco a siete líneas la identidad que construye Camila y cómo el patrocinio cambia tu lectura. Usa las palabras emisor, etiqueta y patrocinado.",
        "El emisor se muestra como entrenadora constante. La etiqueta #SinExcusas juzga a quien no entrena. Al saber que es patrocinado, leo el relato como publicidad de la bebida.",
        ["usa las tres palabras correctamente", "cita elementos de la publicación", "explica el efecto del patrocinio"],
        ["explicación escrita"], ["dar consejos de salud", "ignorar el aviso de pago"],
        "Subraya las tres palabras de vocabulario y revisa que tengan sentido en tu frase."),
    reinforce="Escribe tres etiquetas inventadas y di qué idea instala cada una.",
    extend="Describe cómo te presentarías en un perfil laboral y qué elementos darían respaldo a lo que dices.",
)

build(
    O, 3, F3,
    use="Hoy analizo paso a paso: separo las voces, recojo pistas, sitúo el contexto e integro un análisis.",
    prior=["Reconozco emisor y etiquetas.", "Distingo citas de comentarios.", "Identifico palabras valorativas."],
    explain=[
        "Paso uno: diferencia las voces. En una publicación pueden hablar el medio, la persona entrevistada y quienes comentan. Las comillas ayudan a saber qué dijo textualmente alguien y qué agrega el medio.",
        "Paso dos: recoge pistas, como sustantivos, adjetivos y expresiones que valoran. Paso tres: sitúa el contexto: qué medio es, a quién le habla y qué debate social existe sobre el tema.",
        "Paso cuatro: integra. Escribe qué postura tiene el medio, con qué pistas lo demuestra, qué propósito explícito e implícito reconoces y qué dato faltaría para evaluar lo que afirma en general.",
    ],
    vocab=[("voz", "quien habla dentro de un texto"), ("cita textual", "palabras exactas de alguien, entre comillas"), ("pista", "palabra o detalle que apoya una interpretación"), ("integrar", "unir lo observado en una explicación")],
    worked=[
        ("Separar voces", "«“No doy abasto”, dice Pedro. La falta de personal es evidente».", ["Entre comillas habla Pedro.", "La segunda oración la agrega el medio."], "Dos voces: Pedro y el medio"),
        ("De la pista a la postura", "Un titular llama «valientes» a quienes emprenden.", ["Pista: el adjetivo «valientes».", "Ese adjetivo elogia."], "El medio se muestra favorable a quienes emprenden"),
    ],
    mistakes=[("Atribuir al entrevistado lo que escribió el medio.", "Se mezclan voces y se le adjudica una opinión.", "Revisa dónde se abren y cierran las comillas."),
              ("Tomar un caso como prueba de una tendencia.", "La historia de una persona no dice cuántas hay.", "Pide un dato que respalde «cada vez más».")],
    T=[
        ("abc", "{F} ¿Qué voz aparece entre comillas?", "La de Olga Fuentes", "La del medio La Plaza", "La de quienes comentan", "Las comillas encierran lo que ella cuenta."),
        ("{F} ¿Qué oficio aprendió Olga?", "Soldadura", "El texto dice que terminó un curso de soldadura."),
        ("abc", "{F} ¿De quién es la frase «Cada vez más mujeres desafían los viejos prejuicios»?", "Del medio", "De Olga", "De un comentario", "Está fuera de las comillas y la agrega la redacción."),
        ("abc", "{F} ¿Qué expresión del titular elogia romper con lo esperado?", "«Rompiendo moldes»", "«En el taller»", "«Es tarde»", "«Romper moldes» presenta el cambio como algo positivo."),
        ("abc", "{F} ¿Qué adjetivo del texto valora negativamente las ideas que se oponen?", "«Viejos»", "«Cada»", "«Más»", "«Viejos prejuicios» las muestra como superadas e injustas."),
        ("ab", "{F} ¿Cuál es el posicionamiento del medio?", "Favorable a que mujeres ejerzan oficios como este", "Neutral, porque informa un curso sin valorarlo", "El titular y los adjetivos muestran apoyo claro."),
        ("abc", "{F} ¿Qué aporta la imagen de Olga soldando con el casco levantado?", "Muestra su rostro y su capacidad en plena labor", "Prueba cuántas mujeres sueldan en el país", "Enseña las normas de seguridad del oficio", "La foto personaliza el relato y la presenta competente."),
        ("abc", "{F} ¿Qué afirmación necesitaría un dato de respaldo?", "«Cada vez más mujeres»", "«Terminó un curso»", "«Me decían que esto no era para mí»", "Es una tendencia y no se prueba con un solo caso."),
        ("{F} ¿Cuántos años tiene la mujer de la imagen? Escribe el número.", "58", "La descripción de la imagen indica su edad."),
        ("abc", "{F} ¿Cuál es el propósito implícito más probable?", "Cuestionar la idea de que hay oficios solo para algunos", "Vender máquinas y cursos de soldar a quienes ya trabajan en talleres", "Advertir que soldar es demasiado difícil", "El titular y la etiqueta #SinMoldes apuntan a esa idea."),
        ("abc", "{F} ¿Cuál integración está bien hecha?", "El medio apoya el cambio («rompiendo moldes») y usa el caso de Olga, aunque no da cifras", "Olga afirma que cada vez más mujeres sueldan y el medio lo confirma entregando las cifras de todo el país", "La publicación es neutral porque solo cuenta que alguien hizo un curso", "Une postura, pista, recurso y vacío sin confundir las voces."),
        ("ab", "{F} Si el titular fuera «¿Soldar a los 58? Qué ocurrencia», ¿qué cambiaría?", "El medio pasaría a burlarse o dudar de la decisión", "Nada, porque la foto seguiría siendo la misma", "El titular orienta cómo se lee la imagen y el relato."),
        ("{F} ¿Con qué signo se marca la cita textual de Olga?", "Con comillas", "Las comillas señalan sus palabras exactas."),
    ],
    ctx=("abc", "Una publicación dice: «“Esperé tres horas”, relata un usuario. El servicio está colapsado». ¿Qué está comprobado?", "Solo que un usuario relata haber esperado; el colapso es afirmación de la publicación", "Que el servicio está colapsado todo el año, porque un usuario esperó tres horas", "Que el usuario afirma que el servicio funciona bien", "Separa el testimonio individual de la conclusión del emisor."),
    sc=[("En Lengua y Literatura: nombra los cuatro pasos del análisis de una publicación.", "Voces, pistas, contexto e integración", "Esa secuencia ordena la lectura antes de juzgar."),
        ("En Lengua y Literatura: ¿para qué sirven las comillas?", "Para marcar palabras textuales de alguien", "Permiten saber qué voz dice cada cosa."),
        ("En Lengua y Literatura: ¿un caso prueba una tendencia?", "No, se necesitan datos", "Un ejemplo ilustra, pero no mide cuántos hay.")],
    op=("{F} Escribe el análisis en cuatro apartados breves: voces, pistas, contexto e integración (con tu juicio).",
        "Voces: el medio y Olga. Pistas: «rompiendo moldes», «viejos prejuicios». Contexto: medio digital, debate sobre oficios y género. Integración: apoya el cambio; emociona, pero falta un dato para «cada vez más».",
        ["separa las voces sin mezclarlas", "recoge al menos dos pistas", "integra postura y juicio con razones"],
        ["análisis en cuatro apartados"], ["atribuir al entrevistado la voz del medio", "terminar sin juicio"],
        "Relee las comillas antes de entregar: ¿cada frase está atribuida a quien la dijo?"),
    reinforce="Escribe dos oraciones: una con cita textual inventada y otra con la opinión del medio.",
    extend="Redacta un titular neutral y uno crítico para la misma imagen y compara su efecto.",
)

build(
    O, 4, F4,
    use="Hoy practico con apoyo cómo una imagen y su texto construyen una ideología, y escucho las voces de los comentarios.",
    prior=["Separo voces.", "Recojo pistas.", "Detecto ideas implícitas."],
    explain=[
        "Una ideología es un conjunto de ideas y valores sobre cómo es o debería ser la sociedad. No siempre se declara; aparece en lo que un mensaje presenta como normal, bueno o vergonzoso.",
        "En una imagen con contraste, dos figuras se ponen una contra otra. La ropa, la hora y las palabras indican a cuál se debe admirar. Es un falso dilema cuando solo ofrece dos opciones y hay muchas más.",
        "Los comentarios son otras voces. Pueden apoyar, cuestionar o aportar una experiencia que el mensaje dejó fuera. Leerlos ayuda a ver a quién incluye y a quién excluye una publicación.",
    ],
    vocab=[("ideología", "ideas y valores sobre cómo debe ser la sociedad"), ("contraste", "poner lado a lado cosas para oponerlas"), ("falso dilema", "presentar solo dos opciones habiendo más"), ("excluir", "dejar fuera a personas o experiencias")],
    worked=[
        ("Reconocer un falso dilema", "«O ahorras todo o eres un derrochador».", ["Ofrece solo dos posiciones.", "Se puede ahorrar algo y gastar en lo necesario."], "Es un falso dilema porque borra los casos intermedios"),
        ("Leer lo que se presenta como bueno", "Foto de un escritorio de noche con «Así se triunfa».", ["Lo elogiado: trabajar hasta tarde.", "Implícito: descansar aleja del triunfo."], "Instala el trabajo sin descanso como valor"),
    ],
    mistakes=[("Ver solo el dibujo y no lo que valora.", "La imagen toma partido con sus contrastes.", "Pregunta qué figura se premia y cuál se castiga."),
              ("Descartar un comentario por ser breve.", "Puede mostrar a quién deja fuera el mensaje.", "Pregunta qué experiencia aporta.")],
    T=[
        ("abc", "{F} ¿Qué palabra acompaña a la persona de traje?", "«ÉXITO»", "«excusas»", "«decides»", "El dibujo une el traje y las cinco de la mañana con el éxito."),
        ("{F} ¿Qué hora marca el reloj asociado a «excusas»?", "09:00", "La persona en pijama aparece junto a las nueve."),
        ("abc", "{F} ¿Qué valora la publicación como bueno?", "Levantarse muy temprano", "Descansar después de un turno", "Compartir en familia", "Premia las cinco de la mañana con la palabra éxito."),
        ("abc", "{F} ¿Qué recurso visual domina?", "El contraste entre dos figuras", "La rima entre dos versos", "La descripción de un paisaje", "Dos relojes y dos personas opuestas guían el juicio."),
        ("ab", "{F} ¿«excusas» escrito en minúsculas frente a «ÉXITO» en mayúsculas influye?", "Sí, engrandece una opción y empequeñece la otra", "No, el tamaño de las letras nunca comunica nada", "La tipografía jerarquiza y refuerza el juicio del mensaje."),
        ("abc", "{F} ¿Por qué es un falso dilema?", "Porque reduce las vidas posibles a triunfar madrugando o excusarse", "Porque los dos relojes marcan horas distintas y no se pueden comparar entre sí", "Porque hay dos comentarios con opiniones", "Deja fuera horarios y circunstancias muy distintas."),
        ("abc", "{F} ¿Qué experiencia aporta Rita?", "Que hay personas que duermen de día por trabajar de noche", "Que levantarse a las cinco es imposible para cualquier persona que trabaje", "Que los trajes son incómodos en verano", "Su turno muestra un caso que el dibujo excluye."),
        ("{F} ¿Quién apoya la publicación en los comentarios?", "Teo", "Teo escribe que está totalmente de acuerdo."),
        ("abc", "{F} ¿Qué idea sobre la sociedad hay en «el que quiere puede»?", "Que los resultados dependen solo de la voluntad personal", "Que las condiciones de cada persona explican todo", "Que nadie debería trabajar de noche", "Omite salud, turnos, cuidados y otras condiciones."),
        ("abc", "{F} ¿Cuál respuesta a Teo es respetuosa y crítica?", "«La voluntad importa, pero también el turno y los cuidados de cada persona»", "«Se nota que nunca has hecho un turno de noche, así que mejor no opines sobre cosas que no sabes»", "«Tienes toda la razón y quien duerme hasta tarde no merece nada»", "Reconoce una parte y agrega lo omitido sin atacar."),
        ("abc", "{F} ¿Qué propósito tiene probablemente la cuenta «Pymes con Garra»?", "Motivar a emprendedores promoviendo un modelo de esfuerzo", "Explicar los derechos de quienes hacen turnos", "Vender relojes despertadores con datos de calidad", "El nombre y el mensaje apuntan a una audiencia emprendedora."),
        ("ab", "{F} ¿Qué versión evita el falso dilema?", "«Organiza tu tiempo según tu realidad»", "«O madrugas o fracasas, así de simple»", "Admite distintas realidades y no divide en ganadores y perdedores."),
        ("{F} Escribe el nombre de la figura de razonamiento que ofrece solo dos opciones.", "Falso dilema", "Se llama así cuando se ocultan las demás posibilidades."),
    ],
    ctx=("abc", "Un afiche muestra «Buen trabajador» junto a alguien que nunca falta y «Mal trabajador» junto a alguien con licencia. ¿Qué cuestionas?", "Que presenta una ausencia justificada como falta de compromiso", "Que el afiche usa dos colores fuertes que cansan la vista", "Que no indica el nombre del diseñador", "El contraste juzga a personas por una situación que no depende del esfuerzo."),
    sc=[("En Lengua y Literatura: ¿qué es una ideología en un mensaje?", "Las ideas y valores que presenta como normales", "Aparece en lo que se premia o se avergüenza."),
        ("En Lengua y Literatura: da la señal de un falso dilema.", "Ofrece solo dos opciones", "La realidad suele tener más alternativas que esas."),
        ("En Lengua y Literatura: ¿por qué leer comentarios?", "Porque traen otras voces y experiencias", "Muestran a quién incluye o excluye el mensaje.")],
    op=("{F} Escribe un comentario respetuoso de cinco a seis líneas para la publicación: di qué valora, a quién deja fuera y qué propondrías.",
        "El dibujo premia madrugar y llama excusa a lo demás. Deja fuera a quienes trabajan de noche o cuidan a otros. Propongo hablar de organizar el tiempo según cada realidad.",
        ["identifica lo que valora", "nombra a quién excluye", "propone sin ofender"],
        ["comentario escrito"], ["atacar a quien opina distinto", "quedarse en la descripción del dibujo"],
        "Antes de dar por listo tu comentario, imagina que lo lee Teo: ¿criticas la idea y no a la persona?"),
    reinforce="Convierte dos falsos dilemas inventados en frases que admitan más opciones.",
    extend="Describe una imagen alternativa para el mismo tema y explica qué valores transmitiría.",
)

build(
    O, 5, F5,
    use="Hoy aplico el análisis a una alerta que circula en la comunidad y decido qué hacer con ella.",
    prior=["Reviso fecha y fuente.", "Reconozco emociones que se buscan.", "Distingo testimonio y dato."],
    explain=[
        "Las cadenas de alerta suelen usar urgencia, mayúsculas, muchos signos de exclamación y la orden de reenviar. Esas señales no prueban que sean falsas, pero empujan a actuar antes de pensar.",
        "«Un primo lo confirmó» es una fuente que no se puede ubicar. Una fuente identificable tiene nombre, cargo o institución, fecha y una forma de consultarla. Lo razonable es ir al canal oficial.",
        "Compartir también es un acto de comunicación: te vuelve emisor. Si no puedes comprobar, no reenvíes como cierto. Puedes preguntar en el grupo, informar lo que dice la institución y consultar ante cualquier duda de salud.",
    ],
    vocab=[("cadena", "mensaje que pide ser reenviado muchas veces"), ("fuente identificable", "origen con nombre, fecha y forma de consultarlo"), ("urgencia", "presión para actuar de inmediato"), ("desinformación", "información falsa o engañosa que circula")],
    worked=[
        ("Revisar la fuente", "«Dicen que cerrarán el consultorio».", ["«Dicen» no nombra a nadie.", "Se consulta al consultorio o a la municipalidad."], "No hay fuente identificable; hay que verificar"),
        ("Reconocer la presión", "«¡Último aviso! Reenvía ya».", ["Usa exclamaciones y una orden.", "No entrega datos."], "Busca difusión rápida sin comprobación"),
    ],
    mistakes=[("Reenviar «por si acaso».", "Puede causar alarma y gastos sin motivo.", "Verifica primero en la fuente que corresponde."),
              ("Burlarse de quien envió una cadena.", "La persona quizá quiso proteger a otros.", "Responde con la información verificada y con respeto.")],
    T=[
        ("abc", "{F} ¿Qué fuente invoca el mensaje reenviado?", "Un primo sin nombre", "La empresa de agua", "Un informe de laboratorio", "Solo menciona a un primo que no se puede ubicar."),
        ("{F} ¿Qué palabra en mayúsculas abre el mensaje?", "URGENTE", "El mensaje comienza declarando que hay urgencia."),
        ("abc", "{F} ¿Qué datos faltan en el mensaje?", "Fecha, comuna y nombre de quien informa", "La palabra «agua» y el verbo «tomar»", "Los signos de exclamación y las mayúsculas", "Sin ellos no se sabe de dónde ni de cuándo es."),
        ("abc", "{F} ¿Para qué sirve «antes de que lo borren»?", "Para sugerir que se oculta algo y apurar el reenvío", "Para indicar que el mensaje se publicó hace muy poco rato", "Para pedir que se borre el mensaje", "Agrega sospecha y presión sin demostrar nada."),
        ("ab", "{F} ¿Qué respuesta oficial está disponible?", "Que no hay alertas vigentes en la comuna", "Que el agua está contaminada desde hoy", "La cuenta oficial informa hoy que no existen alertas."),
        ("abc", "{F} ¿Qué diferencia más a la cuenta oficial del mensaje reenviado?", "Se identifica, pone fecha y ofrece un canal de consulta", "Está escrita con más palabras técnicas y menos saludos", "Pide reenviar a todas las personas", "Esas señales permiten comprobar y responsabilizar."),
        ("abc", "{F} ¿Se puede afirmar que el mensaje reenviado habla de esta comuna?", "No, porque no la nombra", "Sí, porque llegó a un grupo de vecinos", "Sí, porque dice «allá»", "Llegar a un grupo local no indica dónde ocurre lo contado."),
        ("{F} ¿Qué verbo en imperativo pide difundir el mensaje?", "Reenvía", "La orden busca que el mensaje siga circulando."),
        ("abc", "{F} ¿Qué harías primero?", "Consultar el canal oficial y no reenviar como cierto", "Reenviar a otros dos grupos para avisar antes", "Escribir que el primo es un mentiroso", "Verificar antes de difundir evita alarma sin fundamento."),
        ("abc", "{F} ¿Qué mensaje escribirías al grupo?", "«Revisé la cuenta oficial: hoy no hay alertas. Si notan algo raro en el agua, consulten a la empresa»", "«Es mentira, dejen de mandar cosas sin saber, siempre es lo mismo en este grupo y después nadie se hace responsable»", "«No sé si es verdad, pero por si acaso reenvíen a todos ahora»", "Informa lo comprobado, orienta y mantiene el respeto."),
        ("ab", "{F} Si mañana la empresa publica una alerta, ¿el primo queda confirmado?", "No necesariamente: su mensaje seguía sin respaldo cuando circuló", "Sí: si la alerta llega mañana, lo que él contó queda probado desde hoy", "Un acierto posterior no convierte un rumor en información verificada."),
        ("abc", "{F} ¿Qué efecto puede tener la cadena en una persona mayor que vive sola?", "Alarma y decisiones apresuradas sin datos", "Mayor claridad sobre la calidad del agua", "Ningún efecto, porque es solo texto", "La urgencia presiona sobre todo a quien no puede contrastar."),
        ("{F} ¿Cómo se llama la información falsa o engañosa que circula?", "Desinformación", "El vocabulario nombra así ese tipo de contenido."),
    ],
    ctx=("abc", "En tu grupo de trabajo circula: «Mañana no hay pago, me dijo alguien de arriba». ¿Qué haces?", "Preguntas a quien corresponde en la empresa antes de repetirlo", "Lo reenvías a las demás áreas para que todos alcancen a organizarse", "Avisas a tu familia que no habrá pago", "«Alguien de arriba» no es una fuente que se pueda comprobar."),
    sc=[("En Lengua y Literatura: ¿qué hace identificable a una fuente?", "Nombre o institución, fecha y forma de consultar", "Con esos datos se puede comprobar lo que dice."),
        ("En Lengua y Literatura: nombra una señal de cadena.", "Urgencia y orden de reenviar", "Esas marcas empujan a difundir sin pensar."),
        ("En Lengua y Literatura: al reenviar, ¿en qué te conviertes?", "En emisor del mensaje", "Quien difunde participa en lo que otros creen.")],
    op=("{F} Escribe tu respuesta al grupo (cuatro a cinco líneas) y luego explica en tres líneas qué señales del mensaje original te hicieron dudar.",
        "«Vecinos, revisé la cuenta oficial: hoy no hay alertas. Ante cualquier duda, consulten a la empresa o en su centro de salud». Dudé por las mayúsculas, el primo sin nombre y la falta de fecha.",
        ["informa lo verificado y su fuente", "mantiene un trato respetuoso", "explica tres señales"],
        ["respuesta al grupo y explicación"], ["asegurar más de lo comprobado", "ridiculizar a quien reenvió"],
        "Comprueba que tu respuesta diga dónde consultaste."),
    reinforce="Anota tres preguntas que harías antes de reenviar cualquier alerta.",
    extend="Reescribe la alerta como aviso responsable suponiendo que fuera confirmada, con todos los datos necesarios marcados como ejemplo.",
)

build(
    O, 6, F6,
    use="Hoy reviso lo logrado con un análisis completo de una publicación que promete dinero y decido qué repasar.",
    prior=["Aplico los cuatro pasos de análisis.", "Reconozco patrocinio y presión.", "Evalúo la confiabilidad."],
    explain=[
        "Un análisis completo responde: quién emite y qué identidad construye; a quién se dirige; qué voces aparecen; qué pistas muestran su propósito; qué implica, qué calla y qué sesgo tiene; y tu juicio con razones.",
        "Los testimonios son relatos de experiencia. Pueden ser reales o preparados. Cuando no se sabe quién habla, no sirven como prueba. «Comprobado por miles» exige saber quién comprobó, cómo y dónde verlo.",
        "Esta clase analiza un mensaje, no da consejo financiero. Ante ofertas de ganancias, no entregues datos ni dinero sin verificar y consulta a la institución que corresponda.",
    ],
    vocab=[("testimonio", "relato de una experiencia"), ("promesa", "anuncio de un resultado futuro"), ("condición", "requisito o límite de una oferta"), ("juicio crítico", "evaluación apoyada en razones")],
    worked=[
        ("Evaluar un testimonio", "Una cuenta sin nombre escribe: «A mí me resultó».", ["No se sabe quién es.", "No dice qué resultó ni cuánto."], "No sirve como prueba del método"),
        ("Examinar una prisa", "«Solo por hoy».", ["Limita el tiempo para decidir.", "Reduce la posibilidad de comparar."], "Es un recurso de presión"),
    ],
    mistakes=[("Contar tres comentarios iguales como tres pruebas.", "Pueden venir de un mismo origen y no dicen nada concreto.", "Mira quién habla y qué dato aporta."),
              ("Juzgar el mensaje solo por lo bien producido.", "Un video cuidado puede carecer de respaldo.", "Busca nombre, condiciones y datos.")],
    T=[
        ("abc", "{F} ¿Qué se promete?", "Ganar dinero desde el sillón", "Aprender a manejar un auto", "Pagar las cuentas del hogar", "El joven afirma que hoy gana sin salir de casa."),
        ("{F} ¿Qué palabra hay que escribir para entrar?", "QUIERO", "El video pide escribir esa palabra."),
        ("abc", "{F} ¿Qué recurso genera prisa?", "«Cupos limitados»", "«Antes no llegaba»", "«Desde el sillón»", "Sugiere que si no decides ya, quedarás fuera."),
        ("abc", "{F} ¿A qué audiencia apunta?", "Personas con dificultades de dinero", "Personas que ya viven de sus ahorros y no trabajan", "Especialistas en economía", "Empieza hablando de no llegar a fin de mes."),
        ("ab", "{F} ¿Qué identidad construye el joven?", "La de alguien que sufrió el problema y lo resolvió", "La de un funcionario que explica una norma", "Se presenta como semejante a su audiencia que ahora triunfa."),
        ("abc", "{F} ¿Para qué se muestra el auto?", "Para asociar el método con un buen resultado", "Para enseñar normas de tránsito", "Para indicar la dirección de la oficina", "El objeto sugiere éxito sin demostrar su origen."),
        ("abc", "{F} ¿Qué falta para evaluar la oferta?", "Quién la ofrece, en qué consiste y con qué condiciones", "El modelo del auto, la edad del joven y la duración del video", "La cantidad de signos del texto", "Sin esos datos no hay nada que verificar."),
        ("{F} ¿Cuántas cuentas repiten «A mí me funcionó»? Escribe el número.", "3", "La descripción indica tres cuentas sin foto."),
        ("abc", "{F} ¿Cómo evalúas «Método comprobado por miles»?", "No tiene respaldo: no dice quiénes ni cómo se comprobó", "Es confiable porque la cifra es muy grande", "Es cierto porque aparece escrito en la publicación", "La afirmación no ofrece forma de revisarla."),
        ("abc", "{F} ¿Cuál juicio final está mejor fundamentado?", "Es poco confiable: apela a una necesidad, apura y no entrega datos verificables", "Es una estafa ya comprobada y el joven del video fue denunciado por las tres cuentas", "Es una buena oportunidad porque varias cuentas la apoyan", "Juzga con razones sin afirmar hechos que no se conocen."),
        ("ab", "{F} Un amigo quiere escribir QUIERO y enviar sus datos. ¿Qué le dices?", "Que no envíe datos sin saber quién los recibe y que verifique antes", "Que escriba pronto, porque los cupos se acaban y siempre puede arrepentirse", "Entregar datos a un emisor desconocido es un riesgo evitable."),
        ("abc", "{F} ¿Qué cambio haría la publicación más transparente?", "Informar empresa, actividad, costos, riesgos y condiciones", "Agregar música alegre, subtítulos grandes y más comentarios positivos", "Mostrar un auto más caro en el video", "Entrega la información que permite decidir."),
        ("{F} ¿Qué nombre recibe el relato de una experiencia usado para convencer?", "Testimonio", "El testimonio cuenta una vivencia para dar credibilidad."),
    ],
    ctx=("abc", "Una publicación ofrece «trabajo desde casa, paga una inscripción hoy». ¿Qué señales examinas?", "Quién ofrece, qué se hará, por qué hay que pagar y por qué la prisa", "Si la foto muestra una casa cómoda y un computador nuevo", "Cuántas palabras tiene el título", "Esas preguntas atacan los vacíos y la presión del mensaje."),
    sc=[("En Lengua y Literatura: ¿qué debe tener un juicio crítico?", "Razones apoyadas en el texto", "Sin razones es solo una impresión personal."),
        ("En Lengua y Literatura: ¿tres testimonios anónimos prueban algo?", "No", "No se sabe quién habla ni qué ocurrió."),
        ("En Lengua y Literatura: ¿qué preguntas ante «comprobado»?", "Quién, cómo y dónde se puede revisar", "La palabra por sí sola no comprueba nada.")],
    op=("{F} Escribe un análisis completo (emisor, audiencia, voces, pistas, implícitos, juicio). Cierra diciendo qué paso te cuesta más y cómo practicarás.",
        "Emisor: cuenta sin empresa conocida; el joven se muestra como ex afligido. Audiencia: quien no llega a fin de mes. Pistas: cupos, miles. Implícito: ganar no requiere esfuerzo. Juicio: poco confiable. Me cuesta lo implícito.",
        ["cubre los seis puntos", "cita pistas", "el juicio no afirma hechos desconocidos"],
        ["análisis escrito y plan de repaso"], ["acusar sin evidencia", "omitir el juicio"],
        "Marca cada punto con un número del 1 al 6 para ver si falta alguno."),
    reinforce="Haz una lista de cinco preguntas de lectura crítica para tener a mano.",
    extend="Reescribe la oferta como un aviso honesto de un taller ficticio, con condiciones claras.",
)

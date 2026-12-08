"""Lengua y Literatura EPJA Media Nivel 2, módulo 1: OAD-04, interpretar a partir de los efectos estéticos de recursos del lenguaje. Todos los textos literarios son originales."""
from __future__ import annotations

from epja_leli_nm2_a_common import build

O = "EPJA-LELI-NM2-OAD-04"

F1 = ("Dos maneras de contar lo mismo (originales). A: «Eran las seis de la mañana y hacía frío. Rosa esperó el bus durante veinte minutos». "
      "B: «A las seis, el frío mordía los dedos. Rosa esperaba, esperaba, esperaba, y la calle bostezaba sin ningún bus en la boca».")

build(
    O, 1, F1,
    use="Hoy noto que las palabras elegidas cambian lo que se siente al leer.",
    prior=["En la vida diaria uso expresiones como «me muero de hambre».", "Distingo informar de emocionar.", "Sé que un mismo hecho se puede contar de distintas formas."],
    explain=[
        "Un recurso literario es una forma especial de usar el lenguaje para producir un efecto. El efecto estético es lo que esa forma provoca en quien lee: una emoción, una imagen, una sensación de ritmo o de sorpresa.",
        "Algunos recursos frecuentes son la personificación, que atribuye acciones humanas a cosas; la repetición, que insiste en una palabra; la comparación, que une dos cosas con «como», y la hipérbole, que exagera.",
        "Tú ya los usas al decir «el despertador me gritó» o «esperé un siglo». La diferencia es que un autor los elige con intención. Para interpretar, se nombra el recurso, se describe el efecto y se relaciona con el sentido.",
    ],
    vocab=[("efecto estético", "emoción, imagen o sensación que produce la forma de un texto"), ("personificación", "atribuir acciones o rasgos humanos a cosas o animales"), ("repetición", "uso insistente de una palabra o frase"), ("hipérbole", "exageración intencionada")],
    worked=[
        ("Reconocer una personificación", "Frase de ejemplo: «La olla protestaba sobre el fuego.»", ["Protestar es una acción de personas.", "Se la atribuye a la olla.", "Describo el efecto."], "Personificación: hace oír el hervor como un reclamo y anima la cocina"),
        ("Reconocer una hipérbole", "Frase de ejemplo: «La fila llegaba hasta el fin del mundo.»", ["Es imposible en sentido literal.", "Exagera el largo de la fila."], "Hipérbole: transmite el cansancio de una espera enorme"),
    ],
    mistakes=[("Entender un recurso al pie de la letra.", "Se lee como si fuera un informe.", "Pregunta qué quiere hacer sentir o imaginar."),
              ("Decir que el recurso «hace bonito» sin precisar.", "Es una respuesta que parece servir siempre.", "Nombra la sensación concreta: apuro, calma, soledad, cansancio.")],
    T=[
        ("abc", "{F} ¿Qué texto informa los hechos de forma directa?", "El A", "El B", "Ninguno de los dos", "El texto A entrega hora, clima y duración sin adornos."),
        ("{F} ¿Qué verbo se repite tres veces en el texto B? Escríbelo tal como aparece.", "esperaba", "La palabra «esperaba» aparece tres veces seguidas."),
        ("ab", "{F} ¿Cuántos minutos esperó Rosa según el texto A?", "Veinte minutos", "Sesenta minutos", "El texto A lo indica de manera exacta."),
        ("abc", "{F} ¿Qué recurso hay en «el frío mordía los dedos»?", "Personificación", "Comparación", "Pregunta retórica", "Morder es una acción propia de un ser vivo atribuida al frío."),
        ("abc", "{F} ¿Qué efecto produce «esperaba, esperaba, esperaba»?", "Hace sentir que el tiempo se alarga", "Hace sentir que todo ocurre muy rápido", "Hace sentir que Rosa está celebrando", "La insistencia alarga la lectura y la espera."),
        ("ab", "{F} «La calle bostezaba» sugiere:", "una calle vacía y adormecida", "una calle llena de gente apurada", "El bostezo evoca sueño y falta de movimiento."),
        ("abc", "{F} ¿Qué sensación comunica el texto B que el A casi no transmite?", "El cansancio y la soledad de la espera", "La cantidad exacta de minutos esperados", "El número de la línea de bus que pasa", "Las imágenes hacen vivir la experiencia."),
        ("abc", "¿Qué recurso aparece en «sus manos eran suaves como pan recién hecho»?", "Comparación", "Hipérbole", "Repetición", "La palabra «como» une las manos con el pan."),
        ("ab", "¿Cuál oración contiene una hipérbole?", "«Traía un bolso que pesaba una tonelada de preocupaciones»", "«Traía un bolso de tela con todos sus documentos del trabajo»", "La primera exagera el peso de manera intencionada."),
        ("abc", "{F} Para un aviso con el horario exacto del primer bus, ¿qué estilo conviene?", "El del texto A, claro y directo", "El del texto B, lleno de imágenes", "Cualquiera, porque informan igual de bien", "Un aviso necesita datos precisos y sin ambigüedad."),
        ("ab", "{F} Alguien dice: «La calle no puede bostezar, el texto B está mal». ¿Qué respondes?", "Es un recurso: se usa a propósito para dar una sensación", "Tiene razón: un texto literario debe ser siempre literal", "El lenguaje literario no pretende describir al pie de la letra."),
        ("{F} ¿Cómo se llama el recurso que atribuye acciones humanas a las cosas? Escribe una palabra.", "personificación", "La calle que bostezaba y el frío que mordía lo ejemplifican."),
        ("abc", "{F} ¿Qué interpretación del texto B se apoya en sus recursos?", "La espera se vive como algo interminable y desolado", "Rosa disfruta cada minuto de la mañana fría", "El bus llega antes de la hora que se esperaba", "Repetición y personificación sostienen esa lectura."),
    ],
    ctx=("abc", "Una compañera de ejemplo escribe un mensaje: «Llevo mil horas en la fila y los pies me gritan». ¿Qué está haciendo?", "Usa exageración y personificación para mostrar su cansancio", "Informa con exactitud cuántas horas lleva esperando en la fila", "Pide que llamen a alguien porque oye gritos", "Ninguna de las dos expresiones es literal."),
    sc=[("En Lengua y Literatura: ¿qué es el efecto estético?", "Lo que la forma de un texto provoca en quien lee", "Puede ser una emoción, una imagen o un ritmo."),
        ("En Lengua y Literatura: ¿qué hace la personificación?", "Atribuye rasgos humanos a cosas o animales", "Así vuelve vivo lo que no actúa como persona."),
        ("En Lengua y Literatura: ¿qué es una hipérbole?", "Una exageración intencionada", "Intensifica una sensación sin pretender ser exacta.")],
    op=("Lee los dos textos: {F} Elige un momento cotidiano inventado y cuéntalo dos veces: una informando y otra con dos recursos. Explica el efecto de cada recurso.",
        "A: «Lavé los platos durante media hora». B: «Los platos me miraban en fila, y lavé, lavé, lavé». La personificación hace ver los platos como una presión; la repetición muestra que la tarea no terminaba.",
        ["escribe las dos versiones", "usa dos recursos", "explica el efecto de cada uno"], ["dos textos breves y dos oraciones"], ["poner recursos sin explicarlos", "que ambas versiones sean iguales"], "Pregunta: «¿Qué sientes distinto en la segunda versión?»."),
    reinforce="Anota una exageración que hayas dicho hoy y reescríbela de forma literal.",
    extend="Reescribe el texto B para que transmita alegría en vez de cansancio.",
)

F2 = ("Poema (original) «Taller»: «La máquina de coser es un corazón de fierro. / Tac, tac, tac, late bajo la lámpara. / Como un río de tela la noche pasa entre mis dedos. / Nadie ve la puntada. / Nadie ve la espalda. / Nadie ve el sueño.»")

build(
    O, 2, F2,
    use="Hoy reconozco y nombro recursos del lenguaje en un poema.",
    prior=["Reconozco personificación, repetición e hipérbole.", "Sé que un poema se organiza en versos.", "Conozco sonidos de máquinas y herramientas."],
    explain=[
        "La metáfora identifica una cosa con otra sin usar «como»: dice que algo es otra cosa. La comparación, en cambio, mantiene separadas ambas y las une con «como» o «parece».",
        "La onomatopeya imita un sonido con letras. La anáfora es la repetición de una o más palabras al comienzo de varios versos seguidos.",
        "También cuentan las imágenes sensoriales, que apelan a los sentidos: lo que se ve, se oye o se toca. Cada recurso aporta algo distinto al conjunto, y todos juntos construyen una atmósfera, que es el ambiente emocional del texto.",
    ],
    vocab=[("metáfora", "identificar una cosa con otra sin usar «como»"), ("anáfora", "repetición de palabras al inicio de versos seguidos"), ("onomatopeya", "palabra que imita un sonido"), ("atmósfera", "ambiente emocional que crea un texto")],
    worked=[
        ("Distinguir metáfora y comparación", "Frases de ejemplo: «El turno es un túnel» y «El turno es largo como un túnel».", ["La primera identifica el turno con el túnel.", "La segunda los une con «como»."], "La primera es metáfora y la segunda es comparación"),
        ("Reconocer una anáfora", "Versos de ejemplo: «Vuelve la lluvia, / vuelve el barro, / vuelve el paraguas roto.»", ["Miro el comienzo de cada verso.", "Todos empiezan con «vuelve»."], "Hay anáfora: insiste en que el invierno regresa"),
    ],
    mistakes=[("Llamar metáfora a toda frase con «como».", "Se piensa que cualquier imagen es metáfora.", "Si aparece «como» uniendo dos cosas, es comparación."),
              ("Llamar anáfora a cualquier palabra repetida.", "Toda repetición parece igual.", "La anáfora está al comienzo de versos o frases seguidas.")],
    T=[
        ("abc", "{F} ¿Con qué se identifica la máquina de coser?", "Con un corazón de fierro", "Con un río de tela", "Con una lámpara", "El primer verso afirma que es un corazón de fierro."),
        ("{F} Escribe la onomatopeya que imita el sonido de la máquina, una sola vez.", "Tac", "La palabra «tac» imita el golpe de la aguja."),
        ("ab", "{F} «La máquina de coser es un corazón de fierro» es:", "una metáfora", "una comparación", "Identifica ambas cosas sin usar «como»."),
        ("abc", "{F} ¿Qué verso contiene una comparación introducida por «como»?", "El tercero", "El primero", "El cuarto", "Comienza con «Como un río de tela»."),
        ("abc", "{F} ¿Qué recurso forman los tres últimos versos?", "Anáfora", "Onomatopeya", "Hipérbole", "Los tres comienzan con las mismas palabras: «Nadie ve»."),
        ("abc", "{F} ¿Qué verso ofrece principalmente una imagen para el oído?", "El segundo", "El cuarto", "El quinto", "El «tac, tac, tac» hace escuchar la máquina."),
        ("ab", "{F} ¿Qué aporta llamar «corazón» a la máquina?", "Sugiere que de su latido depende la vida de quien cose", "Indica que la máquina está hecha de carne y hueso", "El corazón evoca lo que mantiene vivo."),
        ("abc", "{F} ¿Qué efecto produce repetir «Nadie ve»?", "Insiste en que el esfuerzo pasa inadvertido", "Indica que el taller está sin lámpara", "Muestra que la costurera quiere esconderse", "La insistencia acumula lo que no se reconoce."),
        ("ab", "{F} Los versos finales son muy cortos. ¿Qué logran?", "Frenan la lectura y dan peso a cada ausencia", "Aceleran la lectura como una carrera alegre", "La brevedad obliga a detenerse en cada uno."),
        ("abc", "{F} ¿Cuál es la atmósfera del poema?", "De trabajo nocturno, esforzado y silencioso", "De fiesta ruidosa con muchas personas", "De vacaciones tranquilas junto al mar", "La lámpara, la noche y el cansancio la construyen."),
        ("ab", "{F} Entre «la puntada», «la espalda» y «el sueño», ¿qué avance se observa?", "Va de la obra hacia la persona y lo que le cuesta", "Va de la persona hacia las herramientas del taller", "Se pasa de un detalle del trabajo al cuerpo y al descanso."),
        ("abc", "¿Cuál frase es una metáfora?", "«Sus ojos son dos faroles encendidos»", "«Sus ojos brillan como dos faroles»", "«Sus ojos se cerraron a las once»", "Identifica ojos y faroles sin nexo comparativo."),
        ("abc", "{F} ¿Qué tema se interpreta a partir de estos recursos?", "El valor invisible del trabajo manual", "La reparación de máquinas antiguas", "El curso de los ríos durante la noche", "Todos apuntan a un esfuerzo que otros no ven."),
    ],
    ctx=("abc", "Una agrupación de costureras de ejemplo quiere un lema que use una metáfora. ¿Cuál lo hace?", "«Cada puntada es un ladrillo de nuestra casa»", "«Cosemos como quien levanta una casa»", "«Cosemos prendas para pagar nuestra casa»", "Identifica la puntada con un ladrillo sin usar «como»."),
    sc=[("En Lengua y Literatura: ¿en qué se distinguen metáfora y comparación?", "La comparación usa un nexo como «como»; la metáfora no", "Ambas relacionan dos cosas de modo distinto."),
        ("En Lengua y Literatura: ¿qué es una onomatopeya?", "Una palabra que imita un sonido", "Permite casi escuchar lo que se describe."),
        ("En Lengua y Literatura: ¿qué es la anáfora?", "La repetición de palabras al comenzar versos seguidos", "Crea ritmo e insiste en una idea.")],
    op=("Lee el poema: {F} Escribe una interpretación que use dos recursos distintos y explique el efecto de cada uno.",
        "El poema muestra un trabajo que sostiene pero no se ve. La metáfora del corazón de fierro hace de la máquina algo vital; la anáfora «Nadie ve» acumula lo que queda sin reconocimiento.",
        ["propone una interpretación", "nombra dos recursos correctamente", "explica sus efectos"], ["tres o cuatro oraciones"], ["listar recursos sin interpretar", "confundir metáfora con comparación"], "Pregunta: «¿Qué te hace sentir ese verso?»."),
    reinforce="Escribe una comparación y conviértela en metáfora.",
    extend="Escribe cuatro versos sobre una herramienta de trabajo con anáfora y onomatopeya.",
)

F3 = ("Fragmento (original) «La herramienta»: «Imagina que abres la caja de herramientas de tu viejo. El olor a aceite te llega antes que las cosas. Tomas el martillo y el mango tiene la forma de otra mano. La tuya no calza. "
      "Aprietas igual. Clavas, fallas, clavas. Algún día, piensas, el mango se olvidará de él. Y entonces sueltas el martillo, como si quemara».")

build(
    O, 3, F3,
    use="Hoy veo paso a paso cómo la elección del narrador y otros recursos producen un efecto.",
    prior=["Nombro recursos como metáfora y repetición.", "Sé que en un relato hay una voz que cuenta.", "Conozco objetos que recuerdan a alguien."],
    explain=[
        "El narrador es la voz que cuenta. Puede hablar en primera persona («yo abro»), en tercera («él abre») o en segunda («tú abres»). La segunda persona es poco frecuente y mete al lector dentro de la escena.",
        "Otros recursos de la narración son el orden de las acciones, el largo de las oraciones y la selección de detalles sensoriales. Las oraciones breves pueden sugerir tensión o contención.",
        "Para analizar sigue los pasos: subraya la marca en el texto, nombra el recurso, describe el efecto y relaciónalo con el sentido. Aquí el narrador nunca dice que el padre falta ni que alguien lo extraña: lo hace sentir.",
    ],
    vocab=[("narrador", "voz que cuenta la historia"), ("segunda persona", "forma de narrar dirigida a un «tú»"), ("imagen sensorial", "descripción que apela a un sentido"), ("sugerir", "dar a entender sin decirlo directamente")],
    worked=[
        ("Reconocer la persona del narrador", "Frases de ejemplo: «Caminas por el pasillo y buscas tu turno.»", ["Los verbos «caminas» y «buscas» se dirigen a un tú.", "Describo el efecto."], "Segunda persona: hace que quien lee se sienta protagonista"),
        ("Analizar el largo de las oraciones", "Frases de ejemplo: «Llamó. Nada. Llamó otra vez. Nada.»", ["Son oraciones muy cortas.", "Cortan el ritmo."], "El corte transmite tensión y espera ansiosa"),
    ],
    mistakes=[("Confundir al narrador en segunda persona con un diálogo.", "Aparece la palabra «tú».", "Fíjate en que no hay respuesta ni guiones: es la voz que narra."),
              ("Afirmar como hecho lo que el texto solo sugiere.", "La sugerencia parece muy clara.", "Escribe «el texto sugiere» y muestra la pista.")],
    T=[
        ("abc", "{F} ¿Qué se abre al comienzo?", "Una caja de herramientas", "Un cajón de cartas", "Una puerta del taller", "El texto invita a imaginar que abres esa caja."),
        ("{F} ¿Qué herramienta se toma? Escribe una palabra.", "martillo", "El fragmento dice que tomas el martillo."),
        ("ab", "{F} ¿A qué huele la caja?", "A aceite", "A madera quemada", "La segunda oración del texto lo menciona."),
        ("abc", "{F} ¿En qué persona está contado el fragmento?", "En segunda persona", "En primera persona", "En tercera persona", "Los verbos «abres», «tomas» y «aprietas» se dirigen a un tú."),
        ("abc", "{F} ¿Qué efecto produce esa persona narrativa?", "Pone a quien lee dentro de la experiencia", "Aleja a quien lee como en un informe", "Muestra que hablan dos personajes distintos", "El «tú» hace sentir que uno mismo realiza las acciones."),
        ("ab", "{F} «El olor a aceite te llega antes que las cosas» es una imagen:", "del olfato", "del oído", "Apela al sentido con que percibimos olores."),
        ("abc", "{F} ¿Qué sugiere que el mango tenga la forma de otra mano?", "Que alguien lo usó tanto que dejó su huella", "Que el martillo viene mal fabricado de origen", "Que el mango fue pintado hace poco tiempo", "El desgaste guarda la forma de quien trabajó con él."),
        ("abc", "{F} ¿Qué transmite «Clavas, fallas, clavas»?", "El intento insistente y torpe por seguir", "La destreza de alguien con mucha experiencia", "El descanso después de terminar la obra", "El ritmo corto alterna error e intento."),
        ("ab", "{F} «Como si quemara» es:", "una comparación", "una onomatopeya", "Usa «como» para relacionar el contacto con una quemadura."),
        ("abc", "{F} ¿Por qué se suelta el martillo?", "Por la emoción ante la idea de que se borre la huella del padre", "Porque el metal estaba caliente por el sol de la tarde", "Porque ya terminó de clavar todo lo que tenía pendiente esa tarde", "Ocurre justo después de pensar que el mango lo olvidará."),
        ("ab", "{F} El texto no dice «te hace falta tu papá». ¿Qué logra al callarlo?", "Que quien lee descubra y sienta la ausencia", "Que no se pueda saber de qué trata el texto", "Los detalles sugieren la ausencia sin declararla."),
        ("abc", "{F} Si se reescribiera como «Él abrió la caja de su padre», ¿qué cambiaría?", "Habría más distancia entre quien lee y la experiencia", "El olor y el martillo dejarían de aparecer", "Quien lee se sentiría todavía más dentro de la escena", "La tercera persona mira desde fuera."),
        ("{F} Escribe el verbo que está entre las dos veces que aparece «Clavas».", "fallas", "La secuencia dice «Clavas, fallas, clavas»."),
    ],
    ctx=("abc", "Una campaña de ejemplo sobre seguridad en la obra empieza: «Subes el andamio. Miras abajo. Te falta el arnés». ¿Por qué usa «tú»?", "Para que quien lee se imagine en la situación", "Para ocultar de quién es el arnés que falta", "Para contar lo que le ocurrió a un tercero", "La segunda persona involucra directamente a quien lee."),
    sc=[("En Lengua y Literatura: ¿qué efecto suele tener la narración en segunda persona?", "Involucra a quien lee como protagonista", "Los verbos se dirigen a un «tú»."),
        ("En Lengua y Literatura: ¿qué es una imagen sensorial?", "Una descripción que apela a alguno de los sentidos", "Permite ver, oír, oler o tocar con la imaginación."),
        ("En Lengua y Literatura: ¿cuáles son los pasos para analizar un recurso?", "Marcar, nombrar, describir el efecto y relacionar con el sentido", "Así se llega de la forma a la interpretación.")],
    op=("Lee el fragmento: {F} Escribe un párrafo que explique qué sentimiento construye el texto, usando el narrador y otro recurso con su efecto.",
        "El texto construye la pena de reemplazar a alguien. El narrador en segunda persona me pone frente a la caja; el mango con forma de otra mano sugiere que el padre sigue presente y que ocupar su lugar duele.",
        ["nombra el sentimiento como lectura", "explica el efecto del narrador", "usa otro recurso"], ["un párrafo de tres o cuatro oraciones"], ["afirmar hechos que no están", "nombrar recursos sin efecto"], "Pregunta: «¿Qué palabra del texto te provoca eso?»."),
    reinforce="Reescribe tres oraciones del fragmento en primera persona y comenta la diferencia.",
    extend="Escribe cinco líneas en segunda persona sobre abrir un objeto guardado, sin nombrar la emoción.",
)

F4 = ("Dos descripciones (originales) del mismo pasaje. D1: «El pasaje es angosto. Las casas, pegadas. La ropa cuelga como banderas de un país cansado. Un perro ladra; una radio carraspea; alguien fríe cebolla». "
      "D2: «El pasaje abraza sus casas. La ropa baila al sol como banderas de fiesta. Un perro saluda; una radio canta; el olor a cebolla invita a almorzar».")

build(
    O, 4, F4,
    use="Practico cómo la elección de palabras crea miradas distintas sobre un mismo lugar.",
    prior=["Reconozco comparación, personificación e imágenes.", "Sé que describir no es neutral siempre.", "Conozco lugares que se pueden mirar con cariño o con cansancio."],
    explain=[
        "Las palabras tienen un significado directo y además una carga de asociaciones, llamada connotación. «Carraspea» y «canta» pueden referirse a la misma radio, pero sugieren cosas muy distintas.",
        "La enumeración es una serie de elementos puestos uno tras otro. Sirve para dar abundancia, movimiento o agobio, según las palabras elegidas.",
        "Al comparar dos versiones se ve con claridad la intención: el efecto no está en el lugar, sino en la forma de mostrarlo. Interpretar es preguntarse qué actitud hacia ese lugar construye cada voz y con qué palabras concretas lo consigue.",
    ],
    vocab=[("connotación", "asociaciones que una palabra sugiere además de su significado"), ("enumeración", "serie de elementos presentados uno tras otro"), ("actitud del emisor", "postura o ánimo con que se mira lo que se cuenta"), ("descripción", "texto que muestra cómo es alguien o algo")],
    worked=[
        ("Comparar connotaciones", "Palabras de ejemplo: «casucha» y «casita».", ["Ambas nombran una vivienda pequeña.", "La primera sugiere desprecio; la segunda, cariño."], "La elección de la palabra revela la actitud de quien habla"),
        ("Leer una enumeración", "Frase de ejemplo: «Cuentas, recetas, boletas, avisos cubrían la mesa.»", ["Hay varios elementos seguidos.", "Todos son papeles pendientes."], "La enumeración transmite acumulación y agobio"),
    ],
    mistakes=[("Creer que dos palabras parecidas producen el mismo efecto.", "Se atiende solo al significado.", "Prueba cambiando una por otra y observa qué se siente."),
              ("Pensar que una descripción siempre es objetiva.", "Parece que solo muestra lo que hay.", "Fíjate en las palabras que valoran o animan las cosas.")],
    T=[
        ("abc", "{F} ¿Qué cuelga en ambas descripciones?", "La ropa", "Las radios", "Las cebollas", "Las dos comparan la ropa con banderas."),
        ("{F} ¿Qué animal aparece en las dos versiones? Escribe una palabra.", "perro", "En D1 ladra y en D2 saluda."),
        ("ab", "{F} ¿Qué hace la radio en D2?", "Canta", "Carraspea", "La segunda versión usa ese verbo."),
        ("abc", "{F} ¿Qué sugiere «un país cansado»?", "Agotamiento y desánimo", "Alegría y celebración", "Orden y limpieza", "La palabra «cansado» tiñe toda la comparación."),
        ("abc", "{F} ¿Qué efecto produce «El pasaje abraza sus casas»?", "Hace sentir protección y cercanía", "Hace sentir encierro y peligro", "Hace sentir distancia y abandono", "Abrazar es un gesto asociado al cariño."),
        ("ab", "{F} «Carraspea», aplicado a la radio, sugiere:", "un sonido áspero y molesto", "una melodía clara y dulce", "Carraspear evoca el sonido de una garganta irritada."),
        ("abc", "{F} ¿Qué recurso hay en «Un perro ladra; una radio carraspea; alguien fríe cebolla»?", "Enumeración", "Metáfora", "Pregunta retórica", "Presenta una serie de elementos seguidos."),
        ("abc", "{F} ¿Qué actitud transmite D2 hacia el pasaje?", "Afecto y alegría", "Rechazo y temor", "Indiferencia total", "Sus verbos son acogedores y festivos."),
        ("ab", "{F} ¿Cambia el lugar entre D1 y D2?", "No: cambia la manera de mirarlo", "Sí: se trata de dos pasajes distintos", "Los elementos son los mismos con otras palabras."),
        ("abc", "{F} En «Las casas, pegadas», se omite el verbo. ¿Qué logra?", "Una frase seca que refuerza la estrechez", "Una frase larga que da sensación de amplitud", "Una pregunta que espera una respuesta", "La brevedad hace sentir apretado el espacio."),
        ("ab", "Para escribir con cariño sobre un puesto de feria, ¿qué opción conviene?", "«El puesto despierta con sus colores»", "«El puesto estorba con sus cajones»", "«Despierta» y «colores» sugieren vida y agrado."),
        ("abc", "{F} Si en D2 se cambiara «saluda» por «amenaza», ¿qué ocurriría?", "Se rompería la atmósfera acogedora", "La atmósfera sería todavía más alegre", "La radio dejaría de cantar en el texto", "Una sola palabra con otra connotación altera el ambiente."),
        ("abc", "{F} ¿Qué interpretación compara bien ambas versiones?", "Un mismo barrio puede sentirse como carga o como hogar según las palabras", "El primer barrio es pobre y el segundo es un barrio rico y moderno", "La segunda descripción es la única verdadera de las dos que se presentan", "Explica el efecto de la forma sin inventar datos."),
    ],
    ctx=("abc", "Una junta de vecinos de ejemplo quiere invitar a una feria en el pasaje. ¿Cuál frase crea mejor un ánimo acogedor?", "«El pasaje abre sus puertas y huele a pan amasado»", "«El pasaje angosto tendrá puestos el día sábado»", "«El pasaje junta ruido, humo y cajas apiladas»", "Personifica el lugar y suma un aroma agradable."),
    sc=[("En Lengua y Literatura: ¿qué es la connotación?", "Lo que una palabra sugiere además de su significado", "Dos palabras afines pueden transmitir ánimos opuestos."),
        ("En Lengua y Literatura: ¿para qué sirve una enumeración?", "Para dar sensación de abundancia, movimiento o agobio", "El efecto depende de los elementos que se suman."),
        ("En Lengua y Literatura: ¿puede una descripción mostrar una actitud?", "Sí, por las palabras que elige", "Verbos y adjetivos revelan cómo se mira.")],
    op=("Lee las dos descripciones: {F} Describe un lugar inventado dos veces, con actitudes opuestas, y explica dos palabras que producen la diferencia.",
        "Versión 1: «La cocina bosteza entre ollas frías». Versión 2: «La cocina despierta entre ollas relucientes». «Bosteza» sugiere abandono; «relucientes», cuidado y energía.",
        ["escribe dos actitudes distintas", "mantiene el mismo lugar", "explica dos connotaciones"], ["dos descripciones y dos oraciones"], ["cambiar de lugar", "no explicar las palabras"], "Pregunta: «¿Qué sugiere esa palabra además de lo que nombra?»."),
    reinforce="Busca en D1 una palabra, cámbiala y di cómo cambia el ánimo.",
    extend="Escribe una tercera descripción del pasaje que mezcle cansancio y cariño.",
)

F5 = ("Texto (original) para el aniversario de una posta rural: «¿Quién abre la puerta cuando todavía es de noche? ¿Quién sabe cuál abuelo no oye y cuál niña le teme a la aguja? "
      "La posta es pequeña como una semilla. De ella brota, cada mañana, la calma de cincuenta casas». "
      "Encargo: leerlo en el acto y explicar, en dos líneas del programa, por qué emociona.")

build(
    O, 5, F5,
    use="Aplico el análisis de efectos estéticos a un texto para un acto de la comunidad.",
    prior=["Relaciono recursos con efectos.", "Sé adaptar un texto a quien lo escucha.", "He asistido a actos o reuniones comunitarias."],
    explain=[
        "La pregunta retórica se formula sin esperar respuesta: sirve para llamar la atención y para que el público piense en algo que ya sabe.",
        "Un texto que se lee en voz alta cuida el ritmo. Las preguntas seguidas y las pausas ayudan a que quien escucha siga la idea. Una imagen sencilla, como la semilla, se recuerda mejor que una explicación larga.",
        "Para explicar a otros por qué un texto emociona, conviene señalar un recurso, decir qué provoca y evitar palabras técnicas sin explicación. El análisis también puede ser breve y claro.",
    ],
    vocab=[("pregunta retórica", "pregunta que no espera respuesta y busca un efecto"), ("ritmo", "movimiento que dan las pausas y repeticiones al leer"), ("imagen", "expresión que hace ver o sentir algo"), ("posta rural", "centro pequeño de atención de salud en el campo")],
    worked=[
        ("Reconocer una pregunta retórica", "Frase de ejemplo: «¿Qué sería de la feria sin quienes llegan de madrugada?»", ["No espera que alguien conteste.", "Quiere que el público reconozca a esas personas."], "Es retórica: destaca el valor de quienes madrugan"),
        ("Explicar un efecto en lenguaje simple", "Recurso de ejemplo: «El cuartel es un faro».", ["Nombro la imagen.", "Digo qué hace pensar, sin tecnicismos."], "Al llamarlo faro, sentimos que orienta y protege cuando hay peligro"),
    ],
    mistakes=[("Responder la pregunta retórica como si pidiera datos.", "Tiene forma de pregunta.", "Pregunta qué quiere que sienta o reconozca quien escucha."),
              ("Explicar con palabras técnicas que el público no conoce.", "Se quiere demostrar lo aprendido.", "Di el efecto con palabras de todos los días.")],
    T=[
        ("abc", "{F} ¿Para qué acto se escribió el texto?", "El aniversario de una posta rural", "La apertura de una feria libre", "El cierre de año de una escuela", "La ficha lo indica al comienzo."),
        ("{F} ¿Con qué se compara la posta? Escribe una palabra.", "semilla", "El texto dice que es pequeña como una semilla."),
        ("ab", "{F} ¿Cuántas casas reciben calma, según el texto?", "Cincuenta", "Quinientas", "La última frase habla de cincuenta casas."),
        ("abc", "{F} ¿Qué recurso abre el texto?", "Preguntas retóricas", "Onomatopeyas", "Diálogo con guiones", "Pregunta sin esperar que alguien responda."),
        ("abc", "{F} ¿Qué efecto producen esas preguntas?", "Hacen que el público piense en personas que ya conoce", "Obligan al público a levantar la mano y contestar", "Piden información para llenar un formulario", "Despiertan el reconocimiento de quienes atienden."),
        ("ab", "{F} «Cuál abuelo no oye y cuál niña le teme a la aguja» muestra que el personal:", "conoce de cerca a cada persona", "lleva solo estadísticas generales", "Son detalles que solo sabe quien atiende con cercanía."),
        ("abc", "{F} ¿Qué sugiere la imagen de la semilla?", "Que algo pequeño puede dar mucho", "Que la posta está rodeada de siembras", "Que la posta debe cerrar en invierno", "De una semilla brota algo más grande."),
        ("abc", "{F} ¿Qué palabra continúa la imagen de la semilla?", "«brota»", "«abre»", "«teme»", "Brotar es lo que hace una planta al nacer."),
        ("ab", "{F} Las dos preguntas empiezan con «¿Quién». ¿Qué logra esa repetición?", "Un ritmo que destaca a las personas detrás del trabajo", "Una confusión sobre cuál posta se está celebrando", "Insistir en «quién» pone a las personas al centro."),
        ("abc", "{F} ¿Qué línea para el programa explica con claridad por qué emociona?", "«Muestra el cuidado cercano y compara la posta con una semilla que da calma»", "«Presenta isotopías vegetales e interrogaciones de carácter pragmático»", "«Es un texto muy bonito que a casi todas las personas les va a gustar»", "Nombra los recursos con palabras comunes y dice su efecto."),
        ("ab", "{F} ¿Qué conviene al leerlo en voz alta?", "Hacer una pausa breve después de cada pregunta", "Leer todo seguido y rápido para terminar pronto", "La pausa permite que el público piense."),
        ("abc", "{F} Si se cambiara todo por «La posta atiende de lunes a viernes», ¿qué se perdería?", "La emoción y la imagen que honran el trabajo", "La información sobre los días de atención", "La posibilidad de leerlo en un acto público", "La frase informa, pero no produce el efecto buscado."),
        ("{F} ¿Con qué sentimiento o estado brota cada mañana, según el texto? Escribe una palabra.", "calma", "El texto dice que brota la calma de cincuenta casas."),
    ],
    ctx=("abc", "Te piden abrir un acto de ejemplo en honor a quienes recogen la basura. ¿Cuál inicio usa una pregunta retórica?", "«¿Quién limpia la calle mientras todos dormimos?»", "«¿A qué hora pasa el camión por este pasaje?»", "«El camión recolector pasa tres veces por semana»", "No pide un dato: invita a reconocer ese trabajo."),
    sc=[("En Lengua y Literatura: ¿qué es una pregunta retórica?", "Una pregunta que busca un efecto y no una respuesta", "Hace que el público piense en lo que ya sabe."),
        ("En Lengua y Literatura: ¿qué ayuda al ritmo en la lectura en voz alta?", "Las pausas y las repeticiones", "Permiten seguir y recordar las ideas."),
        ("En Lengua y Literatura: ¿cómo explicar un efecto a cualquier público?", "Nombrando lo que el texto hace sentir con palabras simples", "La claridad importa más que el término técnico.")],
    op=("Lee el texto y el encargo: {F} Escribe las líneas para el programa y luego un texto propio de cuatro líneas para otro grupo, con una pregunta retórica y una imagen.",
        "Emociona porque sus preguntas recuerdan la cercanía del personal y la semilla muestra que un lugar pequeño da mucho. Texto propio: «¿Quién prende la olla antes que el sol? / ¿Quién guarda un plato para el que llega tarde? / La olla común es un fogón: / entibia toda la cuadra».",
        ["explica dos efectos con claridad", "usa una pregunta retórica", "incluye una imagen coherente"], ["dos líneas de explicación y cuatro de texto"], ["usar tecnicismos sin explicar", "poner preguntas que piden datos"], "Léelo en voz alta y marca dónde harías pausa."),
    reinforce="Escribe dos preguntas retóricas sobre un oficio que admires.",
    extend="Reescribe el texto de la posta para una audiencia infantil que visita el lugar, sin perder la imagen.",
)

F6 = ("Microtexto (original): «El ascensor está malo hace un mes. Don Eliseo, octavo piso, mira la escalera como quien mira una montaña. Baja un peldaño. Otro. Otro. Abajo lo espera el sol, enorme, como un pan». "
      "Interpretación de un estudiante (ejemplo): «Hay una comparación. Hay repetición. El texto es bueno».")

build(
    O, 6, F6,
    use="Reviso una interpretación de efectos estéticos y evalúo lo que logré en este módulo.",
    prior=["Reconozco varios recursos literarios.", "Relaciono recurso, efecto y sentido.", "Sé autoevaluar un texto."],
    explain=[
        "Una interpretación basada en efectos estéticos une tres piezas: el recurso con su cita breve, el efecto que produce y el sentido que se construye. Una lista de recursos, sin las otras dos, no interpreta.",
        "La fórmula «cuando el texto dice..., hace sentir..., y con eso muestra...» ayuda a no olvidar ninguna. Después se revisa que la idea sea clara para quien no estudió los nombres de los recursos.",
        "Al cerrar el módulo conviene mirar el recorrido: interpretar una escena, comentar temas, relacionar con otros referentes y analizar efectos. Reconoce cuál manejas mejor y cuál quieres reforzar.",
    ],
    vocab=[("cita breve", "pocas palabras del texto copiadas entre comillas"), ("sentido", "idea o significado que se construye al leer"), ("recorrido", "conjunto de pasos avanzados en un aprendizaje"), ("reforzar", "volver sobre algo para dominarlo mejor")],
    worked=[
        ("Unir las tres piezas", "Texto de ejemplo: «El reloj arrastraba los minutos.»", ["Cito: «arrastraba los minutos».", "Efecto: se siente pesadez.", "Sentido: la espera cansa."], "Cuando dice que el reloj arrastraba los minutos, se siente pesadez y se muestra una espera agotadora"),
        ("Mejorar una lista", "Lista de ejemplo: «Hay metáfora» sobre «la oficina es una nevera».", ["Cito la frase.", "Agrego efecto y sentido."], "Al llamar nevera a la oficina se siente frío, y eso muestra un trato distante"),
    ],
    mistakes=[("Hacer una lista de recursos y darla por interpretación.", "Reconocer nombres parece lo más importante.", "Después de cada recurso escribe efecto y sentido."),
              ("Copiar largos trozos del texto como cita.", "Se quiere asegurar el respaldo.", "Elige las pocas palabras donde ocurre el recurso.")],
    T=[
        ("abc", "{F} ¿En qué piso vive don Eliseo?", "En el octavo", "En el segundo", "En el décimo", "El microtexto indica el octavo piso."),
        ("{F} ¿Cuánto tiempo lleva malo el ascensor? Completa con una palabra: un ...", "mes", "El texto dice que está malo hace un mes."),
        ("ab", "{F} ¿Con qué se compara el sol?", "Con un pan", "Con una montaña", "La última oración dice «enorme, como un pan»."),
        ("abc", "{F} ¿Qué efecto produce «como quien mira una montaña»?", "Hace ver la escalera como un desafío enorme", "Hace ver la escalera como un paseo agradable", "Hace ver la escalera como un adorno del edificio", "La montaña evoca altura y esfuerzo."),
        ("abc", "{F} ¿Qué efecto produce «Baja un peldaño. Otro. Otro»?", "Hace sentir la lentitud y el esfuerzo de cada paso", "Hace sentir que baja corriendo y sin problemas", "Hace sentir que se detuvo y volvió a su casa", "Las pausas separan y alargan cada peldaño."),
        ("ab", "{F} La comparación del sol con un pan sugiere:", "una recompensa cálida al llegar abajo", "un peligro que lo espera en la calle", "El pan se asocia con calor y alimento."),
        ("abc", "{F} ¿Qué le falta a la interpretación del estudiante?", "Decir qué efecto producen los recursos y qué sentido crean", "Contar cuántas oraciones y palabras tiene el microtexto completo", "Nombrar muchos más recursos aunque no estén", "Solo lista nombres y entrega una valoración."),
        ("abc", "{F} ¿Cuál oración une cita, efecto y sentido?", "«Otro. Otro» alarga la bajada y muestra cuánto cuesta algo cotidiano sin ascensor", "En el texto hay una repetición y también aparece una comparación bonita que llama mucho la atención", "Don Eliseo vive en el octavo piso y el ascensor está malo hace un mes", "Incluye las tres piezas del análisis."),
        ("ab", "{F} ¿Qué cita es adecuadamente breve para analizar la primera comparación?", "«como quien mira una montaña»", "Todo el microtexto, desde la primera hasta la última palabra", "Bastan las palabras donde ocurre el recurso."),
        ("abc", "{F} ¿Qué tema puede interpretarse a partir de los efectos?", "La dignidad del esfuerzo ante una barrera diaria", "La historia de la construcción de los edificios", "La preparación del pan en las mañanas", "La escalera y la llegada al sol sostienen esa idea."),
        ("ab", "{F} ¿Sería válido decir que el texto muestra que don Eliseo odia a sus vecinos?", "No: nada en el texto habla de sus vecinos", "Sí: quien baja escaleras siempre está enojado", "Una lectura necesita apoyo en las palabras del texto."),
        ("abc", "{F} Para un lector que no conoce los nombres de los recursos, ¿qué conviene?", "Explicar qué se siente y por qué, usando la cita", "Usar solo los nombres técnicos sin más detalle", "Omitir las citas para que el texto quede corto", "Así se entiende aunque no domine los términos."),
        ("abc", "{F} Una estudiante distingue recursos con facilidad, pero le cuesta explicar el sentido. ¿Qué meta le sirve?", "Completar «y con eso muestra...» después de cada efecto", "Memorizar otros diez nombres de recursos literarios", "Leer únicamente textos que no tengan comparaciones", "Ataca justo la pieza que le falta."),
    ],
    ctx=("abc", "En un edificio de ejemplo quieren pegar el microtexto para pedir con respeto la reparación del ascensor. ¿Qué nota lo acompaña mejor?", "«La escalera es una montaña para algunos vecinos: reparemos el ascensor»", "«Este microtexto tiene dos comparaciones y una repetición de palabras»", "«Quien no pague la reparación es la peor persona de todo el edificio»", "Usa el efecto del texto para pedir sin atacar a nadie."),
    sc=[("En Lengua y Literatura: ¿qué tres piezas tiene un análisis de efecto estético?", "Recurso citado, efecto que produce y sentido que construye", "Con las tres el recurso se convierte en interpretación."),
        ("En Lengua y Literatura: ¿cuánto se cita del texto?", "Solo las palabras donde ocurre el recurso", "Una cita breve enfoca la atención."),
        ("En Lengua y Literatura: ¿qué actividad cierra el recorrido del módulo?", "Reconocer qué se domina y qué falta reforzar", "Esa mirada permite decidir los próximos pasos.")],
    op=("Lee la ficha: {F} Reescribe la interpretación del estudiante con dos recursos y sus tres piezas. Después anota cuál de estas tareas dominas más y cuál reforzarás: interpretar escenas, comentar temas, relacionar referentes o analizar efectos.",
        "«Como quien mira una montaña» hace ver la escalera enorme y muestra que bajar es una hazaña. «Otro. Otro» alarga cada paso y hace sentir el cansancio. Domino comentar temas; reforzaré relacionar referentes.",
        ["analiza dos recursos con cita, efecto y sentido", "evita valorar sin razones", "declara fortaleza y meta"], ["cuatro o cinco oraciones"], ["volver a hacer una lista", "no elegir una meta concreta"], "Revisa cada recurso con la fórmula de las tres piezas."),
    reinforce="Toma una frase del microtexto y completa: «hace sentir... y muestra...».",
    extend="Escribe un microtexto propio de cuatro oraciones y su análisis con las tres piezas.",
)

"""Lenguaje y Comunicación EPJA Nivel 3 básico, módulo 2: OAD-07, organizadores gráficos y estereotipos. Textos originales con datos inventados."""
from __future__ import annotations

from hc_common import make_build

build = make_build(
    "Lápiz, regla, goma y cuaderno. Los textos están escritos aquí y son inventados para este cuaderno. "
    "Los organizadores se dibujan a mano con cajas y líneas simples; no necesitas computador ni internet."
)
O = "EPJA-LECO-NB3-OAD-07"

F1 = ("Texto de ejemplo: «Para pedir un certificado en la municipalidad ficticia de Los Robles hay tres vías. Presencial: se atiende en la ventanilla, de lunes a viernes. "
      "En línea: se pide en cualquier momento y llega al correo. Por teléfono: solo se entrega orientación.»")

build(
    O, 1, F1,
    use="Hoy convierto un texto en un esquema para ver de un vistazo cómo se ordena la información.",
    prior=["He hecho listas para compras o tareas.", "He pedido algún documento o información.", "Sé distinguir tema e ideas principales."],
    explain=[
        "Un organizador gráfico es un dibujo ordenado de ideas: usa cajas, líneas, flechas o columnas. Muestra qué va con qué, algo que en un párrafo largo cuesta ver.",
        "El más sencillo es el esquema de llaves o de ramas. Arriba o a la izquierda va el tema; desde ahí salen las ideas principales; de cada una salen sus detalles. En el texto de ejemplo, el tema es pedir un certificado y salen tres ramas: presencial, en línea y por teléfono.",
        "Para hacerlo, primero lee, luego marca las categorías y al final escribe palabras clave, no oraciones largas. Si una rama queda vacía o un dato no cabe en ninguna, revisa tu orden.",
    ],
    vocab=[("organizador gráfico", "dibujo que ordena ideas con cajas, líneas o columnas"), ("rama", "línea que sale del tema hacia una idea"), ("categoría", "grupo de cosas con algo en común"), ("vía", "camino o forma de hacer un trámite")],
    worked=[
        ("Hacer un esquema de ramas", "«Hay dos tipos de residuos: orgánicos, como cáscaras, y reciclables, como latas».", ["Tema al centro: residuos.", "Dos ramas: orgánicos y reciclables.", "En cada rama, su ejemplo: cáscaras; latas."], "Residuos: orgánicos (cáscaras) y reciclables (latas)."),
        ("Elegir palabras clave", "«La atención presencial se realiza de lunes a viernes».", ["Quito palabras de enlace.", "Conservo la vía y los días."], "Presencial: lunes a viernes."),
    ],
    mistakes=[
        ("Copiar oraciones enteras dentro de las cajas.", "El esquema deja de verse de un vistazo.", "Usa dos a cinco palabras por caja."),
        ("Poner un detalle al mismo nivel que una categoría.", "Se confunde la jerarquía de las ideas.", "Pregunta: ¿esto es un grupo o algo que está dentro de un grupo?"),
    ],
    T=[
        ("abc", "{F} ¿Qué va en la caja central del esquema?", "Pedir un certificado", "Ventanilla", "Correo", "Es el tema del que salen todas las vías."),
        ("=", "{F} ¿Cuántas ramas principales salen del tema?", "1+1+1", "Hay una rama por cada vía: presencial, en línea y teléfono.", " ramas"),
        ("abc", "{F} ¿Qué detalle va en la rama «En línea»?", "Llega al correo", "Lunes a viernes", "Solo orientación", "El texto asocia el envío al correo con la vía en línea."),
        ("ab", "{F} En la rama «Por teléfono» se escribe:", "solo orientación", "entrega del certificado", "El texto dice que por teléfono únicamente se orienta."),
        ("abc", "{F} ¿Cuál es una categoría y no un detalle?", "Presencial", "Ventanilla", "Correo", "Presencial agrupa los datos de una forma de atención."),
        ("ab", "Dentro de una caja conviene escribir:", "palabras clave", "la oración completa", "Las palabras clave permiten ver la estructura rápido."),
        ("ab", "{F} Alguien necesita pedirlo un domingo. En el esquema elige la rama:", "En línea", "Presencial", "Es la vía que funciona en cualquier momento."),
        ("{F} Escribe en palabras clave la rama presencial.", "Presencial: ventanilla, lunes a viernes", "Conserva la vía, el lugar y los días sin oraciones largas."),
        ("abc", "{F} ¿Qué dato NO cabe en el esquema porque no está en el texto?", "El precio del certificado", "El horario de lunes a viernes", "El envío al correo", "El texto no habla de cobros."),
        ("abc", "¿Qué esquema ordena bien «Frutas: manzana. Verduras: lechuga»?", "Alimentos: frutas (manzana) y verduras (lechuga)", "Manzana: frutas, verduras, lechuga", "Lechuga: alimentos y manzana", "Respeta la jerarquía de grupo y ejemplo."),
        ("ab", "Si un dato no cabe en ninguna rama, conviene:", "revisar las categorías o abrir otra si el texto la justifica", "borrar el dato sin pensarlo", "El esquema debe representar toda la información relevante."),
        ("Ordena en dos categorías: bus, bicicleta, tren, caminar. Escribe los nombres de los grupos.", "Por ejemplo: transporte con motor (bus, tren) y sin motor (bicicleta, caminar)", "El criterio del motor separa los cuatro elementos sin que sobre ninguno."),
        ("ab", "{F} Frente al texto, el esquema sirve sobre todo para:", "comparar las tres vías de un vistazo", "agregar vías que no existen", "Ordena la información para ver diferencias."),
    ],
    ctx=("{F} Una persona quiere ir en persona a pedirlo. ¿Qué datos del esquema le das?", "Que se atiende en la ventanilla de lunes a viernes.", "Son los detalles de la rama presencial."),
    sc=[
        ("¿Qué muestra un organizador gráfico?", "Cómo se relacionan las ideas", "Hace visible el orden y la jerarquía."),
        ("¿Dónde va el tema en un esquema de ramas?", "En el punto de partida, al centro o arriba", "De él nacen las ideas principales."),
        ("¿Oraciones largas o palabras clave?", "Palabras clave", "Con pocas palabras el esquema se lee más rápido."),
    ],
    op=("{F} Dibuja el esquema de ramas completo y explica en una oración por qué lo ordenaste así.",
        "«Certificado: presencial (ventanilla, lunes a viernes), en línea (cualquier momento, correo), teléfono (orientación). Lo ordené por vías porque así el texto las presenta.»",
        ["Tema como punto de partida.", "Tres ramas con detalles correctos.", "Explica el criterio."],
        "Esquema dibujado y oración de justificación.",
        ["Mezclar detalles entre vías.", "Escribir párrafos en las cajas."],
        "Revisa cada detalle contra el texto y muévelo a su rama correcta."),
    reinforce="Haz un esquema de ramas de tus tareas de ejemplo de un día en dos grupos.",
    extend="Agrega al esquema una columna de preguntas que harías sobre cada vía.",
)

F2 = ("Cuatro situaciones de ejemplo. Situación 1: los pasos para inscribirse en un curso, en orden. Situación 2: ventajas de dos planes de internet ficticios. "
      "Situación 3: hechos de la historia de una sede vecinal: 2005 se funda, 2012 se amplía, 2020 cierra por reparaciones. Situación 4: ideas sobre la salud y cómo se relacionan.")

build(
    O, 2, F2,
    use="Hoy aprendo los nombres de los organizadores y cuál conviene para cada tipo de información.",
    prior=["Sé hacer un esquema de ramas.", "He seguido pasos de un instructivo.", "He comparado dos ofertas antes de elegir."],
    explain=[
        "No todas las ideas se ordenan igual. La línea de tiempo sirve para sucesos en el orden en que ocurrieron. El diagrama de flujo muestra pasos de un proceso unidos por flechas.",
        "El cuadro comparativo usa columnas para lo que se compara y filas para los criterios, es decir, los aspectos que se miran. El mapa conceptual une conceptos con líneas que llevan palabras de enlace, como «incluye» o «produce».",
        "El mapa mental parte de una idea central y abre ramas libres, útil para reunir lo que ya se sabe. Para elegir, pregunta: ¿hay orden en el tiempo?, ¿son pasos?, ¿se compara?, ¿se relacionan conceptos?",
    ],
    vocab=[("línea de tiempo", "línea con sucesos ordenados por fecha"), ("diagrama de flujo", "cajas unidas por flechas que muestran pasos"), ("cuadro comparativo", "tabla que contrasta dos o más cosas"), ("mapa conceptual", "conceptos unidos con palabras de enlace")],
    worked=[
        ("Elegir según el orden", "Información: preparar una postulación, paso a paso.", ["Hay acciones que se hacen una después de otra.", "Las flechas mostrarán el orden."], "Diagrama de flujo."),
        ("Armar un enlace de mapa conceptual", "Conceptos: «ejercicio» y «bienestar».", ["Busco el verbo que los relaciona.", "Escribo la palabra sobre la línea."], "Ejercicio — favorece → bienestar."),
    ],
    mistakes=[
        ("Usar línea de tiempo para comparar dos productos.", "No hay sucesos en orden, sino características.", "Usa un cuadro comparativo."),
        ("Unir conceptos con líneas sin palabra de enlace.", "No se sabe qué relación existe.", "Escribe sobre cada línea un verbo o frase corta."),
    ],
    T=[
        ("abc", "{F} ¿Qué organizador conviene en la situación 1?", "Diagrama de flujo", "Cuadro comparativo", "Línea de tiempo con años", "Son pasos que se siguen en orden."),
        ("abc", "{F} ¿Y en la situación 2?", "Cuadro comparativo", "Diagrama de flujo", "Línea de tiempo", "Se contrastan las ventajas de dos planes."),
        ("abc", "{F} ¿Y en la situación 3?", "Línea de tiempo", "Mapa mental", "Cuadro comparativo", "Son hechos ubicados en distintos años."),
        ("ab", "{F} Para la situación 4 conviene:", "un mapa conceptual", "una línea de tiempo", "Se trata de ideas y de las relaciones entre ellas."),
        ("=", "{F} ¿Cuántos años pasaron entre la fundación y la ampliación de la sede?", "2012-2005", "Se resta el año de fundación al de ampliación.", " años"),
        ("ab", "{F} En la línea de tiempo de la sede, 2012 va:", "entre 2005 y 2020", "antes de 2005", "La línea sigue el orden en que ocurrieron."),
        ("abc", "{F} En el cuadro de los planes, ¿qué va en las filas?", "Los criterios, como velocidad o precio", "Los nombres de los dos planes", "El título del cuadro", "Las filas son los aspectos que se comparan."),
        ("¿Qué palabra de enlace uniría «agua» y «sed» en un mapa conceptual?", "calma (o quita)", "Expresa la relación del primer concepto con el segundo."),
        ("ab", "Las flechas de un diagrama de flujo indican:", "el orden de los pasos", "cuál paso es más bonito", "Dirigen de una acción a la siguiente."),
        ("abc", "¿Qué información conviene reunir en un mapa mental?", "Una lluvia de ideas sobre cuidar plantas", "El orden exacto de una receta", "Fechas de una historia", "El mapa mental admite ramas libres alrededor de una idea."),
        ("ab", "Para ver quién ofrece más minutos, un párrafo largo o un cuadro:", "el cuadro permite comparar fila por fila", "el párrafo, porque tiene más palabras", "Las columnas ponen los datos lado a lado."),
        ("Nombra el organizador para mostrar «primero lavar, luego pelar, después cortar».", "Diagrama de flujo", "Son acciones que se realizan una tras otra."),
        ("abc", "Una persona quiere mostrar causas de un problema y cómo se conectan. Elige:", "Un mapa conceptual con enlaces", "Una línea de tiempo sin fechas", "Una lista de compras", "Los enlaces explicitan las relaciones entre causas."),
    ],
    ctx=("{F} Te piden mostrar a vecinos nuevos la historia de la sede. ¿Qué dibujas y en qué orden?", "Una línea de tiempo: 2005 fundación, 2012 ampliación, 2020 cierre por reparaciones.", "Muestra los hechos según el año en que ocurrieron."),
    sc=[
        ("¿Cuál organizador usa fechas?", "La línea de tiempo", "Ubica los sucesos según el momento en que ocurrieron."),
        ("¿Cuál usa columnas y filas?", "El cuadro comparativo", "Permite contrastar las alternativas criterio por criterio."),
        ("¿Qué lleva cada línea de un mapa conceptual?", "Una palabra de enlace", "Indica cómo se relacionan los conceptos."),
    ],
    op=("{F} Elige dos situaciones y dibuja su organizador. Explica por qué elegiste cada tipo.",
        "«Situación 3: línea 2005 — 2012 — 2020 con sus hechos, porque hay fechas. Situación 1: flecha de llenar ficha a entregarla, porque son pasos.»",
        ["El tipo coincide con la información.", "El orden es correcto.", "Da una razón para cada elección."],
        "Dos organizadores con justificación.",
        ["Elegir por gusto sin mirar la información.", "Omitir los años."],
        "Antes de dibujar, responde: ¿hay tiempo, pasos, comparación o relaciones?"),
    reinforce="Haz una lista de los cuatro tipos y escribe un ejemplo de uso diario para cada uno.",
    extend="Transforma la situación 2 en un cuadro con datos inventados rotulados como ejemplo.",
)

F3 = ("Texto de ejemplo: «El sueño cumple funciones importantes. Permite que el cuerpo descanse y que la memoria ordene lo aprendido. "
      "La falta de sueño produce cansancio y dificulta la concentración. Las pantallas encendidas de noche pueden retrasar el sueño.»")

build(
    O, 3, F3,
    use="Hoy armo un mapa conceptual paso a paso, desde subrayar los conceptos hasta revisar los enlaces.",
    prior=["Conozco los tipos de organizador.", "Subrayo ideas principales.", "He notado cómo me siento cuando duermo poco."],
    explain=[
        "Paso 1: lee y subraya los conceptos, que suelen ser sustantivos: sueño, cuerpo, memoria, cansancio, concentración, pantallas.",
        "Paso 2: elige el concepto más general y ponlo arriba: «sueño». Paso 3: ubica debajo los conceptos que se relacionan con él.",
        "Paso 4: une con líneas y escribe palabras de enlace tomadas del sentido del texto: «permite descanso de», «su falta produce». Paso 5: lee cada unión como una oración; si no se entiende o dice algo falso, corrígela. Recuerda que este texto es un ejemplo escolar; ante problemas de sueño, la orientación la da un centro de salud.",
    ],
    vocab=[("concepto", "idea que se nombra con una o pocas palabras"), ("sustantivo", "palabra que nombra seres, cosas o ideas"), ("jerarquía", "orden de lo más general a lo más particular"), ("enlace", "palabra que explica la unión entre dos conceptos")],
    worked=[
        ("Construir una unión", "«La falta de sueño produce cansancio».", ["Conceptos: falta de sueño y cansancio.", "Enlace: «produce».", "Leo: la falta de sueño produce cansancio."], "Falta de sueño — produce → cansancio."),
        ("Revisar una unión errada", "Mapa: «pantallas — mejoran → sueño».", ["Leo la unión como oración.", "El texto dice que pueden retrasarlo."], "Pantallas — pueden retrasar → sueño."),
    ],
    mistakes=[
        ("Poner un verbo como concepto, por ejemplo «permite».", "El verbo describe la relación, no es la idea.", "Deja los verbos sobre las líneas."),
        ("Cambiar «pueden retrasar» por «impiden».", "Se exagera lo que el texto afirma.", "Conserva la fuerza de las palabras originales."),
    ],
    T=[
        ("abc", "{F} ¿Cuál es el concepto más general?", "Sueño", "Pantallas", "Cansancio", "Todos los demás se relacionan con él."),
        ("abc", "{F} ¿Cuál palabra es un sustantivo que va en una caja?", "memoria", "permite", "dificulta", "Nombra una capacidad y no una acción."),
        ("ab", "{F} Entre «falta de sueño» y «cansancio» el enlace es:", "produce", "evita", "La tercera oración usa esa relación."),
        ("ab", "{F} Entre «pantallas de noche» y «sueño» el enlace fiel es:", "pueden retrasar", "siempre impiden", "El texto habla de una posibilidad y de retraso."),
        ("abc", "{F} ¿Qué hace el sueño con lo aprendido?", "Permite que la memoria lo ordene", "Lo borra", "Lo copia en pantallas", "La segunda oración describe esa función del sueño."),
        ("ab", "{F} «concentración» va unida a la falta de sueño con:", "dificulta", "mejora", "La falta de sueño la vuelve más difícil."),
        ("=", "Un mapa tiene 6 conceptos y cada uno, salvo el principal, tiene una línea hacia él o hacia otro. ¿Cuántas líneas hay?", "6-1", "Cada concepto distinto del principal aporta una línea.", " líneas"),
        ("¿Qué paso sirve para detectar un enlace equivocado?", "Leer cada unión como una oración", "Si la oración suena falsa, el enlace está mal."),
        ("abc", "{F} ¿Qué unión es falsa según el texto?", "Las pantallas de noche ayudan a ordenar lo aprendido", "El sueño permite que el cuerpo descanse", "La falta de sueño dificulta la concentración", "El texto no afirma nada así."),
        ("ab", "El orden recomendado es:", "subrayar conceptos y luego unirlos", "dibujar líneas y después leer", "Primero se necesitan las ideas que se van a conectar."),
        ("{F} Completa la unión: sueño — permite que descanse → ___", "el cuerpo", "La segunda oración atribuye el descanso al cuerpo."),
        ("abc", "{F} ¿Dónde pondrías «memoria»?", "Debajo de sueño, unida por «ayuda a ordenar en»", "Arriba de sueño como tema", "Sin ninguna línea", "Es un concepto subordinado al tema."),
        ("ab", "Un mapa con muchas cajas y ningún enlace:", "no muestra cómo se relacionan las ideas", "es un mapa conceptual completo", "Los enlaces son los que dan sentido."),
    ],
    ctx=("{F} Explicas el mapa a una persona que trabaja de noche. ¿Qué unión sobre las pantallas le lees?", "Las pantallas encendidas de noche pueden retrasar el sueño.", "Es la unión fiel del texto, sin exagerar."),
    sc=[
        ("¿Qué va en las cajas?", "Conceptos", "Las relaciones van en los enlaces."),
        ("¿Qué va sobre las líneas?", "Palabras de enlace", "Dicen cómo se relacionan los dos conceptos unidos."),
        ("¿Dónde se coloca el concepto más general?", "Arriba", "Desde ese concepto descienden los que son más particulares."),
    ],
    op=("{F} Dibuja el mapa conceptual completo y escribe dos de sus uniones como oraciones.",
        "«Sueño arriba; debajo cuerpo, memoria, falta de sueño y pantallas con enlaces. Oraciones: el sueño permite que el cuerpo descanse; la falta de sueño produce cansancio.»",
        ["Tema arriba.", "Enlaces escritos y fieles.", "Las oraciones se entienden."],
        "Mapa con dos oraciones leídas.",
        ["Dejar líneas sin palabra.", "Agregar consejos que el texto no da."],
        "Lee en voz alta cada unión y compárala con la oración original."),
    reinforce="Arma un mapa de tres cajas sobre un tema conocido y lee sus uniones.",
    extend="Agrega al mapa una causa de falta de sueño de ejemplo, marcada como idea tuya.",
)

F4 = ("Texto de ejemplo: «El taller de costura se reúne los martes, dura dos horas y cuesta 3.000 pesos al mes en materiales; cupo de 12 personas. "
      "El taller de electricidad básica se reúne los jueves, dura tres horas y es gratuito; cupo de 8 personas. Ambos entregan constancia de participación.»")

build(
    O, 4, F4,
    use="Hoy practico con apoyo cómo llenar un cuadro comparativo y sacar conclusiones de él.",
    prior=["Sé cuándo usar un cuadro comparativo.", "He comparado horarios y costos.", "Sé sumar y restar precios."],
    explain=[
        "Un cuadro comparativo se arma en cuatro movimientos. Primero, anota arriba lo que comparas: aquí, costura y electricidad. Segundo, elige criterios para las filas: día, duración, costo, cupo y constancia.",
        "Tercero, completa cada casilla solo con datos del texto. Si un dato falta, escribe «no se informa»; no lo adivines. Cuarto, lee fila por fila para ver semejanzas y diferencias.",
        "Las conclusiones dependen de la necesidad de quien lee. El cuadro muestra que uno es gratuito y que el otro tiene más cupos, pero no decide cuál es mejor. «Mejor» es una valoración que necesita un criterio personal.",
    ],
    vocab=[("criterio", "aspecto que se usa para comparar"), ("casilla", "cada espacio de un cuadro"), ("semejanza", "algo en que dos cosas se parecen"), ("constancia", "papel que acredita que alguien participó")],
    worked=[
        ("Completar una casilla", "Criterio: día. Taller de costura.", ["Busco en el texto la oración de costura.", "Copio solo el dato."], "Martes."),
        ("Dato ausente", "Criterio: sala. Taller de costura.", ["Busco la sala en el texto.", "No aparece."], "«No se informa»."),
    ],
    mistakes=[
        ("Inventar un dato para no dejar la casilla vacía.", "El cuadro dejaría de ser confiable.", "Escribe «no se informa»."),
        ("Usar criterios distintos para cada columna.", "Así no se puede comparar.", "Cada fila debe responder lo mismo para ambas."),
    ],
    T=[
        ("ab", "{F} Casilla «día» de electricidad:", "jueves", "martes", "El texto sitúa electricidad los jueves."),
        ("abc", "{F} Casilla «constancia» de ambos:", "Sí, en los dos", "Solo en costura", "No se informa", "La última oración lo dice para ambos."),
        ("abc", "{F} ¿Cuál es una semejanza?", "Los dos entregan constancia", "Los dos son gratuitos", "Los dos duran dos horas", "Es el único rasgo compartido que se informa."),
        ("=", "{F} ¿Cuántos cupos suman los dos talleres?", "12+8", "Doce de costura más ocho de electricidad.", " cupos"),
        ("=", "{F} ¿Cuánto se gasta en materiales de costura en 4 meses?", "4*3000", "Cuatro meses a 3.000 pesos cada uno.", " pesos"),
        ("ab", "{F} Casilla «costo» de electricidad:", "gratuito", "3.000 pesos", "El texto dice que no se cobra."),
        ("abc", "{F} Alguien solo puede los martes. ¿Qué fila del cuadro mira?", "Día", "Cupo", "Constancia", "Saber si puede asistir depende del día del taller."),
        ("¿Qué se escribe en la casilla «profesor» si el texto no lo menciona?", "No se informa", "Cuando falta un dato, no se debe inventar."),
        ("ab", "{F} «Electricidad es mejor» es:", "una valoración que depende de un criterio", "un dato del cuadro", "El cuadro no incluye una escala de calidad."),
        ("abc", "{F} Si la prioridad es no gastar dinero, ¿qué taller conviene según los datos?", "Electricidad", "Costura", "No hay información de costos", "El texto informa que ese taller es gratuito."),
        ("abc", "{F} ¿Qué conclusión es válida?", "Electricidad dura una hora más por sesión", "Costura es más fácil", "Electricidad tiene más cupos", "Tres horas frente a dos permite esa comparación."),
        ("ab", "En una misma fila, una columna anota el horario y la otra el color. El problema es:", "usa criterios distintos y no permite comparar", "tiene demasiadas filas", "Cada fila debe preguntar lo mismo a ambas columnas."),
        ("Escribe una diferencia de cupo en una oración.", "Costura tiene 4 cupos más que electricidad.", "Al restar ocho cupos de doce quedan cuatro."),
    ],
    ctx=("{F} Una persona trabaja los martes y quiere un taller. ¿Qué le muestras y qué le adviertes?", "El de electricidad, los jueves y gratuito; advertirle que dura tres horas y tiene 8 cupos.", "Usa las filas relevantes sin decidir por ella."),
    sc=[
        ("¿Qué va en las columnas del cuadro?", "Lo que se compara", "Cada columna representa una de las alternativas comparadas."),
        ("¿Qué se escribe si falta un dato?", "No se informa", "De ese modo no se inventa ningún dato."),
        ("¿El cuadro decide cuál es mejor? Sí o no.", "No", "Muestra datos; la elección depende de cada persona."),
    ],
    op=("{F} Dibuja el cuadro completo y escribe una semejanza, una diferencia y una conclusión según una necesidad inventada.",
        "«Criterios: día, duración, costo, cupo, constancia. Semejanza: constancia. Diferencia: uno es gratuito. Conclusión: para quien puede los jueves y no quiere gastar, electricidad.»",
        ["Filas iguales para ambos.", "Datos correctos.", "Conclusión ligada a una necesidad."],
        "Cuadro y tres oraciones.",
        ["Concluir «es mejor» sin criterio.", "Cruzar los datos entre talleres."],
        "Verifica cada casilla con la oración del texto antes de concluir."),
    reinforce="Compara en un cuadro dos formas de ir a un lugar con criterios iguales.",
    extend="Agrega un criterio que falte en el texto y escribe la pregunta para averiguarlo.",
)

F5 = ("Dos avisos publicitarios inventados. Aviso A: «Detergente Brisa: porque las mamás saben dejar la ropa impecable». "
      "Aviso B: «Taladro Fuerte: para hombres de verdad». En un tercer aviso, una app de ejemplo muestra a una persona mayor confundida con el lema «Fácil hasta para los abuelos».")

build(
    O, 5, F5,
    use="Hoy reconozco estereotipos en avisos y los ordeno en un cuadro para analizarlos con criterio.",
    prior=["He visto publicidad en la calle o la televisión.", "Sé hacer un cuadro comparativo.", "Conozco personas que no calzan con lo que se dice de «su grupo»."],
    explain=[
        "Un estereotipo es una idea fija y simplificada sobre un grupo: «las mujeres cocinan», «los jóvenes son flojos». Un prejuicio es juzgar de antemano a alguien por pertenecer a un grupo.",
        "Los medios y la publicidad pueden reforzarlos con palabras o imágenes: quién aparece haciendo cada tarea, quién queda fuera, qué se da por sabido.",
        "Para analizar, usa un cuadro con cuatro columnas: aviso, grupo representado, idea que da por hecha y alternativa. La alternativa muestra cómo comunicar lo mismo sin encasillar. Cuestionar un estereotipo no es atacar a quien compra el producto; es leer con atención.",
    ],
    vocab=[("estereotipo", "idea fija y simplificada sobre un grupo"), ("prejuicio", "juicio hecho de antemano, sin conocer"), ("publicidad", "mensajes para convencer de comprar o usar algo"), ("lema", "frase corta que acompaña un aviso")],
    worked=[
        ("Analizar un aviso", "Aviso: «Cocina Fácil, el regalo ideal para ella».", ["Grupo: las mujeres.", "Idea dada por hecha: cocinar es tarea de ellas.", "Alternativa: «para quien disfruta cocinar»."], "Refuerza que la cocina corresponde a las mujeres."),
        ("Proponer una alternativa", "Aviso: «Herramientas para papá».", ["Quien usa herramientas puede ser cualquiera.", "Cambio el destinatario por la actividad."], "«Herramientas para quien repara en casa»."),
    ],
    mistakes=[
        ("Creer que un estereotipo positivo no es estereotipo.", "También encasilla: «los hombres siempre son fuertes».", "Revisa si atribuye algo a todo un grupo."),
        ("Cambiar un estereotipo por otro.", "Se sigue encasillando a las personas.", "Describe la actividad o necesidad sin asignarla a un grupo."),
    ],
    T=[
        ("abc", "{F} ¿Qué idea da por hecha el aviso A?", "Que lavar la ropa es tarea de las mamás", "Que la ropa se lava en seco", "Que los detergentes son caros", "Menciona solo a las mamás como quienes lavan bien."),
        ("abc", "{F} ¿Qué idea da por hecha el aviso B?", "Que usar herramientas es cosa de hombres", "Que el taladro es barato", "Que nadie usa taladros", "El lema asocia el taladro con la hombría."),
        ("ab", "{F} El tercer aviso presenta a las personas mayores como:", "poco capaces de usar tecnología", "expertas en la aplicación", "«Hasta para los abuelos» sugiere que les cuesta todo."),
        ("ab", "Un estereotipo es:", "una idea simplificada sobre un grupo", "un dato medido sobre una persona", "Generaliza sin mirar a cada persona."),
        ("abc", "{F} ¿Qué lema reemplaza mejor al del aviso A?", "Ropa impecable para quien lava en casa", "Para las mejores dueñas de casa", "Los papás tampoco saben lavar", "Describe la actividad sin asignarla a un grupo."),
        ("abc", "{F} ¿Y para el aviso B?", "Un taladro resistente para sus reparaciones", "Para mujeres valientes", "Solo para expertos varones", "Habla del producto y su uso sin género."),
        ("ab", "«Las mujeres son naturalmente cariñosas» es:", "un estereotipo, aunque suene amable", "un hecho comprobado para todas", "Atribuye un rasgo a un grupo completo."),
        ("¿Cuántas columnas tiene el cuadro de análisis propuesto y cuál es la última?", "Cuatro; la última es la alternativa", "Aviso, grupo, idea dada por hecha y alternativa."),
        ("abc", "{F} ¿Qué grupo se representa en el tercer aviso?", "Las personas mayores", "Los vendedores", "Los trabajadores de la construcción", "El lema nombra a los abuelos."),
        ("ab", "Rechazar de entrada a un postulante por su edad sin ver sus habilidades es:", "actuar con prejuicio", "hacer un análisis de datos", "Se juzga antes de conocer a la persona."),
        ("abc", "¿Qué elemento de una imagen conviene observar?", "Quién hace cada tarea", "El tamaño del papel", "El precio de la impresión", "La distribución de tareas puede reforzar ideas fijas."),
        ("Reescribe «Fácil hasta para los abuelos» sin estereotipo.", "Fácil de usar paso a paso.", "Destaca una característica del producto sin menospreciar a nadie."),
        ("ab", "Alguien dice que un aviso con estereotipo «no importa, es solo publicidad». Un buen contraargumento es:", "repetido muchas veces, puede reforzar ideas sobre quién hace qué", "la publicidad nunca la ve nadie", "La repetición influye en lo que se considera normal."),
    ],
    ctx=("{F} Un comité hará un aviso para un curso de cocina. ¿Cómo evitas el error del aviso A?", "Invitando a toda persona interesada en cocinar, sin nombrar un género.", "El destinatario se define por el interés y no por el grupo."),
    sc=[
        ("En Lenguaje y Comunicación: ¿Qué es un prejuicio?", "Un juicio hecho de antemano", "Se emite sin conocer a la persona."),
        ("¿Un estereotipo puede sonar positivo?", "Sí", "Aunque suene amable, igual encasilla a un grupo."),
        ("¿Qué propone la columna «alternativa»?", "Comunicar sin encasillar", "Reemplaza la idea fija por otra forma justa."),
    ],
    op=("{F} Dibuja el cuadro de cuatro columnas y analiza dos de los avisos.",
        "«A — mamás — lavar es tarea de ellas — Ropa impecable para quien lava. B — hombres — las herramientas son suyas — Para sus reparaciones.»",
        ["Identifica grupo e idea.", "Propone alternativas sin nuevos estereotipos.", "Usa las cuatro columnas."],
        "Cuadro con dos filas completas.",
        ["Insultar a quien creó el aviso.", "Cambiar un grupo por otro."],
        "Prueba tu alternativa preguntando si deja fuera a alguien."),
    reinforce="Observa tres avisos que recuerdes y anota quién hace cada tarea.",
    extend="Diseña en palabras un aviso inventado que muestre a distintas personas sin encasillarlas.",
)

F6 = ("Texto de ejemplo: «El reciclaje en el edificio tiene tres pasos: separar en casa, llevar a la sala común y retirar los viernes. Se reciben papel, vidrio y latas. No se reciben restos de comida.» "
      "Organizador de un compañero: «Tema: edificio. Pasos: retirar los viernes → separar en casa → llevar a la sala. Se reciben: papel, vidrio, latas, restos de comida.»")

build(
    O, 6, F6,
    use="Hoy reviso un organizador con errores, lo corrijo y decido qué debo cuidar en los míos.",
    prior=["He hecho esquemas, mapas y cuadros.", "Comparo el organizador con el texto.", "Sé que el orden de los pasos importa."],
    explain=[
        "Un buen organizador cumple cuatro criterios. Es fiel: no cambia ni agrega datos. Está completo: incluye lo importante. Está bien ordenado: respeta pasos, fechas o jerarquías. Es claro: usa pocas palabras y tiene título.",
        "Para revisar, compara cada caja con el texto. Marca con una señal lo correcto y encierra lo que no coincide.",
        "Un error pequeño puede cambiar lo que alguien hace. Si el organizador del edificio incluye restos de comida, un vecino podría dejarlos en la sala. Corregir no es fracasar: es la parte del trabajo que asegura que la información sirva a quien la use.",
    ],
    vocab=[("fiel", "que respeta lo que dice el texto"), ("completo", "que no deja fuera lo importante"), ("secuencia", "orden en que ocurren las cosas"), ("corregir", "cambiar lo que está mal")],
    worked=[
        ("Detectar un orden errado", "Texto: «Primero se paga y después se retira». Esquema: retirar → pagar.", ["Comparo la secuencia con el texto.", "Las flechas están al revés."], "Pagar → retirar."),
        ("Mejorar un título", "Título del esquema: «Cosas».", ["No dice de qué trata.", "Uso el tema del texto."], "«Cómo retirar un encargo»."),
    ],
    mistakes=[
        ("Revisar solo si se ve ordenado y bonito.", "Un diseño limpio puede tener datos falsos.", "Compara cada dato con el texto."),
        ("Borrar un paso para que quepa.", "El proceso queda incompleto.", "Reduce palabras, no pasos."),
    ],
    T=[
        ("abc", "{F} ¿Qué falla en el tema del compañero?", "«Edificio» no dice que se trata del reciclaje", "Es demasiado largo", "Está escrito con números", "El tema debe precisar el asunto."),
        ("abc", "{F} ¿Cuál es el primer paso correcto?", "Separar en casa", "Retirar los viernes", "Llevar a la sala", "El texto comienza la secuencia por separar."),
        ("ab", "{F} ¿Qué elemento sobra en «Se reciben»?", "restos de comida", "latas", "El texto dice que no se reciben."),
        ("abc", "{F} ¿Cuál es la secuencia correcta?", "separar → llevar → retirar", "llevar → separar → retirar", "retirar → llevar → separar", "Sigue el orden que da el texto."),
        ("ab", "{F} El retiro es los:", "viernes", "lunes", "El texto fija el viernes como día de retiro."),
        ("=", "{F} ¿Cuántos tipos de material se reciben correctamente?", "1+1+1", "Papel, vidrio y latas son tres.", " tipos"),
        ("¿Qué criterio falla cuando se agrega un dato que no está?", "Fidelidad (no es fiel)", "El organizador debe respetar el texto."),
        ("ab", "Un esquema sin título falla sobre todo en:", "claridad", "secuencia de pasos", "Sin título cuesta saber de qué trata."),
        ("abc", "{F} ¿Qué consecuencia tendría el error de la comida?", "Alguien podría dejar restos de comida en la sala", "Se perdería el día de retiro", "Se reciclaría más vidrio", "Un dato falso lleva a una acción equivocada."),
        ("Propón un mejor título para el organizador del edificio.", "Reciclaje en el edificio", "Nombra con precisión el tema del que se trata."),
        ("abc", "{F} ¿Dónde pondrías «No se reciben restos de comida»?", "En una caja aparte rotulada «No se reciben»", "Entre los pasos", "En el título", "Es una excepción que conviene destacar."),
        ("ab", "Para que quepa en media hoja, conviene:", "acortar las frases de las cajas", "eliminar un paso", "Así se ahorra espacio sin perder información importante."),
        ("abc", "{F} ¿Qué organizador combina mejor este texto?", "Un flujo de pasos y una lista de materiales", "Una línea de tiempo con años", "Un cuadro de dos talleres", "Hay una secuencia y una clasificación de materiales."),
    ],
    ctx=("{F} El organizador se pegará en la sala común. ¿Qué debe quedar muy visible?", "Qué se recibe, qué no se recibe y el orden de los pasos.", "Es lo que un vecino necesita para actuar bien."),
    sc=[
        ("Nombra los cuatro criterios.", "Fiel, completo, ordenado y claro", "Son cuatro preguntas útiles para revisar cualquier organizador."),
        ("¿Se pueden agregar datos que parezcan útiles?", "No", "El organizador debe representar solamente lo que dice el texto."),
        ("¿Qué se compara al revisar?", "Cada caja con el texto", "Al comparar cada caja se detectan los errores."),
    ],
    op=("{F} Corrige el organizador del compañero y escribe qué cambiaste y qué cuidarás en los tuyos.",
        "«Tema: reciclaje en el edificio. Separar → llevar → retirar (viernes). Se reciben: papel, vidrio, latas. No: comida. Cambié tema, orden y comida. Cuidaré la secuencia.»",
        ["Corrige los tres errores.", "Conserva lo correcto.", "Anota una meta personal."],
        "Organizador corregido y comentario.",
        ["Cambiar datos que estaban bien.", "No explicar los cambios."],
        "Pasa los cuatro criterios uno por uno sobre tu versión corregida."),
    reinforce="Revisa un organizador de una clase anterior con los cuatro criterios.",
    extend="Crea un organizador con un error a propósito y explica cómo lo descubriría otra persona.",
)

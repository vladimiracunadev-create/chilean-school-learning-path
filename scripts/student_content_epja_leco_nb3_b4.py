"""Lenguaje y Comunicación EPJA Nivel 3 básico, módulo 2: OAD-08, sintetizar en una infografía. Textos originales con datos inventados."""
from __future__ import annotations

from hc_common import make_build

build = make_build(
    "Lápiz, lápices de color si tienes, regla y hojas. La infografía se hace a mano: cajas, flechas, dibujos simples y barras. "
    "Los textos y cifras están escritos aquí y son inventados para este cuaderno."
)
O = "EPJA-LECO-NB3-OAD-08"

F1 = ("Descripción de una infografía de ejemplo: título «Cuidemos el agua en casa»; tres bloques con un dibujo cada uno: gota con llave («Cierra la llave al lavarte los dientes»), "
      "ducha («Duchas breves») y balde («Reutiliza el agua del lavado de verduras para regar»). Abajo: «Fuente: junta de vecinos de ejemplo».")

build(
    O, 1, F1,
    use="Hoy descubro qué es una infografía y cómo une pocas palabras con imágenes para informar rápido.",
    prior=["He visto afiches con dibujos y consejos.", "Sé encontrar ideas principales.", "He hecho organizadores con cajas."],
    explain=[
        "Una infografía es una lámina que explica un tema combinando texto breve, imágenes y a veces cifras. Se lee en poco tiempo y destaca lo esencial.",
        "Suele tener un título que anuncia el tema, bloques que separan las ideas, dibujos o íconos que ayudan a reconocer cada una y una fuente que dice de dónde salió la información.",
        "No es un texto largo con adornos. Cada imagen debe aportar: si un dibujo no se relaciona con su frase, confunde. Para leerla, parte por el título, sigue los bloques en orden y revisa la fuente. Así sabes de qué trata, qué recomienda o muestra y quién lo dice.",
    ],
    vocab=[("infografía", "lámina que informa con texto breve e imágenes"), ("ícono", "dibujo pequeño que representa una idea"), ("bloque", "sector separado de la lámina"), ("fuente", "origen de la información")],
    worked=[
        ("Leer una infografía", "Título: «Separa tus residuos»; tres dibujos: papel, vidrio, lata.", ["El título anuncia el tema.", "Cada dibujo indica un material.", "Las palabras confirman qué hacer."], "Informa que hay que separar tres materiales."),
        ("Relacionar imagen y frase", "Frase: «Duerme lo necesario». Dibujo posible: una cama o un auto.", ["La imagen debe ayudar a recordar la idea.", "La cama se asocia con dormir."], "Conviene la cama."),
    ],
    mistakes=[
        ("Llenar la lámina de párrafos.", "Nadie la lee de un vistazo.", "Deja frases cortas y una idea por bloque."),
        ("Poner dibujos solo para decorar.", "Distraen y pueden confundir.", "Elige imágenes que representen cada idea."),
    ],
    T=[
        ("abc", "{F} ¿Cuál es el tema?", "El cuidado del agua en casa", "El riego de plazas", "La limpieza dental", "El título de la lámina anuncia ese asunto."),
        ("=", "{F} ¿Cuántos consejos presenta?", "1+1+1", "Hay un consejo en cada uno de los tres bloques.", " consejos"),
        ("abc", "{F} ¿Qué dibujo acompaña «Duchas breves»?", "Una ducha", "Un balde", "Una gota con llave", "La descripción asocia ese ícono al consejo."),
        ("ab", "{F} ¿Quién entrega la información?", "la junta de vecinos de ejemplo", "una empresa de televisión", "Lo indica la fuente al pie."),
        ("abc", "{F} ¿Para qué sirve el balde?", "Para representar reutilizar agua para regar", "Para mostrar la ducha", "Para indicar el precio", "Acompaña el consejo de regar con agua usada."),
        ("ab", "En una infografía se espera:", "texto breve e imágenes que aportan", "un párrafo largo sin imágenes", "Combina ambos para informar con rapidez."),
        ("abc", "{F} ¿Qué parte se lee primero para saber de qué trata?", "El título", "La fuente", "El último dibujo", "El título es la parte que anuncia el asunto."),
        ("{F} ¿Qué palabra del título indica que es una invitación a actuar?", "Cuidemos", "Es un verbo que incluye a quien lee."),
        ("ab", "{F} Un dibujo de un auto junto a «Duchas breves»:", "confundiría porque no se relaciona", "aclararía el consejo", "La imagen debe representar la idea."),
        ("abc", "{F} ¿Qué consejo encaja como cuarto bloque?", "Revisa las llaves que gotean", "Compra un televisor nuevo", "Pinta la casa de azul", "Mantiene el tema del cuidado del agua."),
        ("ab", "¿Por qué es útil la fuente?", "permite saber quién afirma y consultar", "hace la lámina más grande", "Da la posibilidad de verificar la información."),
        ("Resume el mensaje general de la infografía en una oración.", "Con hábitos sencillos se puede cuidar el agua en casa.", "Reúne los tres consejos en una idea."),
        ("abc", "{F} ¿Qué faltaría para afirmar cuánta agua se ahorra?", "Datos medidos con su fuente", "Más colores", "Un título más largo", "Una cifra necesita una medición que la respalde."),
    ],
    ctx=("{F} La pegarán junto a los medidores. ¿Qué consejo aplica a quien lava verduras?", "Reutilizar el agua del lavado para regar.", "Es el bloque que trata el lavado de verduras."),
    sc=[
        ("¿Qué combina una infografía?", "Texto breve e imágenes", "Al combinarlos, la lámina informa de forma rápida."),
        ("¿Qué anuncia el título?", "El tema", "Saber el tema orienta la lectura de todo lo demás."),
        ("¿Para qué se incluye la fuente?", "Para saber de dónde viene la información", "Permite verificar el origen antes de confiar en ella."),
    ],
    op=("{F} Dibuja un boceto de esta infografía y agrega un cuarto bloque con su dibujo y frase.",
        "«Título arriba; gota, ducha, balde; cuarto: llave que gotea con «Repara las filtraciones»; fuente abajo.»",
        ["Conserva título y fuente.", "El cuarto bloque es del tema.", "El dibujo se relaciona con la frase."],
        "Boceto con cuatro bloques.",
        ["Escribir párrafos en los bloques.", "Poner dibujos sin relación."],
        "Muestra solo los dibujos a alguien y mira si adivina cada consejo."),
    reinforce="Observa un afiche cercano y anota título, bloques y fuente.",
    extend="Cambia el tema a ahorrar energía y propone tres bloques.",
)

F2 = ("Boceto de ejemplo: Zona 1, arriba y en letras grandes: «Donar sangre: ¿qué se pide?». Zona 2: tres cajas numeradas «1 Inscripción», «2 Entrevista», «3 Donación». "
      "Zona 3: gráfico de barras de una campaña inventada: lunes 12 personas, martes 18, miércoles 9. Zona 4: «Fuente: datos de ejemplo del cuaderno. Requisitos reales: consultar en el centro de salud».")

build(
    O, 2, F2,
    use="Hoy aprendo las partes de una infografía y qué función cumple cada una.",
    prior=["Sé que una infografía tiene título e imágenes.", "He visto gráficos de barras.", "Reconozco pasos numerados."],
    explain=[
        "Las partes de una infografía tienen tareas distintas. El título presenta el tema. Los bloques o cajas agrupan ideas. Los números o flechas indican en qué orden mirar.",
        "Un gráfico de barras compara cantidades: la barra más alta representa el número mayor. Necesita nombres en cada barra y, de preferencia, las cifras escritas.",
        "La jerarquía visual es el orden de importancia que se ve: lo grande o destacado se lee primero. La fuente va al final. En temas de salud, una infografía informa en general; los requisitos y la situación de cada persona los explica el centro de salud correspondiente.",
    ],
    vocab=[("gráfico de barras", "dibujo que compara cantidades con rectángulos"), ("jerarquía visual", "orden de importancia que se nota a la vista"), ("requisito", "condición que se debe cumplir"), ("boceto", "primer dibujo rápido de una idea")],
    worked=[
        ("Leer una barra", "Barras: viernes 5, sábado 10.", ["Miro las etiquetas y cifras.", "La barra del sábado es el doble de alta."], "El sábado hubo el doble que el viernes."),
        ("Asignar jerarquía", "Elementos: título, fuente, tres pasos.", ["El título es lo primero que debe verse.", "La fuente es de apoyo."], "Título grande, pasos medianos y fuente pequeña."),
    ],
    mistakes=[
        ("Dibujar barras sin nombres ni cifras.", "No se sabe qué comparan.", "Rotula cada barra."),
        ("Poner la fuente más grande que el título.", "El lector no sabe por dónde empezar.", "Da el mayor tamaño al tema."),
    ],
    T=[
        ("abc", "{F} ¿Qué función cumple la zona 1?", "Presentar el tema", "Citar la fuente", "Comparar cantidades", "Es el título escrito arriba y con letras grandes."),
        ("ab", "{F} Los números de las cajas indican:", "el orden de los pasos", "cuántas personas donaron", "Los números marcan la secuencia que sigue el proceso."),
        ("abc", "{F} ¿Qué día muestra la barra más alta?", "Martes", "Lunes", "Miércoles", "Con 18 personas es la mayor cifra."),
        ("=", "{F} ¿Cuántas personas hubo en los tres días?", "12+18+9", "Se suman las tres cifras de las barras.", " personas"),
        ("=", "{F} ¿Cuántas más hubo el martes que el miércoles?", "18-9", "La diferencia entre dieciocho y nueve.", " personas"),
        ("ab", "{F} Después de «Inscripción» viene:", "Entrevista", "Donación", "La caja 2 sigue a la caja 1."),
        ("abc", "{F} ¿Qué zona aclara de dónde salen los datos?", "La zona 4", "La zona 1", "La zona 2", "En esa zona aparece escrita la fuente de los datos."),
        ("{F} ¿Dónde se deben consultar los requisitos reales según la lámina?", "En el centro de salud", "La zona 4 lo indica expresamente."),
        ("ab", "El gráfico de barras sirve para:", "comparar cantidades", "narrar una historia familiar", "La altura de cada barra permite ver las diferencias."),
        ("abc", "{F} ¿Qué elemento debería ser el más grande?", "El título", "La fuente", "La cifra del miércoles", "La jerarquía visual empieza por el tema."),
        ("ab", "{F} «El martes siempre dona más gente» a partir de este gráfico es:", "una generalización que los datos no permiten", "un hecho seguro", "Solo hay datos de una campaña inventada."),
        ("{F} ¿Cuál es la barra más baja y cuánto mide en personas?", "Miércoles, 9 personas", "Es la menor de las tres cantidades del boceto: lunes 12, martes 18, miércoles 9."),
        ("abc", "{F} Para mostrar la secuencia de pasos sin números, usarías:", "Flechas entre las cajas", "Más barras", "Letras más pequeñas", "Las flechas señalan el recorrido de un paso a otro."),
    ],
    ctx=("{F} Un vecino pregunta si puede donar. Según la lámina, ¿qué le respondes?", "Que debe consultarlo en el centro de salud, porque la lámina no decide su caso.", "La zona 4 deriva los requisitos reales."),
    sc=[
        ("¿Qué indican flechas o números?", "El orden", "Guían la vista para leer en el orden correcto."),
        ("¿Qué necesita cada barra?", "Nombre y cifra", "Sin ambos no se entiende qué se está comparando."),
        ("¿Qué es la jerarquía visual?", "El orden de importancia que se ve", "Lo que más destaca suele leerse antes que el resto."),
    ],
    op=("{F} Copia el boceto, dibuja las barras proporcionales y rotula la función de cada zona.",
        "«Zona 1: título, presenta. Zona 2: pasos, ordenan. Zona 3: barras 12, 18, 9, comparan. Zona 4: fuente, respalda.»",
        ["Barras en orden de altura correcto.", "Todas rotuladas.", "Funciones bien nombradas."],
        "Boceto rotulado.",
        ["Hacer la barra del miércoles la más alta.", "Omitir la fuente."],
        "Usa la cuadrícula: un cuadrito por cada tres personas."),
    reinforce="Dibuja un gráfico de barras de tres días de ejemplo con sus cifras.",
    extend="Rediseña la jerarquía para quien lee a distancia y explica tu elección.",
)

F3 = ("Texto de ejemplo: «En invierno, las estufas ayudan a calentar la casa, pero exigen cuidado. Antes de encenderlas conviene revisar que estén en buen estado. "
      "Mientras funcionan, se debe ventilar la pieza y mantenerlas lejos de cortinas y ropa. Al dormir, es recomendable apagarlas. Muchas personas las usan para secar la ropa, una costumbre peligrosa.»")

build(
    O, 3, F3,
    use="Hoy sintetizo paso a paso un texto para convertirlo en los bloques de una infografía.",
    prior=["Identifico ideas principales y secundarias.", "Conozco las partes de una infografía.", "He visto estufas en uso."],
    explain=[
        "Sintetizar es reunir lo esencial con palabras propias y en menos espacio, sin cambiar el sentido. No es copiar la primera oración ni cortar al azar.",
        "Paso 1: escribe el tema. Paso 2: marca la idea de cada oración. Paso 3: agrupa las que se parecen; aquí, antes, durante y al dormir. Paso 4: convierte cada grupo en una frase corta que comience con un verbo: «Revisa», «Ventila», «Apaga».",
        "Paso 5: compara con el texto para ver que no falte una advertencia ni aparezca algo nuevo. Estas indicaciones son un ejemplo de lectura; para un caso real, sigue las instrucciones del fabricante y de las autoridades.",
    ],
    vocab=[("sintetizar", "reunir lo esencial en pocas palabras"), ("agrupar", "juntar lo que se parece"), ("advertencia", "aviso de un peligro"), ("ventilar", "dejar entrar aire")],
    worked=[
        ("De oración a frase corta", "«Antes de encenderlas conviene revisar que estén en buen estado».", ["Idea: revisar antes.", "Comienzo con un verbo."], "Revisa antes de encender."),
        ("Agrupar ideas", "«Ventilar» y «alejar de cortinas».", ["Ambas ocurren mientras la estufa funciona.", "Las pongo en el mismo bloque."], "Bloque «Mientras funciona»: ventila y aleja de telas."),
    ],
    mistakes=[
        ("Eliminar la advertencia sobre la ropa porque está al final.", "Es una de las ideas más importantes para la seguridad.", "Valora la importancia y no la posición."),
        ("Cambiar «conviene» por una cifra o norma inventada.", "La síntesis no agrega información.", "Quédate con lo que dice el texto."),
    ],
    T=[
        ("abc", "{F} ¿Cuál es el tema?", "El uso cuidadoso de las estufas en invierno", "El lavado de ropa", "La compra de cortinas", "Todo el texto trata del cuidado con las estufas."),
        ("abc", "{F} ¿Qué va en el bloque «Antes»?", "Revisar que estén en buen estado", "Apagarlas", "Ventilar la pieza", "La segunda oración habla de antes de encender."),
        ("ab", "{F} «Ventilar» va en el bloque:", "mientras funciona", "antes de comprar", "El texto lo asocia al funcionamiento."),
        ("ab", "{F} «Al dormir» corresponde la frase:", "Apaga la estufa", "Seca la ropa", "Es la recomendación para la noche."),
        ("abc", "{F} ¿Qué advertencia no puede faltar?", "No secar ropa en la estufa", "No usar cortinas nunca", "No abrir la puerta en invierno", "El texto califica esa costumbre de peligrosa."),
        ("¿Con qué tipo de palabra conviene empezar cada frase de acción?", "Con un verbo", "Un verbo al comienzo indica claramente qué hacer."),
        ("abc", "{F} ¿Cuál síntesis es fiel?", "Revisa, ventila, aleja las telas y apaga al dormir", "Las estufas son malas y no se usan", "Ventila solo antes de dormir", "Recoge las acciones del texto sin cambiar su sentido."),
        ("ab", "{F} «Las estufas son siempre peligrosas» como síntesis:", "exagera lo que dice el texto", "resume fielmente", "El texto reconoce que ayudan y que piden cuidado."),
        ("=", "{F} ¿Cuántos momentos agrupa el esquema antes, durante y al dormir?", "1+1+1", "Antes, durante y al dormir son tres momentos.", " momentos"),
        ("Sintetiza «mantenerlas lejos de cortinas y ropa» en máximo cuatro palabras.", "Aléjalas de las telas", "Conserva la acción y el objeto de riesgo en pocas palabras."),
        ("abc", "{F} ¿Qué frase agrega información que no está?", "Ventila exactamente cada diez minutos", "Ventila mientras funciona", "Apaga al dormir", "El texto no entrega ninguna frecuencia."),
        ("ab", "El paso 5 sirve para:", "comprobar que no falte ni sobre información", "elegir los colores", "Se compara la síntesis con el original."),
        ("abc", "{F} ¿Qué título de infografía sintetiza mejor?", "Estufas en invierno: caliéntate con cuidado", "Historia de la calefacción", "Cómo secar la ropa rápido", "Reúne la utilidad y la precaución."),
    ],
    ctx=("{F} Alguien en casa cuelga ropa sobre la estufa. ¿Qué bloque de tu infografía le muestras?", "La advertencia: no secar ropa en la estufa.", "Responde directamente a la costumbre peligrosa."),
    sc=[
        ("En Lenguaje y Comunicación: ¿Qué es sintetizar?", "Reunir lo esencial en pocas palabras", "Se reduce la extensión sin cambiar el sentido original."),
        ("¿Se agregan datos nuevos al sintetizar?", "No", "La síntesis representa el texto y no suma información."),
        ("¿Qué se hace después de marcar ideas?", "Agrupar las parecidas", "Cada grupo de ideas parecidas se vuelve un bloque."),
    ],
    op=("{F} Escribe los cinco pasos aplicados: tema, ideas, grupos, frases cortas y revisión.",
        "«Tema: estufas. Grupos: antes (revisa), durante (ventila, aleja telas), dormir (apaga), aviso (no seques ropa). Revisé: no agregué datos.»",
        ["Incluye la advertencia.", "Frases cortas con verbo.", "Muestra la revisión."],
        "Registro de los cinco pasos.",
        ["Copiar oraciones completas.", "Olvidar el momento de dormir."],
        "Cuenta las palabras de cada frase y busca bajar a cinco o menos."),
    reinforce="Convierte tres oraciones de un instructivo propio en frases con verbo.",
    extend="Diseña los íconos para cada bloque y descríbelos con palabras.",
)

F4 = ("Datos de una encuesta inventada a 40 vecinos sobre cómo van a la feria: caminando 20, en bus 12, en bicicleta 6, en auto 2. "
      "Fuente: encuesta de ejemplo de este cuaderno.")

build(
    O, 4, F4,
    use="Hoy practico con apoyo cómo mostrar cifras en una infografía sin confundir a quien la lee.",
    prior=["Leo gráficos de barras.", "Sumo y comparo cantidades.", "Sé que toda cifra necesita fuente."],
    explain=[
        "Antes de dibujar cifras, revisa que cuadren: la suma de las partes debe dar el total. Aquí, 20, 12, 6 y 2 suman 40.",
        "Después elige cómo mostrarlas. Barras para comparar; un número grande para destacar un dato; dibujos repetidos, donde cada figura vale una cantidad fija, por ejemplo una persona dibujada por cada 2 vecinos.",
        "Las palabras deben coincidir con los números. «La mitad» corresponde a 20 de 40. «La mayoría» es más de la mitad, así que no se aplica a 20 de 40. Escribe siempre a cuántas personas se preguntó: el resultado habla de ellas, no de todo el país ni de todo el barrio.",
    ],
    vocab=[("encuesta", "preguntas hechas a un grupo para reunir datos"), ("total", "la suma de todas las partes"), ("mitad", "una de dos partes iguales"), ("mayoría", "más de la mitad de un grupo")],
    worked=[
        ("Revisar la suma", "Datos: 7 sí, 3 no, total 10.", ["Sumo 7 y 3.", "Comparo con el total."], "Cuadra: 10."),
        ("Elegir la palabra correcta", "30 de 40 prefieren la mañana.", ["La mitad de 40 es 20.", "30 es más que 20."], "Se puede decir «la mayoría»."),
    ],
    mistakes=[
        ("Escribir «la mayoría camina» cuando son 20 de 40.", "20 es exactamente la mitad.", "Di «la mitad camina»."),
        ("Presentar los resultados como si fueran de todos los chilenos.", "Solo respondieron 40 vecinos.", "Indica siempre a quiénes se preguntó."),
    ],
    T=[
        ("=", "{F} Comprueba el total sumando las cuatro cifras.", "20+12+6+2", "Las partes suman las 40 personas encuestadas.", " vecinos"),
        ("ab", "{F} ¿Qué medio usa más gente?", "caminar", "el bus", "Veinte es la cifra mayor de las cuatro registradas."),
        ("=", "{F} ¿Cuántos vecinos no van caminando?", "40-20", "Al total se le restan quienes caminan.", " vecinos"),
        ("=", "{F} Si cada figura vale 2 vecinos, ¿cuántas figuras se dibujan para el bus?", "12/2", "Doce vecinos divididos en grupos de dos.", " figuras"),
        ("ab", "{F} Quienes caminan son:", "la mitad", "la mayoría", "20 de 40 es exactamente la mitad."),
        ("abc", "{F} ¿Qué barra debe ser la más corta?", "Auto", "Bicicleta", "Bus", "Solo dos personas van en auto."),
        ("=", "{F} ¿Cuántas personas más van en bus que en bicicleta?", "12-6", "La diferencia entre las dos cifras.", " vecinos"),
        ("{F} ¿Qué cantidad va como número grande si quieres destacar quienes caminan?", "20 de 40", "Muestra la cifra junto al total."),
        ("ab", "{F} «En el barrio nadie usa auto» es:", "falso según la encuesta: hay 2", "lo que muestran los datos", "Los datos muestran que dos encuestados usan el auto."),
        ("abc", "{F} ¿Qué titular es fiel?", "De 40 vecinos encuestados, la mitad va caminando a la feria", "Los chilenos caminan a la feria", "La mayoría odia el bus", "Precisa el grupo y la proporción."),
        ("ab", "{F} En un gráfico, bus y bicicleta deben verse:", "una barra del doble que la otra", "del mismo tamaño", "12 es el doble de 6."),
        ("{F} Escribe la fuente tal como debe ir en la lámina.", "Fuente: encuesta de ejemplo de este cuaderno", "Declara el origen y que es un ejemplo."),
        ("abc", "{F} Si alguien cambia 12 por 22 en bus, ¿cómo se detecta?", "La suma da 50 y no 40", "La fuente cambia sola", "El título queda más largo", "Sumar las partes revela el error."),
    ],
    ctx=("{F} La feria quiere instalar estacionamiento de bicicletas. ¿Qué dato aporta la encuesta?", "Que 6 de 40 vecinos encuestados van en bicicleta.", "Entrega la cifra con su grupo, sin exagerar."),
    sc=[
        ("¿Cuánto debe dar la suma de las partes?", "El total", "Si no cuadra, hay un error."),
        ("En Lenguaje y Comunicación: ¿Qué es la mayoría?", "Más de la mitad", "Para ser mayoría no basta con la mitad exacta."),
        ("¿Qué se debe indicar con los resultados?", "A cuántas y a quiénes se preguntó", "Limita el alcance de la conclusión."),
    ],
    op=("{F} Diseña el bloque de datos con barras o figuras, un titular fiel y la fuente.",
        "«Titular: la mitad camina. Barras 20, 12, 6, 2 rotuladas. Abajo: 40 vecinos, encuesta de ejemplo.»",
        ["Cifras correctas y proporcionales.", "Titular que no exagera.", "Incluye fuente y total."],
        "Bloque de datos dibujado.",
        ["Usar «mayoría» para la mitad.", "Omitir el total."],
        "Suma lo que dibujaste y compara con 40 antes de entregar."),
    reinforce="Pregunta ficticia: reparte 10 respuestas en tres opciones y dibuja barras.",
    extend="Muestra los mismos datos con figuras y compara cuál se entiende mejor.",
)

F5 = ("Encargo de ejemplo: la sede vecinal pide una infografía para invitar a un curso de uso del teléfono. Datos: sábados de 10:00 a 12:00, 4 sesiones, gratuito, cupo 15, inscripción en la sede. "
      "Borrador del equipo: dibujo de una abuela asustada con un teléfono y un joven riéndose; texto «Hasta tú puedes aprender».")

build(
    O, 5, F5,
    use="Hoy aplico lo aprendido a un encargo de la comunidad, cuidando el mensaje y evitando estereotipos.",
    prior=["Sintetizo y ordeno información.", "Reconozco estereotipos en avisos.", "He recibido invitaciones a actividades."],
    explain=[
        "Un encargo tiene propósito y destinatario. El propósito es para qué se hace: aquí, invitar. El destinatario es a quién se dirige: personas del barrio que quieran aprender.",
        "La infografía debe responder lo que esa persona necesita: qué, cuándo, cuánto dura, cuánto cuesta, cuántos cupos y cómo inscribirse.",
        "Las imágenes también comunican ideas. Una persona mayor asustada y un joven riéndose refuerzan el prejuicio de que la edad impide aprender, y pueden hacer que alguien no quiera ir. Mejor mostrar personas distintas aprendiendo juntas, con tono respetuoso: «Aprende a tu ritmo».",
    ],
    vocab=[("propósito", "para qué se hace un texto"), ("destinatario", "a quién va dirigido"), ("encargo", "trabajo que alguien pide"), ("tono", "actitud que transmite un mensaje")],
    worked=[
        ("Definir propósito y destinatario", "Encargo: avisar a trabajadores de un cambio de turno.", ["Propósito: informar el cambio.", "Destinatario: el equipo afectado."], "Informar al equipo cuándo cambia su turno."),
        ("Mejorar un tono", "Frase: «Hasta tú puedes».", ["«Hasta tú» sugiere que la persona es poco capaz.", "Cambio por una invitación respetuosa."], "«Todas las personas son bienvenidas»."),
    ],
    mistakes=[
        ("Adornar tanto que se olvide cómo inscribirse.", "La invitación no logra su propósito.", "Revisa la lista de preguntas del destinatario."),
        ("Usar la burla como recurso para llamar la atención.", "Hiere y refuerza prejuicios.", "Muestra a las personas con dignidad."),
    ],
    T=[
        ("abc", "{F} ¿Cuál es el propósito?", "Invitar al curso", "Vender teléfonos", "Informar un corte de luz", "El encargo pide una infografía para invitar."),
        ("ab", "{F} El destinatario son:", "personas del barrio que quieran aprender", "solo personas expertas en teléfonos", "El curso es para quienes quieren aprender a usarlos."),
        ("=", "{F} ¿Cuántas horas dura el curso completo?", "4*2", "Cuatro sesiones de dos horas cada una.", " horas"),
        ("abc", "{F} ¿Qué dato NO está en el encargo?", "El nombre del monitor", "El cupo", "El horario", "El encargo no menciona quién enseña."),
        ("ab", "{F} El borrador de la abuela asustada:", "refuerza un prejuicio sobre la edad", "informa mejor el horario", "Presenta a la persona mayor como incapaz."),
        ("abc", "{F} ¿Qué lema reemplaza mejor «Hasta tú puedes aprender»?", "Aprende a tu ritmo, te acompañamos", "Si no sabes, es tu culpa", "Solo para los que entienden", "Invita con respeto y sin encasillar."),
        ("ab", "{F} Un dibujo adecuado sería:", "personas de distintas edades practicando juntas", "alguien llorando frente a un teléfono", "Muestra a personas aprendiendo juntas y sin ninguna burla."),
        ("{F} ¿Dónde se hace la inscripción?", "En la sede", "El encargo señala que la inscripción es en la sede."),
        ("ab", "{F} Al diseñar, el dato «gratuito» conviene:", "destacarlo, porque ayuda a decidir", "esconderlo en letra mínima", "Es información relevante para quien lee."),
        ("abc", "{F} ¿Qué bloque ordena mejor los datos?", "Cuándo / Cuánto / Cómo inscribirse", "Abuela / Joven / Teléfono", "Colores / Letras / Bordes", "Esos bloques responden lo que el destinatario necesita saber."),
        ("abc", "{F} Si quedan 15 cupos y se inscriben 9 personas, ¿cuántos quedan?", "6", "9", "24", "Si a quince cupos se restan nueve, quedan seis."),
        ("Escribe el título de la infografía en menos de seis palabras.", "Por ejemplo: Curso gratuito de teléfono", "Anuncia el tema y un dato clave."),
        ("ab", "Antes de publicar, conviene que lo revise:", "alguien del grupo destinatario", "solo quien dibujó", "Puede detectar dudas o tonos que ofenden."),
    ],
    ctx=("{F} Una persona mayor (ejemplo) dice que le da vergüenza ir. ¿Qué parte de tu infografía la anima?", "El lema «Aprende a tu ritmo» y la imagen de personas distintas practicando.", "Comunica acompañamiento en vez de burla."),
    sc=[
        ("En Lenguaje y Comunicación: ¿Qué es el destinatario?", "A quién va dirigido el texto", "Define qué datos y tono usar."),
        ("¿Las imágenes pueden transmitir estereotipos?", "Sí", "Muestran quién puede o no hacer algo."),
        ("¿Qué pregunta responde el propósito?", "Para qué se hace", "Saber para qué se hace guía qué información elegir."),
    ],
    op=("{F} Dibuja el boceto final de la invitación, sin estereotipos, con todos los datos.",
        "«Título: curso gratuito de teléfono. Personas variadas practicando. Sábados 10:00 a 12:00, 4 sesiones, 15 cupos. Inscripción en la sede. Lema: aprende a tu ritmo.»",
        ["Incluye todos los datos.", "Imágenes respetuosas.", "Orden claro."],
        "Boceto completo.",
        ["Omitir cómo inscribirse.", "Mantener la burla del borrador."],
        "Responde con tu boceto: qué, cuándo, cuánto, cupos y dónde."),
    reinforce="Escribe propósito y destinatario de tres avisos que conozcas.",
    extend="Adapta la invitación para un mensaje de teléfono y explica qué quitarías.",
)

F6 = ("Infografía de un estudiante de ejemplo: título «Cosas»; cinco párrafos largos sobre alimentación en la sede; dibujo de un automóvil; gráfico sin rótulos; cifra «80 % de las personas come mal» sin fuente. "
      "Pauta: título claro, ideas breves, imágenes relacionadas, datos con fuente y orden de lectura.")

build(
    O, 6, F6,
    use="Hoy evalúo una infografía con una pauta, propongo mejoras y decido qué reforzar en la mía.",
    prior=["Conozco las partes de una infografía.", "Sé revisar cifras y fuentes.", "He corregido organizadores."],
    explain=[
        "Evaluar es comparar un trabajo con criterios claros y explicar el juicio. «No me gusta» no ayuda; «el título no dice el tema» sí, porque muestra qué cambiar.",
        "Usa la pauta punto por punto. En cada criterio anota «logrado» o «por mejorar», la evidencia que ves y una propuesta.",
        "Las cifras sin fuente merecen cuidado especial: si no se sabe de dónde salen ni a quiénes se preguntó, no se deben presentar como ciertas. Mejor quitarlas o conseguir un respaldo. Una retroalimentación respetuosa empieza por un acierto, sigue con una mejora concreta y mira el trabajo, no a la persona.",
    ],
    vocab=[("evaluar", "juzgar usando criterios y razones"), ("evidencia", "lo que se observa y apoya un juicio"), ("retroalimentación", "comentario que ayuda a mejorar"), ("respaldo", "dato o documento que apoya una afirmación")],
    worked=[
        ("Evaluar un criterio", "Criterio: título claro. Título: «Info».", ["Observo que no nombra un tema.", "Propongo un título preciso."], "Por mejorar; propuesta: «Horarios del consultorio»."),
        ("Comentar con respeto", "Un compañero hizo textos muy largos.", ["Parto por algo logrado: eligió un tema útil.", "Propongo acortar cada bloque."], "«Buen tema; probemos una frase por bloque»."),
    ],
    mistakes=[
        ("Evaluar a la persona en vez del trabajo.", "Desanima y no muestra cómo mejorar.", "Habla de lo que se ve en la lámina."),
        ("Dejar una cifra llamativa sin comprobar.", "Puede difundir información falsa.", "Pide la fuente o elimínala."),
    ],
    T=[
        ("abc", "{F} ¿Qué criterio falla con el título «Cosas»?", "Título claro", "Datos con fuente", "Orden de lectura", "Con esa palabra no se puede saber el tema."),
        ("ab", "{F} Los cinco párrafos largos incumplen:", "ideas breves", "imágenes relacionadas", "Una infografía requiere frases cortas y fáciles de ver."),
        ("ab", "{F} El dibujo del automóvil:", "no se relaciona con la alimentación", "representa bien el tema", "La imagen debe apoyar la idea."),
        ("abc", "{F} ¿Qué falla en «80 % de las personas come mal»?", "No indica fuente ni qué es comer mal", "El porcentaje es muy corto", "No tiene color", "Sin origen ni definición no se puede verificar."),
        ("abc", "{F} ¿Qué le falta al gráfico?", "Rótulos que digan qué comparan", "Un borde más grueso", "Una barra de adorno", "Sin nombres no se entiende qué compara cada barra."),
        ("abc", "{F} ¿Qué título propondrías?", "Alimentación en la sede: ideas para compartir", "Muchas cosas", "Mi trabajo", "Ese título nombra el tema de la lámina con claridad."),
        ("ab", "{F} Para la cifra sin respaldo, lo adecuado es:", "quitarla o conseguir su fuente", "hacerla más grande", "Una cifra sin respaldo no debe presentarse como cierta."),
        ("¿Qué tres cosas se anotan por cada criterio?", "Logro o mejora, evidencia y propuesta", "Así el juicio queda fundado y útil."),
        ("abc", "¿Cuál es una retroalimentación útil?", "Acorta cada párrafo a una frase con verbo", "Está feo", "Eres desordenado", "Es concreta y se refiere al trabajo."),
        ("=", "{F} Si de los 5 criterios la lámina logra 0 y tras corregir logra 4, ¿cuántos quedan por mejorar?", "5-4", "De cinco criterios se restan los cuatro ya logrados.", " criterios"),
        ("ab", "Un comentario respetuoso suele comenzar por:", "un acierto observable", "una burla sobre el error", "Reconocer lo logrado facilita escuchar la mejora."),
        ("Escribe una propuesta para el dibujo del automóvil.", "Cambiarlo por un plato con verduras y frutas.", "La imagen nueva se relaciona con la alimentación."),
        ("abc", "{F} ¿Qué cambio ayuda al orden de lectura?", "Numerar los bloques de arriba abajo", "Poner todo en un párrafo", "Mezclar colores al azar", "Los números indican por dónde seguir leyendo la lámina."),
    ],
    ctx=("{F} La infografía se publicará mañana en la sede. ¿Qué error corriges primero y por qué?", "La cifra sin fuente, porque puede difundir información no comprobada.", "Su riesgo es mayor que el de un problema de diseño."),
    sc=[
        ("¿Basta decir «no me gusta» para evaluar?", "No", "Evaluar exige usar criterios y explicar las razones."),
        ("En Lenguaje y Comunicación: ¿Qué se hace con una cifra sin fuente?", "Verificarla o quitarla", "Mientras no tenga fuente, no se presenta como cierta."),
        ("¿La retroalimentación se dirige a la persona o al trabajo?", "Al trabajo", "Así ayuda a mejorar sin ofender."),
    ],
    op=("{F} Evalúa la lámina con la pauta, rediséñala en un boceto y anota qué reforzarás en tu próxima infografía.",
        "«Título y brevedad: por mejorar. Nuevo: «Alimentación en la sede», tres frases, plato dibujado, sin cifra, bloques numerados. Reforzaré: usar frases cortas.»",
        ["Evalúa los cinco criterios.", "El boceto corrige los problemas.", "Define una meta personal."],
        "Evaluación, boceto y meta.",
        ["Opinar sin evidencia.", "Mantener la cifra sin respaldo."],
        "Revisa tu boceto con la misma pauta antes de darlo por terminado."),
    reinforce="Aplica la pauta a tu boceto de una clase anterior.",
    extend="Escribe una retroalimentación de dos líneas para un compañero ficticio.",
)

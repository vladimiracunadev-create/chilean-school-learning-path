"""Lengua y Literatura EPJA Media Nivel 2, módulo 4: OAD-14, procesar la información recopilada en una investigación según un propósito. Datos y fuentes inventados."""
from __future__ import annotations

from epja_leli_nm2_d_common import build

O = "EPJA-LELI-NM2-OAD-14"

# ============================================================ clase 1
F1 = ("Apuntes sueltos de Marisol (inventados), que quiere decidir si su equipo adopta una agenda compartida en el teléfono: "
      "1) «Ayer dos turnos se cruzaron». 2) «La app de ejemplo es gratis para hasta 10 personas». 3) «Mi café estaba frío». "
      "4) «Julio no tiene teléfono con internet». 5) «El mes pasado hubo 3 cruces de turno». 6) «En el equipo somos 8».")

build(
    O, 1, F1,
    use="Hoy ordeno apuntes sueltos, como cuando organizo recados, para que sirvan a una decisión.",
    prior=["Anoto datos en papeles o en el teléfono.", "Sé que una investigación tiene un propósito.", "A veces separo lo importante de lo que sobra."],
    explain=[
        "Reunir información no es lo mismo que entenderla. Procesarla es seleccionar lo que sirve, ordenarlo y relacionarlo para responder la pregunta. Lo haces al juntar las cuentas del mes: apartas lo que corresponde y dejas lo demás.",
        "El criterio de selección es el propósito. Marisol quiere decidir sobre una agenda compartida: le sirven datos sobre turnos, costo, tamaño del equipo y acceso al teléfono. El café frío no responde nada.",
        "Después de seleccionar se agrupa por categorías, es decir, conjuntos con algo en común, como problema, ventajas y dificultades. Con los grupos a la vista se nota qué se sabe y qué falta averiguar.",
    ],
    vocab=[("procesar información", "seleccionar, ordenar y relacionar datos para responder algo"), ("seleccionar", "elegir lo que sirve al propósito"), ("categoría", "grupo de datos con algo en común"), ("vacío", "dato que falta para responder")],
    worked=[
        ("Elegir según el propósito", "Propósito (inventado): decidir qué día hacer una colecta. Apuntes: «el sábado hay más gente», «el local es azul».", ["Pregunto si el dato ayuda a elegir el día.", "La gente del sábado sí; el color no."], "Selecciono que el sábado hay más gente"),
        ("Crear categorías", "Apuntes: «cuesta poco», «no todos saben usarlo», «ahorra llamadas».", ["Dos son ventajas: precio y llamadas.", "Una es dificultad: no saber usarlo."], "Ventajas: dos datos; dificultades: un dato"),
    ],
    mistakes=[("Guardar todo porque podría servir.", "El exceso esconde lo importante.", "Pregunta si cada dato ayuda a responder."),
              ("Borrar los datos que complican la decisión.", "Una dificultad también responde la pregunta.", "Consérvala en su categoría.")],
    T=[
        ("{F} ¿Qué número de apunte no sirve para el propósito? Escribe el número.", "3", "El café frío no ayuda a decidir sobre la agenda."),
        ("abc", "{F} ¿Qué apunte muestra una dificultad de acceso?", "El apunte 4", "El apunte 2", "El apunte 6", "Julio no tiene internet en su teléfono."),
        ("ab", "En Lengua y Literatura: ¿qué guía la selección de datos?", "El propósito de la investigación", "El orden en que fueron anotados", "Cada dato se conserva si ayuda a lograr el propósito."),
        ("abc", "{F} ¿Qué apuntes describen el problema de los turnos?", "Los apuntes 1 y 5", "Los apuntes 2 y 3", "Los apuntes 4 y 6", "Ambos hablan de cruces de turno."),
        ("abc", "{F} ¿Qué categoría reúne mejor los apuntes 2 y 6?", "Si la herramienta alcanza para el equipo", "Problemas que ocurrieron ayer en el trabajo", "Opiniones sobre el café", "El límite de diez y los ocho integrantes se relacionan."),
        ("abc", "{F} ¿Qué se concluye al relacionar los apuntes 2 y 6?", "El equipo cabe en la versión gratis", "La versión gratis no alcanza", "Todos tienen teléfono", "Ocho personas es menos que el límite de diez."),
        ("abc", "{F} ¿Qué vacío conviene llenar antes de decidir?", "Cómo recibiría Julio los cambios de turno", "Qué tipo de café prefiere tomar Marisol en el turno", "El color de la aplicación", "Sin resolver eso, una persona quedaría fuera."),
        ("abc", "Quieres decidir qué bus tomar al trabajo. ¿Qué dato seleccionas?", "A qué hora llega cada recorrido", "El color de los asientos", "El nombre de la calle de un amigo", "La hora de llegada responde al propósito."),
        ("abc", "{F} ¿Qué orden de categorías ayuda a presentar la decisión?", "Problema, ventajas, dificultades y propuesta", "Por largo de las frases", "Propuesta antes de nombrar el problema y sin dificultades", "El lector entiende primero qué pasa y luego qué se propone."),
        ("abc", "{F} «Habrá menos cruces con la agenda». ¿Los apuntes lo prueban?", "No: muestran que hubo cruces, no que la agenda los evite", "Sí, porque el apunte 5 cuenta los cruces y eso demuestra que la agenda los eliminará", "Sí: porque es gratis", "Falta evidencia sobre el efecto de la herramienta."),
        ("abc", "{F} ¿Qué propuesta es coherente con los datos?", "Probarla un mes y avisar a Julio por otro medio", "Imponerla y que Julio se arregle", "Descartar todo porque hubo un café frío", "Atiende el problema sin dejar a nadie fuera y permite comprobar."),
        ("abc", "Dos apuntes dicen lo mismo con otras palabras. ¿Qué haces?", "Los junto como un solo dato", "Los cuento como dos pruebas", "Borro ambos", "Repetir el mismo dato no agrega evidencia."),
        ("abc", "Un dato importante no tiene origen anotado. ¿Qué conviene?", "Verificarlo antes de usarlo", "Presentarlo como seguro", "Atribuirlo a cualquiera", "Sin origen no se puede responder por él."),
    ],
    ctx=("abc", "Tienes diez mensajes sobre el paseo de la junta de vecinos y debes informar el costo. ¿Qué haces?", "Selecciono los datos de precio y los ordeno por gasto", "Reenvío los diez mensajes sin leerlos para que cada persona calcule por su cuenta", "Resumo los saludos y las fotos", "El propósito es el costo, así que se seleccionan y ordenan los precios."),
    sc=[("¿Qué es procesar información?", "Seleccionar, ordenar y relacionar datos", "Así los datos sueltos pasan a responder una pregunta."),
        ("En Lengua y Literatura: ¿qué es una categoría?", "Un grupo de datos con algo en común", "Agrupar permite ver el conjunto y los vacíos."),
        ("¿Se eliminan las dificultades al seleccionar?", "No, se conservan si sirven al propósito", "Decidir bien requiere ver también lo que complica.")],
    op=("Ordena los apuntes de Marisol en tres categorías con título, deja fuera lo que no sirve y escribe un vacío por averiguar. {F}",
        "Problema: 1 y 5. Herramienta y equipo: 2 y 6. Dificultad: 4. Fuera: 3. Falta saber cómo avisar a Julio.",
        ["tres categorías con título claro", "deja fuera el apunte 3", "nombra un vacío pertinente"],
        ["un esquema escrito"],
        ["borrar el apunte sobre Julio", "categorías sin título"],
        "Pregunta: «¿Qué tienen en común los datos de cada grupo?»."),
    reinforce="Toma una lista de compras mezclada que inventes y agrúpala en tres categorías.",
    extend="Escribe cinco apuntes inventados sobre un problema del barrio y selecciona tres según un propósito.",
)

# ============================================================ clase 2
F2 = ("Texto original (inventado), de la nutricionista Paula Rivas, boletín del consultorio de ejemplo, 2025: "
      "«Planificar las comidas de la semana ayuda a comprar solo lo necesario. También reduce los alimentos que terminan en la basura». "
      "Nota A: «Según Rivas (2025), organizar el menú semanal permite comprar lo justo y botar menos comida». "
      "Nota B: «Planificar las comidas de la semana ayuda a comprar solo lo necesario» (sin comillas ni autora). "
      "Nota C: «Rivas: planificar → compra justa, menos basura».")

build(
    O, 2, F2,
    use="Hoy aprendo a nombrar las formas de registrar información: cita, paráfrasis, resumen y referencia.",
    prior=["Sé seleccionar datos según un propósito.", "Puedo contar con mis palabras lo que leí.", "Sé que las ideas tienen autores."],
    explain=[
        "Citar es copiar las palabras exactas entre comillas e indicar quién las dijo. Parafrasear es decir la misma idea con palabras y orden propios. Resumir es reducir un texto a lo principal. En las tres se menciona la fuente, porque la idea no es tuya.",
        "Copiar palabras ajenas sin comillas ni autor se llama plagio, aunque sea una sola oración. Cambiar dos palabras y callar el origen tampoco es parafrasear de manera honesta.",
        "La referencia reúne los datos para volver a encontrar la fuente: autor, año, título y lugar de publicación. Un esquema o ficha guarda ideas en forma breve, con flechas o palabras clave, y siempre con su origen.",
    ],
    vocab=[("cita textual", "palabras exactas entre comillas, con su autor"), ("paráfrasis", "la misma idea dicha con palabras propias, con fuente"), ("resumen", "versión breve con lo principal"), ("plagio", "presentar como propio lo que es de otra persona"), ("referencia", "datos para identificar y encontrar una fuente")],
    worked=[
        ("Hacer una paráfrasis", "Original (inventado), de J. Soto: «El turno de noche exige iluminar bien los pasillos».", ["Entiendo la idea: de noche se necesita buena luz.", "Cambio palabras y orden.", "Agrego la autoría."], "Para Soto, trabajar de noche requiere pasillos bien iluminados"),
        ("Citar correctamente", "Quiero usar la frase exacta de Soto.", ["Copio sin cambiar nada.", "Pongo comillas y el nombre."], "Soto afirma: «El turno de noche exige iluminar bien los pasillos»"),
    ],
    mistakes=[("Creer que si cambio una palabra ya es mía la oración.", "La idea y la estructura siguen siendo de la fuente.", "Redacta de nuevo y nombra al autor."),
              ("Poner comillas a algo que cambié.", "Las comillas prometen palabras exactas.", "Usa comillas solo en la copia fiel.")],
    T=[
        ("abc", "{F} ¿Qué nota es una paráfrasis bien atribuida?", "La Nota A", "La Nota B", "La Nota C", "Dice la idea con otras palabras y nombra a la autora."),
        ("abc", "{F} ¿Qué nota es plagio?", "La Nota B", "La Nota A", "La Nota C", "Copia la frase exacta sin comillas ni autora."),
        ("abc", "{F} ¿Qué forma de registro es la Nota C?", "Un esquema o ficha breve", "Una cita textual", "Una copia completa", "Usa palabras clave y flechas, con el nombre de la fuente."),
        ("abc", "En Lengua y Literatura: ¿qué signo anuncia que las palabras son exactas?", "Las comillas", "El guion", "La coma", "Las comillas marcan que el texto se copió tal cual."),
        ("{F} ¿Cuántas oraciones tiene el texto original de Rivas? Escribe el número.", "2", "Hay dos oraciones separadas por un punto."),
        ("abc", "{F} ¿Qué dos efectos de planificar menciona Rivas?", "Comprar lo necesario y botar menos alimentos", "Cocinar más rápido y gastar gas", "Comer en horarios fijos y dormir mejor", "Son las dos ideas del texto, sin agregados."),
        ("abc", "{F} ¿Cuál resumen es fiel?", "Rivas indica que planificar ayuda a comprar lo justo y desperdiciar menos", "Rivas afirma que planificar las comidas elimina por completo el gasto en alimentos", "Rivas prohíbe comprar fuera del menú", "Conserva la idea sin exagerar ni añadir reglas."),
        ("abc", "{F} ¿Qué referencia permite encontrar mejor el texto?", "Rivas, Paula (2025). Boletín del consultorio", "Lo leí en alguna parte que ya no recuerdo bien", "Una señora, hace un tiempo", "Incluye autora, año y lugar de publicación."),
        ("abc", "Quieres reproducir exactamente un artículo del reglamento. ¿Qué usas?", "Una cita textual", "Una paráfrasis libre", "Un dibujo", "Cuando importan las palabras exactas, se cita."),
        ("abc", "{F} Alguien escribe: «Rivas dice que planificar cura enfermedades». ¿Qué falla?", "Atribuye a la autora algo que no dijo", "Nombra a la autora solo por su apellido", "Repite el verbo «planificar» del original", "Poner ideas falsas en boca de otro distorsiona la fuente."),
        ("abc", "¿Por qué un recorte de cita puede engañar?", "Puede quitar una condición que cambia el sentido", "Porque al acortar una cita siempre se pierde la elegancia del texto original", "Porque usa comillas", "Omitir «solo si» u otra condición altera lo dicho."),
        ("abc", "Una persona traduce con sus palabras una idea y no menciona de dónde salió. ¿Es correcto?", "No: la fuente se debe indicar igual", "Sí: al cambiar palabras es propia", "Sí: si la idea es corta", "Parafrasear no elimina el deber de atribuir."),
        ("abc", "Original (inventado): «El reciclaje funciona si hay retiro semanal». ¿Qué paráfrasis conserva la condición?", "Para que dé resultado, el reciclaje requiere que se retire cada semana", "El reciclaje funciona siempre que exista un contenedor, aunque nadie pase a retirar lo que se junta", "El retiro semanal es innecesario", "Mantiene que el resultado depende del retiro."),
    ],
    ctx=("abc", "Preparas un afiche para tu trabajo con una recomendación leída en un folleto. ¿Qué agregas?", "De dónde viene la recomendación", "Tu firma como autor de la idea", "Nada, porque es un afiche", "En cualquier formato se reconoce la fuente."),
    sc=[("¿Qué diferencia citar de parafrasear?", "Citar copia exacto; parafrasear usa palabras propias", "En ambos casos se nombra la fuente de la idea."),
        ("En Lengua y Literatura: ¿qué es el plagio?", "Presentar como propio lo ajeno", "Ocurre al callar el origen de palabras o ideas."),
        ("¿Qué datos lleva una referencia básica?", "Autor, año, título y publicación", "Permiten volver a encontrar y revisar la fuente.")],
    op=("Del texto de Rivas escribe una cita textual, una paráfrasis y un esquema, cada uno con su fuente. {F}",
        "Cita: Rivas (2025) señala que planificar «reduce los alimentos que terminan en la basura». Paráfrasis: para Rivas, tener un menú evita desperdicios. Esquema: Rivas: menú → menos basura.",
        ["cita exacta entre comillas", "paráfrasis con palabras propias", "los tres indican la autora"],
        ["tres registros distintos"],
        ["cambiar palabras dentro de las comillas", "omitir la fuente"],
        "Pregunta: «¿Qué palabras son de Rivas y cuáles tuyas?»."),
    reinforce="Escribe una oración, pásala a otra persona y compara su paráfrasis con tu idea.",
    extend="Resume en una oración una noticia inventada por ti de cinco líneas, sin perder sus condiciones.",
)

# ============================================================ clase 3
F3 = ("Propósito (de ejemplo): proponer un horario para la biblioteca comunitaria. "
      "Fichas: 1) Registro de préstamos: lunes 6, miércoles 8, sábado 22. 2) Encargada: «Entre semana la mayoría llega después de las 18:00». "
      "3) Usuario: «Los sábados no puedo porque trabajo». 4) Acta vecinal: la sala se puede usar de 17:00 a 20:00 entre semana y de 10:00 a 13:00 el sábado.")

build(
    O, 3, F3,
    use="Hoy veo paso a paso cómo pasar de fichas sueltas a una conclusión apoyada.",
    prior=["Sé citar y parafrasear.", "Puedo agrupar datos.", "Sé calcular una suma simple."],
    explain=[
        "Paso 1: releo el propósito. Paso 2: anoto cada dato en una ficha con su origen. Paso 3: defino categorías, por ejemplo uso, necesidades y restricciones. Paso 4: organizo en una tabla.",
        "Paso 5: relaciono. Dos datos pueden coincidir, completarse o contradecirse. Que una persona no pueda el sábado no anula que ese día haya más préstamos: muestra que conviene no depender de un solo horario.",
        "Paso 6: concluyo. La conclusión responde el propósito, usa los datos y respeta las restricciones. Un buen texto distingue qué dice cada fuente y qué propongo yo, con expresiones como «según el registro» y «por eso propongo».",
    ],
    vocab=[("organizador", "tabla o esquema para ordenar datos"), ("coincidir", "decir o mostrar lo mismo"), ("complementar", "agregar lo que a otro dato le falta"), ("restricción", "condición que limita las opciones")],
    worked=[
        ("Relacionar dos datos", "Registro (inventado): más ventas en la tarde. Vendedora: «La mañana es lenta».", ["El registro muestra cantidades.", "La vendedora describe lo mismo desde su experiencia."], "Los dos datos coinciden"),
        ("Escribir la conclusión", "Datos: hay más ventas en la tarde; el local debe cerrar a las 20:00.", ["Tomo la necesidad: atender en la tarde.", "Respeto la restricción de cierre."], "Según las ventas, conviene reforzar la tarde, dentro del cierre de las 20:00"),
    ],
    mistakes=[("Copiar las fichas una tras otra y llamarlo conclusión.", "Falta relacionarlas y responder.", "Di qué muestran en conjunto."),
              ("Proponer algo que choca con una restricción.", "La propuesta no se podrá cumplir.", "Revisa las condiciones antes de concluir.")],
    T=[
        ("=", "{F} Suma los préstamos de los tres días del registro.", "6 + 8 + 22", "Se suman las cantidades de lunes, miércoles y sábado."),
        ("=", "{F} ¿Cuántos préstamos más tiene el sábado que el lunes?", "22 - 6", "La diferencia entre ambos días se obtiene restando."),
        ("abc", "{F} ¿Qué ficha contiene una restricción de uso de la sala?", "La ficha 4", "La ficha 1", "La ficha 2", "El acta fija los horarios permitidos."),
        ("abc", "{F} ¿Qué categoría corresponde a la ficha 3?", "Necesidades de usuarios", "Cantidad de préstamos", "Reglas de la sala", "Expresa una limitación personal para asistir."),
        ("abc", "{F} ¿Qué relación hay entre las fichas 2 y 4?", "Se complementan: hay llegada tardía y la sala permite abrir hasta las 20:00", "Se contradicen, porque la sala cierra a las 17:00 y nadie podría llegar después de las 18:00", "No hablan de horarios", "Juntas muestran un horario posible entre semana."),
        ("abc", "{F} ¿Qué muestra comparar las fichas 1 y 3?", "El sábado es muy usado, pero no sirve a todas las personas", "Que el sábado casi nadie usa la biblioteca porque muchas personas trabajan ese día", "El usuario está equivocado", "Una experiencia particular no anula la cifra, la completa."),
        ("abc", "{F} ¿Qué propuesta respeta las restricciones y necesidades?", "Abrir un día de semana de 18:00 a 20:00 y el sábado de 10:00 a 13:00", "Abrir todos los días de 21:00 a 23:00 para que alcancen a llegar quienes trabajan", "Cerrar el sábado aunque tenga más préstamos", "Cae dentro de las horas permitidas y cubre ambos grupos."),
        ("abc", "{F} ¿Cuál frase distingue el dato de tu propuesta?", "Según el registro, el sábado hay 22 préstamos; por eso propongo mantenerlo", "El sábado es claramente el mejor día para todo el barrio y no hace falta revisar ningún otro dato", "Todos quieren venir siempre", "Separa lo que dice la fuente y lo que se decide a partir de ello."),
        ("abc", "¿Qué paso va después de anotar las fichas con su origen?", "Definir categorías", "Publicar la conclusión", "Cambiar el propósito", "Las categorías permiten organizar los datos antes de relacionar."),
        ("abc", "{F} ¿Por qué no basta el dato de 22 préstamos para abrir solo el sábado?", "Hay personas que no pueden ese día", "Porque 22 es un número par", "Porque el acta lo prohíbe", "La ficha 3 muestra que algunas quedarían excluidas."),
        ("abc", "{F} ¿Qué dato adicional haría más sólida la propuesta?", "Cuántas personas pueden asistir en cada horario", "El color de las repisas y la forma en que están ordenados los libros en la sala", "La marca de los lápices", "Informaría directamente sobre la elección de horario."),
        ("abc", "{F} Alguien propone abrir de 20:00 a 22:00 porque la gente llega tarde. ¿Qué falla?", "Queda fuera del horario autorizado", "No hay préstamos en la ficha", "La encargada no existe", "El acta permite usar la sala solo hasta las 20:00."),
        ("abc", "{F} ¿Qué conclusión sobre miércoles y lunes es correcta?", "El miércoles tuvo 2 préstamos más que el lunes", "El lunes tuvo el doble que el miércoles", "Ambos tuvieron lo mismo", "Ocho menos seis es dos, según el registro."),
    ],
    ctx=("abc", "Tienes la lista de gastos y la opinión de tu familia sobre cambiar de proveedor de gas de ejemplo. ¿Qué haces antes de concluir?", "Ordeno en una tabla y relaciono gasto y necesidades", "Decido de inmediato según el último mensaje que haya enviado alguien de la familia", "Copio todo sin ordenar", "La tabla permite relacionar antes de decidir."),
    sc=[("¿Qué relaciones puede haber entre dos datos?", "Coinciden, se complementan o se contradicen", "Identificar la relación permite construir una conclusión."),
        ("En Lengua y Literatura: ¿qué es una restricción?", "Una condición que limita las opciones", "Toda propuesta debe respetarla para poder cumplirse."),
        ("¿Qué expresión separa dato y propuesta?", "Según el registro… por eso propongo", "Así el lector sabe qué viene de la fuente.")],
    op=("Haz una tabla con las columnas ficha, categoría y qué aporta; después escribe una propuesta de horario de dos oraciones apoyada en dos fichas. {F}",
        "1: uso, sábado más usado. 2: necesidad, llegada tarde. 3: necesidad, no puede sábado. 4: restricción, horarios. Propuesta: abrir miércoles de 18:00 a 20:00 y sábado de 10:00 a 13:00, porque así se atiende a quienes llegan tarde y se mantiene el día de más préstamos.",
        ["tabla con las cuatro fichas", "propuesta dentro del horario permitido", "menciona dos fichas"],
        ["tabla y propuesta"],
        ["ignorar el acta", "no justificar"],
        "Pregunta: «¿Qué ficha te hizo elegir ese horario?»."),
    reinforce="Clasifica como coincidencia o contradicción: «La boleta marca más gasto en julio» y «En julio gastamos menos que nunca». Explica por qué.",
    extend="Reescribe tu propuesta para presentarla en un afiche de tres líneas sin perder las condiciones.",
)

# ============================================================ clase 4
F4 = ("Encuesta de ejemplo a 40 personas de una empresa: «¿Dónde prefieres recibir los avisos de turno?». "
      "Mensaje al teléfono: 24. Cartel en la entrada: 10. Correo: 6. Comentarios anotados: «El cartel lo veo aunque no tenga datos» y «Los mensajes llegan a deshora».")

build(
    O, 4, F4,
    use="Hoy practico con apoyo cómo procesar una encuesta: leer cifras, sumar comentarios y decir lo justo.",
    prior=["Sé ordenar datos en tablas.", "Puedo relacionar datos y comentarios.", "Distingo dato de propuesta."],
    explain=[
        "Una encuesta entrega números. Conviene revisar que las partes sumen el total y expresar proporciones con palabras claras, como «seis de cada diez». El porcentaje se calcula dividiendo la parte por el total y multiplicando por cien.",
        "Los comentarios entregan razones que las cifras no muestran. No se cuentan como mayoría: dos frases anotadas indican dos situaciones que vale la pena considerar.",
        "Al redactar, elige verbos precisos: «prefiere», «mencionó», «registra». Evita «odian» o «exigen» si nadie dijo eso. La selección de palabras cambia lo que el lector cree que ocurrió.",
    ],
    vocab=[("encuesta", "consulta con las mismas preguntas a varias personas"), ("proporción", "parte de un total"), ("mayoría", "más de la mitad de un grupo"), ("verbo preciso", "verbo que dice exactamente lo que ocurrió")],
    worked=[
        ("Calcular un porcentaje", "En un grupo de ejemplo, 15 de 50 prefieren la mañana.", ["Divido 15 por 50: 0,3.", "Multiplico por 100: 30."], "El 30 % prefiere la mañana"),
        ("Usar un comentario con medida", "Una persona anota: «No me llegan los correos».", ["Es una situación concreta.", "No se sabe si le pasa a otros."], "Una persona mencionó que no le llegan los correos"),
    ],
    mistakes=[("Decir «todos prefieren» cuando gana una opción.", "La opción ganadora deja a otras personas fuera.", "Di cuántas la prefieren."),
              ("Convertir un comentario en opinión general.", "Un comentario representa a quien lo escribió.", "Atribúyelo a una persona.")],
    T=[
        ("=", "{F} Comprueba el total: suma las tres opciones.", "24 + 10 + 6", "La suma debe coincidir con las personas encuestadas."),
        ("=", "{F} ¿Qué porcentaje prefiere el mensaje al teléfono?", "24 * 100 / 40", "Veinticuatro de cuarenta son seis de cada diez.", "%"),
        ("=", "{F} ¿Qué porcentaje prefiere el cartel?", "10 * 100 / 40", "Diez de cuarenta es la cuarta parte del grupo.", "%"),
        ("abc", "{F} ¿Qué opción tiene mayoría?", "El mensaje al teléfono", "El cartel en la entrada", "El correo electrónico", "Supera la mitad de las cuarenta respuestas."),
        ("=", "{F} ¿Cuántas personas no eligieron el mensaje al teléfono?", "40 - 24", "Se restan del total quienes sí lo eligieron."),
        ("abc", "{F} ¿Qué razón a favor del cartel aparece en los comentarios?", "Se puede ver sin datos en el teléfono", "Llega al teléfono a cualquier hora", "Es la opción que prefiere la mayoría", "Así lo dice el primer comentario anotado."),
        ("abc", "{F} ¿Qué problema plantea el segundo comentario?", "Los mensajes llegan en horas inoportunas", "El cartel de la entrada no se entiende", "El correo se llena y no recibe avisos", "Habla de que los mensajes llegan a deshora."),
        ("abc", "{F} ¿Cuál oración informa con verbos precisos?", "La mayor parte prefiere el mensaje; una persona mencionó que llegan a deshora", "Todo el personal adora los mensajes al teléfono y rechaza por completo cualquier otra forma de aviso", "El personal exige acabar con el cartel", "Describe lo registrado sin añadir emociones ni exigencias."),
        ("abc", "{F} ¿Qué propuesta usa cifras y comentarios?", "Avisar por mensaje en horario acordado y mantener el cartel", "Usar solamente el correo, porque queda guardado y se puede revisar después", "Quitar el cartel porque ganó el mensaje", "Atiende la preferencia y las dos dificultades."),
        ("abc", "{F} ¿Por qué mantener el cartel aunque gane el mensaje?", "Hay quienes lo prefieren o no cuentan con datos", "Porque obtuvo más votos", "Porque es obligatorio según la encuesta", "Un grupo quedaría sin información si se elimina."),
        ("abc", "{F} ¿Qué afirmación NO se puede sacar de la encuesta?", "Que el mensaje reducirá los atrasos", "Que 6 personas prefieren correo", "Que el cartel tuvo más votos que el correo", "La encuesta preguntó preferencias, no efectos en atrasos."),
        ("abc", "Si la empresa tiene 100 personas y solo respondieron 40, ¿qué conviene decir?", "«De las 40 que respondieron…»", "«Las 100 personas prefieren…»", "«Nadie más tiene opinión»", "No se sabe lo que piensa quien no respondió."),
        ("abc", "¿Qué organizador sirve para mostrar las tres preferencias?", "Una tabla con opción y cantidad", "Un párrafo sin cifras", "Un listado de nombres de las personas", "La tabla permite comparar sin exponer identidades."),
    ],
    ctx=("abc", "En el curso, 18 de 20 eligen reunirse el jueves. ¿Cómo lo informas?", "18 de las 20 personas consultadas eligieron el jueves", "Todo el curso quiere el jueves", "Algunos piensan distinto, así que nada se sabe", "Entrega la cifra exacta y su alcance."),
    sc=[("¿Cómo calculas un porcentaje?", "Parte dividida por total, por cien", "Expresa la parte como si el total fuera cien."),
        ("En Lengua y Literatura: ¿qué aportan los comentarios de una encuesta?", "Razones y situaciones que las cifras no muestran", "Complementan, sin representar a la mayoría."),
        ("¿Cuándo se habla de mayoría?", "Cuando es más de la mitad", "Ganar una votación no siempre alcanza la mitad.")],
    op=("Redacta un informe de cuatro oraciones sobre la encuesta: resultado principal, otras opciones, un comentario y una propuesta. {F}",
        "De las 40 personas, 24 prefieren el mensaje. El cartel suma 10 y el correo 6. Una persona anotó que los mensajes llegan a deshora. Propongo enviarlos en un horario acordado y mantener el cartel.",
        ["cifras correctas", "atribuye el comentario a quien lo hizo", "propuesta coherente"],
        ["cuatro oraciones"],
        ["usar «todos»", "inventar causas"],
        "Pregunta: «¿Qué cifra o comentario apoya tu propuesta?»."),
    reinforce="Expresa 3 de 12 y 9 de 12 como porcentaje y con palabras.",
    extend="Crea una encuesta de dos preguntas neutras sobre un tema del barrio y una tabla vacía para registrarla.",
)

# ============================================================ clase 5
F5 = ("Tarea (inventada): informar al comité del jardín comunitario cómo regar mejor. "
      "Fuente A, técnica agrícola de ejemplo: «Regar temprano o al atardecer reduce la pérdida por evaporación». "
      "Fuente B, cuaderno del comité: con riego al mediodía se usaron 120 litros por día; con riego al atardecer, 90 litros. "
      "Fuente C, vecina: «Al atardecer yo no alcanzo; puedo de mañana».")

build(
    O, 5, F5,
    use="Hoy aplico lo aprendido para escribir un informe breve que sirva a mi comunidad.",
    prior=["Sé relacionar fuentes.", "Calculo diferencias y porcentajes.", "Atribuyo cada idea a su origen."],
    explain=[
        "Un informe breve tiene propósito, hallazgos, relación entre ellos y propuesta. Sus lectores deben poder decidir sin haber visto las fuentes, así que cada dato va con su origen.",
        "Los conectores muestran la lógica. «Además» agrega; «sin embargo» opone o pone un reparo; «por lo tanto» concluye; «porque» da la razón. Un conector mal elegido cambia el sentido del argumento.",
        "Las herramientas digitales, como un procesador de texto o una planilla, ayudan a ordenar y calcular. También se puede hacer a mano. En cualquier caso, revisa los datos: la herramienta no sabe si anotaste mal una cifra.",
    ],
    vocab=[("hallazgo", "lo que se encuentra al investigar"), ("informe", "texto que comunica resultados para decidir"), ("planilla", "tabla digital que ordena y calcula"), ("atribuir", "indicar a quién pertenece un dato o idea")],
    worked=[
        ("Elegir el conector", "«El taller tiene demanda ___ no hay sala disponible».", ["La segunda idea pone un reparo a la primera.", "Descarto «por lo tanto»."], "sin embargo"),
        ("Atribuir un hallazgo", "Dato de la bitácora (inventada): 5 filtraciones en un mes.", ["Nombro la fuente.", "Doy cantidad y período."], "Según la bitácora, hubo 5 filtraciones en un mes"),
    ],
    mistakes=[("Escribir los hallazgos sin decir de dónde salen.", "El lector no puede revisarlos ni pesar su valor.", "Agrega «según…»."),
              ("Usar «por lo tanto» entre ideas sin relación.", "Anuncia una conclusión que no existe.", "Pregunta si la segunda idea se desprende de la primera.")],
    T=[
        ("=", "{F} ¿Cuántos litros menos por día se usaron al atardecer?", "120 - 90", "Se restan los litros de ambos horarios de riego."),
        ("=", "{F} ¿Qué porcentaje del agua del mediodía representa ese ahorro?", "30 * 100 / 120", "El ahorro de treinta litros es la cuarta parte.", "%"),
        ("abc", "{F} ¿Qué fuente es el registro del propio comité?", "La Fuente B", "La Fuente A", "La Fuente C", "El cuaderno anota las mediciones del jardín."),
        ("abc", "{F} ¿Qué relación hay entre A y B?", "B coincide con lo que señala A", "B contradice lo que señala A", "B trata un tema distinto de A", "El menor uso al atardecer va en la dirección de lo que dice A."),
        ("abc", "{F} ¿Qué aporta la Fuente C?", "Una restricción de horario de una persona", "Una cifra de litros", "Una explicación técnica de la evaporación", "Muestra quién no puede cumplir el horario de la tarde."),
        ("abc", "{F} Completa: «Al atardecer se gastó menos agua; ___, una vecina no puede a esa hora».", "sin embargo", "por lo tanto", "porque", "La segunda idea pone un reparo a la primera."),
        ("abc", "{F} ¿Qué propuesta integra las tres fuentes?", "Regar temprano o al atardecer, con turnos según disponibilidad", "Regar al mediodía, porque a esa hora hay más personas desocupadas que pueden hacerlo", "Exigir a la vecina regar de tarde", "Respeta el hallazgo técnico y la disponibilidad."),
        ("abc", "{F} ¿Cuál oración atribuye correctamente?", "Según el cuaderno del comité, al atardecer se usaron 90 litros diarios", "Está comprobado que en cualquier jardín del país se usan exactamente 90 litros al atardecer", "Yo descubrí que regar de tarde ahorra", "Nombra la fuente y limita el dato al jardín."),
        ("abc", "{F} ¿Cuál es el mejor propósito para abrir el informe?", "Proponer un horario de riego que cuide el agua y sea posible de cumplir", "Hablar en general sobre las plantas del jardín, sus colores y las distintas épocas del año", "Contar mi semana en el jardín", "Anuncia qué decisión se quiere apoyar."),
        ("abc", "{F} ¿Se puede asegurar que toda la diferencia se debe al horario?", "No: habría que saber si cambiaron el clima o las plantas", "Sí, porque dos cifras distintas en horarios distintos bastan para probar la causa", "Sí: lo dijo la vecina", "Otros factores podrían influir en el consumo medido."),
        ("abc", "{F} ¿Qué se podría anotar en las próximas semanas para comprobarlo?", "Litros, horario, temperatura y área regada", "Nombre de quien riega y día de la semana", "Precio de la manguera y lugar de compra", "Registrar condiciones permite comparar de forma justa."),
        ("abc", "En una planilla alguien escribió 900 en vez de 90. ¿Qué haces?", "Reviso con el registro original y corrijo", "Confío porque la planilla calculó", "Cambio las demás cifras a juego", "La herramienta calcula con lo que se ingresa, aunque esté mal."),
        ("abc", "{F} ¿Qué orden hace comprensible el informe?", "Propósito, hallazgos con fuente, relación y propuesta", "Propuesta primero, luego una despedida y los datos en cualquier orden", "Fuentes sin propósito ni propuesta", "El lector sabe para qué lee y cómo se llega a la propuesta."),
    ],
    ctx=("abc", "Debes contar a tu equipo que un cambio de proveedor de ejemplo es más barato, pero tarda más en entregar. ¿Qué conector une ambas ideas?", "sin embargo", "por lo tanto", "es decir", "La demora es un reparo frente a la ventaja del precio."),
    sc=[("¿Qué partes tiene un informe breve?", "Propósito, hallazgos, relación y propuesta", "Con ellas el lector puede entender y decidir."),
        ("En Lengua y Literatura: ¿qué conector introduce una razón?", "Porque", "Lo que sigue explica la idea anterior."),
        ("¿La planilla garantiza datos correctos?", "No, hay que revisar lo ingresado", "Un error de digitación se arrastra a los cálculos.")],
    op=("Escribe el informe para el comité en cinco o seis oraciones, con las tres fuentes, dos conectores distintos y una propuesta. {F}",
        "Buscamos un horario de riego que cuide el agua. Según el cuaderno, al atardecer se usaron 90 litros y al mediodía 120. Esto coincide con la técnica agrícola, porque se evapora menos. Sin embargo, una vecina solo puede de mañana. Por lo tanto, proponemos turnos temprano y al atardecer.",
        ["usa las tres fuentes", "dos conectores bien empleados", "propuesta posible de cumplir"],
        ["informe escrito"],
        ["afirmar causas sin cuidado", "omitir la restricción"],
        "Pregunta: «¿Qué relación marca cada conector?»."),
    reinforce="Escribe una oración con «además», otra con «sin embargo» y otra con «por lo tanto».",
    extend="Diseña la planilla de registro del riego con sus columnas y dos filas de ejemplo.",
)

# ============================================================ clase 6
F6 = ("Borrador de un estudiante (inventado) sobre pagos con teléfono en la feria: «La gente quiere pagar con el celular. Es obvio que vender así es mejor. "
      "Un reportaje dice que “las ventas suben”». "
      "Fuente original del reportaje (de ejemplo): «En los puestos con buena señal, las ventas suben algo los días de mucho público». "
      "Dato del borrador: se preguntó a 12 clientes y 7 dijeron que usarían ese pago.")

build(
    O, 6, F6,
    use="Hoy reviso un borrador, verifico lo que sé de procesar información y decido qué mejorar.",
    prior=["Cito y parafraseo con fuente.", "Relaciono datos con conectores.", "Calculo y comunico cifras con cuidado."],
    explain=[
        "Revisar lo procesado es comparar el texto con las fuentes. Pregunta: ¿cada afirmación tiene apoyo?, ¿las citas están completas?, ¿las cifras son las mismas del registro?",
        "Una cita recortada puede cambiar el sentido. Si la fuente puso condiciones, como «con buena señal», quitarlas convierte un resultado limitado en una regla general. Eso es un uso poco ético de la información.",
        "Expresiones como «es obvio» o «todo el mundo sabe» no son razones. Reemplázalas por el dato que las apoya o bórralas. Al final, anota qué haces bien y qué quieres practicar.",
    ],
    vocab=[("borrador", "versión de un texto que aún se puede mejorar"), ("tergiversar", "cambiar el sentido de lo que otro dijo"), ("condición", "requisito para que algo ocurra"), ("matizar", "precisar una afirmación para no exagerarla")],
    worked=[
        ("Reparar una cita", "Fuente (inventada): «El curso sirve si se practica». Borrador: la fuente dice que “el curso sirve”.", ["Falta la condición «si se practica».", "La repongo."], "La fuente señala que «el curso sirve si se practica»"),
        ("Cambiar una frase sin apoyo", "«Es obvio que nadie lee carteles».", ["«Es obvio» no entrega evidencia.", "Busco el dato disponible: 3 de 10 dijeron no leerlos."], "Tres de diez personas consultadas dijeron no leer los carteles"),
    ],
    mistakes=[("Cortar la parte de una cita que no conviene.", "Se hace decir al autor algo distinto.", "Cita con sus condiciones o parafraséalas."),
              ("Entregar sin comparar con las fuentes.", "Los errores de copia pasan inadvertidos.", "Coteja cifra por cifra.")],
    T=[
        ("abc", "{F} ¿Qué condiciones del reportaje desaparecieron en el borrador?", "Buena señal y días de mucho público", "El nombre de la feria y el precio", "Los doce clientes encuestados", "Esas dos condiciones limitan cuándo suben las ventas."),
        ("abc", "{F} ¿Qué expresión del borrador no entrega razón alguna?", "Es obvio", "las ventas", "el celular", "Afirma como evidente algo que debe demostrarse."),
        ("=", "{F} ¿Cuántos clientes no dijeron que usarían ese pago?", "12 - 7", "Se restan los que sí lo dijeron al total."),
        ("abc", "{F} ¿Cuál reemplazo de «La gente quiere» es fiel?", "7 de 12 clientes consultados dicen que lo usarían", "Absolutamente toda la gente de la feria está pidiendo pagar con su teléfono", "Los feriantes lo exigen", "Informa exactamente el grupo y la respuesta."),
        ("abc", "{F} ¿Qué paráfrasis del reportaje es correcta?", "Con buena señal, en días concurridos las ventas aumentan algo", "El pago con celular multiplica las ventas de cualquier puesto los fines de semana", "Las ventas suben en toda feria", "Mantiene condiciones y la magnitud moderada."),
        ("abc", "{F} La palabra «algo» del reportaje indica que el aumento es…", "moderado", "enorme", "inexistente", "«Algo» señala un incremento pequeño o limitado."),
        ("abc", "{F} ¿Qué dato faltaría para recomendarlo a un puesto concreto?", "Si en ese lugar hay buena señal", "El color del toldo", "El nombre del reportero favorito", "La condición del reportaje debe cumplirse en ese puesto."),
        ("abc", "{F} ¿Cuál conclusión está bien matizada?", "Podría convenir donde haya señal, porque varios clientes lo usarían", "Conviene siempre y en todos los puestos de cualquier feria, porque pagar con teléfono es lo moderno", "No sirve porque 5 no lo usarían", "Reconoce apoyo y límites sin exagerar."),
        ("abc", "{F} ¿Qué referencia debe agregar el borrador al citar?", "Quién publicó el reportaje y cuándo", "Cuántos «me gusta» recibió el texto", "Quién leyó el reportaje en la feria", "Sin esos datos no se puede revisar la cita."),
        ("abc", "{F} ¿Por qué «se preguntó a 12 clientes» es útil escribirlo?", "Muestra el alcance de la cifra", "Alarga el texto sin motivo", "Prueba lo que piensa toda la ciudad", "El lector sabe cuántas personas respaldan el dato."),
        ("abc", "{F} ¿Qué tipo de error comete quien deja solo «las ventas suben»?", "Tergiversa al quitar condiciones", "Comete una falta de ortografía", "Usa una palabra extranjera", "La cita recortada dice más que la fuente."),
        ("abc", "Al revisar, ¿qué pregunta va primero?", "¿Cada afirmación tiene apoyo en las fuentes?", "¿El texto se ve suficientemente largo y ordenado en la hoja?", "¿Usé palabras difíciles?", "El apoyo es lo que hace confiable un informe."),
        ("abc", "Si una cifra no aparece en tus registros, ¿qué haces?", "La saco o verifico su origen antes de usarla", "La dejo en el informe porque suena razonable y apoya mi idea", "La redondeo hacia arriba", "No se informan datos que no se pueden respaldar."),
    ],
    ctx=("abc", "Antes de publicar en el diario mural una frase atribuida a una vecina, ¿qué conviene?", "Confirmar con ella las palabras y pedir permiso", "Publicarla recortada para que llame la atención", "Poner su teléfono para que la consulten", "El uso ético respeta lo que dijo y su consentimiento."),
    sc=[("¿Qué es tergiversar una cita?", "Cambiar el sentido de lo que se dijo", "Ocurre, por ejemplo, al omitir condiciones."),
        ("En Lengua y Literatura: ¿qué es matizar?", "Precisar para no exagerar una afirmación", "Palabras como «en este caso» marcan el alcance."),
        ("¿Qué comparas al revisar un informe?", "El texto con las fuentes originales", "Así se detectan cifras o citas mal copiadas.")],
    op=("Reescribe el borrador en cuatro oraciones fieles a las fuentes. Agrega una oración sobre qué logras bien y otra sobre qué quieres practicar. {F}",
        "De 12 clientes consultados, 7 dicen que pagarían con el celular. Un reportaje indica que, con buena señal, las ventas suben algo los días concurridos. Podría probarse donde haya señal. Conviene medir las ventas antes y después. Logro citar con fuente; quiero practicar cómo matizar conclusiones.",
        ["conserva las condiciones del reportaje", "usa la cifra correcta", "incluye autoevaluación"],
        ["texto reescrito y autoevaluación"],
        ["repetir «es obvio»", "omitir la señal"],
        "Pregunta: «¿Qué cambiaría si en tu puesto no hubiera señal?»."),
    reinforce="Busca en una frase inventada la condición escondida y escríbela destacada.",
    extend="Prepara una lista de cotejo de cuatro puntos para revisar tus próximos informes.",
)

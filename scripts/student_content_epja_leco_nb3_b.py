"""Lenguaje y Comunicación EPJA Nivel 3 básico, módulo 2: OAD-05, distinguir hechos y opiniones. Textos originales con datos inventados."""
from __future__ import annotations

from hc_common import make_build

build = make_build(
    "Lápiz, goma y cuaderno. Los textos y datos están escritos aquí y son inventados para este cuaderno: no necesitas libros, audio ni internet. "
    "Donde hay un guion para escuchar, puedes leerlo en voz alta o pedir a otra persona que lo lea. No anotes datos personales reales."
)
O = "EPJA-LECO-NB3-OAD-05"

F1 = ("Mensaje de ejemplo en el grupo de un barrio: «La feria libre se instaló el sábado en calle Maitén. Había 18 puestos. Para mí, fue la mejor feria del año. "
      "Cerró a las 15:00. Las frutas estaban carísimas.»")

build(
    O, 1, F1,
    use="Hoy separo lo que se puede comprobar de lo que alguien piensa, algo que ya haces cuando escuchas un comentario del barrio.",
    prior=["He escuchado comentarios sobre precios, partidos o noticias.", "Sé que dos personas pueden pensar distinto sobre lo mismo.", "He dudado alguna vez de algo que me contaron."],
    explain=[
        "En un mismo mensaje se mezclan cosas distintas. Un hecho es algo que ocurrió o existe y que se puede comprobar: contando, midiendo, mirando un documento o preguntando a testigos. «La feria cerró a las 15:00» es un hecho porque alguien puede verificar esa hora.",
        "Una opinión es lo que una persona piensa, siente o valora sobre algo. «Fue la mejor feria del año» es una opinión: otra persona puede pensar lo contrario y ninguna medición decide quién tiene la razón.",
        "La pregunta que ayuda es: ¿cómo podría comprobarlo? Si hay una forma clara de revisarlo, es un hecho, aunque todavía no lo hayas revisado. Si depende del gusto o del juicio de quien habla, es una opinión. Las dos tienen valor, pero no sirven para lo mismo.",
    ],
    vocab=[("hecho", "algo que pasó o existe y se puede comprobar"), ("opinión", "lo que una persona piensa o valora"), ("comprobar", "revisar si algo es cierto con una prueba"), ("valorar", "decir si algo es bueno, malo, caro o bonito")],
    worked=[
        ("Clasificar una frase sobre un bus", "Frase de ejemplo: «El bus de las 7:30 pasó a las 7:50».", ["Pregunto cómo comprobarlo: mirando el reloj o el registro del paradero.", "Hay una forma clara de revisarlo y no depende del gusto de nadie."], "Es un hecho."),
        ("Clasificar una frase sobre el mismo bus", "Frase de ejemplo: «Ese recorrido es un desastre».", ["Busco una prueba que decida qué es «un desastre» y no la encuentro.", "La palabra «desastre» muestra el juicio de quien habla."], "Es una opinión."),
    ],
    mistakes=[
        ("Creer que es hecho todo lo que se dice con mucha seguridad.", "La seguridad del que habla no sirve como prueba.", "Pregunta siempre cómo se podría comprobar."),
        ("Pensar que una opinión es lo mismo que una mentira.", "Una opinión expresa un juicio; no intenta contar algo falso.", "Trátala como un punto de vista y busca sus razones."),
    ],
    T=[
        ("ab", "{F} «Había 18 puestos» es:", "un hecho", "una opinión", "Los puestos se pueden contar uno por uno."),
        ("ab", "{F} «Fue la mejor feria del año» es:", "una opinión", "un hecho", "Decir que es la mejor depende del juicio de quien escribe."),
        ("ab", "{F} «Cerró a las 15:00» es:", "un hecho", "una opinión", "La hora de cierre se puede verificar con un reloj o testigos."),
        ("abc", "{F} ¿Qué expresión muestra que viene una opinión?", "Para mí", "El sábado", "En calle Maitén", "«Para mí» anuncia que se trata del punto de vista personal."),
        ("abc", "{F} ¿Cómo se podría comprobar dónde se instaló la feria?", "Preguntando a vecinos o mirando el permiso", "Preguntando si a alguien le gustó la calle", "Decidiendo cuál calle es más bonita", "Testigos y documentos permiten verificar el lugar de la feria."),
        ("ab", "{F} «Las frutas estaban carísimas» es opinión porque:", "«carísimas» valora el precio sin dar la cifra", "habla de frutas, que no se pueden contar", "Sin precios, «carísimas» solo muestra cómo le pareció a quien escribe."),
        ("abc", "{F} ¿Cuál frase convierte el comentario sobre las frutas en un hecho?", "El kilo de manzanas costaba 1.500 pesos", "Las manzanas estaban demasiado caras", "Nadie debería pagar tanto por una manzana", "Un precio concreto se puede revisar en el cartel del puesto."),
        ("=", "{F} Si de los 18 puestos 11 vendían verduras y frutas, ¿cuántos vendían otras cosas?", "18-11", "Al total de 18 se le restan los 11 de verduras y frutas.", " puestos"),
        ("{F} Escribe la frase del mensaje que da el número de puestos.", "Había 18 puestos.", "Esa es la única oración que entrega la cantidad de puestos."),
        ("ab", "Ana dice: «La feria cerró a las 14:00». El mensaje dice 15:00. La frase de Ana:", "es sobre un hecho que habría que verificar", "es una opinión porque no coincide", "La hora se puede comprobar, aunque una de las dos versiones esté equivocada."),
        ("abc", "{F} ¿Para qué sirve separar hechos de opiniones antes de reenviar este mensaje?", "Para saber qué datos se pueden confirmar", "Para borrar todo lo que no gusta", "Para que el mensaje quede más largo", "Así se distingue la información verificable del juicio personal."),
        ("ab", "«El agua hierve más rápido en mi cocina que en cualquier otra, lo sé». Sin ninguna medición, esto es:", "una afirmación que habría que comprobar antes de creerla", "un hecho probado porque la persona dice saberlo", "Decir «lo sé» no reemplaza una medición que permita comparar."),
        ("Transforma «La plaza es horrible» en un hecho posible sobre la plaza, sin juicios. Escribe un ejemplo.", "Por ejemplo: la plaza tiene dos bancos rotos y no tiene luminarias.", "El ejemplo usa datos que se pueden observar y contar."),
    ],
    ctx=("{F} Quieres avisar a un familiar cuándo ir a la próxima feria. ¿Qué parte del mensaje te sirve como dato?", "La hora de cierre y el lugar, porque se pueden comprobar.", "Para organizar la visita se necesitan datos verificables y no valoraciones."),
    sc=[
        ("Un hecho se reconoce porque:", "se puede comprobar", "La posibilidad de verificarlo es lo que define un hecho."),
        ("¿«Me encantó la reunión» es hecho u opinión?", "Opinión", "Expresa un gusto personal de quien participó en la reunión."),
        ("¿«La reunión empezó a las 19:00» es hecho u opinión?", "Hecho", "La hora de inicio puede revisarse en un acta o reloj."),
    ],
    op=("{F} Escribe tu propio mensaje de tres oraciones sobre un lugar del barrio inventado: dos hechos y una opinión. Marca cuál es cuál.",
        "«La plaza Los Boldos tiene 6 bancos (hecho). Abre todo el día (hecho). Creo que es la más agradable del sector (opinión).»",
        ["Hay dos hechos que se pueden comprobar.", "Hay una opinión claramente reconocible.", "Cada oración está marcada."],
        "Mensaje de tres oraciones con su clasificación.",
        ["Poner un juicio como «lindo» dentro de un hecho.", "No explicar cómo se comprobaría el hecho."],
        "Si un hecho tiene una palabra de gusto, reemplázala por un dato que se pueda contar o ver."),
    reinforce="Escribe cuatro frases sobre tu día de ejemplo y ponles H si se comprueban u O si son juicio.",
    extend="Elige una opinión del cuaderno y escribe qué dato verificable ayudaría a apoyarla.",
)

F2 = ("Reseña de ejemplo de un taller municipal: «El taller de huerto comenzó en marzo y reunió a 14 personas. La monitora es extraordinaria. "
      "Lamentablemente, las sesiones son demasiado cortas. Cada sesión dura 60 minutos. Sin duda, todos deberían inscribirse.»")

build(
    O, 2, F2,
    use="Hoy aprendo los nombres de las palabras que delatan una opinión: adjetivos, adverbios y verbos.",
    prior=["Sé distinguir un dato de un comentario.", "Uso palabras como «bueno», «malo», «mucho» al contar algo.", "He leído reseñas o recomendaciones de personas."],
    explain=[
        "Algunas palabras funcionan como señales. El adjetivo calificativo dice cómo es algo: «extraordinaria», «corta», «aburrido». Cuando valora, suele marcar una opinión.",
        "El adverbio acompaña a un verbo, un adjetivo u otro adverbio: «lamentablemente», «demasiado», «sin duda» (que funciona como locución adverbial). Estas palabras muestran la actitud de quien escribe.",
        "También hay verbos que anuncian un punto de vista: «creo», «pienso», «me parece», «debería». La palabra «debería» recomienda, no describe. Ojo: no todo adjetivo opina. «Taller municipal» o «sesión semanal» solo clasifican y se pueden comprobar. La señal ayuda, pero la prueba decide: pregunta siempre cómo se revisa.",
    ],
    vocab=[("adjetivo calificativo", "palabra que dice cómo es alguien o algo"), ("adverbio", "palabra que precisa cómo, cuánto o cuándo ocurre algo"), ("marcador de opinión", "palabra o frase que anuncia un juicio"), ("reseña", "texto corto que cuenta y valora una actividad")],
    worked=[
        ("Encontrar la señal en una frase", "Frase de ejemplo: «Por suerte, el curso es gratuito».", ["«Gratuito» se puede comprobar en las condiciones del curso.", "«Por suerte» muestra que a quien escribe le alegra ese dato."], "La frase une un hecho (es gratuito) y una señal de opinión (por suerte)."),
        ("Distinguir un adjetivo que clasifica", "Frase de ejemplo: «La reunión mensual fue tediosa».", ["«Mensual» clasifica: se comprueba en el calendario.", "«Tediosa» valora cómo la vivió quien habla."], "«Mensual» informa y «tediosa» opina."),
    ],
    mistakes=[
        ("Marcar como opinión cualquier adjetivo.", "Adjetivos como «municipal» o «semanal» clasifican y son verificables.", "Pregunta si el adjetivo juzga o solo describe una condición comprobable."),
        ("Pasar por alto «debería».", "Ese verbo recomienda una acción; no informa que ocurra.", "Subraya «debería», «conviene» y «hay que» como posibles señales."),
    ],
    T=[
        ("abc", "{F} ¿Cuál palabra es un adjetivo que valora a la monitora?", "extraordinaria", "monitora", "comenzó", "«Extraordinaria» califica de forma positiva a la monitora."),
        ("abc", "{F} ¿Cuál es un adverbio que muestra pesar?", "Lamentablemente", "sesiones", "huerto", "«Lamentablemente» expresa que a quien escribe le pesa algo."),
        ("ab", "{F} «El taller reunió a 14 personas» es:", "un hecho", "una opinión", "La cantidad de participantes se puede contar en la lista."),
        ("ab", "{F} En «las sesiones son demasiado cortas», la señal de juicio es:", "demasiado", "sesiones", "«Demasiado» indica que, para quien escribe, el tiempo no basta."),
        ("abc", "{F} ¿Qué oración recomienda una acción?", "Todos deberían inscribirse", "El taller comenzó en marzo", "Cada sesión dura 60 minutos", "El verbo «deberían» aconseja y no describe algo ocurrido."),
        ("ab", "En «taller municipal», la palabra «municipal»:", "clasifica y se puede comprobar", "muestra el gusto del autor", "Indica quién organiza el taller, lo que puede verificarse."),
        ("=", "{F} Si el taller tiene 4 sesiones y cada una dura 60 minutos, ¿cuántos minutos son en total?", "4*60", "Cuatro sesiones de 60 minutos suman 240 minutos.", " minutos"),
        ("¿Qué verbo anuncia opinión en «Pienso que el horario sirve»?", "Pienso", "«Pienso» avisa que lo que sigue es el punto de vista del hablante."),
        ("abc", "¿Cuál versión de «La monitora es extraordinaria» queda como hecho posible?", "La monitora respondió todas las preguntas anotadas", "La monitora es realmente genial", "La monitora es la más simpática", "Las preguntas anotadas y respondidas se pueden revisar."),
        ("ab", "«El taller es muy corto: dura 60 minutos». ¿Qué parte se puede comprobar?", "que dura 60 minutos", "que es muy corto", "La duración se mide; considerarla corta depende de cada persona."),
        ("abc", "¿Cuál oración no tiene marcadores de opinión?", "La inscripción se hace en la oficina 2", "Obviamente la oficina atiende mal", "Me parece que la oficina es pequeña", "Solo informa un lugar, sin juicios ni palabras de actitud."),
        ("Quita las señales de opinión de «Afortunadamente, el maravilloso taller abre en abril».", "El taller abre en abril.", "Se eliminan «afortunadamente» y «maravilloso», que son juicios."),
        ("ab", "Dos reseñas dan la misma duración, pero una dice «corta» y otra «adecuada». Esto muestra que:", "el hecho es igual y la valoración cambia", "una de las dos miente sobre los minutos", "Las valoraciones difieren aunque el dato medido coincida."),
    ],
    ctx=("{F} Una vecina pregunta cuánto dura cada sesión antes de inscribirse. ¿Qué le respondes sin opinar?", "Que cada sesión dura 60 minutos.", "La respuesta entrega el dato y deja que ella juzgue si le basta."),
    sc=[
        ("¿Qué tipo de palabra es «excelente» en «un servicio excelente»?", "Adjetivo calificativo", "Dice cómo es el servicio y además lo valora."),
        ("Nombra un verbo que anuncie opinión.", "Creo (también pienso o me parece)", "Estos verbos avisan que viene un punto de vista personal."),
        ("¿Todo adjetivo expresa opinión? Responde sí o no.", "No", "Algunos solo clasifican, como semanal o municipal."),
    ],
    op=("{F} Reescribe la reseña usando solo hechos. Luego agrega al final una opinión tuya que empiece con «Me parece».",
        "«El taller de huerto comenzó en marzo y reunió a 14 personas. Cada sesión dura 60 minutos. Me parece una buena actividad para aprender a sembrar.»",
        ["La primera parte no tiene juicios.", "Conserva los datos correctos.", "La opinión final empieza con «Me parece»."],
        "Reseña reescrita con una opinión separada.",
        ["Dejar «demasiado» o «lamentablemente».", "Inventar datos que la reseña no da."],
        "Revisa cada adjetivo y adverbio: si juzga, sácalo de la parte informativa."),
    reinforce="Copia cinco adjetivos de la vida diaria y marca cuáles valoran y cuáles clasifican.",
    extend="Escribe dos reseñas de un mismo servicio inventado, con iguales hechos y opiniones opuestas.",
)

F3 = ("Artículo de ejemplo (datos inventados): «La empresa ficticia Cielo Alto anunció que venderá viajes al borde del espacio. Cada vuelo llevará 6 pasajeros y durará 90 minutos. "
      "Esta iniciativa es fascinante. Sin embargo, su pasaje costará una fortuna, por lo que me parece un lujo innecesario. Ella, la gerenta, aseguró que el primer vuelo será en dos años.»")

build(
    O, 3, F3,
    use="Hoy sigo un método paso a paso para clasificar las oraciones de un artículo y entender cómo se unen.",
    prior=["Reconozco palabras que anuncian juicios.", "He leído noticias sobre avances o proyectos.", "Sé que «pero» presenta una idea que se opone."],
    explain=[
        "El método tiene tres pasos. Primero, lee el texto completo para saber de qué trata. Segundo, separa una oración y pregunta si se puede comprobar. Tercero, busca marcadores de opinión y decide.",
        "Un texto se entiende porque sus partes están conectadas. Eso se llama cohesión. Las conjunciones y conectores como «sin embargo», «por lo que» o «porque» muestran si una idea se opone, es consecuencia o es causa. Los pronombres como «su», «esta» o «ella» evitan repetir un nombre: hay que saber a quién apuntan.",
        "Cuidado con los anuncios. «La gerenta aseguró que el vuelo será en dos años» contiene un hecho comprobable: ella lo dijo. Que el vuelo ocurra todavía no se puede comprobar, porque es una predicción.",
    ],
    vocab=[("cohesión", "unión de las palabras y oraciones de un texto"), ("conector", "palabra o frase que une ideas y muestra su relación"), ("pronombre", "palabra que reemplaza o señala a un nombre"), ("predicción", "anuncio de algo que todavía no ocurre")],
    worked=[
        ("Aplicar los tres pasos", "Oración del artículo: «Cada vuelo llevará 6 pasajeros».", ["El texto trata de viajes que una empresa ficticia anuncia.", "La capacidad anunciada se puede revisar en la información de la empresa.", "No hay palabras que juzguen."], "Es un dato anunciado y verificable; todavía no es un vuelo ocurrido."),
        ("Seguir un conector", "«Es fascinante. Sin embargo, su pasaje costará una fortuna».", ["«Sin embargo» opone la idea nueva a la anterior.", "«Su» apunta a la iniciativa de viajes."], "El autor admira la idea, pero le objeta el costo."),
    ],
    mistakes=[
        ("Tomar una predicción como algo ya ocurrido.", "Los verbos en futuro hablan de lo que se espera.", "Fíjate en la conjugación: «será» y «llevará» apuntan al futuro."),
        ("No saber a quién señala un pronombre.", "Se pierde quién hizo o dijo algo.", "Vuelve atrás y busca el nombre que el pronombre reemplaza."),
    ],
    T=[
        ("ab", "{F} «Esta iniciativa es fascinante» es:", "una opinión", "un hecho", "«Fascinante» valora la iniciativa según quien escribe."),
        ("abc", "{F} ¿A qué se refiere «Esta iniciativa»?", "A la venta de viajes al borde del espacio", "A la gerenta de la empresa", "Al precio del pasaje", "El demostrativo retoma el anuncio de la oración anterior."),
        ("abc", "{F} ¿A quién señala «Ella»?", "A la gerenta", "A la empresa Cielo Alto", "A la iniciativa", "El propio texto aclara el pronombre con «la gerenta»."),
        ("ab", "{F} «Sin embargo» introduce una idea que:", "se opone a la anterior", "explica la causa de la anterior", "Pasa del elogio a una objeción sobre el costo."),
        ("ab", "{F} «por lo que» introduce:", "una consecuencia", "una oposición", "Del alto costo se desprende que le parece un lujo."),
        ("abc", "{F} ¿En qué tiempo está «durará»?", "Futuro", "Pasado", "Presente", "La terminación indica una acción que aún no ocurre."),
        ("=", "{F} Si se hacen 5 vuelos llenos, ¿cuántos pasajeros viajan?", "5*6", "Cinco vuelos con 6 pasajeros cada uno suman 30.", " pasajeros"),
        ("ab", "{F} ¿Qué se puede comprobar hoy?", "que la empresa anunció los viajes", "que el primer vuelo será en dos años", "El anuncio ya ocurrió; la fecha del vuelo es una promesa."),
        ("{F} Copia el marcador que muestra opinión personal en la oración sobre el lujo.", "me parece", "«Me parece» señala que se trata del juicio del autor."),
        ("abc", "{F} ¿Cuál es la postura del autor?", "Le atrae la idea, pero cuestiona su costo", "Rechaza todo avance sobre el espacio", "Recomienda comprar pasajes pronto", "Combina «fascinante» con la objeción de «lujo innecesario»."),
        ("ab", "{F} «Costará una fortuna» no es un dato preciso porque:", "no da la cifra y valora el precio como muy alto", "habla de dinero, y el dinero no se comprueba", "Con una cifra se podría revisar; «una fortuna» es una valoración."),
        ("Completa con «porque» o «pero»: «El proyecto es atractivo, ___ todavía no hay vuelos».", "pero", "La segunda idea limita o se opone a la primera."),
        ("abc", "{F} Si se quitara la segunda mitad del artículo desde «Sin embargo», el lector:", "no conocería la objeción del autor", "sabría mejor cuánto cuesta el pasaje", "dejaría de saber cuántos pasajeros van", "La crítica sobre el costo aparece solo en esa parte."),
    ],
    ctx=("{F} Alguien dice: «Ya están volando». ¿Qué le aclaras usando el texto?", "Que el texto anuncia un vuelo futuro, en dos años, y no vuelos ya realizados.", "Los verbos en futuro muestran que todavía no ha ocurrido."),
    sc=[
        ("En un artículo, ¿qué hace un conector entre dos ideas?", "Une ideas y muestra su relación", "Indica si hay causa, oposición o consecuencia entre ideas."),
        ("¿Una predicción ya está comprobada? Responde sí o no.", "No", "Habla de algo que todavía no ha sucedido."),
        ("¿Qué reemplaza un pronombre?", "Un nombre", "Evita repetir y señala a alguien o algo ya mencionado."),
    ],
    op=("{F} Aplica los tres pasos a dos oraciones del artículo: una que sea hecho o dato anunciado y otra que sea opinión. Escribe cada paso.",
        "«Oración: cada vuelo durará 90 minutos. Trata de viajes; se puede revisar en el anuncio; no juzga: dato anunciado. Oración: es un lujo innecesario. Trata del costo; no hay prueba que lo decida; dice «me parece»: opinión.»",
        ["Elige dos oraciones distintas.", "Muestra la pregunta de comprobación.", "Señala marcadores cuando los hay."],
        "Dos análisis con tres pasos cada uno.",
        ["Responder sin explicar cómo comprobar.", "Confundir una promesa con un suceso."],
        "Agrega a cada análisis la frase «lo comprobaría con...» y completa."),
    reinforce="Escribe tres oraciones unidas con «porque», «pero» y «por lo que».",
    extend="Redacta un anuncio inventado de cuatro líneas y marca qué es predicción y qué es hecho actual.",
)

F4 = ("Nota de ejemplo con tabla (datos inventados): «El consultorio Los Peumos atendió más público este trimestre. "
      "Atenciones: enero 420, febrero 380, marzo 510. La atención ha sido pésima, dicen algunos vecinos. La directora informó que desde abril habrá un módulo de orientación.»")

build(
    O, 4, F4,
    use="Hoy practico con apoyo: uso una tabla para revisar si una nota dice lo que los datos muestran.",
    prior=["Clasifico oraciones en hechos y opiniones.", "Sé leer cifras ordenadas por mes.", "He escuchado quejas sobre la atención de algún servicio."],
    explain=[
        "Los números de una tabla o lista son una forma de entregar hechos. Para usarlos, lee primero el título o la frase que los presenta, luego cada categoría y su cifra, y al final compáralas. Las mismas cifras pueden verse en un gráfico de barras: la barra más larga marca la cifra mayor.",
        "Una nota puede incluir la opinión de otras personas. «La atención ha sido pésima, dicen algunos vecinos» tiene dos capas: es un hecho que algunos lo dicen, si se puede confirmar; pero que la atención sea pésima es su opinión. El texto no la prueba.",
        "Una tabla tampoco explica todo. Muestra cuántas atenciones hubo, no si fueron buenas, ni por qué subieron. Si alguien concluye algo que los datos no muestran, está interpretando. Una interpretación puede ser razonable, pero necesita más información para confirmarse.",
    ],
    vocab=[("tabla", "datos ordenados en categorías"), ("trimestre", "periodo de tres meses"), ("fuente", "persona o documento que entrega la información"), ("interpretación", "explicación que alguien da a partir de los datos")],
    worked=[
        ("Revisar una afirmación con los datos", "Afirmación: «En marzo hubo más atenciones que en enero».", ["Busco enero: 420. Busco marzo: 510.", "Comparo: 510 es mayor que 420."], "La afirmación coincide con los datos: es un hecho según la nota."),
        ("Separar las capas de una cita", "«El servicio es lento, dijo un usuario».", ["Se puede confirmar que el usuario lo dijo.", "Que el servicio sea lento sin tiempos medidos es su juicio."], "Decirlo es un hecho; «lento» es una opinión."),
    ],
    mistakes=[
        ("Creer que más atenciones significa mejor atención.", "La cantidad no mide la calidad.", "Pregunta qué mide exactamente cada número."),
        ("Presentar la opinión de algunos como la de todos.", "«Algunos vecinos» no es todo el vecindario.", "Conserva quién opina y cuántos son si el texto lo dice."),
    ],
    T=[
        ("abc", "{F} ¿Cuántas atenciones hubo en febrero?", "380", "420", "510", "La lista de la nota asigna 380 a febrero."),
        ("ab", "{F} ¿Qué mes tuvo más atenciones?", "marzo", "enero", "Marzo registra 510, la cifra mayor de las tres."),
        ("=", "{F} ¿Cuántas atenciones hubo en el trimestre?", "420+380+510", "Se suman las cifras de los tres meses.", " atenciones"),
        ("=", "{F} ¿Cuántas atenciones más hubo en marzo que en febrero?", "510-380", "La diferencia entre marzo y febrero es la resta.", " atenciones"),
        ("ab", "{F} «La atención ha sido pésima» es:", "la opinión de algunos vecinos", "un dato de la tabla", "Es un juicio atribuido a vecinos y la tabla no mide calidad."),
        ("abc", "{F} ¿Quién informa sobre el módulo de orientación?", "La directora", "Algunos vecinos", "La nota no lo dice", "La última oración atribuye esa información a la directora."),
        ("abc", "{F} ¿Qué conclusión NO se puede sacar de las cifras?", "Que la atención mejoró en calidad", "Que marzo tuvo más atenciones", "Que febrero tuvo menos que enero", "Las cifras cuentan atenciones y no evalúan cómo fueron."),
        ("ab", "{F} «Atendió más público este trimestre» no se puede confirmar del todo porque:", "no se dan cifras del trimestre anterior", "no se dan cifras del mes de marzo", "Para decir «más» hace falta el periodo con que se compara."),
        ("{F} Si estas cifras se muestran en un gráfico de barras, ¿qué mes tendría la barra más corta?", "Febrero", "Con 380, febrero tiene la cifra más baja de la lista."),
        ("abc", "{F} ¿Qué dato ayudaría a evaluar si la atención fue mala?", "Los minutos de espera registrados", "El color de las paredes", "El nombre de la directora", "El tiempo de espera es una medida relacionada con la atención."),
        ("ab", "{F} Un titular dice: «Todos los vecinos rechazan el consultorio». Este titular:", "exagera lo que informa la nota", "resume fielmente la nota", "La nota habla solo de algunos vecinos y no de rechazo total."),
        ("Reescribe «El consultorio es un caos» como un hecho posible y medible.", "Por ejemplo: el lunes hubo 40 personas esperando a las 9:00.", "El ejemplo entrega una cantidad y un momento verificables."),
        ("abc", "{F} Una persona afirma que marzo subió por una campaña de vacunas. Eso es:", "una interpretación que la nota no confirma", "un hecho que aparece en la lista", "una cifra del trimestre", "La nota no menciona campañas ni causas del aumento."),
    ],
    ctx=("{F} En una reunión te piden decir solo lo que está comprobado sobre marzo. ¿Qué dices?", "Que en marzo se registraron 510 atenciones.", "Es el dato de la nota sin juicios ni causas agregadas."),
    sc=[
        ("¿Una cifra de cantidad mide la calidad? Responde sí o no.", "No", "Contar no es lo mismo que evaluar cómo se hizo."),
        ("En «dicen algunos vecinos», ¿qué palabra indica que no son todos?", "algunos", "La palabra limita la opinión a una parte del grupo."),
        ("¿Qué es la fuente de un dato?", "La persona o documento que lo entrega", "Saber la fuente permite ir a comprobar el dato."),
    ],
    op=("{F} Escribe un párrafo informativo de tres oraciones sobre el trimestre usando solo datos comprobables de la nota.",
        "«El consultorio registró 420 atenciones en enero y 380 en febrero. En marzo hubo 510. La directora informó un módulo de orientación desde abril.»",
        ["Usa cifras correctas.", "No incluye juicios.", "Atribuye el anuncio a la directora."],
        "Párrafo informativo de tres oraciones.",
        ["Escribir que la atención mejoró.", "Cambiar el mes de una cifra."],
        "Revisa cada oración contra la nota; si no puedes señalar de dónde salió, quítala."),
    reinforce="Con la lista de la nota, escribe tres afirmaciones verdaderas usando «más que» o «menos que».",
    extend="Anota dos preguntas que harías para saber por qué cambiaron las atenciones.",
)

F5 = ("Guion de una intervención en la junta de vecinos (ejemplo): «Vecinas y vecinos: este mes se quemaron 4 luminarias en el pasaje Raulí. Yo creo que la municipalidad nos tiene abandonados. "
      "Presentamos un reclamo el día 5 y todavía no hay respuesta. Es urgente que actuemos.»")

build(
    O, 5, F5,
    use="Hoy distingo hechos y opiniones cuando alguien habla, para decidir qué apoyar en una reunión de la comunidad.",
    prior=["He participado o escuchado reuniones.", "Reconozco marcadores como «yo creo».", "He visto problemas comunes en un pasaje o edificio."],
    explain=[
        "Al escuchar no puedes volver a leer, así que conviene anotar. Divide una hoja en dos columnas: «se puede comprobar» y «lo que piensa quien habla». Escribe pocas palabras en cada una.",
        "Las opiniones al hablar suelen venir con «yo creo», «para mí», «es urgente» o «es injusto». También el tono puede convencer, pero el tono no es una prueba.",
        "Para actuar en comunidad, los hechos permiten preparar un reclamo claro: qué pasó, cuántas veces, dónde, cuándo se avisó. Las opiniones explican por qué importa. Un buen diálogo respeta ambas y pregunta antes de contradecir: «¿Cuándo presentaron el reclamo?», «¿Qué te hace pensar que hay abandono?». Así se puede llegar a acuerdos.",
    ],
    vocab=[("intervención", "lo que una persona dice al tomar la palabra"), ("reclamo", "aviso formal de un problema para pedir solución"), ("luminaria", "lámpara del alumbrado de la calle"), ("acuerdo", "decisión que varias personas aceptan")],
    worked=[
        ("Anotar en dos columnas", "Alguien dice: «El ascensor falló dos veces esta semana. Es una vergüenza».", ["Columna comprobable: ascensor, 2 fallas, esta semana.", "Columna de juicio: «es una vergüenza»."], "Las fallas son el hecho y la vergüenza es la opinión."),
        ("Preguntar con respeto", "Alguien dice: «Nadie limpia nunca».", ["«Nadie» y «nunca» generalizan sin prueba.", "Preparo una pregunta que pida un dato."], "«¿Qué días viste que no se limpió?»"),
    ],
    mistakes=[
        ("Aceptar una opinión como prueba porque se dijo con fuerza.", "El volumen y la emoción no verifican nada.", "Anota la frase y busca qué dato la apoyaría."),
        ("Contestar con una ofensa a una opinión distinta.", "Corta el diálogo y no aclara los hechos.", "Haz una pregunta o reformula: «Si entendí, dices que...»."),
    ],
    T=[
        ("ab", "{F} «Se quemaron 4 luminarias» es:", "un hecho", "una opinión", "Las lámparas quemadas se pueden ir a contar."),
        ("abc", "{F} ¿Cuál es una opinión del guion?", "La municipalidad nos tiene abandonados", "Presentamos un reclamo el día 5", "Se quemaron 4 luminarias", "Sentirse abandonado es una valoración introducida por «yo creo»."),
        ("abc", "{F} ¿Dónde ocurrió el problema?", "En el pasaje Raulí", "En la sede vecinal", "En la plaza", "El guion nombra el pasaje Raulí como lugar de las luminarias."),
        ("ab", "{F} ¿Cómo se comprueba que hubo un reclamo?", "con el comprobante de ingreso", "con el tono de quien habla", "Un documento con fecha deja registro verificable del reclamo."),
        ("abc", "{F} ¿Qué respuesta reformula antes de opinar?", "Si entendí, piden respuesta al reclamo del día 5", "Eso es mentira, siempre exageras", "No me interesa, pasemos a otra cosa", "Repite la idea con otras palabras para confirmar que se comprendió."),
        ("ab", "{F} «Es urgente que actuemos» expresa:", "una valoración y un llamado a actuar", "un dato que ya fue medido", "La urgencia es un juicio que invita a hacer algo."),
        ("=", "{F} Si hoy es día 19, ¿cuántos días han pasado desde el reclamo del día 5 del mismo mes?", "19-5", "Se resta el día del reclamo al día actual.", " días"),
        ("{F} ¿Qué dos palabras del guion muestran que la persona da su opinión sobre la municipalidad?", "Yo creo", "Ese marcador presenta lo que sigue como pensamiento propio."),
        ("abc", "{F} ¿Qué pregunta busca un hecho?", "¿Qué número tiene el reclamo?", "¿No te da rabia todo esto?", "¿Verdad que son unos flojos?", "El número del reclamo es un dato que se puede revisar."),
        ("ab", "En un reclamo escrito conviene poner primero:", "qué luminarias fallan, dónde y desde cuándo", "que la autoridad no se preocupa de nadie", "Los hechos permiten identificar el problema y atenderlo."),
        ("abc", "{F} ¿Qué dato falta para que otra persona ubique las lámparas?", "Frente a qué casas o postes están", "Cuánto le molesta a quien habla", "Quién preside la reunión", "Con la ubicación exacta se pueden encontrar las luminarias."),
        ("{F} Cambia «Nunca arreglan nada» por una frase comprobable sobre este caso.", "El reclamo del día 5 todavía no tiene respuesta.", "Se reemplaza la generalización por un hecho que el guion entrega."),
        ("ab", "Dos vecinos coinciden en los datos, pero uno cree que hay abandono y otro que solo hay demora. Pueden:", "acordar el reclamo aunque piensen distinto", "no hacer nada hasta pensar igual", "Los hechos compartidos bastan para actuar juntos."),
    ],
    ctx=("{F} Te toca escribir el acta. ¿Qué anotas como hecho informado?", "Que se informaron 4 luminarias quemadas en pasaje Raulí y un reclamo del día 5 sin respuesta.", "El acta registra lo comprobable y quién lo informó."),
    sc=[
        ("¿El tono de voz prueba un hecho? Responde sí o no.", "No", "Solo una evidencia permite confirmar lo dicho."),
        ("Escribe un comienzo para reformular.", "Si entendí bien, dices que...", "Esta fórmula permite confirmar la idea del otro."),
        ("¿Qué permiten los hechos en un reclamo?", "Describir el problema con claridad", "Quien recibe el reclamo sabe qué y dónde revisar."),
    ],
    op=("{F} Escribe tu respuesta oral de cuatro líneas en la reunión: reconoce un hecho, haz una pregunta y propone un paso.",
        "«Entiendo que hay 4 luminarias quemadas en el pasaje. ¿Alguien guarda el comprobante del reclamo? Propongo volver a presentarlo con la ubicación de cada poste. Así sabremos qué pasa.»",
        ["Retoma un hecho del guion.", "Incluye una pregunta respetuosa.", "Propone una acción."],
        "Intervención breve escrita.",
        ["Descalificar a quien habló.", "Agregar datos como si fueran ciertos."],
        "Léela en voz alta: si suena a ataque, cambia el juicio por una pregunta."),
    reinforce="Pide a alguien que lea el guion y anota en dos columnas sin mirar el texto.",
    extend="Inventa una intervención sobre un problema de la sede y subraya sus generalizaciones.",
)

F6 = ("Carta de ejemplo a un diario comunal: «Señor director: desde junio, el recorrido ficticio 12 pasa cada 40 minutos; antes pasaba cada 20. "
      "Ayer esperé bajo la lluvia. Considero que este cambio perjudica a quienes trabajan temprano. La empresa debería restituir la frecuencia anterior.»")

build(
    O, 6, F6,
    use="Hoy reviso lo que logré: clasifico, explico con señales y verbos, y decido qué debo repasar.",
    prior=["Uso la pregunta ¿se puede comprobar?", "Reconozco adjetivos, adverbios y verbos de opinión.", "Sé que los conectores relacionan ideas."],
    explain=[
        "Para revisar tu avance usa cuatro preguntas. Primera: ¿puedo decir cómo se comprobaría cada hecho? Segunda: ¿encuentro las palabras que anuncian juicio? Tercera: ¿entiendo el tiempo de los verbos? Cuarta: ¿distingo lo que propone el autor de lo que informa?",
        "La conjugación ayuda. «Pasa» habla del presente, «pasaba» de una situación anterior que se repetía, «esperé» de algo terminado y «debería» de una recomendación.",
        "Una carta al director suele unir hechos y opiniones para convencer. No es un defecto: las razones con datos hacen más fuerte una opinión. Tu tarea como lector es ver qué datos la apoyan y cuáles faltarían para aceptarla.",
    ],
    vocab=[("conjugación", "forma que toma un verbo según quién y cuándo"), ("frecuencia", "cada cuánto tiempo se repite algo"), ("restituir", "volver a poner como estaba"), ("carta al director", "texto en que un lector expresa su postura en un medio")],
    worked=[
        ("Usar la conjugación", "«Antes pasaba cada 20 minutos».", ["«Pasaba» señala algo habitual en el pasado.", "La frecuencia se puede revisar en el horario antiguo."], "Es un hecho sobre una situación anterior."),
        ("Reconocer la propuesta", "«La empresa debería restituir la frecuencia».", ["«Debería» recomienda.", "No informa que la empresa lo haga."], "Es una opinión que propone una acción."),
    ],
    mistakes=[
        ("Rechazar la carta completa porque contiene opiniones.", "Opinar es parte de este tipo de texto.", "Evalúa si las opiniones tienen datos que las apoyen."),
        ("Confundir «pasaba» con «pasa».", "Se mezcla la situación anterior con la actual.", "Mira la terminación y las palabras «antes» y «desde»."),
    ],
    T=[
        ("ab", "{F} «El recorrido pasa cada 40 minutos» es:", "un hecho", "una opinión", "La frecuencia se mide observando el paradero."),
        ("abc", "{F} ¿Qué verbo anuncia la postura del autor?", "Considero", "pasaba", "esperé", "«Considero» presenta el juicio de quien firma la carta."),
        ("ab", "{F} «pasaba» se refiere a:", "algo que ocurría antes", "algo que ocurrirá después", "El imperfecto describe una situación habitual del pasado."),
        ("=", "{F} ¿Cuántos minutos más de intervalo hay ahora?", "40-20", "La diferencia entre la frecuencia nueva y la anterior.", " minutos"),
        ("=", "{F} ¿Cuántos intervalos completos de 40 minutos caben en 120 minutos?", "120/40", "En 120 minutos caben tres intervalos de 40.", " intervalos"),
        ("abc", "{F} ¿Qué dato apoya que el cambio perjudica?", "Ahora hay que esperar el doble entre buses", "El autor escribe al director", "El recorrido tiene el número 12", "El intervalo pasó de 20 a 40 minutos, lo que afecta la espera."),
        ("ab", "{F} «Ayer esperé bajo la lluvia» es:", "una experiencia que el autor informa como ocurrida", "una recomendación para la empresa", "Cuenta un suceso terminado, no propone ni valora."),
        ("abc", "{F} ¿Cuál es el propósito principal de la carta?", "Convencer de volver a la frecuencia anterior", "Enseñar a manejar un bus", "Vender pasajes del recorrido", "La carta termina pidiendo que se restituya la frecuencia."),
        ("{F} Escribe el verbo que muestra que la última oración es una recomendación.", "debería", "Ese verbo aconseja una acción que todavía no se realiza."),
        ("abc", "{F} ¿Qué información adicional haría más fuerte la carta?", "Cuántas personas toman el bus temprano", "El color de los buses", "El gusto musical del conductor", "Mostrar a cuántos afecta apoya la idea del perjuicio."),
        ("ab", "{F} Si el horario oficial muestra intervalos de 20 minutos y los vecinos miden 40, conviene:", "informar ambos datos y pedir una explicación", "decidir que el reclamo es solo una opinión", "La diferencia entre lo anunciado y lo medido merece revisarse."),
        ("Une en una oración con «porque»: el cambio perjudica / los buses pasan menos seguido.", "El cambio perjudica porque los buses pasan menos seguido.", "«Porque» presenta la razón que sostiene la afirmación."),
        ("abc", "{F} ¿Cuál resumen respeta hechos y opiniones?", "El bus pasa cada 40 minutos y el autor cree que eso perjudica", "El bus perjudica a todos, como está comprobado", "El autor opina que el bus pasa cada 40 minutos", "Mantiene el dato como dato y el juicio atribuido al autor."),
    ],
    ctx=("{F} Quieres apoyar la carta con tu firma. ¿Qué revisarías primero?", "La frecuencia real del recorrido, observando u obteniendo el horario.", "Antes de apoyar conviene confirmar el hecho en que se basa."),
    sc=[
        ("¿Qué indica el verbo «debería»?", "Una recomendación", "Aconseja algo en vez de informar un suceso."),
        ("¿Puede una opinión apoyarse con hechos?", "Sí", "Los datos dan razones para considerar el juicio."),
        ("¿En qué tiempo está «esperé»?", "Pasado", "Se refiere a una acción ya terminada ayer."),
    ],
    op=("{F} Escribe tu balance: qué sabes hacer ya para distinguir hechos y opiniones, un ejemplo de la carta y qué repasarás.",
        "«Ya sé preguntar cómo se comprueba. En la carta, «pasa cada 40 minutos» es hecho y «perjudica» es opinión. Repasaré los tiempos verbales.»",
        ["Nombra una habilidad lograda.", "Da un ejemplo correcto.", "Define un paso siguiente."],
        "Balance personal de tres o más oraciones.",
        ["Decir «todo bien» sin ejemplo.", "No elegir nada para repasar."],
        "Escoge una de las cuatro preguntas de la clase como meta y practícala con otro texto."),
    reinforce="Aplica las cuatro preguntas a dos oraciones de la carta.",
    extend="Escribe una carta de ejemplo de cinco líneas con dos hechos que apoyen una opinión.",
)

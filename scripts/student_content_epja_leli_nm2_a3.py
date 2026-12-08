"""Lengua y Literatura EPJA Media Nivel 2, módulo 1: OAD-03, relaciones intertextuales entre obras leídas y otros referentes de la cultura y las artes. Textos originales y referentes de dominio público."""
from __future__ import annotations

from epja_leli_nm2_a_common import build

O = "EPJA-LELI-NM2-OAD-03"

F1 = ("Mensaje (inventado) de Karen en el grupo de su turno: «Llevo tres semanas armando la bodega. Ordeno de día y de noche el camión la desordena. Me siento como Penélope con su tejido». "
      "Dato: en la «Odisea», poema griego antiguo atribuido a Homero, Penélope espera el regreso de su esposo Odiseo. Para aplazar a quienes quieren casarse con ella, promete decidir cuando termine un tejido, que avanza de día y deshace de noche.")

build(
    O, 1, F1,
    use="Hoy reconozco que ya uso referentes culturales al hablar y que eso es una forma de intertextualidad.",
    prior=["He oído o dicho frases que recuerdan cuentos, películas o refranes.", "Sé comparar dos situaciones.", "Reconozco temas como la espera o el esfuerzo."],
    explain=[
        "Intertextualidad es la relación entre un texto y otros textos o referentes culturales, como mitos, cuentos, canciones, pinturas o películas. El texto conocido se llama referente, y el que lo recuerda dialoga con él.",
        "La usamos a diario. Quien dice «se cree Superman» o «abrió la caja de Pandora» trae una historia conocida para decir algo con fuerza y en pocas palabras. Para que funcione, quien escucha debe reconocer el referente.",
        "Para analizar una relación sirven tres preguntas: ¿qué referente aparece?, ¿en qué se parece a la situación nueva?, ¿en qué se diferencia? La diferencia suele ser tan reveladora como el parecido.",
    ],
    vocab=[("referente", "texto, obra o historia conocida que otro texto recuerda"), ("intertextualidad", "diálogo entre un texto y otros referentes"), ("alusión", "mención breve o indirecta de un referente"), ("mito", "relato antiguo de una cultura sobre dioses, héroes u orígenes")],
    worked=[
        ("Analizar una alusión", "Frase de ejemplo: «Revisar ese archivador fue abrir la caja de Pandora». En el mito griego, al abrirse esa caja (o tinaja) escapan los males.", ["Referente: el mito de Pandora.", "Parecido: al abrir aparecen muchos problemas.", "Diferencia: el archivador es algo cotidiano."], "La alusión dice que de una sola acción salieron muchos problemas"),
        ("Reconocer lo que debe saber quien escucha", "Frase de ejemplo: «No seas como el pastor mentiroso». En esa fábula, un pastor avisa en falso que viene el lobo y luego nadie le cree.", ["Quien escucha debe conocer la fábula.", "Así entiende que si miente, dejarán de creerle."], "El referente permite advertir sin dar un largo discurso"),
    ],
    mistakes=[("Creer que la intertextualidad solo existe en libros difíciles.", "Se asocia a estudios especializados.", "Busca referentes en lo que se dice en la casa y el trabajo."),
              ("Nombrar el referente sin explicar la relación.", "Se supone que el parecido es evidente.", "Di en qué se parecen y en qué no.")],
    T=[
        ("abc", "{F} ¿Qué referente usa Karen?", "El tejido de Penélope", "La caja de Pandora", "El pastor mentiroso", "Ella dice que se siente como Penélope con su tejido."),
        ("{F} ¿Cuántas semanas lleva Karen armando la bodega? Escribe el número en palabras.", "tres", "Su mensaje comienza diciendo que lleva tres semanas."),
        ("ab", "{F} ¿Cómo se llama el esposo que Penélope espera?", "Odiseo", "Homero", "El dato nombra a Odiseo; Homero es a quien se atribuye el poema."),
        ("abc", "{F} ¿En qué se parecen Karen y Penélope?", "Lo que avanzan se deshace y deben empezar otra vez", "Las dos esperan que su esposo regrese de un largo viaje", "Las dos trabajan en una bodega de día", "El parecido está en el trabajo que se hace y se deshace."),
        ("ab", "{F} ¿Cuál es una diferencia importante?", "Penélope deshace a propósito y Karen no elige el desorden", "Penélope quiere terminar pronto y Karen quiere que no se acabe", "Una controla la repetición y la otra la sufre."),
        ("abc", "{F} ¿Qué logra Karen con esa comparación?", "Expresar con pocas palabras un esfuerzo que no avanza", "Anunciar que espera a alguien que viene de un largo viaje", "Avisar que dejará su trabajo mañana mismo", "El referente resume su situación con fuerza."),
        ("ab", "{F} Un compañero no conoce la historia. ¿Qué le ocurrirá?", "Quizás no entienda la comparación sin una explicación", "La entenderá igual de bien que quien conoce el poema", "La alusión depende de que el referente se reconozca."),
        ("abc", "«Mi jefa es un Quijote: pelea con molinos». En la novela de Cervantes, don Quijote ataca molinos creyendo que son gigantes. ¿Qué quiere decir la frase?", "Que lucha contra problemas que imagina más grandes", "Que administra un molino de harina muy antiguo", "Que escribe novelas largas en sus horas libres", "Traslada el rasgo del personaje a la persona descrita."),
        ("abc", "«Cuidado, que el que corre sin mirar es la liebre». En la fábula, la liebre se confía y pierde ante la tortuga. ¿Qué advierte la frase?", "Que confiarse puede hacer perder la ventaja", "Que conviene criar liebres en lugar de tortugas", "Que correr siempre asegura llegar primero", "La fábula muestra que la constancia supera al exceso de confianza."),
        ("{F} ¿Cómo se llama el poema griego citado en el dato? Escribe el título.", "Odisea", "El dato dice que Penélope aparece en la «Odisea»."),
        ("abc", "{F} Si Karen quisiera expresar que sí logrará terminar, ¿qué cambio conviene?", "«Soy como Penélope, pero yo esta vez no voy a destejer»", "«Soy como Penélope y mañana todo vuelve a deshacerse»", "«Soy como Penélope y prefiero no hacer nada más»", "Usa el referente y marca una diferencia de actitud."),
        ("ab", "{F} Alguien dice que Karen «copió» la «Odisea». ¿Es correcto?", "No: aludió a ella para expresar algo propio", "Sí: nombrar un personaje es copiar la obra", "Aludir es establecer un diálogo, no reproducir el texto."),
        ("abc", "{F} ¿Qué tema une el mensaje con el poema?", "La paciencia ante una tarea que vuelve a comenzar", "La rivalidad entre el turno de día y el de noche", "El peligro de los viajes por el mar", "Ambos muestran una labor repetida que exige aguante."),
    ],
    ctx=("abc", "En una reunión de ejemplo quieres advertir que una decisión apurada traerá muchos problemas. ¿Qué alusión calza mejor?", "«Cuidado con abrir la caja de Pandora»", "«Cuidado con tejer como Penélope»", "«Cuidado con vencer a los molinos»", "La caja de Pandora representa males que se desatan de golpe."),
    sc=[("En Lengua y Literatura: ¿qué es un referente en una relación intertextual?", "La obra o historia conocida que otro texto recuerda", "Sin él la alusión pierde su sentido."),
        ("En Lengua y Literatura: ¿qué tres preguntas ayudan a analizar una relación?", "Qué referente es, en qué se parece y en qué se diferencia", "Así se pasa de nombrar a interpretar."),
        ("En Lengua y Literatura: ¿qué es una alusión?", "Una mención breve o indirecta de un referente", "Confía en que quien lee lo reconozca.")],
    op=("Lee el mensaje y el dato: {F} Responde a Karen con un mensaje que use otro referente (la liebre y la tortuga, Pandora o los molinos) y explica el parecido y la diferencia.",
        "«Karen, sé como la tortuga: avanza una repisa por turno». Se parece en que la constancia sirve; se diferencia en que aquí no hay una carrera contra nadie.",
        ["usa un referente claro", "explica un parecido", "explica una diferencia"], ["un mensaje y dos oraciones"], ["nombrar sin explicar", "usar un referente que no calza"], "Pregunta: «¿Qué rasgo del referente estás trasladando?»."),
    reinforce="Anota dos frases que uses y que vengan de un cuento o refrán.",
    extend="Inventa una situación de tu entorno y descríbela con una alusión que otra persona pueda reconocer.",
)

F2 = ("Cuatro textos (originales) que recuerdan el mito de Ícaro. Mito: para escapar de un encierro, Dédalo fabrica alas con plumas y cera; advierte a su hijo Ícaro que no vuele muy alto; el joven se acerca al sol, la cera se derrite y cae al mar. "
      "T1: «Como enseña el mito, no subas tanto que se derrita la cera». "
      "T2: «Ícaro pidió un parapente con garantía y seguro, y reclamó porque el sol no venía en el contrato». "
      "T3: «En la población, el hijo de Delia armó alas de cartón para mirar los techos. Su madre le dijo: hasta la segunda grada, no más». "
      "T4: «Después de mirar una pintura de una caída al mar, escribí estos versos sobre mis propios apuros».")

build(
    O, 2, F2,
    use="Hoy reconozco distintas formas de intertextualidad y su nombre.",
    prior=["Sé qué es un referente y una alusión.", "Reconozco el humor y la imitación.", "Puedo comparar dos versiones de una historia."],
    explain=[
        "La intertextualidad se manifiesta de varias formas. La cita o mención nombra o repite algo de otro texto. La alusión lo recuerda de manera indirecta.",
        "La parodia imita un referente cambiando su tono para hacer reír o criticar. La recreación o readecuación cuenta la historia de nuevo en otro lugar o época. La inspiración toma una obra como punto de partida para crear algo distinto.",
        "Estas formas pueden combinarse. Para clasificarlas, mira la intención: ¿recuerda?, ¿se burla?, ¿traslada la historia?, ¿parte de ella para hablar de otra cosa? Anota siempre el detalle que te lleva a decidir.",
    ],
    vocab=[("mención", "referencia explícita a otra obra"), ("parodia", "imitación que cambia el tono para divertir o criticar"), ("recreación", "nueva versión de una historia en otro contexto"), ("inspiración", "creación que parte de una obra y toma otro camino")],
    worked=[
        ("Reconocer una parodia", "Texto de ejemplo: «El lobo tocó el timbre y los chanchitos le pidieron que volviera en horario de oficina».", ["El referente es el cuento de los tres cerditos.", "Cambia el miedo por una respuesta burocrática y cómica."], "Es una parodia: imita el cuento para hacer reír"),
        ("Reconocer una recreación", "Texto de ejemplo: la historia de la liebre y la tortuga contada como dos repartidores.", ["Se mantiene la estructura: uno rápido y confiado, otro constante.", "Cambian el lugar y los personajes."], "Es una recreación en un contexto actual"),
    ],
    mistakes=[("Llamar parodia a cualquier versión nueva.", "Toda versión parece un juego.", "Reserva «parodia» para las que cambian el tono para divertir o criticar."),
              ("Creer que la inspiración debe repetir la historia original.", "Se espera reconocer los mismos hechos.", "La inspiración puede tomar solo una imagen o emoción.")],
    T=[
        ("abc", "{F} ¿Con qué estaban hechas las alas del mito?", "Con plumas y cera", "Con tela y alambre", "Con hojas y barro", "El resumen del mito menciona plumas y cera."),
        ("{F} ¿Quién fabrica las alas? Escribe su nombre.", "Dédalo", "El mito dice que el padre, Dédalo, las fabrica."),
        ("ab", "{F} ¿Por qué cae Ícaro?", "Porque el calor derrite la cera", "Porque se queda dormido en el aire", "El mito explica que se acerca demasiado al sol."),
        ("abc", "{F} ¿Qué forma de intertextualidad usa T1, que nombra el mito para aconsejar?", "Mención", "Parodia", "Recreación", "Dice expresamente «como escribió el mito»."),
        ("abc", "{F} ¿Qué forma predomina en T2?", "Parodia", "Cita textual", "Resumen fiel", "El parapente con garantía cambia el tono trágico por humor."),
        ("abc", "{F} ¿Qué forma predomina en T3?", "Recreación en otro contexto", "Parodia de un contrato", "Mención sin historia", "Traslada padre e hijo, alas y advertencia a una población."),
        ("abc", "{F} ¿Qué forma muestra T4?", "Inspiración", "Copia del mito", "Parodia del sol", "Parte de una obra para escribir sobre otra cosa."),
        ("ab", "{F} ¿Qué elemento del mito conserva T3?", "La advertencia de un adulto sobre no subir demasiado", "La cera de las alas que se derrite cerca del sol", "La madre cumple la función que tenía Dédalo."),
        ("abc", "{F} ¿Qué crítica o burla podría sugerir T2?", "A quien exige garantías para todo, incluso para sus imprudencias", "A los padres que advierten a sus hijos sobre los peligros de volar", "A quienes fabrican velas de cera en sus casas", "El reclamo por el contrato ridiculiza esa actitud."),
        ("ab", "{F} Alguien dice que T3 es una parodia porque las alas son de cartón. ¿Qué responderías?", "Más que burla, traslada el mito a un barrio con un tono cotidiano", "Es parodia, porque basta con cambiar el material de las alas", "El criterio es la intención y el tono, no un solo detalle."),
        ("abc", "{F} ¿Qué tema mantienen en común el mito y T3?", "Los límites que se ponen para proteger", "La riqueza que se hereda de los padres", "La guerra entre dos pueblos vecinos", "En ambos hay una advertencia por el riesgo de subir."),
        ("«El Cenicienta del turno noche se fue antes de que marcaran las doce y dejó un bototo en la escalera.» ¿Qué cuento recrea? Escribe el nombre del personaje femenino original.", "Cenicienta", "La salida antes de medianoche y el calzado olvidado vienen de ese cuento."),
        ("ab", "{F} ¿Qué se necesita para disfrutar T2?", "Conocer el mito para notar lo que se cambió", "Haber contratado alguna vez un seguro", "La gracia nace del contraste con el referente."),
    ],
    ctx=("abc", "Un centro comunitario de ejemplo prepara una función donde la fábula de la liebre y la tortuga se cuenta con dos postulantes a un oficio, sin burlas. ¿Cómo se llama esa forma?", "Recreación", "Parodia", "Cita textual", "Cuenta la historia de nuevo en un contexto actual con tono serio."),
    sc=[("En Lengua y Literatura: ¿qué distingue a la parodia?", "Imita un referente cambiando el tono para divertir o criticar", "Su efecto depende de reconocer lo imitado."),
        ("En Lengua y Literatura: ¿qué es una recreación?", "Una historia conocida contada en otro lugar o época", "Conserva la estructura y cambia el contexto."),
        ("En Lengua y Literatura: ¿qué es la inspiración como forma intertextual?", "Tomar una obra como punto de partida para algo distinto", "No necesita repetir los hechos del original.")],
    op=("Lee la ficha: {F} Escribe tu propia versión breve del mito de Ícaro como recreación o como parodia, indica cuál elegiste y qué cambiaste.",
        "Recreación: «Rubén subió el andamio sin amarrarse aunque la maestra le advirtió». Cambié las alas por un andamio y mantuve la advertencia desoída.",
        ["conserva un elemento reconocible", "nombra la forma elegida", "explica el cambio"], ["tres a cinco líneas y una explicación"], ["que no se reconozca el mito", "llamar parodia a un texto serio"], "Pregunta: «¿Qué conservaste para que se reconozca?»."),
    reinforce="Clasifica una publicidad o chiste que recuerdes según la forma intertextual que usa.",
    extend="Escribe la misma versión en las otras formas y compara su efecto.",
)

F3 = ("Poema (original) «Puerto chico»: «Mi padre no peleó con cíclopes ni oyó cantar sirenas. / Peleó con la marea y con el precio del pescado. / Volvió cada tarde, no en diez años, / con las manos partidas y la misma pregunta: / ¿comieron?» "
      "Dato: en la «Odisea», Odiseo tarda diez años en volver a Ítaca tras la guerra de Troya; en el camino enfrenta al cíclope Polifemo y escucha el canto de las sirenas atado al mástil.")

build(
    O, 3, F3,
    use="Hoy veo paso a paso cómo una relación intertextual enriquece la interpretación de un poema.",
    prior=["Reconozco formas de intertextualidad.", "Sé que un poema se escribe en versos.", "Comparo semejanzas y diferencias."],
    explain=[
        "En un poema, la voz que habla se llama hablante lírico; no hay que confundirla con la persona real que escribió los versos. Aquí el hablante recuerda a su padre.",
        "El método tiene cuatro pasos: identificar las marcas del referente, recordar lo necesario de él, comparar semejanzas y diferencias, y concluir qué agrega esa comparación al sentido del poema.",
        "Este poema nombra a Odiseo sin decir su nombre: cíclopes, sirenas y diez años son las marcas. Al negar esas hazañas, el hablante propone otra forma de heroísmo, la del trabajo diario.",
    ],
    vocab=[("hablante lírico", "voz que habla dentro de un poema"), ("verso", "cada línea de un poema"), ("marca intertextual", "palabra o detalle que remite a un referente"), ("heroísmo", "valor para enfrentar lo difícil por algo que importa")],
    worked=[
        ("Identificar marcas", "Verso de ejemplo: «Ella también mordió la manzana del turno extra».", ["La manzana mordida remite al relato del Génesis sobre el fruto prohibido (el texto no nombra manzana).", "Indica una tentación con consecuencias."], "La marca presenta el turno extra como una tentación que tendrá costo"),
        ("Concluir sentido", "Comparación de ejemplo: un vendedor es llamado «Atlas del carrito». En el mito, Atlas sostiene el cielo.", ["Parecido: ambos cargan mucho.", "Diferencia: el vendedor carga mercadería a diario.", "Concluyo qué agrega."], "Se engrandece el esfuerzo cotidiano de quien carga el carrito"),
    ],
    mistakes=[("Decir que el poema trata sobre Odiseo.", "Las marcas llaman la atención sobre el héroe.", "El referente sirve para hablar del padre, que es el centro."),
              ("Confundir al hablante con quien escribió.", "El poema usa «mi».", "Habla del «hablante», que es una voz creada.")],
    T=[
        ("abc", "{F} ¿De quién habla el hablante lírico?", "De su padre", "De su capitán", "De su hermano", "El poema comienza con «Mi padre»."),
        ("{F} ¿Cuántos años tarda Odiseo en volver? Escribe el número en palabras.", "diez", "El dato dice que tarda diez años en volver a Ítaca."),
        ("ab", "{F} ¿Con qué peleó el padre?", "Con la marea y el precio del pescado", "Con los cíclopes y las sirenas del mar", "El segundo verso lo dice de forma directa."),
        ("abc", "{F} ¿Cuáles son marcas que remiten a la «Odisea»?", "Cíclopes, sirenas y diez años", "Manos, tarde y pregunta", "Precio, pescado y marea", "Son detalles propios del viaje de Odiseo."),
        ("abc", "{F} ¿En qué se diferencia el regreso del padre?", "Vuelve cada tarde y no tras diez años", "Vuelve a Ítaca después de una guerra", "No vuelve nunca a su casa del puerto", "El cuarto verso opone la vuelta diaria a la larga ausencia."),
        ("ab", "{F} ¿En qué se parecen el padre y Odiseo?", "Los dos enfrentan el mar y dificultades", "Los dos tardan diez años en volver a casa", "El mar y la lucha son comunes, aunque de distinta manera."),
        ("abc", "{F} ¿Qué efecto produce empezar negando las hazañas?", "Hace esperar otro tipo de héroe, uno cotidiano", "Muestra que el padre fue un cobarde en el mar", "Indica que el hablante no conoce ningún mito", "La negación prepara la comparación con lo diario."),
        ("abc", "{F} La pregunta «¿comieron?» sugiere que:", "su hazaña es preocuparse por su familia", "olvidó preparar la comida del día", "quiere que otros cocinen para él", "Después del trabajo duro lo primero son los suyos."),
        ("ab", "{F} ¿Es el poema una parodia?", "No: usa el referente en serio para dignificar al padre", "Sí: comparar a un pescador con un héroe es burlarse", "El tono es respetuoso y no busca hacer reír."),
        ("abc", "{F} ¿Cuál conclusión integra la relación intertextual?", "Al compararlo con Odiseo, el poema muestra el heroísmo del trabajo diario", "El poema resume en cinco versos las aventuras completas de Odiseo", "El poema prueba que los pescadores viajan más que los héroes antiguos", "Explica qué agrega el referente al sentido."),
        ("ab", "{F} Sin el referente, ¿qué perdería el poema?", "La idea de que lo diario puede ser tan grande como una epopeya", "La información sobre el precio del pescado y la fuerza de la marea", "El contraste con el héroe es lo que engrandece al padre."),
        ("{F} ¿A qué isla vuelve Odiseo? Escribe el nombre.", "Ítaca", "El dato menciona que vuelve a Ítaca."),
        ("abc", "«Mi abuela no tuvo hilo de Ariadna: encontró sola la salida del consultorio.» En el mito, Ariadna da a Teseo un hilo para salir del laberinto. ¿Qué muestra el verso?", "Que se orientó sin ayuda en un lugar enredado", "Que la abuela tejía en la sala de espera", "Que el consultorio quedaba junto al mar", "Compara el consultorio con un laberinto y niega la ayuda."),
    ],
    ctx=("abc", "Para el aniversario de una agrupación de ejemplo quieres escribir sobre quienes cocinan en la olla común. ¿Qué frase usa un referente para engrandecer lo diario?", "«No cargan el cielo como Atlas, pero sostienen cien platos»", "«Cocinan en una olla grande que hay en la sede»", "«Atlas es un personaje de la mitología de los griegos»", "Relaciona el mito con la labor concreta y la valora."),
    sc=[("En Lengua y Literatura: ¿quién es el hablante lírico?", "La voz que habla dentro del poema", "No se identifica necesariamente con quien lo escribió."),
        ("En Lengua y Literatura: ¿cuáles son los pasos para analizar una relación intertextual?", "Hallar marcas, recordar el referente, comparar y concluir", "La conclusión dice qué agrega al sentido."),
        ("En Lengua y Literatura: ¿qué es una marca intertextual?", "Un detalle del texto que remite a otra obra", "Permite reconocer el referente aunque no se nombre.")],
    op=("Lee el poema y el dato: {F} Escribe una interpretación siguiendo los cuatro pasos: marcas, referente, semejanza y diferencia, conclusión.",
        "Marcas: cíclopes, sirenas, diez años. Referente: Odiseo. Semejanza: ambos luchan con el mar; diferencia: el padre vuelve cada tarde. Conclusión: el poema presenta su trabajo como una hazaña silenciosa.",
        ["identifica dos marcas", "compara semejanza y diferencia", "concluye sobre el sentido"], ["cuatro oraciones"], ["resumir la Odisea", "no volver al padre"], "Pregunta: «¿Qué dice esto sobre el padre?»."),
    reinforce="Escribe un verso que compare una tarea diaria con una hazaña conocida.",
    extend="Agrega dos versos al poema con otra marca de la «Odisea» y explica su efecto.",
)

F4 = ("Texto (original) «La fila»: «La señora Berta decía que su vida era la de Sísifo. Subía la cuesta con el balón de gas, lo gastaba y volvía a bajar. Subía la carpeta de papeles hasta la ventanilla 3, y la ventanilla la mandaba de vuelta abajo. "
      "Hasta que un día, en la fila, una desconocida le dijo: “Traiga la fotocopia por los dos lados”. Berta pensó que a Sísifo nadie le sopló nada». "
      "Dato: en la mitología griega, Sísifo es castigado a empujar una roca cuesta arriba; antes de llegar a la cima la roca cae y debe empezar otra vez, sin fin.")

build(
    O, 4, F4,
    use="Hoy practico la comparación entre un relato y un mito para interpretar el relato.",
    prior=["Uso los cuatro pasos del análisis intertextual.", "Sé qué es un símbolo.", "Conozco trámites que se repiten."],
    explain=[
        "El mito de Sísifo es uno de los referentes más usados para hablar de tareas que se repiten sin terminar. Por eso se habla de una labor de Sísifo cuando el esfuerzo parece inútil.",
        "Un texto no siempre repite el sentido del referente. A veces lo confirma y a veces lo corrige: introduce algo que el mito no tenía, como la ayuda de otra persona.",
        "Cuando analices, fíjate en el punto de giro: el momento en que el relato se aparta del referente. Allí suele estar la idea que quiere destacar.",
    ],
    vocab=[("confirmar un referente", "usarlo conservando su sentido"), ("invertir o corregir un referente", "usarlo para mostrar algo distinto"), ("punto de giro", "momento en que la historia cambia de dirección"), ("ventanilla", "lugar de atención al público en una oficina")],
    worked=[
        ("Hallar el punto de giro", "Caso de ejemplo: un texto cuenta que alguien era «un Narciso» hasta que dejó de mirarse y miró a su hermano. En el mito, Narciso se enamora de su reflejo.", ["Referente: encerrarse en sí mismo.", "Giro: empieza a mirar a otro."], "El texto corrige el mito para mostrar un cambio posible"),
        ("Distinguir confirmar y corregir", "Texto de ejemplo: «Prometió y la liebre se durmió otra vez».", ["La fábula muestra la confianza excesiva.", "El texto repite ese comportamiento."], "El texto confirma el sentido del referente"),
    ],
    mistakes=[("Suponer que el texto nuevo dice lo mismo que el mito.", "El referente es fuerte y arrastra.", "Busca lo que cambia: ahí está la propuesta del texto."),
              ("Usar el mito sin recordar su desenlace.", "Se conoce solo el nombre.", "Repasa los hechos principales antes de comparar.")],
    T=[
        ("abc", "{F} ¿Con quién compara Berta su vida?", "Con Sísifo", "Con Odiseo", "Con Narciso", "El texto comienza con esa comparación."),
        ("{F} ¿A qué número de ventanilla lleva la carpeta? Escribe el número.", "3", "El relato menciona la ventanilla 3."),
        ("ab", "{F} ¿Qué le dice la desconocida?", "Que traiga la fotocopia por los dos lados", "Que vuelva otro día, mucho más temprano", "La frase aparece entre comillas en el relato."),
        ("abc", "{F} Según el mito, ¿qué pasa con la roca?", "Cae antes de llegar a la cima", "Queda fija arriba para siempre", "Se rompe en muchos pedazos", "Por eso la tarea no termina jamás."),
        ("abc", "{F} ¿Qué dos experiencias de Berta se parecen al castigo?", "El balón de gas y la carpeta de papeles", "La fila y la fotocopia de la desconocida", "La cuesta y la conversación del final", "Ambas implican subir, bajar y volver a comenzar."),
        ("ab", "{F} ¿Cuál es el punto de giro?", "El consejo de la desconocida", "La subida con el balón", "Desde allí aparece algo que el mito no contempla."),
        ("abc", "{F} ¿Qué agrega el relato que no está en el mito?", "La ayuda de otra persona", "La roca que vuelve a caer", "El castigo sin final", "Sísifo está solo; Berta recibe un dato."),
        ("abc", "{F} ¿Qué significa «a Sísifo nadie le sopló nada»?", "Que Berta, a diferencia de él, puede salir del círculo", "Que Sísifo nunca quiso escuchar los consejos de nadie", "Que Berta quiere soplar la roca del mito", "«Soplar» es dar un dato: marca la diferencia."),
        ("ab", "{F} El relato respecto del mito:", "lo corrige al mostrar una salida posible", "lo repite sin cambiar en nada su sentido", "La ayuda rompe la idea de repetición sin fin."),
        ("abc", "{F} ¿Qué tema surge de la comparación?", "El apoyo entre personas frente a trámites que se repiten", "El peligro de cargar balones de gas cuesta arriba sin ayuda", "La historia de los castigos en la antigua Grecia", "Une la repetición y la salida que ofrece otra persona."),
        ("ab", "{F} Alguien dice: «El relato critica a Berta por floja». ¿Se sostiene?", "No: la muestra esforzándose una y otra vez", "Sí: compararla con Sísifo es llamarla floja", "El mito alude a un esfuerzo sin fruto, no a pereza."),
        ("abc", "{F} ¿Cómo continuaría un final que confirmara el mito?", "Con la fotocopia lista, le piden un papel nuevo y vuelve a empezar", "Entrega los papeles con la fotocopia, termina el trámite y se va tranquila", "Decide enseñar a otras personas cómo hacer el trámite", "La tarea recomenzaría, como la roca que cae."),
        ("{F} Escribe el nombre del personaje mitológico que empuja la roca.", "Sísifo", "El dato lo identifica como castigado a esa tarea."),
    ],
    ctx=("abc", "En una oficina de ejemplo, un cartel dice «Aquí no somos Sísifo: pregunte en informaciones antes de hacer la fila». ¿Qué quiere comunicar?", "Que preguntar puede evitar repetir el trámite", "Que está prohibido subir cargas por las escaleras", "Que la atención se hace solo en la mitología", "Usa el referente para advertir sobre vueltas inútiles."),
    sc=[("En Lengua y Literatura: ¿qué es un punto de giro?", "El momento en que la historia cambia de dirección", "Al compararlo con el referente se ve la propuesta del texto."),
        ("En Lengua y Literatura: ¿un texto puede contradecir su referente?", "Sí, puede corregirlo para mostrar algo distinto", "Esa diferencia produce un sentido nuevo."),
        ("En Lengua y Literatura: ¿qué representa hoy la imagen de Sísifo?", "Un esfuerzo que se repite sin terminar", "Proviene del castigo de la roca que siempre cae.")],
    op=("Lee el texto y el dato: {F} Explica en un párrafo para qué usa el mito el relato, señalando el punto de giro y lo que cambia.",
        "El relato usa a Sísifo para mostrar el cansancio de las tareas repetidas. El giro llega cuando una desconocida entrega un dato. A diferencia del mito, Berta no está sola: la ayuda puede cortar la repetición.",
        ["explica la semejanza", "identifica el punto de giro", "concluye sobre el cambio"], ["un párrafo de tres o cuatro oraciones"], ["contar solo el mito", "no señalar la diferencia"], "Pregunta: «¿Dónde se separa el relato del mito?»."),
    reinforce="Escribe una situación que sí se parezca a Sísifo y otra que solo al comienzo se parezca.",
    extend="Reescribe el final desde la voz de la desconocida usando otro referente.",
)

F5 = ("Proyecto (ejemplo): un grupo de vecinas pinta un mural en la sede. Boceto descrito: al centro, una mujer que regresa del trabajo con bolsas; sobre sus hombros, un globo terráqueo, como Atlas; a sus pies, una niña sostiene un ovillo de hilo rojo, como el de Ariadna; al fondo, un laberinto formado por pasajes de la población. "
      "Datos: Atlas es el titán condenado a sostener el cielo, y suele representarse cargando un globo; Ariadna entrega a Teseo un hilo para salir del laberinto.")

build(
    O, 5, F5,
    use="Hoy aplico la intertextualidad a una creación comunitaria que une imagen y relato.",
    prior=["Comparo referentes con situaciones actuales.", "Reconozco símbolos.", "He visto murales o afiches en mi entorno."],
    explain=[
        "La intertextualidad no ocurre solo entre libros. Pinturas, murales, afiches, películas y canciones también retoman historias conocidas. En una imagen, las marcas son objetos, posturas o composiciones.",
        "Para leer un mural se describe primero lo que se ve, luego se reconocen los referentes y finalmente se interpreta qué dicen juntos. Dos referentes pueden complementarse: uno habla del peso y otro de la salida.",
        "Para comunicarlo a la comunidad se puede escribir una cartela, que es un texto breve junto a la obra: título, qué referentes usa y qué invita a pensar. Debe entenderse aunque no se conozcan los mitos.",
    ],
    vocab=[("referente visual", "imagen u objeto que remite a una historia conocida"), ("composición", "forma en que se ordenan los elementos de una imagen"), ("cartela", "texto breve que acompaña y presenta una obra"), ("titán", "en la mitología griega, ser divino de una generación anterior a los dioses del Olimpo")],
    worked=[
        ("Leer una imagen", "Afiche de ejemplo: un hombre con casco y una capa roja de superhéroe.", ["Veo el casco de trabajo y la capa.", "Referente: los superhéroes.", "Interpreto la unión."], "Presenta al trabajador como alguien que realiza una labor heroica"),
        ("Escribir una cartela", "Obra de ejemplo: figura de una tortuga hecha con cajas de reparto.", ["Título breve.", "Explico el referente.", "Invito a pensar."], "«Paso a paso». Como la tortuga de la fábula, valora la constancia. ¿Qué avanzas de a poco?"),
    ],
    mistakes=[("Interpretar un elemento aislado sin mirar el conjunto.", "Un detalle llama más la atención.", "Relaciona todos los elementos antes de concluir."),
              ("Escribir una cartela que solo entienden quienes conocen el mito.", "Se da por sabido el referente.", "Explica en una línea cada referente.")],
    T=[
        ("abc", "{F} ¿Qué carga la mujer sobre los hombros?", "Un globo terráqueo", "Un balón de gas", "Un fardo de ropa", "El boceto describe un globo como el de Atlas."),
        ("{F} ¿De qué color es el hilo del ovillo? Escribe el color.", "rojo", "El boceto dice que es un ovillo de hilo rojo."),
        ("ab", "{F} ¿Quién sostiene el ovillo?", "Una niña", "La mujer", "El boceto la ubica a los pies de la mujer."),
        ("abc", "{F} ¿A qué referente alude el globo sobre los hombros?", "Atlas", "Ariadna", "Teseo", "Atlas suele representarse cargando un globo."),
        ("abc", "{F} ¿Qué dice la alusión a Atlas sobre la mujer?", "Que lleva un peso enorme de responsabilidades", "Que estudia geografía en sus ratos libres", "Que viaja constantemente por el mundo", "El referente representa una carga inmensa."),
        ("ab", "{F} ¿Qué simboliza el hilo rojo?", "Una guía para no perderse y encontrar salida", "Una costura pendiente que hay que terminar", "Evoca el hilo que Ariadna entrega a Teseo."),
        ("abc", "{F} ¿Qué representa el laberinto formado por pasajes?", "La complejidad de la vida diaria en el barrio", "Un castigo antiguo que nadie en el barrio recuerda", "El plano oficial de la municipalidad", "Traslada el laberinto del mito a la población."),
        ("abc", "{F} ¿Cómo se complementan los dos referentes?", "Uno muestra el peso y otro la posibilidad de salida", "Los dos muestran, cada uno a su modo, la misma carga", "Uno anula por completo lo que dice el otro", "Juntos amplían el sentido de la imagen."),
        ("ab", "{F} Que sea una niña quien tiene el hilo sugiere que:", "la ayuda también puede venir de otra generación", "la niña carga más peso que la mujer adulta", "El hilo, que es la salida, está en manos de una niña."),
        ("abc", "{F} ¿Qué título resume mejor el mural?", "«El peso y el hilo»", "«Bolsas del mercado»", "«Mapa de los pasajes»", "El título reúne los dos referentes principales."),
        ("ab", "{F} ¿Cuál cartela se entiende sin conocer los mitos?", "«Como Atlas, que sostiene el cielo, ella carga mucho; el hilo recuerda al que ayudó a salir de un laberinto.»", "«Atlas y Ariadna dialogan aquí según su muy conocida tradición mitológica, que no hace falta explicar a nadie.»", "Explica en pocas palabras cada referente."),
        ("abc", "{F} Una vecina propone cambiar el globo por una olla enorme. ¿Qué ocurre con la relación intertextual?", "Se mantiene la idea de carga, pero el referente se reconoce menos", "Se vuelve todavía más claro para el público que se trata de la figura de Atlas", "Se convierte automáticamente en una cita del mito", "El globo es la marca que permite reconocer a Atlas."),
        ("abc", "{F} ¿Qué cierre de cartela invita a participar?", "«¿Quién te ha pasado un hilo cuando estabas perdido?»", "«Esta obra no admite ninguna otra opinión.»", "«Mire la pintura en silencio y siga su camino.»", "Abre la conversación con quienes miran."),
    ],
    ctx=("abc", "Una biblioteca de ejemplo pide un afiche para animar a personas adultas a retomar estudios usando un referente. ¿Cuál es adecuado y respetuoso?", "Una persona que sigue un hilo rojo hasta una puerta abierta", "Una liebre dormida con el rótulo «así eras antes»", "Una persona atrapada en un laberinto sin ninguna salida", "Usa el hilo como guía y no ridiculiza a quien vuelve."),
    sc=[("En Lengua y Literatura: ¿puede haber intertextualidad en una imagen?", "Sí, con objetos, posturas o composiciones que recuerdan otras obras", "Los referentes no son solo palabras."),
        ("En Lengua y Literatura: ¿qué orden ayuda a leer una imagen?", "Describir, reconocer referentes e interpretar el conjunto", "Así la interpretación se apoya en lo visible."),
        ("En Lengua y Literatura: ¿qué es una cartela?", "Un texto breve que presenta una obra a quien la mira", "Orienta sin imponer una única lectura.")],
    op=("Lee el proyecto: {F} Escribe la cartela del mural: título, explicación de los dos referentes, tu interpretación y una pregunta para quien mire.",
        "El peso y el hilo. Como Atlas, que sostiene el cielo, esta mujer carga mucho. La niña tiene un hilo como el que permitió salir de un laberinto. El mural sugiere que el peso se sobrelleva cuando alguien ayuda. ¿Quién te ha pasado un hilo?",
        ["explica ambos referentes", "interpreta el conjunto", "se entiende sin conocer los mitos"], ["cuatro a seis oraciones con título"], ["describir sin interpretar", "dar por sabidos los mitos"], "Pide a alguien que no conozca los mitos que la lea."),
    reinforce="Dibuja o describe un objeto que recuerde un cuento conocido y escribe cuál.",
    extend="Propón un tercer referente para el mural y explica qué sumaría o qué confundiría.",
)

F6 = ("Respuesta de ejemplo de una estudiante sobre el microrrelato (original) «Caperucita en el paradero»: «A las once de la noche, la joven de polerón rojo no habló con el desconocido. Llamó a su abuela y esperó la micro bajo la luz». "
      "Respuesta: «[1] Se parece a Caperucita. [2] Hay un polerón rojo. [3] Ella no habló con el desconocido. [4] Fin.» "
      "Dato: en el cuento tradicional, Caperucita Roja conversa con el lobo en el bosque y le revela que va a casa de su abuela.")

build(
    O, 6, F6,
    use="Hoy reviso mi análisis intertextual y decido qué debo seguir practicando.",
    prior=["Reconozco formas de intertextualidad.", "Comparo semejanzas y diferencias.", "Reviso un texto pensando en las ideas primero."],
    explain=[
        "Un análisis intertextual completo nombra el referente, señala las marcas, compara y, sobre todo, explica qué sentido nuevo aparece. Si se detiene en «se parece», queda a medio camino.",
        "La conclusión responde: ¿para qué sirve la relación?, ¿qué entendemos mejor gracias a ella? Una buena forma de redactarla es: «al cambiar..., el texto muestra que...».",
        "Para autoevaluarte, marca cada paso como logrado, en proceso o pendiente, y elige uno solo para practicar. Avanzar de a un paso es más útil que querer arreglar todo de una sola vez, porque permite notar el progreso.",
    ],
    vocab=[("análisis", "revisión de las partes para entender cómo funcionan juntas"), ("conclusión", "idea final que se desprende de lo comparado"), ("logrado", "paso que ya se cumple con seguridad"), ("fundamentar", "dar razones que sostienen una idea")],
    worked=[
        ("Completar un análisis", "Análisis de ejemplo: «Se parece a la liebre y la tortuga».", ["Agrego marcas: alguien rápido se confía.", "Comparo: aquí la lenta no gana, pero aprende.", "Concluyo."], "Al cambiar el final, el texto muestra que la constancia vale aunque no haya premio"),
        ("Autoevaluar un paso", "Caso de ejemplo: nombro referentes con facilidad, pero no concluyo.", ["Marco «referente»: logrado.", "Marco «conclusión»: pendiente."], "Próximo paso: practicar la conclusión"),
    ],
    mistakes=[("Terminar en «se parece a».", "Reconocer el referente produce satisfacción y se detiene ahí.", "Pregunta qué cambia y qué significa ese cambio."),
              ("Forzar un referente que no tiene marcas en el texto.", "Cualquier historia conocida puede asociarse.", "Exige al menos un detalle del texto que lo apoye.")],
    T=[
        ("abc", "{F} ¿De qué color es el polerón?", "Rojo", "Verde", "Azul", "El microrrelato menciona un polerón rojo."),
        ("{F} ¿A quién llama la joven? Escribe una palabra.", "abuela", "El texto dice que llamó a su abuela."),
        ("ab", "{F} ¿Qué hace la Caperucita tradicional con el lobo?", "Conversa y le cuenta adónde va", "No le dirige ninguna palabra", "El dato sobre el cuento lo explica."),
        ("abc", "{F} ¿Cuáles son marcas del referente?", "El polerón rojo, la abuela y el desconocido", "La hora, la micro y la luz del paradero", "El paradero, la noche y el teléfono", "Recuerdan la capa roja, la abuela y el lobo."),
        ("abc", "{F} ¿Cuál es la diferencia decisiva?", "La joven no entrega información al desconocido", "La joven usa una prenda de color rojo", "La joven tiene una abuela a quien quiere", "Esa conducta es contraria a la del cuento."),
        ("ab", "{F} ¿Qué forma de intertextualidad predomina?", "Recreación en un contexto actual", "Cita textual de frases del cuento", "Cuenta de nuevo la situación en un paradero de hoy."),
        ("abc", "{F} ¿Qué paso le falta a la respuesta de la estudiante?", "Una conclusión sobre lo que significa el cambio", "El nombre de al menos un referente conocido por todos", "La mención de un detalle del texto", "Nombra el parecido y datos, pero no interpreta."),
        ("abc", "{F} ¿Cuál conclusión está mejor fundamentada?", "Al no conversar, esta Caperucita muestra que puede cuidarse y pedir apoyo", "El cuento de Caperucita es muy antiguo y casi todas las personas lo conocen", "La micro pasa tarde y por eso la joven debe esperar bastante rato", "Une el cambio con el sentido y se apoya en el texto."),
        ("ab", "{F} Otra persona dice que el texto alude a «Moby Dick», novela sobre la caza de una ballena. ¿Hay marcas?", "No: ningún detalle remite al mar ni a la ballena", "Sí: cualquier texto puede aludir a cualquier obra", "Una relación necesita detalles que la sostengan."),
        ("abc", "{F} ¿Qué conector sirve para señalar la diferencia con el cuento?", "«A diferencia de»", "«Del mismo modo que»", "«Por ejemplo, cuando»", "Introduce un contraste entre ambas versiones."),
        ("ab", "{F} La estudiante reconoce referentes y marcas, pero no concluye. ¿Cómo se autoevalúa?", "Referente logrado; conclusión pendiente", "Referente pendiente; conclusión lograda", "Corresponde a lo que muestra su respuesta."),
        ("abc", "{F} ¿Qué frase sirve para redactar la conclusión?", "«Al cambiar la conducta de la joven, el texto muestra que...»", "«Y eso es todo lo que se puede decir sobre...»", "«El texto tiene pocas líneas y, además de eso, dice que...»", "Obliga a unir el cambio con un sentido."),
        ("abc", "{F} ¿Qué tema se conserva respecto del cuento tradicional?", "El cuidado frente a un posible peligro", "La competencia por llegar primero", "La búsqueda de un tesoro escondido", "Ambas versiones tratan del riesgo ante un desconocido."),
    ],
    ctx=("abc", "En un taller de ejemplo, un compañero escribe solo «esto es como el Quijote» sobre un relato. ¿Qué le preguntas para ayudarlo?", "¿En qué detalle lo notas y qué cambia respecto del Quijote?", "¿Por qué no elegiste una obra mucho más corta?", "¿Sabes cuántas partes y páginas tiene la novela de Cervantes?", "La pregunta lo lleva a fundamentar y comparar."),
    sc=[("En Lengua y Literatura: ¿qué pasos tiene un análisis intertextual completo?", "Referente, marcas, comparación y sentido que aparece", "Sin el último paso solo se reconoce el parecido."),
        ("En Lengua y Literatura: ¿cómo saber si una relación es forzada?", "Si ningún detalle del texto la sostiene", "Las marcas son la prueba de la relación."),
        ("En Lengua y Literatura: ¿cómo elegir qué practicar?", "Tomando un solo paso pendiente", "Un foco preciso permite notar el avance.")],
    op=("Lee la ficha: {F} Mejora la respuesta de la estudiante con marcas, comparación y conclusión. Luego marca tus propios pasos como logrado, en proceso o pendiente.",
        "El polerón rojo, la abuela y el desconocido recuerdan a Caperucita. A diferencia de ella, la joven no conversa y llama a su abuela. Así el texto muestra que cuidarse incluye avisar a alguien. Mi paso pendiente: conclusiones más precisas.",
        ["señala marcas", "compara con el dato", "concluye y se autoevalúa"], ["cuatro oraciones y una lista breve"], ["detenerse en el parecido", "marcar todo como logrado sin revisar"], "Pregunta: «¿Qué se entiende mejor gracias a la relación?»."),
    reinforce="Repite el análisis con otra marca del texto y escribe una sola oración de sentido.",
    extend="Escribe un microrrelato que dialogue con una fábula y pide a otra persona que reconozca las marcas.",
)

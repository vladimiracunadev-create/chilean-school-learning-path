"""Lengua y Literatura EPJA Media Nivel 2, módulo 2: OAD-05, seleccionar una interpretación y defenderla oralmente. Textos originales."""
from __future__ import annotations

from epja_leli_nm2_b_common import build

O = "EPJA-LELI-NM2-OAD-05"

# ============================================================ clase 1
F = ("Microcuento (original), «El mural»: «Cada noche alguien pintaba un pájaro en el muro gris del paradero. Cada mañana la cuadrilla lo cubría con pintura. "
     "Al mes, el muro tenía tantas capas que los pájaros parecían asomarse desde adentro. Don Evaristo, que barría esa esquina, empezó a llegar más temprano para mirarlos.»")
build(
    O, 1, F,
    use="Hoy distingo lo que un texto dice de lo que yo interpreto, y apoyo mi idea en algo del texto.",
    prior=["He opinado sobre un mural, una canción o una película.", "Sé contar de qué trata un relato breve.", "He escuchado que dos personas entienden distinto una misma historia."],
    explain=[
        "Ya interpretas a diario: ves un rayado en un muro o escuchas una canción y dices qué te parece que quiere decir. Interpretar un texto literario es proponer un sentido para él.",
        "Conviene separar dos cosas. Lo literal es lo que el texto dice de manera directa: quién hace qué, dónde y cuándo. La interpretación es lo que tú sostienes que eso significa. La primera se comprueba señalando una frase; la segunda se defiende con razones.",
        "Un mismo texto admite varias interpretaciones, pero no cualquiera. Una interpretación sirve cuando se apoya en evidencias, es decir, en palabras o hechos que están en el texto, y no choca con ellos.",
    ],
    vocab=[("interpretación", "sentido que una persona propone para un texto y puede defender"), ("lo literal", "lo que el texto dice de forma directa"), ("evidencia textual", "palabra, frase o hecho del texto que apoya una idea")],
    worked=[
        ("Separar lo literal de lo interpretado", "Frase (inventada): «La abuela dejó la luz del pasillo encendida toda la noche».", ["Lo literal: una abuela dejó encendida una luz.", "Una interpretación: esperaba a alguien que aún no volvía."], "Lo literal se ve en la frase; la espera es una interpretación"),
        ("Apoyar una idea", "Frase (inventada): «Guardó la carta sin abrirla y la puso bajo el florero».", ["Propongo: la persona teme lo que dice la carta.", "Busco evidencia: la guarda sin abrirla y la deja bajo un objeto."], "Idea apoyada en dos acciones del texto"),
    ],
    mistakes=[("Decir que toda interpretación vale igual.", "Se confunde tener libertad para opinar con no necesitar razones.", "Pregunta qué frase del texto sostiene la idea."),
              ("Repetir la historia creyendo que eso es interpretar.", "Contar los hechos no propone ningún sentido.", "Completa: «Esto significa que..., porque el texto dice...».")],
    T=[
        ("{F} ¿Qué animal aparece pintado cada noche en el muro?", "Un pájaro", "El texto dice que alguien pintaba un pájaro."),
        ("abc", "{F} ¿Quién barría la esquina?", "Don Evaristo", "El pintor", "La cuadrilla", "El relato nombra a don Evaristo como quien barría."),
        ("abc", "{F} ¿Qué hacía la cuadrilla cada mañana?", "Cubría el pájaro con pintura", "Pintaba un pájaro nuevo", "Barría la esquina del paradero", "El texto afirma que la cuadrilla cubría el dibujo."),
        ("abc", "{F} ¿Cuál de estas frases es una interpretación y no un dato literal?", "Mirar los pájaros cambió algo en el ánimo de Evaristo", "El muro del paradero era de color gris antes de ser pintado", "Evaristo empezó a llegar más temprano para mirar los pájaros", "El texto no habla de su ánimo: eso lo propone quien lee."),
        ("ab", "{F} ¿Qué evidencia apoya que los dibujos le importan a Evaristo?", "Que empezó a llegar más temprano para mirarlos", "Que el muro del paradero era de color gris", "Llegar antes es una acción suya que muestra interés."),
        ("abc", "{F} ¿Qué interpretación choca con el texto?", "Después de la primera mañana nadie volvió a pintar", "Lo que se tapa puede seguir presente de otro modo", "La insistencia del pintor logra llamar la atención", "El relato dice que cada noche se pintaba de nuevo."),
        ("{F} Completa con una sola palabra del texto: los pájaros parecían asomarse desde ___.", "adentro", "La frase sobre las capas usa la palabra adentro."),
        ("abc", "{F} Una persona sostiene: «El cuento muestra que algo insistente termina por notarse». ¿Qué cita la apoya mejor?", "«empezó a llegar más temprano para mirarlos»", "«el muro gris del paradero» y «la cuadrilla lo cubría»", "«que barría esa esquina»", "La cita muestra que la insistencia logró atraer la mirada."),
        ("ab", "{F} Si alguien dice «el cuento trata de la limpieza de las calles», ¿qué le falta a esa idea?", "Explicar el papel de los pájaros y la reacción de Evaristo", "Mencionar de qué marca era la pintura que usaban cada mañana", "Una interpretación debe dar cuenta de lo central del relato."),
        ("abc", "{F} ¿Por qué dos lectores pueden entender distinto los pájaros?", "Porque el texto no explica qué significan y deja espacio al lector", "Porque el texto tiene errores que impiden saber lo que ocurre", "Porque uno de los dos necesariamente leyó mal la historia", "El silencio del texto sobre el sentido permite varias lecturas."),
        ("{F} ¿El texto dice quién pintaba los pájaros? Responde sí o no.", "no", "Solo habla de «alguien», sin nombrar a la persona."),
        ("abc", "{F} ¿Cuál interpretación se apoya en dos evidencias a la vez?", "La belleza resiste: se repinta cada noche y se asoma tras las capas", "La cuadrilla es mala: todas las cuadrillas del mundo actúan así", "Evaristo es el pintor: porque barrer y pintar son oficios parecidos", "Usa la repetición nocturna y la imagen de las capas."),
        ("abc", "{F} ¿Qué título resume la interpretación «mirar con atención cambia lo cotidiano»?", "La esquina que Evaristo aprendió a ver", "Cómo pintar un muro en un solo mes", "Horario de trabajo de la cuadrilla", "El título pone al centro la nueva mirada del barrendero."),
    ],
    ctx=("abc", "En la sede vecinal se comenta un mural con una mano que sostiene una semilla. Ana dice: «Habla de cuidar lo que empieza». ¿Qué debería agregar para defenderlo?", "Qué se ve en el mural que la lleva a esa idea", "Que a ella le gusta mucho el color usado", "Que nadie puede opinar distinto sobre el arte", "Defender una lectura exige señalar lo observado que la sostiene."),
    sc=[("En Lengua y Literatura: ¿cómo se llama el sentido que propones para un texto?", "interpretación", "Interpretar es proponer un sentido y poder defenderlo."),
        ("ab", "En un relato, ¿cómo se comprueba un dato literal?", "Señalando la frase donde el texto lo dice", "Preguntando a otros si les gustó el texto", "Lo literal está escrito y puede señalarse directamente."),
        ("abc", "¿Qué hace válida una interpretación?", "Se apoya en el texto y no lo contradice", "La repite mucha gente en el grupo de lectura", "Se dice con voz firme y segura", "La validez depende de las evidencias, no de la mayoría.")],
    op=("{F} Di en voz alta, en tres frases, qué crees que significan los pájaros y por qué.", "Creo que los pájaros muestran que la belleza insiste. Cada noche vuelven a aparecer. Hasta Evaristo termina llegando antes para verlos.",
        ["Propone un sentido claro", "Cita al menos una evidencia", "No contradice el relato"], "Notas de las tres frases dichas", "Solo recontar los hechos", "Si repetiste la historia, agrega «esto significa que...»."),
    reinforce="Anota dos datos literales del microcuento y una idea que tú propongas; marca cuál es cuál.",
    extend="Propón una segunda interpretación centrada en Evaristo y compárala con la primera.",
)

# ============================================================ clase 2
F = ("Poema breve (original), «Taller»: «Mi padre dejó el taller cerrado: / las sierras duermen bocabajo, / el banco guarda, como un secreto, / la viruta del último trabajo. / Yo abro la ventana y no me atrevo a barrer.»")
build(
    O, 2, F,
    use="Hoy reconozco recursos literarios y explico qué efecto producen en quien lee.",
    prior=["Distingo un dato literal de una interpretación.", "Sé apoyar una idea en una frase del texto.", "En la conversación diaria uso expresiones como «se me partió el alma»."],
    explain=[
        "Un recurso literario es una manera especial de usar el lenguaje para sugerir más de lo que se dice. Tú ya los usas cuando afirmas que el tiempo vuela.",
        "Tres recursos muy frecuentes: la personificación da acciones humanas a cosas o animales; la comparación une dos elementos con la palabra «como» u otra parecida; la metáfora nombra una cosa con otra, sin ese nexo. El hablante lírico es la voz que habla en el poema, y no siempre es el autor.",
        "El efecto estético es lo que la forma del texto provoca en quien lee: calma, inquietud, ternura, extrañeza. Para explicarlo, nombra el recurso, copia la parte donde está y di qué te hace sentir o pensar.",
    ],
    vocab=[("personificación", "atribuir acciones o rasgos humanos a algo que no es persona"), ("comparación", "relación entre dos elementos mediante «como» u otro nexo"), ("metáfora", "nombrar una cosa con otra por un parecido, sin nexo comparativo"), ("efecto estético", "impresión que la forma del texto provoca en quien lee")],
    worked=[
        ("Reconocer una personificación", "Verso (inventado): «La tetera se queja en la cocina».", ["Una tetera no puede quejarse: es una acción humana.", "El efecto es que la casa parece viva y cansada."], "Personificación"),
        ("Distinguir comparación de metáfora", "Versos (inventados): «Tus manos son pan» y «Tus manos como pan».", ["El segundo usa «como»: es comparación.", "El primero dice que las manos son pan, sin nexo: es metáfora."], "«Son pan»: metáfora; «como pan»: comparación"),
    ],
    mistakes=[("Nombrar el recurso y no decir su efecto.", "Se cree que basta con la etiqueta.", "Agrega «esto me hace sentir o pensar que...»."),
              ("Confundir al hablante lírico con el autor.", "El poema puede crear una voz que no vivió lo mismo que quien lo escribe.", "Di «el hablante», salvo que tengas datos seguros del autor.")],
    T=[
        ("{F} ¿Qué herramientas «duermen bocabajo» en el poema?", "Las sierras", "El segundo verso dice que las sierras duermen."),
        ("abc", "{F} ¿Qué recurso hay en «las sierras duermen»?", "Personificación", "Comparación", "Enumeración", "Dormir es una acción de seres vivos aplicada a herramientas."),
        ("{F} ¿Qué palabra del tercer verso muestra que hay una comparación?", "como", "La expresión «como un secreto» une mediante ese nexo."),
        ("abc", "{F} ¿Con qué se compara el modo en que el banco guarda la viruta?", "Con un secreto", "Con una ventana", "Con una sierra", "El verso dice que el banco guarda como un secreto."),
        ("ab", "{F} ¿Quién habla en el poema?", "Una voz que se presenta como hija o hijo de quien tenía el taller", "El padre, que explica cómo se construye un banco de madera para vender", "El primer verso dice «mi padre», así habla alguien de su familia."),
        ("abc", "{F} ¿Qué efecto produce que las sierras estén dormidas?", "Una quietud: el trabajo se detuvo y todo parece en espera", "Alegría ruidosa de un taller lleno de encargos urgentes", "Miedo a que las herramientas ataquen a quien entre", "La imagen del sueño transmite detención y silencio."),
        ("abc", "{F} ¿Qué sugiere «no me atrevo a barrer»?", "Que quitar la viruta sería borrar una huella del padre", "Que el hablante no ha aprendido a usar una escoba", "Que el piso del taller ya está del todo limpio", "La viruta es lo último que dejó el padre trabajando."),
        ("ab", "{F} ¿El poema afirma de forma literal que el padre murió?", "No: solo dice que dejó el taller cerrado; la ausencia se interpreta", "Sí: el primer verso lo dice exactamente con esas mismas palabras", "La muerte es una lectura posible, pero no está escrita."),
        ("abc", "{F} Otra lectura posible, sin contradecir el poema, es que el padre", "se jubiló o enfermó y ya no puede trabajar", "está trabajando en el taller mientras lo miran", "nunca usó las herramientas que había allí", "El texto dice que cerró el taller y dejó viruta de un trabajo."),
        ("abc", "{F} Para defender que el poema habla de la ausencia, ¿qué par de evidencias sirve más?", "El taller cerrado y la viruta del último trabajo", "La ventana abierta y el material del banco de carpintero", "El número de versos y el título tan corto", "Ambas muestran algo que se detuvo y quedó atrás."),
        ("«Su risa es una campana». ¿Qué recurso es? Escribe el nombre.", "metáfora", "Identifica la risa con una campana sin usar nexo."),
        ("abc", "{F} ¿Qué cambia si el verso fuera «las sierras están guardadas»?", "Se pierde la sensación de que las cosas descansan y esperan", "El poema pasa a hablar de otra familia completamente distinta", "No cambia nada, porque ambas frases producen igual efecto", "La selección de palabras modifica el efecto en quien lee."),
        ("abc", "{F} ¿Cuál explicación une recurso, cita y efecto?", "La personificación de «las sierras duermen» da al taller un aire de duelo callado", "El poema es bonito y triste, y por eso me gustó mucho desde el primer momento", "Hay una personificación en alguna parte de los primeros versos del poema leído", "Reúne el nombre del recurso, la cita y la impresión causada."),
    ],
    ctx=("abc", "Una compañera de turno escribe en una tarjeta: «La bodega bosteza cuando cerramos». ¿Qué logra con esa frase?", "Presenta la bodega como alguien cansado al fin del día", "Informa el horario exacto en que cierra la bodega", "Pide que se arregle una puerta que hace ruido", "El bostezo humano transmite cansancio al lugar."),
    sc=[("En Lengua y Literatura: ¿qué recurso usa «como» para unir dos cosas?", "la comparación", "El nexo explícito es la marca de la comparación."),
        ("ab", "¿Qué es el efecto estético de un poema?", "La impresión que su forma produce al leerlo", "La cantidad de versos que tiene en total", "Se refiere a lo que el texto provoca en quien lee."),
        ("abc", "¿Qué es el hablante lírico?", "La voz que habla en el poema", "La persona que imprime el libro", "El lector que recita en voz alta", "El hablante es una voz creada dentro del poema.")],
    op=("{F} Elige un verso, nombra su recurso y di en voz alta qué efecto te produce.", "Elijo «las sierras duermen». Es personificación. Me da la impresión de un lugar que quedó en silencio, esperando.",
        ["Cita el verso", "Nombra bien el recurso", "Explica un efecto"], "Verso, recurso y efecto anotados", "Decir solo «me gusta»", "Completa con «me hace sentir... porque...»."),
    reinforce="Escribe una comparación y una metáfora sobre un lugar de trabajo y márcalas.",
    extend="Cambia dos palabras del poema y explica cómo varía el efecto.",
)

# ============================================================ clase 3
F = ("Cuento breve (original), «La llave»: «Cuando Nora arrendó la pieza, la dueña le entregó dos llaves y una advertencia: la segunda no abre nada, pero no la pierda. "
     "Nora la colgó de su cuello. Pasó un año de turnos y micros. El día de mudarse devolvió la primera. La segunda, dijo, se le había extraviado. La llevaba puesta.»")
build(
    O, 3, F,
    use="Hoy veo paso a paso cómo se arma una fundamentación con tesis, razones, premisa y evidencia.",
    prior=["Reconozco recursos y su efecto.", "Distingo lo literal de lo interpretado.", "He tenido que explicar por qué pienso algo."],
    explain=[
        "Fundamentar es explicar por qué tu interpretación se sostiene. No basta decir «yo lo veo así»: quien escucha necesita seguir tu camino.",
        "Una fundamentación tiene piezas. La tesis es la interpretación que defiendes. La evidencia es lo que tomas del texto. La razón une la evidencia con la tesis usando «porque». La premisa es una idea general que das por aceptada y hace posible ese paso, por ejemplo: «se conserva lo que tiene valor para uno».",
        "Paso a paso: primero elige una interpretación; luego busca la evidencia; después explícala; por último, pregunta qué idea general estás suponiendo y si otra persona la aceptaría.",
    ],
    vocab=[("tesis", "idea o interpretación que se quiere defender"), ("razón", "explicación que une una evidencia con la tesis"), ("premisa", "idea general que se da por aceptada y permite sacar la conclusión")],
    worked=[
        ("Armar tesis y evidencia", "Frase (inventada): «Todas las tardes ponía dos tazas, aunque vivía solo».", ["Tesis: el hombre aún espera o recuerda a alguien.", "Evidencia: pone dos tazas viviendo solo."], "Tesis apoyada en un hecho que se repite"),
        ("Descubrir la premisa", "Razonamiento: «Echa de menos a alguien, porque pone dos tazas».", ["Pregunto qué se da por supuesto.", "Se supone que repetir un gesto para otro muestra que ese otro importa."], "Premisa: los gestos repetidos para alguien muestran que importa"),
    ],
    mistakes=[("Poner la evidencia sin explicarla.", "Se cree que la cita habla sola.", "Después de citar, di «esto muestra que..., porque...»."),
              ("Usar la tesis como razón de sí misma.", "Decir «es importante porque es relevante» no avanza.", "Busca un hecho del texto distinto de la tesis.")],
    T=[
        ("{F} ¿Cuántas llaves recibió Nora? Escribe el número.", "2", "La dueña le entregó dos llaves al arrendar."),
        ("abc", "{F} ¿Qué advirtió la dueña sobre la segunda llave?", "Que no abre nada, pero no debe perderla", "Que abre la puerta principal por la noche", "Que debe entregarla a otra arrendataria", "La advertencia está escrita al comienzo del cuento."),
        ("{F} Al mudarse, ¿dónde estaba en realidad la segunda llave?", "colgada de su cuello", "El final dice que la llevaba puesta."),
        ("abc", "{F} ¿Cuál es una tesis sobre el cuento?", "Nora se queda con la llave porque se volvió parte de su historia", "Nora arrendó una pieza y la dueña le entregó dos llaves al llegar", "El cuento está contado en muy pocas oraciones seguidas", "Una tesis propone un sentido que se puede discutir."),
        ("abc", "{F} ¿Qué evidencia apoya mejor la idea de que Nora valora la segunda llave?", "Dijo que la había perdido para poder conservarla", "La dueña entregó las llaves al arrendar la pieza", "Pasó un año entre turnos de trabajo y micros", "Mentir para guardarla muestra cuánto le importaba."),
        ("abc", "{F} ¿Qué razón conecta la mentira con la idea de que la llave le importa?", "Nadie suele inventar una excusa para guardar algo que le da igual", "Las llaves antiguas suelen ser de un metal muy resistente al paso del tiempo", "Quien arrienda una pieza debe pagar cada fin de mes", "La razón explica por qué la evidencia pesa."),
        ("ab", "{F} «Nora miente para conservar la llave, así que la valora». ¿Cuál es la premisa supuesta?", "Quien se esfuerza por conservar algo lo valora", "Las llaves que no abren nada cuestan muy caro", "La idea general permite pasar del hecho a la conclusión."),
        ("abc", "{F} ¿Qué otra tesis admite el texto?", "Nora quiso guardar algo propio de ese año", "Nora vendió la llave a la dueña al irse", "La segunda llave abrió una caja con dinero", "Las otras dos inventan hechos que el cuento no cuenta."),
        ("abc", "{F} ¿Qué efecto produce que el final sea tan breve: «La llevaba puesta»?", "Sorprende y obliga a repensar lo que Nora acaba de decir", "Aclara con mucho detalle todos los motivos que tenía Nora", "Resume las reglas que regían el arriendo de la pieza", "La frase corta revela la mentira sin explicarla."),
        ("abc", "{F} «El cuento habla del valor de las cosas pequeñas porque trata de cosas pequeñas que valen». ¿Qué falla?", "La razón repite la tesis y no aporta evidencia del texto", "La tesis es demasiado larga para decirla de viva voz", "La premisa usa una palabra que aparece en el título", "Es un razonamiento circular que no demuestra nada."),
        ("{F} Completa con una palabra: la idea general que se da por aceptada en un razonamiento se llama ___.", "premisa", "Es la pieza que permite pasar del dato a la tesis."),
        ("abc", "{F} Alguien objeta: «Quizá solo olvidó que la llevaba». ¿Qué responde mejor?", "El cuento la colgó de su cuello; es difícil no notarla ahí", "No acepto objeciones, porque mi lectura es la correcta", "La dueña seguramente tenía muchas otras llaves iguales", "Responde con un dato del texto, sin atacar a quien objeta."),
        ("abc", "{F} ¿Cuál es el orden más claro para defender una lectura oral?", "Tesis, evidencia, razón y cierre", "Cierre, razón, saludo y silencio", "Evidencia suelta, resumen y adiós", "Primero se sabe qué se defiende y luego por qué."),
    ],
    ctx=("abc", "En una reunión de apoderados, alguien dice: «El cuento que leyó mi hija trata de la confianza». ¿Qué pregunta le ayuda a fundamentar?", "¿Qué hecho del cuento te hace pensar en la confianza?", "¿Cuánto costó el libro donde venía ese cuento?", "¿No crees que opinar de cuentos es perder tiempo?", "La pregunta pide la evidencia que sostiene la tesis."),
    sc=[("En una fundamentación, ¿cómo se llama la idea que se defiende?", "tesis", "La tesis es aquello que las razones intentan sostener."),
        ("ab", "¿Qué palabra suele introducir una razón?", "porque", "pero", "El conector causal presenta el motivo de la idea."),
        ("abc", "¿Qué aporta la evidencia a quienes escuchan?", "Un punto del texto que se puede revisar", "Un adorno para que la voz suene elegante", "Una orden para que estén de acuerdo", "La evidencia es verificable por quienes escuchan.")],
    op=("{F} Elige una tesis sobre Nora y defiéndela en voz alta con evidencia, razón y premisa.", "Nora quiso guardar ese año. Miente para quedarse la llave. Nadie suele inventar una excusa por algo que no le importa.",
        ["Tesis clara", "Evidencia del cuento", "Premisa reconocible"], "Esquema de tres líneas", "Contar todo el cuento antes de opinar", "Empieza por la tesis y usa solo el hecho que sirve."),
    reinforce="Escribe una tesis sobre el hombre de las dos tazas y subraya tu evidencia.",
    extend="Busca una premisa que alguien podría rechazar y explica por qué.",
)

# ============================================================ clase 4
F = ("Relato (original), «El ascensor»: «El ascensor del edificio de la señora Berta se detenía siempre en el cuarto piso, donde ya no vivía nadie. El técnico lo revisó tres veces. "
     "Berta, que subía al sexto con sus bolsas, dejó de reclamar. Ahora, cuando las puertas se abren en el cuarto, dice buenas tardes y espera a que se cierren.»")
build(
    O, 4, F,
    use="Hoy practico con apoyo: elijo entre interpretaciones y escojo las palabras para defender la mía con respeto.",
    prior=["Armo tesis, evidencia y razón.", "Sé qué es una premisa.", "He tenido que estar en desacuerdo sin pelear."],
    explain=[
        "Para elegir entre varias interpretaciones, compara cuál explica más detalles del texto y cuál necesita inventar menos. Ese criterio te ayuda a decidir sin quedarte con la primera idea que se te ocurre.",
        "La selección léxica es elegir las palabras. «Demuestra» promete certeza total; «sugiere» o «permite pensar» muestran una lectura posible. En literatura suele convenir esta segunda forma, porque el texto deja espacios abiertos.",
        "Los conectores muestran la relación entre las ideas: «porque» da una causa, «además» suma, «sin embargo» opone y «por lo tanto» concluye. Al hablar, ayudan a que el grupo te siga.",
    ],
    vocab=[("selección léxica", "elección de las palabras según lo que se quiere decir"), ("conector", "palabra que une ideas y muestra su relación"), ("modalizar", "indicar cuánta seguridad se tiene, con palabras como quizá o sugiere")],
    worked=[
        ("Comparar dos lecturas", "Texto (inventado): «Regaba cada día una planta seca». Lecturas: a) conserva la esperanza; b) trabaja en un vivero.", ["La a) explica el gesto repetido ante una planta seca.", "La b) agrega un empleo que el texto no menciona."], "Conviene a): explica más e inventa menos"),
        ("Elegir un verbo", "Oración: «El final ___ que ella aún espera».", ["«Demuestra» sería demasiado seguro.", "«Sugiere» reconoce que es una lectura."], "El final sugiere que ella aún espera"),
    ],
    mistakes=[("Hablar con «obviamente» y «cualquiera lo sabe».", "Se confunde firmeza con fuerza de las palabras.", "Usa «me parece» o «el texto sugiere» y muestra la evidencia."),
              ("Usar «sin embargo» para sumar una idea.", "Se desconoce que ese conector opone.", "Para sumar usa «además».")],
    T=[
        ("{F} ¿En qué piso se detiene siempre el ascensor? Escribe el número.", "4", "El relato dice que se detiene en el cuarto piso."),
        ("abc", "{F} ¿Cuántas veces lo revisó el técnico?", "Tres veces", "Una vez", "Seis veces", "La segunda oración indica tres revisiones."),
        ("{F} ¿Qué dice Berta cuando las puertas se abren en el cuarto piso?", "buenas tardes", "El final cuenta cuál es su saludo."),
        ("abc", "{F} ¿Qué interpretación explica el saludo de Berta?", "Trata la parada como una presencia y convive con ella", "Cree que el técnico está escondido en ese piso para revisarlo", "Quiere mudarse pronto a vivir al cuarto piso", "Saludar supone dirigirse a alguien, aunque no se vea."),
        ("abc", "{F} ¿Cuál lectura necesita inventar más cosas?", "Berta heredó el cuarto piso y planea venderlo", "Berta aceptó aquello que no se pudo arreglar", "Berta recuerda a quien vivió antes en ese piso", "El texto no habla de herencias ni de ventas."),
        ("ab", "{F} ¿Qué frase modaliza con prudencia?", "El saludo sugiere que alguien importante vivió allí", "El saludo demuestra sin ninguna duda que hay un fantasma", "El verbo sugerir presenta una lectura sin imponerla."),
        ("Completa con «porque» o «sin embargo»: «El técnico revisó tres veces el ascensor; ___, la falla siguió igual».", "sin embargo", "Opone el esfuerzo del técnico con un resultado contrario a lo esperado."),
        ("abc", "{F} ¿Qué conector sirve para sumar una segunda evidencia?", "además", "en cambio", "aunque", "Además agrega información en la misma dirección."),
        ("abc", "{F} Si alguien dijera que el ascensor «extraña» al antiguo vecino, ¿qué recurso usaría?", "La personificación", "La comparación", "La rima", "Extrañar es un sentimiento humano atribuido a una máquina."),
        ("abc", "{F} ¿Qué efecto produce que algo extraño se cuente con total calma?", "Hace que lo raro parezca parte de la vida diaria e inquieta un poco", "Convierte el relato en un manual para mantener ascensores de edificios", "Elimina cualquier duda sobre la causa técnica que tiene la falla", "El tono sereno vuelve más llamativo el hecho extraño."),
        ("abc", "{F} Un compañero dice: «Es solo una falla». ¿Qué respuesta discute la idea con respeto?", "Puede ser una falla; aun así, el cuento destaca cómo Berta la recibe", "Estás equivocado y se nota que no leíste nada de lo que dice el cuento", "Sí, tienes toda la razón, así que no queda nada más que pensar", "Reconoce su punto y agrega algo del texto."),
        ("abc", "{F} ¿Qué oración tiene tesis y causa bien unidas?", "Berta acepta el misterio, porque deja de reclamar y saluda", "Berta acepta el misterio, sin embargo deja de reclamar y saluda", "Berta acepta el misterio, por lo tanto antes había reclamado", "«Porque» introduce los hechos que apoyan la tesis."),
        ("abc", "{F} El relato se puede conectar con historias de casas donde «algo sigue ahí». ¿Cómo se llama esa conexión?", "Relación intertextual", "Rima consonante", "Resumen literal", "La intertextualidad conecta un texto con otros referentes."),
    ],
    ctx=("abc", "En la pausa, un colega dice que la canción de la radio «obviamente» habla de plata. Tú la entiendes como una despedida. ¿Qué conviene decir?", "Entiendo tu idea; a mí el estribillo me sugiere una despedida", "Obviamente no entendiste nada de la canción que sonó recién", "Mejor no hablemos nunca más de canciones durante la pausa", "Presenta tu lectura con prudencia y señala dónde se apoya."),
    sc=[("¿Qué conector de la clase se usa para presentar una conclusión?", "por lo tanto", "Indica que lo que sigue se desprende de lo anterior."),
        ("ab", "Entre estos dos verbos, ¿cuál expresa menos certeza?", "sugiere", "demuestra", "Sugerir deja abierta la posibilidad de otras lecturas."),
        ("abc", "Al comparar interpretaciones, ¿cuál conviene elegir?", "La que explica más detalles e inventa menos", "La que se pronuncia con la voz más fuerte", "La que usa las palabras más difíciles", "El criterio es la relación con el texto.")],
    op=("{F} Elige: a) Berta recuerda a alguien; b) Berta aprendió a no pelear con lo que no cambia. Defiende una en voz alta usando dos conectores.", "Elijo b) porque deja de reclamar. Además, saluda y espera con calma a que se cierren las puertas.",
        ["Elige una opción", "Usa dos conectores bien", "Usa verbos prudentes"], "Respuesta anotada con conectores marcados", "Defender las dos sin decidir", "Escoge una y di después qué reconoces de la otra."),
    reinforce="Escribe tres oraciones sobre Berta: una con «porque», otra con «además» y otra con «sin embargo».",
    extend="Reescribe tu defensa para una persona que no leyó el relato.",
)

# ============================================================ clase 5
F = ("Letra (original) para una despedida de trabajo: «Se va la Rosa del casino, / se lleva el cucharón y el nombre bordado; / mañana habrá sopa a la misma hora / y no sabrá a lo mismo en ningún plato.» "
     "Interpretaciones propuestas: I) habla de la receta de la sopa; II) habla de que cada persona da un sabor propio a lo cotidiano.")
build(
    O, 5, F,
    use="Hoy aplico lo aprendido: elijo una interpretación y preparo su defensa oral para un grupo de trabajo, hogar o comunidad.",
    prior=["Elijo palabras y conectores.", "Armo una fundamentación.", "He escuchado palabras en una despedida o reunión."],
    explain=[
        "Una defensa oral se escucha una sola vez, por eso debe ser clara y breve. Sirve una estructura de cuatro pasos: anuncio la interpretación, doy una evidencia, la explico y cierro.",
        "El diálogo argumentativo tiene principios. Cooperación: aportar al propósito común y dar espacio a las demás personas. Cantidad: decir lo suficiente, sin alargarse. Relevancia: mantenerse en el tema. Modo: hablar con claridad y orden. Veracidad: no afirmar lo que no se puede sostener.",
        "También puedes relacionar el texto con otro referente, como una canción popular, un refrán o una historia conocida. Esa relación intertextual debe aclarar algo, no solo adornar.",
    ],
    vocab=[("diálogo argumentativo", "conversación en que se defienden y revisan posturas con razones"), ("relación intertextual", "conexión de un texto con otra obra o referente cultural"), ("postura", "posición que alguien toma sobre un asunto")],
    worked=[
        ("Preparar la apertura", "Texto (inventado): «El reloj de la fábrica siguió dando la hora cuando ya no había fábrica».", ["Anuncio: creo que habla de lo que persiste después de un cierre.", "Evidencia: el reloj sigue marcando la hora."], "Apertura con interpretación y evidencia"),
        ("Relacionar con otro referente", "Referente: Penélope, que en la Odisea teje de día y desteje de noche mientras espera a Ulises.", ["Reconozco lo común con un texto sobre alguien que repite un gesto mientras espera.", "Digo qué aclara: el gesto repetido puede ser una forma de resistir."], "Relación que ilumina la lectura"),
    ],
    mistakes=[("Leer en voz alta una hoja completa sin mirar a nadie.", "Se confunde exponer con recitar.", "Lleva pocas palabras clave y habla a las personas."),
              ("Nombrar otra obra sin decir qué tiene en común.", "La referencia queda como adorno.", "Completa: «se parecen en que...».")],
    T=[
        ("{F} ¿Cómo se llama la persona que se va?", "Rosa", "El primer verso la nombra como la Rosa del casino."),
        ("{F} ¿Qué utensilio se lleva?", "el cucharón", "El segundo verso menciona ese objeto."),
        ("abc", "{F} ¿Qué habrá mañana a la misma hora?", "Sopa", "Reunión", "Música", "El tercer verso anuncia que habrá sopa."),
        ("abc", "{F} ¿Qué interpretación explica mejor el verso «no sabrá a lo mismo» junto al resto de la letra?", "La II: falta la persona que daba su sello al servicio", "La I: la receta cambió porque subieron los precios", "Ninguna: el verso solo informa la hora del almuerzo", "La sopa sigue, pero sin Rosa se percibe distinta."),
        ("abc", "{F} ¿Qué evidencia refuerza que se habla de la persona y no solo de comida?", "El «nombre bordado» que se va con ella", "La «misma hora» del almuerzo de mañana", "La palabra «plato» al final de la letra", "El nombre bordado identifica a Rosa como alguien única."),
        ("abc", "{F} ¿Qué apertura es más clara para defender la II?", "Creo que la letra habla de lo que una persona aporta y no se reemplaza", "Bueno, no sé, hay una sopa y también hay una señora que parece que se va", "Antes de comenzar voy a contar los almuerzos que recuerdo de otros años", "Anuncia la interpretación en una sola frase."),
        ("abc", "Mientras defiendes un poema, alguien se pone a hablar de los sueldos del casino. ¿Qué principio descuida?", "Relevancia: la intervención se sale del tema", "Cantidad: faltan datos sobre la sopa servida", "Modo: se habló en voz demasiado clara", "Cada intervención debe vincularse con el tema tratado."),
        ("abc", "Una persona habla diez minutos seguidos sin dejar intervenir. ¿Qué principios descuida?", "Cantidad y cooperación", "Rima y métrica", "Título y autoría", "Se excede y no deja espacio al resto."),
        ("=", "{F} Si tu defensa tiene 4 pasos de 30 segundos cada uno, ¿cuántos segundos dura?", "4*30", "Cuatro pasos de treinta segundos se suman al multiplicar.", " segundos"),
        ("abc", "{F} ¿Qué relación intertextual aclara la lectura II?", "Las canciones de despedida, donde algo cotidiano recuerda a quien partió", "Los avisos de menú, donde se escribe el precio que tiene cada plato servido", "Las boletas del casino, donde figura la hora exacta de cada almuerzo", "Comparten el motivo de la ausencia sentida en lo diario."),
        ("abc", "{F} Defendías la I y notas que no explica el «nombre bordado». ¿Qué conviene?", "Reconocerlo y ajustar tu interpretación", "Negar que ese verso exista en la letra", "Hablar más fuerte para que no se note", "El principio de veracidad pide no sostener lo insostenible."),
        ("ab", "{F} ¿Qué cierre resume mejor la defensa de la II?", "Por eso la sopa de mañana será igual y distinta: faltará Rosa", "Y eso sería todo, aunque hay muchas cosas que no recuerdo", "El cierre retoma la tesis con una imagen del texto."),
        ("abc", "{F} ¿Qué pregunta invita a otra persona a ampliar la idea?", "¿Hay otro verso que a ti te muestre la ausencia?", "¿Verdad que mi interpretación es la única buena?", "¿Alguien quiere terminar ya la conversación?", "Una pregunta abierta suma evidencia y participación."),
    ],
    ctx=("abc", "En tu barrio se despide a un chofer y vas a presentar un poema elegido. ¿Qué preparas primero?", "La idea central que quieres que se entienda del poema", "Una lista de todas las figuras literarias posibles", "Una crítica a quienes elijan otro poema distinto", "Sin idea central, la intervención pierde orden."),
    sc=[("¿Qué principio del diálogo pide no afirmar lo que no tiene pruebas?", "veracidad", "Se sostiene solo aquello que puede respaldarse."),
        ("ab", "¿Qué conviene llevar en la mano al exponer oralmente?", "Palabras clave en una tarjeta", "El discurso entero para leerlo sin pausa", "Las palabras clave permiten mirar y escuchar al grupo."),
        ("abc", "¿Para qué sirve relacionar el texto con otra obra?", "Para aclarar o ampliar la interpretación", "Para demostrar que se tienen más estudios", "Para alargar el tiempo de la intervención", "La relación debe aportar sentido a la lectura.")],
    op=("{F} Prepara y di una defensa de hasta dos minutos de la interpretación que elijas, con apertura, evidencia, explicación y cierre.", "Elijo la II. El nombre bordado se va con Rosa. Eso muestra que nadie sirve igual. La sopa seguirá, pero faltará su sello.",
        ["Sigue los cuatro pasos", "Cita un verso", "Habla claro y breve"], "Tarjeta con palabras clave", "Quedarse en que la sopa es rica", "Conecta el sabor con la persona ausente."),
    reinforce="Ensaya solo la apertura tres veces, cada vez con menos apoyo escrito.",
    extend="Agrega una relación con un refrán o historia que conozcas y explica qué aclara.",
)

# ============================================================ clase 6
F = ("Texto (original), «Turno de noche»: «El guardia apaga las luces del último pasillo y conversa con los maniquíes. Les cuenta que su hijo aprendió a andar en bicicleta. "
     "A las siete, cuando abren la tienda, se despide de cada uno con la cabeza.» "
     "Defensa de ejemplo de Julio: «El guardia está loco. Obviamente. Porque habla con maniquíes. Y eso es todo.»")
build(
    O, 6, F,
    use="Hoy reviso defensas con una pauta, mejoro una y decido qué quiero seguir practicando.",
    prior=["Preparo una defensa de cuatro pasos.", "Conozco los principios del diálogo.", "He recibido comentarios sobre mi trabajo."],
    explain=[
        "Revisar es mirar tu defensa como la oiría otra persona. Una pauta ayuda con cuatro preguntas: ¿hay tesis clara?, ¿hay evidencia?, ¿se explica?, ¿las palabras son respetuosas y precisas?",
        "Un buen comentario describe algo logrado y algo mejorable, y propone cómo hacerlo. «Se entendió tu idea; te falta una cita» ayuda más que «estuvo mal».",
        "Revisar también puede cambiar tu interpretación. Si aparece un detalle que no explicas, ajustarla es señal de buena lectura. Al final, decide un paso concreto, pequeño y fácil de comprobar, para practicar en la próxima conversación.",
    ],
    vocab=[("pauta", "lista de criterios para revisar un trabajo"), ("retroalimentación", "comentario que muestra lo logrado y cómo mejorar"), ("replantear", "volver a formular una idea para mejorarla")],
    worked=[
        ("Dar un comentario útil", "Defensa (inventada): «Habla de la amistad porque sí».", ["Reconozco lo logrado: propone un tema.", "Señalo la mejora: falta un hecho del texto."], "«Tu tema es claro; agrega qué hecho muestra la amistad»"),
        ("Mejorar una defensa", "Original (inventada): «El perro es fiel, está claro».", ["Agrego evidencia: espera en la puerta cada tarde.", "Cambio «está claro» por «sugiere»."], "«Esperar cada tarde sugiere que el perro es fiel»"),
    ],
    mistakes=[("Comentar a la persona en vez de la defensa.", "Se mezcla la opinión sobre alguien con el trabajo hecho.", "Habla de la tesis, la evidencia o el modo."),
              ("Creer que cambiar de idea es perder.", "Se ve el diálogo como competencia.", "Recuerda que dialogar sirve para ampliar lo que se piensa.")],
    T=[
        ("{F} ¿Con quiénes conversa el guardia?", "con los maniquíes", "La primera oración lo dice directamente."),
        ("{F} ¿A qué hora abren la tienda? Escribe el número.", "7", "El texto indica que abren a las siete."),
        ("abc", "{F} ¿Qué les cuenta sobre su hijo?", "Que aprendió a andar en bicicleta", "Que consiguió un trabajo nuevo", "Que entró a estudiar de noche", "La segunda oración narra esa noticia."),
        ("abc", "{F} ¿Qué falta en la defensa de Julio?", "Considerar lo que el guardia cuenta y explicar su sentido", "Decir cuántos maniquíes había en cada uno de los pasillos", "Nombrar el barrio donde se ubica la tienda del relato", "Julio ignora la noticia del hijo, que es clave."),
        ("abc", "{F} ¿Qué expresión de Julio conviene cambiar para poder dialogar?", "«Obviamente»", "«Maniquíes»", "«Habla»", "Cierra la conversación al presentar la idea como indiscutible."),
        ("abc", "{F} ¿Qué tesis explica más detalles del texto?", "El guardia busca compañía para compartir lo que le alegra", "El guardia odia su trabajo y piensa renunciar mañana mismo", "Los maniquíes le responden y le dan consejos al guardia", "Explica la conversación, la noticia y la despedida."),
        ("abc", "{F} ¿Qué cita apoya la idea de que los trata como compañeros?", "«se despide de cada uno con la cabeza»", "«apaga las luces del último pasillo»", "«cuando abren la tienda»", "Despedirse de cada uno es un trato propio entre personas."),
        ("ab", "{F} ¿Qué comentario a Julio es retroalimentación útil?", "Notaste lo raro del gesto; ahora explica por qué le cuenta lo de su hijo", "Tu defensa es pésima y se nota que no entendiste nada de nada del texto", "Reconoce algo logrado y propone un paso concreto."),
        ("abc", "{F} ¿Qué recurso acerca los maniquíes a las personas?", "La personificación, por el trato que reciben", "La comparación hecha con la palabra como", "La rima que hay al final de cada oración", "Se les habla y saluda como si fueran personas."),
        ("abc", "{F} Escuchas: «Quizá ensaya con ellos cómo contarlo a otros». ¿Qué haces si te convence en parte?", "Ajusto mi tesis y digo qué parte acepto", "La rechazo, porque ya había dicho otra cosa", "Guardo silencio y repito mi tesis sin cambios", "El diálogo permite ampliar la propia idea."),
        ("abc", "{F} ¿Qué efecto estético produce la despedida de las siete?", "Ternura mezclada con soledad", "Terror ante un robo inminente", "Risa por un chiste explicado", "El gesto delicado muestra afecto y falta de compañía."),
        ("=", "{F} Una pauta tiene 4 preguntas. Supón que la defensa de Julio responde bien solo 1. ¿Cuántas le faltan?", "4-1", "A las cuatro preguntas se les quita la ya cumplida."),
        ("abc", "{F} ¿Cuál meta personal es concreta?", "En la próxima charla daré una cita antes de opinar", "Quiero ser mucho mejor en todo lo que diga", "Algún día hablaré como las personas expertas en literatura", "Se puede comprobar si se hizo o no."),
    ],
    ctx=("abc", "En tu equipo comentan cómo explicaste la entrega de turno y te dicen: «Faltó un ejemplo». ¿Qué respuesta aprovecha el comentario?", "Gracias; la próxima vez agrego un caso del turno", "No faltó nada, ustedes no estaban escuchando", "Entonces no vuelvo a explicar nada a nadie", "Aprovecha la retroalimentación como paso de mejora."),
    sc=[("¿Cómo se llama la lista de criterios para revisar un trabajo?", "pauta", "Ordena lo que se va a observar."),
        ("ab", "Un buen comentario sobre una exposición se dirige a...", "la defensa presentada", "el carácter de la persona", "Así se mejora el trabajo sin ofender."),
        ("abc", "Cambiar tu interpretación ante una buena evidencia es...", "parte de dialogar y leer bien", "una derrota que conviene ocultar", "una falta a las reglas del grupo", "El diálogo busca construir y ampliar ideas.")],
    op=("{F} Mejora en voz alta la defensa de Julio y anota después qué pregunta de la pauta te cuesta más.", "El guardia quizá busca compañía, porque les cuenta lo de su hijo y los despide uno a uno. Me cuesta explicar la evidencia.",
        ["Tesis, cita y explicación", "Lenguaje respetuoso", "Nombra un paso a mejorar"], "Defensa mejorada y meta anotada", "Cambiar solo una palabra", "Agrega la evidencia y la razón."),
    reinforce="Aplica las cuatro preguntas de la pauta a tu defensa de la clase anterior.",
    extend="Prepara una respuesta a quien sostenga que el guardia solo se aburre.",
)

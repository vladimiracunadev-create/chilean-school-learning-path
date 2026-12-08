"""Lengua y Literatura EPJA Media Nivel 2, módulo 2: OAD-08, juicio ficticio a un personaje literario. Casos originales y resumen propio de Electra."""
from __future__ import annotations

from epja_leli_nm2_b_common import build

O = "EPJA-LELI-NM2-OAD-08"

# ============================================================ clase 1
F = ("Relato (original), «El sobre»: «Jacinta, cajera de una panadería, encontró un sobre con dinero que un cliente olvidó. No lo entregó esa tarde. "
     "Pagó con él el remedio de su vecino y, al mes, devolvió la suma completa al cliente, que ya la daba por perdida.» Juicio ficticio: se acusa a Jacinta de actuar mal.")
build(
    O, 1, F,
    use="Hoy conozco cómo funciona un juicio ficticio a un personaje y tomo una primera postura.",
    prior=["He visto juicios en series o películas.", "He discutido si alguien actuó bien.", "Sé fundamentar una opinión."],
    explain=[
        "Un juicio ficticio es un ejercicio de argumentación sobre un personaje literario. No enseña leyes ni cómo funciona un tribunal real: sirve para interpretar sus acciones con razones tomadas del texto.",
        "Hay roles. La acusación sostiene el cargo, que es la falta que se le atribuye. La defensa busca explicarla o justificarla. Los testigos aportan lo que su personaje podría saber. El jurado escucha y emite un veredicto, es decir, una decisión.",
        "Antes de acusar o defender, distingue el hecho, que es lo que el personaje hizo según el relato, de la motivación, que es por qué lo habría hecho. El hecho se cita; la motivación se interpreta.",
    ],
    vocab=[("cargo", "falta que se atribuye al personaje en el juicio ficticio"), ("veredicto", "decisión del jurado tras escuchar a las partes"), ("motivación", "razón que mueve a un personaje a actuar")],
    worked=[
        ("Separar hecho y motivación", "Relato (inventado): «Bruno rompió la carta antes de que su hermana la viera».", ["Hecho: rompió la carta.", "Motivación posible: protegerla de una mala noticia."], "El hecho está escrito; la protección se interpreta"),
        ("Formular un cargo", "Mismo caso inventado de Bruno.", ["Nombro la acción discutible.", "La digo sin insultos."], "Cargo: ocultar a su hermana un mensaje que era de ella"),
    ],
    mistakes=[("Presentar la motivación como si fuera un hecho.", "El relato no siempre dice por qué alguien actúa.", "Usa «posiblemente» y señala el indicio."),
              ("Creer que el juicio ficticio enseña qué dice la ley.", "Se mezcla un ejercicio literario con un proceso real.", "Argumenta sobre el personaje; para temas legales reales se consulta a quien corresponde.")],
    T=[
        ("{F} ¿Qué encontró Jacinta?", "un sobre con dinero", "El relato comienza con ese hallazgo."),
        ("abc", "{F} ¿En qué trabaja Jacinta?", "Es cajera de una panadería", "Es enfermera de un consultorio", "Es cartera del barrio", "La primera oración indica su oficio."),
        ("abc", "{F} ¿En qué usó primero el dinero?", "En el remedio de su vecino", "En su propio arriendo", "En compras de la panadería", "El texto dice que pagó un remedio."),
        ("abc", "{F} ¿Cuál es un hecho del relato?", "Devolvió la suma completa al mes", "Quería que el vecino la admirara", "Sentía rabia contra el cliente", "Es una acción escrita en el texto."),
        ("abc", "{F} ¿Cuál es una motivación, es decir, algo que se interpreta?", "Que quiso ayudar a su vecino en un apuro", "Que no entregó el sobre esa misma tarde", "Que el cliente había olvidado el dinero", "El propósito no está dicho; se infiere."),
        ("ab", "{F} ¿Qué cargo está bien formulado?", "Usar sin permiso dinero ajeno", "Ser una mala persona en todo", "Un cargo nombra una acción concreta."),
        ("abc", "{F} ¿Quién sostiene el cargo en el juicio?", "La acusación", "La defensa", "El jurado", "Es el rol que presenta la falta."),
        ("{F} ¿Cómo se llama la decisión que emite el jurado?", "veredicto", "El jurado decide después de escuchar a las partes."),
        ("abc", "{F} ¿Qué hecho favorece a la defensa?", "Devolvió todo el dinero", "No entregó el sobre esa tarde", "El dinero era de un cliente", "La devolución completa atenúa el daño."),
        ("abc", "{F} ¿Qué hecho favorece a la acusación?", "Gastó el dinero sin avisar a su dueño", "Trabaja como cajera en una panadería", "El vecino necesitaba un remedio", "Dispuso de algo que no era suyo."),
        ("abc", "{F} ¿Qué testigo podría aportar al caso?", "El vecino, sobre su apuro de salud", "Un lector que nunca leyó el relato", "El dueño de un local de otra ciudad", "Puede saber algo relacionado con los hechos."),
        ("abc", "{F} ¿Qué conflicto de valores presenta el caso?", "Ayudar a alguien frente a respetar lo ajeno", "Trabajar temprano frente a dormir tarde", "Leer en papel frente a leer en pantalla", "Dos cosas valiosas chocan en la acción."),
        ("abc", "{F} ¿Por qué se parece este juicio a una interpretación?", "Porque se discute el sentido de las acciones con evidencia", "Porque el resultado ya está fijado por las leyes vigentes", "Porque basta con decir si el personaje cae simpático", "Se argumenta a partir del texto."),
    ],
    ctx=("abc", "En la colación discuten si un personaje de una serie hizo bien. ¿Qué aporta orden, al estilo de un juicio ficticio?", "Decir primero qué hizo y después por qué pudo hacerlo", "Decidir según quién grite más fuerte en la mesa", "Opinar sobre el actor y no sobre el personaje", "Separar hecho y motivación aclara la discusión."),
    sc=[("¿Cómo se llama la falta atribuida en el juicio ficticio?", "cargo", "Es lo que la acusación intenta sostener."),
        ("ab", "El hecho de un relato es...", "lo que el personaje hizo", "lo que quizá quiso lograr", "Está dicho de manera directa en el texto."),
        ("abc", "¿Quién emite el veredicto?", "El jurado", "El testigo", "El personaje acusado", "Su función es decidir tras escuchar.")],
    op=("{F} Toma postura: acusar o defender a Jacinta. Dilo en voz alta con un hecho y una motivación posible.", "La defiendo: devolvió todo. Posiblemente usó el dinero porque el remedio era urgente para su vecino.",
        ["Postura clara", "Un hecho del relato", "Motivación como posibilidad"], "Postura anotada", "Insultar al personaje", "Discute sus acciones, con calma."),
    reinforce="Haz dos columnas con hechos y motivaciones del relato.",
    extend="Escribe un argumento breve para la parte contraria a la que elegiste.",
)

# ============================================================ clase 2
F = ("Resumen propio de «Electra», tragedia de Sófocles: el rey Agamenón sacrificó a su hija Ifigenia. Al volver de la guerra de Troya, su esposa Clitemnestra y Egisto lo mataron. "
     "Años después, Electra, otra hija, espera a su hermano Orestes. Orestes regresa y mata a Clitemnestra y a Egisto, con el apoyo de Electra.")
build(
    O, 2, F,
    use="Hoy reconozco el vocabulario de la tragedia y motivos universales como la venganza y la justicia.",
    prior=["Sé qué es un cargo y un veredicto.", "Separo hechos de motivaciones.", "Conozco historias de venganza."],
    explain=[
        "El género dramático está hecho para representarse: los personajes hablan y actúan sin que un narrador lo cuente todo. La tragedia es un tipo de obra dramática, nacida en la antigua Grecia, con un conflicto grave y un desenlace doloroso.",
        "En las tragedias griegas aparece el coro, un grupo que comenta lo que sucede. El protagonista es el personaje principal; el antagonista se le opone.",
        "Algunos motivos son universales, porque reaparecen en muchas culturas: la venganza, la justicia, el regreso, la lealtad a la familia. Identificarlos ayuda a entender por qué una obra tan antigua todavía provoca debate.",
    ],
    vocab=[("tragedia", "obra dramática con un conflicto grave y un final doloroso"), ("coro", "grupo que comenta la acción en el teatro griego"), ("motivo universal", "asunto concreto que reaparece en obras de distintas épocas")],
    worked=[
        ("Reconocer un conflicto", "Caso (inventado): una hija debe elegir entre denunciar a su tío o proteger el nombre familiar.", ["Hay dos deberes que chocan.", "Cumplir uno significa fallar al otro."], "Conflicto entre justicia y lealtad familiar"),
        ("Reconocer un motivo", "Relato (inventado): un hombre vuelve a cobrar un daño sufrido por su padre.", ["Hay un daño antiguo.", "Alguien lo responde con otro daño."], "Motivo de la venganza"),
    ],
    mistakes=[("Confundir justicia con venganza.", "Ambas responden a un daño.", "Pregunta quién decide y si busca reparar o devolver el golpe."),
              ("Juzgar la obra antigua sin mirar sus hechos.", "Se opina de memoria.", "Vuelve al resumen y ordena qué pasó primero.")],
    T=[
        ("{F} ¿Quién escribió esta «Electra»?", "Sófocles", "El resumen indica el autor de la tragedia."),
        ("abc", "{F} ¿A quién sacrificó Agamenón?", "A su hija Ifigenia", "A su hija Electra", "A su hijo Orestes", "El resumen nombra a Ifigenia como la sacrificada."),
        ("abc", "{F} ¿Quiénes mataron a Agamenón?", "Clitemnestra y Egisto", "Electra y Orestes", "Ifigenia y el coro", "Lo hicieron al volver él de Troya."),
        ("{F} ¿A qué hermano espera Electra?", "Orestes", "El resumen dice que espera a Orestes."),
        ("abc", "{F} ¿Qué ocurrió primero?", "El sacrificio de Ifigenia", "El regreso de Orestes", "La muerte de Egisto", "Es el hecho que abre la cadena."),
        ("abc", "{F} ¿Qué motivo universal conecta las tres muertes y el sacrificio?", "Un daño que se responde con otro daño", "Un viaje en busca de un tesoro escondido", "Un amor que se declara por carta", "La cadena de venganza organiza la historia."),
        ("ab", "{F} ¿Qué diferencia justicia de venganza en esta clase?", "Quién decide y si se busca reparar o devolver el golpe", "La cantidad de personajes que están en el escenario", "La explicación propone esas dos preguntas."),
        ("abc", "{F} ¿Qué es el coro en el teatro griego?", "Un grupo que comenta la acción", "El personaje que mata al rey", "El libro donde está la obra", "Es la función que se le asigna."),
        ("abc", "{F} ¿Qué rasgo hace de esta historia una tragedia?", "Un conflicto grave con un final doloroso", "Un enredo cómico que termina en boda", "Una lista de consejos para la familia", "Coincide con la definición del género."),
        ("abc", "{F} ¿Qué motivación podría alegar Clitemnestra?", "El dolor por la hija sacrificada", "El deseo de viajar hasta Troya", "La falta de un hijo varón", "El sacrificio de Ifigenia antecede a su acto."),
        ("abc", "{F} ¿Qué motivación podría alegar Orestes?", "Vengar la muerte de su padre", "Vengar la muerte de Egisto", "Castigar a Electra por esperar", "Mata a quienes mataron a Agamenón."),
        ("abc", "{F} ¿Qué relación intertextual es pertinente?", "Historias actuales de familias donde una venganza trae otra", "Recetas de cocina que pasan de madres a hijas", "Instrucciones para armar un escenario de teatro en una sala", "Comparten el motivo de la cadena de daños."),
        ("{F} ¿Qué género está hecho para representarse con diálogos y acciones? Responde con una palabra.", "dramático", "Es el género al que pertenece la tragedia."),
    ],
    ctx=("abc", "Dos familias del pasaje se devuelven molestias una y otra vez. ¿Qué motivo de la obra se parece, a pequeña escala?", "La cadena de respuestas a un daño anterior", "El regreso triunfal de un rey de la guerra", "El comentario cantado de un coro en escena", "Cada acto responde al anterior sin cerrar el conflicto."),
    sc=[("¿Cómo se llama el grupo que comenta la acción en el teatro griego?", "coro", "Acompaña y opina sobre lo que pasa."),
        ("ab", "Una obra con final doloroso y conflicto grave es una...", "tragedia", "comedia", "Es el rasgo central de ese tipo de obra."),
        ("abc", "Un motivo universal es el que...", "reaparece en obras de distintas épocas", "solo existe en una obra determinada", "se inventó el año pasado", "Su repetición en muchas obras lo hace universal.")],
    op=("{F} Explica en voz alta una motivación de Clitemnestra y una de Orestes, y di qué motivo comparten.", "Clitemnestra pudo actuar por su hija; Orestes, por su padre. Ambos responden a una muerte con otra: la venganza.",
        ["Dos motivaciones apoyadas", "Usa el vocabulario", "Reconoce el motivo común"], "Motivaciones anotadas", "Confundir quién mató a quién", "Ordena primero los hechos del resumen."),
    reinforce="Ordena en una línea de tiempo los cuatro hechos del resumen.",
    extend="Busca una diferencia entre la motivación de Clitemnestra y la de Orestes.",
)

# ============================================================ clase 3
F = ("Resumen propio del caso de «Electra» (Sófocles): Agamenón sacrificó a su hija Ifigenia; después, su esposa Clitemnestra, con Egisto, lo mató. En la obra, ella alega que actuó por justicia, por su hija. "
     "Electra le responde que su verdadera razón fue estar con Egisto. Cargo del juicio ficticio: Clitemnestra mató a Agamenón.")
build(
    O, 3, F,
    use="Hoy veo paso a paso cómo se arma un alegato: tesis, evidencia, testigo, refutación y cierre.",
    prior=["Conozco la historia de la tragedia.", "Sé armar tesis y razones.", "Distingo acusación y defensa."],
    explain=[
        "Un alegato es el discurso con que una parte intenta convencer al jurado. Paso uno: la tesis, que dice si el personaje debe ser absuelto, o sea declarado no culpable, o condenado.",
        "Paso dos: la evidencia, hechos o palabras de la obra, explicados con una razón. Paso tres: un testigo, otro personaje cuya mirada aclara algo. Paso cuatro: la refutación, que responde al argumento más fuerte de la otra parte.",
        "Paso cinco: el cierre, que retoma la tesis. Una refutación honesta no cambia lo que la otra parte dijo: lo repite con justicia y luego muestra por qué no basta.",
    ],
    vocab=[("alegato", "discurso para defender una postura ante el jurado"), ("absolver", "declarar no culpable"), ("refutación", "respuesta que muestra por qué un argumento contrario no basta")],
    worked=[
        ("Argumento con evidencia", "Caso (inventado): Bruno rompió una carta de su hermana; es la defensa.", ["Evidencia: la rompió el día antes del examen de ella.", "Razón: quiso evitar que se angustiara."], "Pudo actuar para protegerla, porque eligió ese día"),
        ("Refutar con justicia", "Contrario (inventado): «Bruno solo quería controlarla».", ["Repito el punto: decidió por ella.", "Respondo: fue una vez y luego se lo contó (dato del caso inventado)."], "Decidió mal por ella, pero el que lo contara no calza con querer controlarla"),
    ],
    mistakes=[("Callar el argumento más fuerte contrario.", "Se cree que nombrarlo da ventaja al otro.", "Nómbralo y respóndelo: tu alegato gana credibilidad."),
              ("Presentar como testigo a alguien que no pudo saber nada.", "Se elige por simpatía.", "Pregunta qué vio o supo ese personaje.")],
    T=[
        ("{F} ¿Cuál es el cargo?", "que Clitemnestra mató a Agamenón", "Está escrito al final de la ficha."),
        ("abc", "{F} ¿Qué razón alega Clitemnestra?", "Que actuó por justicia, por su hija", "Que fue un accidente en el palacio", "Que se lo ordenó su hija Electra", "Es lo que la ficha atribuye a su alegato."),
        ("abc", "{F} ¿Qué responde Electra?", "Que la verdadera razón fue estar con Egisto", "Que Ifigenia nunca llegó a existir en la familia", "Que Agamenón se quedó en Troya", "Electra discute la motivación que su madre declara."),
        ("abc", "{F} ¿Cuál es una tesis de defensa?", "Clitemnestra debe ser absuelta", "Clitemnestra tenía una hija", "Agamenón volvió de la guerra", "Una tesis fija lo que se pide al jurado."),
        ("{F} ¿Qué palabra significa declarar no culpable?", "absolver", "La explicación de la clase entrega esa definición."),
        ("abc", "{F} ¿Qué evidencia usa la defensa?", "El sacrificio de Ifigenia ocurrió antes del crimen", "Electra la acusa de preferir a Egisto", "La obra es una tragedia griega antigua muy conocida", "Da un antecedente que explica su acto."),
        ("abc", "{F} ¿Qué evidencia usa la acusación?", "Actuó junto a Egisto, con quien quería estar", "Perdió a una hija de manera violenta años antes", "Alega que buscaba hacer justicia", "Sugiere que había un interés propio en el acto."),
        ("abc", "{F} ¿Qué testigo conviene a la acusación?", "Electra", "Ifigenia", "El autor", "Ella discute los motivos de su madre."),
        ("ab", "{F} ¿Cuál es una refutación honesta desde la acusación?", "Es cierto que perdió a su hija, pero eso no permite matar", "Ella nunca perdió a nadie y solo inventa para salvarse", "Reconoce el hecho antes de responder."),
        ("abc", "{F} Y la defensa, ¿cómo refuta lo de Egisto?", "Aunque estuviera con él, el dolor por su hija sigue siendo un hecho", "Egisto no existe en la obra, así que Electra no sabe lo que dice", "Electra es muy joven y por eso ninguna de sus palabras importa", "Acepta una posibilidad y muestra que no anula el motivo."),
        ("abc", "{F} ¿Qué orden tiene el alegato enseñado?", "Tesis, evidencia, testigo, refutación y cierre", "Cierre, testigo, tesis, saludo y evidencia", "Refutación, veredicto, cargo y despedida", "Sigue los cinco pasos de la explicación."),
        ("=", "{F} Si cada uno de los 5 pasos del alegato dura 40 segundos, ¿cuántos segundos dura entero?", "5*40", "Cinco pasos de cuarenta segundos se multiplican.", " segundos"),
        ("abc", "{F} ¿Qué falla en «absuélvanla porque pobrecita»?", "Apela a la lástima sin usar hechos ni razones", "Usa demasiadas citas textuales de la obra", "Nombra al testigo antes que a la acusada", "No muestra por qué el jurado debería creerlo."),
    ],
    ctx=("abc", "En una reunión expones por qué no se debe culpar a un colega ausente. ¿Qué paso del alegato te ayuda a ser justo?", "Nombrar el reclamo más fuerte y responderlo con hechos", "Hablar solo de lo simpático que es con el equipo de trabajo", "Evitar que quienes reclaman puedan intervenir", "Refutar con honestidad hace creíble la defensa."),
    sc=[("¿Cómo se llama la respuesta que muestra por qué un argumento contrario no basta?", "refutación", "Es el paso que contesta a la otra parte."),
        ("ab", "Un testigo útil es un personaje que...", "vio o supo algo del asunto", "cae bien a todo el jurado", "Su aporte depende de lo que conoce."),
        ("abc", "El cierre de un alegato...", "retoma la tesis", "cambia de postura", "agrega un cargo nuevo", "Recuerda al jurado qué se pide.")],
    op=("{F} Prepara y di un alegato de cinco pasos, a favor o en contra de Clitemnestra.", "Debe ser condenada. Mató a su esposo. Electra dice que quería a Egisto. Perdió a Ifigenia, pero eso no permite matar. Pido condena.",
        ["Sigue los cinco pasos", "Usa hechos de la ficha", "Refuta con justicia"], "Esquema del alegato", "Omitir la postura contraria", "Agrega el paso de refutación."),
    reinforce="Marca en el ejemplo de la actividad dónde está cada paso.",
    extend="Escribe la mejor réplica posible contra tu propio alegato.",
)

# ============================================================ clase 4
F = ("Relato (original), «La compuerta»: «Rufino cuidaba la compuerta del canal. Una noche de lluvia la abrió sin esperar la orden del jefe: el agua inundó el potrero de un solo dueño, don Lalo, y no entró en ninguna de las diez casas de abajo. "
     "El jefe, que no contestaba el teléfono, lo acusa de desobedecer. Rosa, vecina de abajo, vio el agua subir hasta el umbral de su puerta, sin pasar adentro.»")
build(
    O, 4, F,
    use="Hoy practico con apoyo cómo preparar una intervención, interrogar a un testigo y escoger palabras precisas.",
    prior=["Armo un alegato de cinco pasos.", "Sé refutar con justicia.", "He tenido que decidir algo sin poder consultar."],
    explain=[
        "En el juicio ficticio, una buena pregunta al testigo pide lo que él pudo ver, oír o saber. «¿Qué vio usted?» sirve; «¿verdad que Rufino es un héroe?» ya trae la respuesta puesta.",
        "La selección léxica cambia la imagen del acto. «Desobedeció» destaca la regla; «reaccionó» destaca la urgencia. Elige palabras que puedas sostener con el relato.",
        "Un razonamiento tiene premisas y conclusión. Ejemplo: quien evita un daño mayor sin otra opción actúa bien; Rufino evitó un daño mayor sin otra opción; por lo tanto, actuó bien. La otra parte puede discutir cualquiera de las premisas.",
    ],
    vocab=[("pregunta sugestiva", "pregunta que ya empuja a una respuesta"), ("premisa", "afirmación de la que parte un razonamiento"), ("conclusión", "idea que se saca a partir de las premisas")],
    worked=[
        ("Mejorar una pregunta", "Pregunta (inventada): «¿Cierto que usted lo vio actuar mal?»", ["Trae la respuesta «actuar mal».", "La cambio por una que pida lo observado."], "¿Qué vio usted que hizo él?"),
        ("Ordenar un razonamiento", "Ideas (inventadas): «avisó», «quien avisa no oculta», «por lo tanto no ocultó».", ["Premisa general: quien avisa no oculta.", "Premisa del caso: avisó."], "Conclusión: no ocultó"),
    ],
    mistakes=[("Hacer preguntas que el testigo no puede saber.", "Se le pide adivinar pensamientos.", "Pregunta por lo que vio u oyó."),
              ("Discutir solo la conclusión contraria.", "No se advierte de qué premisas depende.", "Busca qué premisa se puede cuestionar.")],
    T=[
        ("{F} ¿Qué abrió Rufino?", "la compuerta", "El relato dice que abrió la compuerta."),
        ("abc", "{F} ¿Qué se inundó?", "El potrero de don Lalo", "Las diez casas de abajo", "La oficina del jefe", "El agua fue hacia ese potrero."),
        ("=", "{F} ¿En cuántas casas de abajo no entró el agua?", "10", "El relato menciona diez casas."),
        ("abc", "{F} ¿Por qué Rufino no tenía la orden?", "El jefe no contestaba el teléfono", "El jefe le prohibió llamar esa noche", "Rosa le quitó el teléfono", "El texto indica que no contestaba."),
        ("abc", "{F} ¿Qué pregunta a Rosa pide lo que ella pudo saber?", "¿Hasta dónde llegó el agua cerca de su casa?", "¿Qué estaba pensando Rufino en ese momento?", "¿Verdad que el jefe es una persona descuidada?", "Pregunta por algo que ella observó."),
        ("ab", "{F} ¿Cuál es una pregunta sugestiva?", "¿Cierto que Rufino fue el único valiente esa noche?", "¿A qué hora vio usted que subía el agua en su casa?", "La primera empuja a responder que sí."),
        ("abc", "{F} ¿Qué verbo usaría la acusación para destacar la regla?", "Desobedeció", "Protegió", "Socorrió", "Pone el foco en no cumplir la orden."),
        ("abc", "{F} ¿Qué premisa de la defensa podría discutir la acusación?", "Que no había ninguna otra opción", "Que esa noche estaba lloviendo", "Que Rufino cuidaba la compuerta", "Podría sostener que pudo avisar a otra persona."),
        ("abc", "{F} Premisas: «quien daña lo ajeno debe responder» y «Rufino dañó el potrero». ¿Cuál es la conclusión?", "Rufino debe responder", "El potrero era de Rosa", "El jefe debe responder", "Se sigue de las dos premisas dadas."),
        ("abc", "{F} ¿Qué tensión de valores muestra el relato?", "Cumplir una regla frente a evitar un daño mayor", "Ahorrar agua frente a gastar electricidad", "Trabajar de noche frente a trabajar de día", "El acto salva casas pero salta la orden."),
        ("abc", "{F} ¿Quién podría testificar sobre el daño causado?", "Don Lalo", "Un lector cualquiera", "El autor del relato", "Es el dueño del potrero inundado."),
        ("abc", "{F} ¿Qué alegato de defensa es más sostenible?", "Reaccionó ante la crecida sin respuesta del jefe, y el daño fue menor", "Es el mejor trabajador que ha existido y jamás se ha equivocado en nada", "El potrero no importa, porque su dueño seguramente tiene muchos otros", "Se apoya en hechos y no inventa."),
        ("{F} La idea que se saca a partir de las premisas se llama ___.", "conclusión", "Es el resultado al que llega el razonamiento."),
    ],
    ctx=("abc", "Alguien del turno detuvo una máquina sin pedir permiso porque salía humo. Al conversarlo, ¿qué pregunta es justa?", "¿Qué viste antes de detenerla y a quién intentaste avisar?", "¿Por qué siempre quieres hacer las cosas a tu manera?", "¿Cierto que lo hiciste solo para dejar de trabajar?", "Pide hechos observados sin acusar de antemano."),
    sc=[("¿Cómo se llama la pregunta que ya empuja una respuesta?", "pregunta sugestiva", "Sugiere lo que se quiere oír."),
        ("ab", "Para discutir un razonamiento se puede...", "cuestionar una de sus premisas", "repetir la conclusión más fuerte", "Si cae una premisa, la conclusión pierde apoyo."),
        ("abc", "¿Qué verbo destaca la urgencia del acto?", "reaccionó", "desobedeció", "infringió", "Presenta el acto como respuesta a algo.")],
    op=("{F} Prepara dos preguntas a un testigo y un razonamiento con dos premisas y conclusión para tu postura.", "¿Qué vio, Rosa? ¿A qué hora? Quien evita un daño mayor sin otra salida actúa bien; Rufino lo hizo; actuó bien.",
        ["Preguntas no sugestivas", "Premisas claras", "Conclusión que se sigue"], "Preguntas y razonamiento", "Preguntar lo que el testigo ignora", "Limítate a lo que pudo percibir."),
    reinforce="Convierte tres preguntas sugestivas en preguntas neutras.",
    extend="Elige una premisa de la otra parte y explica cómo la discutirías.",
)

# ============================================================ clase 5
F = ("Relato (original), «La promesa»: «Elsa prometió a su madre no vender la casa. Diez años después, con la madre ya fallecida, el techo se caía y su hijo dormía con baldes. Elsa vendió y compró un departamento pequeño y seco. "
     "Su hermano Iván, que vive lejos y no puso un peso para el techo, la acusa de traicionar la promesa.»")
build(
    O, 5, F,
    use="Hoy aplico lo aprendido: organizamos un juicio ficticio completo sobre un conflicto familiar de un relato.",
    prior=["Preparo alegatos y preguntas.", "Reconozco tensiones de valores.", "He visto promesas difíciles de cumplir."],
    explain=[
        "Para organizar el juicio, fija el cargo, reparte roles y acuerda turnos: primero la acusación, luego la defensa, después los testigos, las réplicas y el veredicto. Si estás sola o solo, escribe y di cada parte.",
        "El caso es de ficción. Habla del personaje, no de tu familia ni de la de nadie. Este ejercicio no resuelve problemas reales de herencias o ventas: para eso se consulta a la institución o profesional que corresponda.",
        "El veredicto debe fundamentarse: dice qué argumento pesó más y cuál no convenció. Puede reconocer una parte de razón a quien pierde.",
    ],
    vocab=[("réplica", "respuesta a lo que dijo la otra parte"), ("testimonio", "relato de lo que un testigo vio o sabe"), ("fundamentar un veredicto", "explicar qué razones llevaron a la decisión")],
    worked=[
        ("Dar un veredicto fundamentado", "Caso (inventado): un guardián regaló un fruto que debía cuidar a alguien hambriento.", ["Peso el deber de cuidar y la necesidad.", "Explico cuál pesa más y qué reconozco a la otra parte."], "Se absuelve por el hambre, aunque debió avisar"),
        ("Hacer una réplica", "Acusación (inventada): «Rompió su palabra».", ["Reconozco: hubo una palabra dada.", "Respondo con las circunstancias que cambiaron."], "La palabra existió, pero se dio en otras condiciones"),
    ],
    mistakes=[("Usar el juicio para hablar de un conflicto de alguien presente.", "El caso recuerda situaciones propias.", "Vuelve al relato; nadie debe exponer su vida."),
              ("Dar el veredicto sin razones.", "Se cree que votar basta.", "Completa: «decidimos esto porque...».")],
    T=[
        ("{F} ¿Qué había prometido Elsa?", "no vender la casa", "La primera oración contiene la promesa."),
        ("abc", "{F} ¿Cuántos años pasaron?", "Diez años", "Dos años", "Veinte años", "La segunda oración del relato lo indica."),
        ("abc", "{F} ¿Qué pasaba con el techo?", "Se estaba cayendo", "Era nuevo", "Lo pintaba Iván", "El hijo dormía con baldes por eso."),
        ("abc", "{F} ¿Cuál es el cargo?", "Traicionar la promesa hecha a su madre", "Comprar un departamento sin ventanas", "Dejar a su hermano sin dormitorio", "Es la acusación que plantea su hermano Iván."),
        ("abc", "{F} ¿Qué hecho apoya a la defensa?", "Su hijo dormía con baldes por las goteras", "La promesa fue hecha de palabra a su madre", "Iván vive lejos de la ciudad de Elsa", "Muestra que había una necesidad urgente en casa."),
        ("ab", "{F} ¿Qué dato debilita la autoridad moral del reclamo de Iván?", "Que no aportó para arreglar el techo", "Que es hermano de Elsa y también hijo", "Exige cumplir sin haber ayudado a sostener la casa."),
        ("abc", "{F} ¿Qué réplica de la acusación es válida?", "Aunque no aportó, la promesa la hizo Elsa y no él", "Como vive lejos, tiene siempre toda la razón", "El techo nunca tuvo ningún problema serio", "Responde sin negar los hechos del relato."),
        ("abc", "{F} ¿En qué turno habla la defensa según la clase?", "Después de la acusación", "Después del veredicto", "Antes de fijar el cargo", "El orden acordado la pone en segundo lugar."),
        ("abc", "{F} ¿Qué testigo es pertinente?", "El hijo, sobre cómo era vivir con las goteras", "Un comprador de otra casa en otro barrio", "Un actor que representó otra tragedia", "Vivió el hecho que justifica la venta."),
        ("abc", "{F} ¿Qué veredicto está fundamentado?", "Se absuelve: el cuidado del hijo pesó más, aunque la promesa importaba", "Se absuelve porque Elsa cae mucho mejor que su hermano a la mayoría", "Se condena y no vamos a explicar nada, porque ya se votó la decisión", "Dice qué pesó y reconoce la otra razón."),
        ("abc", "{F} ¿Qué tema universal está en juego?", "La fidelidad a los muertos frente a las necesidades de los vivos", "La conquista de nuevas tierras por parte de un ejército invasor", "La búsqueda de la fama a través de las competencias", "Resume el choque central del relato."),
        ("=", "{F} Hay 4 intervenciones de 3 minutos y un veredicto de 5. ¿Cuántos minutos dura el juicio?", "4*3+5", "Doce minutos de intervenciones más cinco finales.", " minutos"),
        ("abc", "{F} ¿Con qué se relaciona la lealtad de Elsa en la tradición dramática?", "Con Electra, que se mantiene fiel a la memoria de su padre", "Con Ulises, que navega para volver a su isla querida", "Con Narciso, que se queda mirando su propio reflejo", "En ambos casos pesa el deber hacia un familiar muerto."),
    ],
    ctx=("abc", "En el juicio ficticio de la sede, alguien dice: «Esto me pasó con mi casa». ¿Qué responde quien modera?", "Gracias; hablemos de Elsa, y tu caso no necesitas exponerlo", "Cuenta todo y votaremos qué debes hacer tú", "Eso no se puede mencionar nunca en una sede de vecinos", "Protege su privacidad y vuelve a la ficción."),
    sc=[("¿Cómo se llama la respuesta a lo que dijo la otra parte?", "réplica", "Contesta un argumento que ya fue presentado."),
        ("ab", "Un veredicto fundamentado...", "explica qué razones pesaron", "solo anuncia quién ganó", "Las razones permiten entender la decisión."),
        ("abc", "El relato de lo que un testigo vio o sabe es su...", "testimonio", "sentencia", "cargo", "Es el aporte propio del testigo.")],
    op=("{F} Elige un rol (acusación, defensa, testigo o jurado), prepara tu intervención y dila en voz alta.", "Defensa: Elsa prometió, pero el techo caía y su hijo dormía entre baldes. Cuidar a los vivos era urgente. Pido absolverla.",
        ["Cumple el rol", "Usa hechos del relato", "Trata a la otra parte con respeto"], "Intervención escrita", "Hablar de casos reales", "Cíñete a los hechos de Elsa."),
    reinforce="Escribe el cargo, un hecho a favor y uno en contra.",
    extend="Redacta el veredicto contrario al tuyo, también fundamentado.",
)

# ============================================================ clase 6
F = ("Relato (original), «La planilla»: «Para que su amigo no perdiera el trabajo, Nico firmó la planilla declarando que su amigo había llegado a las ocho. En realidad, el amigo llegó a las diez, después de dejar a su propio padre en urgencias.» "
     "Alegato de ejemplo: «Nico es culpable porque mintió. Punto. Además su amigo es flojo, todos lo saben.»")
build(
    O, 6, F,
    use="Hoy evalúo un alegato, lo mejoro y decido qué fortalezas llevo y qué seguiré practicando.",
    prior=["Participo en un juicio ficticio.", "Conozco los cinco pasos del alegato.", "Sé fundamentar un veredicto."],
    explain=[
        "Para evaluar un alegato, usa cinco criterios: tesis clara, evidencia del relato, refutación de la otra postura, palabras respetuosas y cierre. Marca cada uno como logrado o pendiente.",
        "Cuidado con dos fallas. Atacar a la persona en vez de discutir sus actos. Y afirmar cosas que el relato no dice, como si fueran sabidas por todos.",
        "Condenar o absolver no es lo único posible: un veredicto puede declarar que la acción fue incorrecta y, a la vez, comprensible. Al terminar, anota qué aprendiste sobre el personaje y sobre tu manera de argumentar.",
    ],
    vocab=[("criterio", "condición que sirve para juzgar la calidad de algo"), ("ataque personal", "crítica a quien actúa o habla en vez de a sus argumentos"), ("atenuante", "circunstancia que hace menos grave una falta")],
    worked=[
        ("Detectar un ataque personal", "Frase (inventada): «No le crean, siempre ha sido antipático».", ["No discute ningún hecho del caso.", "Habla de cómo es la persona."], "Es un ataque personal"),
        ("Usar un atenuante", "Caso (inventado): tomó una chaqueta ajena para abrigar a alguien mojado.", ["La falta: usar algo ajeno.", "La circunstancia: había una urgencia."], "Fue una falta, atenuada por la urgencia"),
    ],
    mistakes=[("Confundir explicar con justificar del todo.", "Entender un motivo parece borrar la falta.", "Di qué se entiende y qué sigue siendo discutible."),
              ("Evaluar según si estoy de acuerdo con la postura.", "Se juzga la opinión y no la calidad.", "Aplica los mismos criterios a ambas partes.")],
    T=[
        ("{F} ¿Qué firmó Nico?", "la planilla", "El relato dice que firmó la planilla."),
        ("abc", "{F} ¿A qué hora llegó en realidad el amigo?", "A las diez", "A las ocho", "A las doce", "La segunda oración del relato lo precisa."),
        ("abc", "{F} ¿Por qué se atrasó el amigo?", "Dejó a su padre en urgencias", "Se quedó dormido", "Perdió el bus por flojera", "El motivo está escrito en el relato."),
        ("=", "{F} ¿Cuántas horas de diferencia hay entre lo anotado y lo real?", "10-8", "De las ocho a las diez van dos horas.", " horas"),
        ("abc", "{F} ¿Qué criterio sí cumple el alegato de ejemplo?", "Tiene una tesis clara", "Refuta la otra postura", "Usa palabras respetuosas", "Afirma sin ambigüedad que Nico es culpable."),
        ("abc", "{F} ¿Qué frase del alegato es un ataque personal?", "«su amigo es flojo»", "«porque mintió»", "«Nico es culpable»", "Descalifica a la persona sin evidencia."),
        ("abc", "{F} ¿Qué afirmación del alegato no tiene apoyo en el relato?", "Que todos saben que el amigo es flojo", "Que Nico anotó una hora que no era", "Que hubo una planilla firmada", "El texto no dice nada sobre su fama."),
        ("ab", "{F} ¿Cuál es el atenuante del caso?", "La urgencia del padre", "La hora de la planilla", "Explica por qué la falta se hace menos grave."),
        ("abc", "{F} ¿Qué falta en el alegato?", "Responder al argumento de la urgencia", "Decir otra vez la palabra «punto»", "Agregar más críticas al amigo", "No considera la mejor razón de la defensa."),
        ("abc", "{F} ¿Qué veredicto matiza?", "Mintió y no estuvo bien, aunque se entiende por la urgencia", "Es completamente inocente porque la amistad lo permite todo", "Es culpable y el motivo no merece ser escuchado jamás", "Reconoce la falta y la circunstancia."),
        ("abc", "{F} ¿Qué alternativa tenía Nico, que la acusación podría plantear?", "Explicar al jefe lo ocurrido con el padre", "Anotar una hora todavía más temprana en la hoja", "Pedir que nadie revisara la planilla", "Muestra que había un camino sin mentir."),
        ("abc", "{F} ¿Qué motivo universal presenta el relato?", "La lealtad a un amigo frente a la verdad", "El regreso del héroe después de la guerra", "La búsqueda de un lugar perfecto", "Nico elige entre ayudar y decir lo cierto."),
        ("{F} ¿Cómo se llama una circunstancia que hace menos grave una falta?", "atenuante", "La definición está en el vocabulario."),
    ],
    ctx=("abc", "Después del juicio ficticio quieren evaluar sin molestar a nadie. ¿Qué comentario sirve?", "Tu tesis se entendió; faltó responder a la urgencia", "Hablas raro y por eso nadie te creyó nada", "Perdiste, así que no hay nada más que decir sobre eso", "Describe lo logrado y lo pendiente del alegato."),
    sc=[("¿Cómo se llama criticar a la persona en vez de sus argumentos?", "ataque personal", "Desvía la discusión de las razones."),
        ("ab", "Entender un motivo...", "no borra siempre la falta", "convierte la falta en un acierto", "Explicar y justificar no son lo mismo."),
        ("abc", "Los criterios de evaluación se aplican...", "igual a ambas partes", "solo a la parte contraria", "según quién cae mejor", "Así la revisión resulta justa para ambas partes.")],
    op=("{F} Reescribe el alegato cumpliendo los cinco criterios, dilo en voz alta y anota tu fortaleza y tu meta.", "Nico actuó mal: anotó una hora falsa. La urgencia lo atenúa, pero pudo explicar al jefe. Pido una falta atenuada. Mi meta: refutar.",
        ["Cinco criterios", "Sin ataques personales", "Meta concreta"], "Alegato mejorado y autoevaluación", "Mantener la frase sobre el amigo", "Quítala y responde a la urgencia."),
    reinforce="Marca logrado o pendiente en los cinco criterios del alegato de ejemplo.",
    extend="Escribe una defensa de Nico que reconozca el punto más fuerte de la acusación.",
)

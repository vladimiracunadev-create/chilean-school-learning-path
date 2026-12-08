"""Lenguaje y Comunicación EPJA Nivel 3 básico, módulo 3: OAD-09, analizar una entrevista según sus componentes y estructura.
Todas las entrevistas, personas e instituciones son inventadas."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = (
    "Lápiz, goma y cuaderno. Las entrevistas están escritas en cada ejercicio y son inventadas para este cuaderno: "
    "no necesitas audio, video ni internet. Si quieres, léelas en voz alta con otra persona, repartiendo los papeles. "
    "No escribas datos personales reales."
)

build = make_build(MATERIALS)
O = "EPJA-LECO-NB3-OAD-09"

F1 = ("Entrevista de ejemplo, boletín del barrio (inventada). Título: «La feria que no se apaga». Presentación: Rosa Millán vende verduras en la feria "
      "del pasaje Los Aromos desde hace doce años. Conversamos con ella sobre su trabajo. P: ¿A qué hora empieza su jornada? "
      "R: A las cinco, porque hay que ir a buscar la mercadería. P: ¿Qué es lo más difícil? R: El invierno; con lluvia llega menos gente. "
      "Cierre: Agradecemos a Rosa, que nos atendió entre un cliente y otro.")
F2 = ("Entrevista de ejemplo, revista de un centro de salud (inventada). Título: «Escuchar también es atender». Presentación: Héctor Paz trabaja en la "
      "ventanilla de informaciones. Quisimos saber cómo orienta a quienes llegan. P: ¿Qué consultan más las personas? R: Cómo pedir hora. "
      "P: Cuando alguien llega molesto, ¿qué hace usted? R: Primero lo dejo hablar; después le explico los pasos. P: Para terminar, ¿qué recomienda? "
      "R: Traer anotadas las preguntas. Cierre: Gracias, Héctor, por su tiempo.")
F3 = ("Entrevista de ejemplo, radio comunitaria transcrita (inventada). Título: «Un huerto en el techo». Entradilla: Nélida Araya cultiva tomates y "
      "hierbas en la azotea de su edificio. Su experiencia muestra que un espacio pequeño puede dar fruto. P: ¿Cómo comenzó? R: Con tres macetas que "
      "me regaló una vecina. P: ¿Y ahora? R: Ahora son treinta macetas y varios vecinos ayudan a regar. P: Usted habló de vecinos: ¿cómo se organizan? "
      "R: Tenemos un calendario de turnos pegado en la entrada. Cierre: El huerto, dice Nélida, ya es de todos.")
F4 = ("Entrevista de ejemplo, diario de un centro de adultos (inventada). Título: «Volver a estudiar». Presentación: Mauricio Leiva, conductor "
      "de camión, retomó sus estudios este año. P: ¿Por qué decidió volver? R: Quería postular a un cargo de supervisor y me pedían la enseñanza básica. "
      "P: ¿Cómo combina turnos y clases? R: Pido el turno de mañana y estudio en la noche; no siempre resulta. P: ¿Qué le diría a quien duda? "
      "R: Que pregunte en el centro; a mí me explicaron todo sin apuro. Cierre: Mauricio espera terminar en diciembre.")
F5 = ("Entrevista de trabajo de ejemplo (inventada), puesto de auxiliar de bodega. Encargada: Buenos días. Cuénteme qué experiencia tiene. "
      "Postulante: Trabajé dos años reponiendo productos en un supermercado. Encargada: ¿Ha usado planillas de inventario? "
      "Postulante: Sí, anotaba entradas y salidas cada tarde. Encargada: ¿Puede trabajar en turnos? Postulante: Sí, aunque necesito saber el horario con una semana "
      "de anticipación. Encargada: Gracias. Le avisaremos por correo.")
F6 = ("Entrevista de ejemplo, boletín municipal (inventada). Título: «Los libros vuelven a la plaza». Presentación: Ximena Rojo coordina la biblioteca "
      "móvil de la comuna. P: ¿Qué es la biblioteca móvil? R: Un furgón con libros que visita plazas los sábados. P: ¿Quién puede pedir libros? "
      "R: Cualquier vecino inscrito; la inscripción es gratis. P: ¿Le gustan los gatos? R: Sí, tengo dos. P: ¿Qué viene este año? R: Sumaremos "
      "lectura en voz alta para personas mayores.")

# 1
build(
    O, 1, F1,
    use="Hoy reconozco qué es una entrevista a partir de las preguntas y respuestas que ya conozco de la vida diaria.",
    prior=["He contestado preguntas en un trámite, un consultorio o un trabajo.", "He visto o escuchado entrevistas.", "Puedo contar de qué trata un texto breve."],
    explain=[
        "Una entrevista es una conversación preparada en la que una persona pregunta y otra responde, con el fin de conocer información, una experiencia o una opinión. Ya participas en conversaciones parecidas: cuando te preguntan datos en una ventanilla o cuando averiguas cómo funciona un servicio.",
        "Hay dos papeles. El entrevistador prepara y hace las preguntas. El entrevistado responde porque sabe algo del tema o vivió algo que interesa.",
        "No es cualquier charla: tiene un propósito y un público. Antes de creer lo que se dice, conviene preguntarse quién responde, quién publica la entrevista y para qué lo hace. Una respuesta muestra lo que esa persona sabe o piensa, y no siempre es un dato comprobado.",
    ],
    vocab=[("entrevista", "conversación preparada de preguntas y respuestas con un propósito"), ("entrevistador", "quien pregunta"), ("entrevistado", "quien responde"), ("propósito", "para qué se hace el texto")],
    worked=[
        ("Reconocer los papeles", "Diálogo de ejemplo: «P: ¿Cuánto lleva en el taller? R: Siete años arreglando bicicletas», contesta Omar.", ["Quien hace la pregunta es el entrevistador.", "Omar entrega la respuesta desde su experiencia.", "El tema es su trabajo en el taller."], "Omar es el entrevistado; quien pregunta es el entrevistador"),
        ("Descubrir el propósito", "Un boletín de ejemplo entrevista a una bombera voluntaria para contar cómo es un turno.", ["Miro quién responde: alguien que vive esos turnos.", "Miro qué se pregunta: cómo es el trabajo.", "Concluyo que busca dar a conocer una experiencia."], "El propósito es que los lectores conozcan cómo es un turno"),
    ],
    mistakes=[("Creer que toda conversación es una entrevista.", "Una entrevista tiene preguntas preparadas y un propósito definido.", "Pregunta si alguien preparó las preguntas para averiguar algo."),
              ("Tomar una opinión del entrevistado como un hecho comprobado.", "La persona cuenta lo que vive o piensa.", "Distingue entre lo que la persona opina y lo que se puede verificar.")],
    T=[
        ("ab", "{F} ¿Quién es la persona entrevistada?", "Rosa Millán, vendedora de verduras", "Quien escribe el boletín", "Rosa responde las preguntas; quien escribe el boletín es quien pregunta."),
        ("{F} ¿A qué hora empieza la jornada de Rosa? Escribe la hora.", "a las cinco", "La primera respuesta dice que empieza a las cinco."),
        ("abc", "¿Qué hace el entrevistador?", "Prepara y formula las preguntas", "Responde desde su experiencia", "Vende la mercadería", "El entrevistador es quien conduce la conversación con preguntas."),
        ("abc", "{F} ¿Qué es lo más difícil para Rosa?", "El invierno, porque llega menos gente", "Levantarse a las cinco", "Encontrar verduras frescas", "Ella nombra el invierno y explica que con lluvia hay menos clientes."),
        ("ab", "{F} ¿Cuál es el propósito más probable de la entrevista?", "Dar a conocer el trabajo de una vecina", "Vender verduras por catálogo", "Las preguntas buscan conocer su jornada y sus dificultades, no ofrecer productos."),
        ("{F} ¿En qué medio de ejemplo se publica? Responde en pocas palabras.", "en el boletín del barrio", "La ficha lo indica antes del título."),
        ("abc", "{F} ¿Qué dato muestra que Rosa conoce bien el tema?", "Lleva doce años vendiendo en la feria", "El título habla de apagarse", "La entrevista es corta", "Doce años de trabajo explican por qué se la entrevista."),
        ("ab", "«El invierno es lo más difícil». ¿Es un hecho comprobado para toda la feria o la experiencia de Rosa?", "Es la experiencia de Rosa", "Es un hecho comprobado para toda la feria", "La respuesta habla de lo que ella vive; no entrega datos de los demás puestos."),
        ("abc", "{F} ¿A quién le interesaría más leer esta entrevista?", "A vecinos que compran en la feria", "A quienes buscan una receta de cocina", "A quienes estudian astronomía", "El boletín del barrio habla de un puesto cercano a sus lectores."),
        ("abc", "Un volante entrevista a un «cliente feliz» y lo publica la misma tienda. ¿Qué conviene pensar?", "Que la tienda elige lo que le favorece", "Que no hay ningún interés de por medio", "Que el cliente escribió todo el volante", "Quien publica tiene un interés: vender; eso influye en lo que se muestra."),
        ("ab", "¿Cuál de estas situaciones es una entrevista?", "Una periodista pregunta a un panadero cómo organiza su noche y anota las respuestas", "Dos personas comentan el clima al pasar", "La periodista tiene preguntas preparadas y un propósito; el comentario del clima es casual."),
        ("abc", "{F} Si quisieras saber si de verdad llega menos gente en invierno, ¿qué harías?", "Preguntar a otros puestos y comparar", "Creerlo porque está impreso", "Descartar la respuesta como falsa", "Contrastar con más fuentes permite saber si la experiencia se repite."),
        ("ab", "{F} ¿Qué aporta la frase final sobre atender «entre un cliente y otro»?", "Muestra que la conversación ocurrió mientras ella trabajaba", "Indica que Rosa no quiso responder", "Dice que nos atendió, o sea que sí respondió, en medio de su trabajo."),
    ],
    ctx=("abc", "Quieres saber cómo se inscribe una persona en un taller municipal de ejemplo. ¿A quién conviene entrevistar?", "A quien atiende las inscripciones", "A cualquier persona que pase por la calle", "A un actor que hace publicidad", "Quien atiende las inscripciones conoce los pasos por su trabajo."),
    sc=[("En una entrevista, ¿cómo se llama quien responde?", "El entrevistado", "Es quien entrega la información o la opinión que se busca."),
        ("¿En qué se diferencia una entrevista de una charla casual?", "En que tiene preguntas preparadas y un propósito", "La preparación y la finalidad la convierten en entrevista."),
        ("¿Qué conviene revisar antes de creer una entrevista?", "Quién responde, quién publica y para qué", "Así se detecta si hay un interés que influya.")],
    op=("Piensa en una persona de ejemplo con un oficio (por ejemplo, un gasfíter inventado). Escribe a quién entrevistarías, para qué, y dos preguntas.",
        "Entrevistaría a un gasfíter para saber cuidar las cañerías. ¿Qué falla ve más seguido? ¿Cómo se puede prevenir?",
        ["indica entrevistado y propósito", "las dos preguntas sirven al propósito", "las preguntas no se responden solo con sí o no"],
        ["propósito y preguntas escritos en el cuaderno"],
        ["preguntar cosas ajenas al propósito", "no decir para qué se entrevista"],
        "Relee cada pregunta y comprueba que ayude a cumplir el propósito."),
    reinforce="Lee de nuevo la entrevista a Rosa en voz alta con otra persona y marca preguntas con P y respuestas con R.",
    extend="Compara lo que podría preguntar a Rosa un boletín y lo que le preguntaría una escuela de comercio.",
)

# 2
build(
    O, 2, F2,
    use="Hoy nombro las partes de una entrevista para poder encontrarlas y hablar de ellas con precisión.",
    prior=["Sé quién pregunta y quién responde.", "Reconozco un título.", "Puedo decir para qué sirve un texto."],
    explain=[
        "Una entrevista escrita suele tener una estructura, es decir, un orden de partes. El título llama la atención y anticipa el tema. La presentación, también llamada entradilla, dice quién es la persona y por qué se la entrevista.",
        "El cuerpo reúne las preguntas y respuestas. Es la parte más larga y suele ir de lo general a lo particular. El cierre termina la conversación: puede agradecer, resumir una idea o anunciar algo.",
        "Cada parte es un componente con una función. La función es el trabajo que cumple. Para analizar una entrevista no basta con contar lo que dice: hay que explicar qué hace cada parte y si ayuda al propósito.",
    ],
    vocab=[("estructura", "orden en que se organizan las partes"), ("entradilla", "presentación inicial del entrevistado y del tema"), ("cuerpo", "conjunto de preguntas y respuestas"), ("cierre", "final que despide o resume")],
    worked=[
        ("Ubicar las partes", "Ejemplo: «Pan de madrugada. Julio Soto amasa de noche. P: ¿Cuándo duerme? R: De día. Gracias, Julio.»", ["«Pan de madrugada» es el título.", "«Julio Soto amasa de noche» presenta a la persona.", "La pregunta y la respuesta son el cuerpo; el agradecimiento es el cierre."], "Título, entradilla, cuerpo y cierre, en ese orden"),
        ("Decir la función", "Entradilla de ejemplo: «Teresa Vidal lleva diez años cuidando personas mayores.»", ["Nombra a la persona.", "Explica por qué sabe del tema.", "Prepara al lector para las preguntas."], "Su función es presentar y justificar a la entrevistada"),
    ],
    mistakes=[("Confundir el título con la entradilla.", "El título es breve; la entradilla explica quién es la persona.", "Busca la frase corta arriba y luego el párrafo que presenta."),
              ("Pensar que el cierre es siempre la última respuesta.", "El cierre es lo que da término, y a menudo lo escribe el entrevistador.", "Pregunta qué frase despide o resume.")],
    T=[
        ("ab", "{F} ¿Cuál es el título?", "«Escuchar también es atender»", "«Gracias, Héctor, por su tiempo»", "El título encabeza el texto; el agradecimiento está al final."),
        ("{F} ¿Con qué rótulo aparece la parte que dice quién es Héctor Paz? Escríbelo.", "presentación", "Es la presentación o entradilla, que introduce al entrevistado."),
        ("abc", "¿Qué parte reúne las preguntas y respuestas?", "El cuerpo", "El título", "La entradilla", "El cuerpo es el desarrollo de la conversación."),
        ("abc", "{F} ¿Qué función cumple la presentación?", "Decir quién es Héctor y qué se quiere saber de él", "Despedirse del lector", "Dar la respuesta más importante", "Presenta su trabajo en la ventanilla y anuncia el interés de la entrevista."),
        ("ab", "{F} ¿Qué parte es «Gracias, Héctor, por su tiempo»?", "El cierre", "La entradilla", "Aparece al final y despide la conversación."),
        ("{F} ¿Cuántas preguntas tiene el cuerpo? Escribe el número.", "tres", "Se cuentan las consultas frecuentes, la persona molesta y la recomendación."),
        ("abc", "{F} ¿Qué anuncia la expresión «Para terminar»?", "Que viene la última pregunta", "Que comienza la entrevista", "Que Héctor no quiere seguir", "Es una señal de orden que avisa el final del cuerpo."),
        ("ab", "{F} ¿Qué anticipa el título?", "Que la entrevista tratará sobre escuchar al atender público", "Que tratará sobre un concierto", "Las respuestas hablan de dejar hablar y orientar a quienes llegan."),
        ("abc", "{F} ¿Cómo avanza el orden de las preguntas?", "De las consultas comunes a un caso difícil y a un consejo", "Del consejo al nombre de la persona", "Sin ninguna relación entre una y otra", "Parte por lo más frecuente, pasa a una dificultad y termina con una recomendación."),
        ("abc", "{F} Si se quitara la presentación, ¿qué perdería el lector?", "Saber quién es Héctor y por qué responde", "Las tres preguntas", "El agradecimiento", "Solo la presentación explica su cargo en informaciones."),
        ("ab", "¿Cuál sirve más como título de una entrevista a una conductora de bus?", "«La ciudad desde el volante»", "«Preguntas y respuestas número uno»", "Un buen título anticipa el tema y atrae; el otro no dice de qué trata."),
        ("abc", "{F} Un lector dice: «El cuerpo muestra cómo trabaja Héctor». ¿Qué respuesta lo apoya mejor?", "«Primero lo dejo hablar; después le explico los pasos»", "«Gracias, Héctor, por su tiempo»", "«Escuchar también es atender»", "Es la única de las tres que está en el cuerpo y describe su manera de actuar."),
        ("ab", "{F} ¿La entrevista logra relacionar título y cuerpo?", "Sí: la respuesta sobre dejar hablar muestra la idea de escuchar", "No: ninguna respuesta habla de escuchar", "El título se confirma cuando Héctor dice que primero deja hablar a la persona."),
    ],
    ctx=("abc", "El boletín de tu junta de vecinos de ejemplo quiere que lectores apurados sepan de inmediato a quién se entrevista. ¿Qué parte debe cuidar?", "La presentación", "El agradecimiento final", "La numeración de las páginas", "La presentación dice quién es la persona antes de las preguntas."),
    sc=[("En Lenguaje: ¿qué es la entradilla?", "La presentación del entrevistado y del tema", "Prepara al lector antes de las preguntas."),
        ("Nombra las cuatro partes de una entrevista escrita.", "Título, presentación, cuerpo y cierre", "Ese es el orden habitual en que se organizan."),
        ("¿Qué significa decir la función de una parte?", "Explicar para qué sirve dentro del texto", "Analizar es más que copiar lo que dice.")],
    op=("Escribe una entrevista muy breve de ejemplo a un jardinero inventado con las cuatro partes y rotula cada una.",
        "Título: Manos verdes. Presentación: Elías Mora cuida plazas. P: ¿Qué planta resiste el calor? R: La lavanda. Cierre: Gracias, Elías.",
        ["están las cuatro partes", "cada parte está rotulada", "el título se relaciona con la respuesta"],
        ["texto con rótulos en el cuaderno"],
        ["omitir la presentación", "usar un título que no anticipa el tema"],
        "Cubre el texto y pregúntate si el título ya te anuncia de qué se hablará."),
    reinforce="Inventa una entrevista de dos preguntas y marca cada parte con un signo distinto.",
    extend="Propón otro título para la entrevista de Héctor y explica qué idea destaca el tuyo.",
)

# 3
build(
    O, 3, F3,
    use="Hoy sigo, paso a paso, un método para analizar una entrevista y comprobar que se entiende.",
    prior=["Conozco las cuatro partes de una entrevista.", "Distingo entrevistador y entrevistado.", "Sé que un texto tiene propósito."],
    explain=[
        "Analizar es separar un texto en partes y explicar cómo se relacionan. Un método ayuda: primero, mirar título y entradilla para anticipar el tema. Segundo, leer el cuerpo y anotar de qué trata cada pregunta. Tercero, revisar el cierre. Cuarto, decir el propósito con una prueba del texto.",
        "También se observa la coherencia: que todo trate de un mismo tema y avance en orden. Y la cohesión: las palabras que unen las ideas, como «ahora», «también» o «usted habló de».",
        "Una repregunta es una pregunta nueva que nace de la respuesta anterior. Muestra que el entrevistador escuchó con atención y ayuda a profundizar.",
    ],
    vocab=[("analizar", "separar en partes y explicar cómo se relacionan"), ("coherencia", "que las ideas traten de un tema y tengan orden lógico"), ("cohesión", "palabras y recursos que unen las ideas"), ("repregunta", "pregunta que nace de una respuesta anterior")],
    worked=[
        ("Anotar el tema de cada pregunta", "Ejemplo: «P: ¿Cuándo abre el taller? R: A las ocho. P: ¿Qué arregla más? R: Cierres.»", ["La primera pregunta trata del horario.", "La segunda trata del tipo de arreglos.", "Las dos se refieren al trabajo del taller."], "Temas: horario y arreglos; el tema común es el taller"),
        ("Reconocer una repregunta", "Ejemplo: «R: Aprendí mirando a mi tía. P: ¿Qué fue lo primero que su tía le enseñó?»", ["La pregunta menciona a la tía.", "Esa idea apareció en la respuesta anterior."], "Es una repregunta porque nace de lo que la persona acaba de decir"),
    ],
    mistakes=[("Resumir sin explicar las relaciones.", "Contar lo que dice no es analizar.", "Agrega qué función cumple cada parte."),
              ("Decir el propósito sin pruebas.", "Una idea sin cita puede ser solo suposición.", "Copia una frase del texto que lo apoye.")],
    T=[
        ("ab", "{F} Según título y entradilla, ¿cuál es el tema?", "Un huerto cultivado en una azotea", "La reparación de un techo con goteras", "El título nombra el huerto y la entradilla habla de tomates y hierbas."),
        ("{F} ¿Con cuántas macetas comenzó Nélida? Escribe el número.", "tres", "Dice que comenzó con tres macetas regaladas."),
        ("abc", "{F} ¿De qué trata la primera pregunta?", "Del inicio del huerto", "Del precio de los tomates", "De los turnos de riego", "«¿Cómo comenzó?» pide contar el origen."),
        ("abc", "{F} ¿Cuál es una repregunta?", "«Usted habló de vecinos: ¿cómo se organizan?»", "«¿Cómo comenzó?»", "«Un huerto en el techo»", "Retoma la palabra vecinos de la respuesta anterior."),
        ("ab", "{F} ¿Qué palabras de la segunda pregunta la unen con la primera?", "«¿Y ahora?»", "«tomates y hierbas»", "«Y ahora» compara el presente con el comienzo recién contado."),
        ("{F} ¿Dónde está pegado el calendario de turnos? Responde en pocas palabras.", "en la entrada", "La última respuesta dice que está pegado en la entrada."),
        ("abc", "{F} ¿Cómo avanza el cuerpo de la entrevista?", "Origen, situación actual y organización", "Organización, origen y venta", "Precio, receta y despedida", "Las preguntas siguen ese orden lógico en el tiempo."),
        ("ab", "{F} ¿Es coherente la entrevista?", "Sí: todas las preguntas tratan del huerto", "No: cada pregunta trata de un asunto sin relación", "Inicio, tamaño actual y turnos pertenecen al mismo tema."),
        ("abc", "{F} ¿Qué frase prueba que el huerto dejó de ser solo de Nélida?", "«varios vecinos ayudan a regar»", "«Con tres macetas»", "«Nélida Araya cultiva tomates»", "Solo esa frase muestra la participación de otras personas."),
        ("abc", "{F} ¿Cuál es el propósito más claro?", "Mostrar que en un espacio pequeño se puede cultivar", "Enseñar a reparar azoteas paso a paso", "Pedir dinero para comprar un terreno", "La entradilla afirma que un espacio pequeño puede dar fruto."),
        ("ab", "¿Cuál es la mejor repregunta para «Perdí muchas plantas el primer verano»?", "¿Qué cambió después para protegerlas?", "¿Cuál es su color favorito?", "La buena repregunta profundiza en la dificultad que acaba de contar."),
        ("abc", "{F} ¿Qué función cumple el cierre «ya es de todos»?", "Resumir la idea de que el huerto es compartido", "Presentar a la entrevistada", "Abrir un tema nuevo sobre impuestos", "El cierre recoge lo dicho sobre vecinos y turnos."),
        ("ab", "{F} Si la repregunta fuera antes de que Nélida nombrara a los vecinos, ¿qué ocurriría?", "Se entendería mal «usted habló de vecinos», porque aún no lo había hecho", "No cambiaría nada", "La repregunta depende de la respuesta previa; el orden sostiene la cohesión."),
    ],
    ctx=("abc", "Escuchas una entrevista de ejemplo en una radio vecinal sobre reciclaje y quieres no perder la idea. ¿Qué conviene hacer?", "Anotar una palabra clave por cada pregunta", "Intentar copiar cada palabra", "Recordar solo la música de entrada", "Las palabras clave ordenan lo escuchado sin perder el hilo."),
    sc=[("¿Qué es una repregunta?", "Una pregunta que nace de la respuesta anterior", "Permite profundizar en lo recién dicho."),
        ("En Lenguaje: ¿qué es la coherencia?", "Que las ideas traten de un tema con orden lógico", "Sin coherencia el lector pierde el sentido global."),
        ("¿Qué debe acompañar tu afirmación sobre el propósito?", "Una prueba tomada del texto", "La cita permite que otros comprueben tu lectura.")],
    op=("{F}\nAnaliza esta entrevista en cuatro pasos: tema, temas de las preguntas, función del cierre y propósito con una cita.",
        "Tema: huerto en azotea. Preguntas: inicio, presente, organización. Cierre: resume que es compartido. Propósito: mostrar que un espacio pequeño sirve; cita: «puede dar fruto».",
        ["sigue los cuatro pasos", "explica funciones y no solo copia", "usa una cita del texto"],
        ["análisis numerado en el cuaderno"],
        ["omitir la cita", "confundir el tema con el título copiado"],
        "Revisa que tu propósito pueda probarse con una frase de la entrevista."),
    reinforce="Aplica solo los dos primeros pasos a una entrevista de dos preguntas inventada por ti.",
    extend="Escribe dos repreguntas más para Nélida y explica de qué respuesta nace cada una.",
)

# 4
build(
    O, 4, F4,
    use="Hoy practico, con apoyo, el análisis de una entrevista fijándome en las preguntas abiertas y las respuestas.",
    prior=["Tengo un método de cuatro pasos.", "Reconozco una repregunta.", "Puedo citar una frase."],
    explain=[
        "Una pregunta abierta invita a explicar con palabras propias: «¿Cómo combina turnos y clases?». Una pregunta cerrada se responde con sí, no o un dato breve: «¿Trabaja de noche?». Las abiertas dan respuestas más ricas.",
        "Al leer las respuestas conviene separar hechos y opiniones. Un hecho se puede comprobar, como el oficio de alguien. Una opinión o recomendación expresa lo que la persona piensa.",
        "Una pauta de apoyo es útil: ¿qué se pregunta?, ¿qué se responde?, ¿es hecho u opinión?, ¿para qué sirve esa información? Completa una fila por cada pregunta y verás la entrevista ordenada.",
    ],
    vocab=[("pregunta abierta", "la que pide explicar"), ("pregunta cerrada", "la que se responde con sí, no o un dato"), ("hecho", "algo que se puede comprobar"), ("opinión", "lo que alguien piensa o valora")],
    worked=[
        ("Clasificar preguntas", "Ejemplo: «¿Tiene licencia?» y «¿Cómo aprendió a manejar?»", ["La primera se contesta con sí o no.", "La segunda pide un relato."], "La primera es cerrada y la segunda es abierta"),
        ("Completar la pauta", "Ejemplo: «P: ¿Qué opina del turno largo? R: Creo que cansa demasiado.»", ["Se pregunta por el turno largo.", "Responde que cansa.", "«Creo que» señala una opinión."], "Es una opinión sobre el cansancio que produce el turno largo"),
    ],
    mistakes=[("Creer que toda pregunta con signos de interrogación es abierta.", "Muchas se contestan con sí o no.", "Intenta responderla con una palabra y ve si basta."),
              ("Tratar un consejo como un dato.", "Un consejo es lo que la persona propone.", "Mira si se puede comprobar o si es una recomendación.")],
    T=[
        ("ab", "{F} «¿Por qué decidió volver?» es una pregunta:", "abierta", "cerrada", "Pide explicar motivos, no solo contestar sí o no."),
        ("{F} ¿Cuál es el oficio de Mauricio? Responde en pocas palabras.", "conductor de camión", "La presentación dice que conduce un camión."),
        ("abc", "{F} ¿Por qué volvió a estudiar?", "Para postular a un cargo de supervisor", "Porque se quedó sin camión", "Porque se lo pidió una vecina", "Dice que el cargo le exigía la enseñanza básica."),
        ("abc", "{F} ¿Cuál es un hecho que se podría comprobar?", "Mauricio retomó sus estudios este año", "Estudiar es lo mejor que existe", "Todos deberían ser supervisores", "La matrícula de este año puede verificarse; las otras son valoraciones."),
        ("ab", "{F} «Que pregunte en el centro» es:", "una recomendación", "un dato comprobado sobre el centro", "Es un consejo que Mauricio ofrece a quien duda."),
        ("{F} ¿En qué turno pide trabajar? Responde con una palabra.", "mañana", "Dice que pide el turno de mañana para estudiar de noche."),
        ("abc", "{F} ¿Qué muestra «no siempre resulta»?", "Que organizarse tiene dificultades", "Que abandonó las clases", "Que nunca consigue ese turno", "Indica que a veces falla, sin decir que dejó de estudiar."),
        ("ab", "¿Cuál es una pregunta cerrada?", "¿Estudia usted de noche?", "¿Cómo se organiza para estudiar?", "La primera se responde con sí o no."),
        ("abc", "{F} ¿Cuál resume la idea de la entrevista?", "Un trabajador cuenta por qué y cómo volvió a estudiar", "Un conductor explica cómo reparar un camión", "Un centro anuncia sus precios", "Las preguntas tratan de motivos, organización y consejo."),
        ("abc", "¿Qué pregunta abierta reemplaza mejor a «¿Le gusta estudiar?»?", "¿Qué le ha aportado volver a estudiar?", "¿Estudia hoy?", "¿Su curso es de noche?", "Pide explicar la experiencia; las otras se contestan con sí o no."),
        ("ab", "{F} ¿Se puede asegurar que Mauricio terminó sus estudios?", "No: el texto dice que espera terminar", "Sí: el texto confirma que terminó", "«Espera terminar» expresa un plan, no un hecho cumplido."),
        ("abc", "{F} ¿Qué relación hay entre la primera y la segunda pregunta?", "Primero el motivo y después cómo lo logra en la práctica", "La segunda repite la primera", "Tratan de dos personas distintas", "Hay una progresión coherente del porqué al cómo."),
        ("ab", "Un lector dice: «La entrevista prueba que cualquiera puede compatibilizar turnos y clases». ¿Es válido?", "No: muestra un caso y además dice que no siempre resulta", "Sí: un caso basta para afirmar eso de todos", "Generalizar desde una persona va más allá de lo que el texto permite."),
    ],
    ctx=("abc", "Vas a un centro de estudios de ejemplo y quieres que te expliquen la matrícula. ¿Qué pregunta te sirve más?", "¿Cuáles son los pasos para matricularse?", "¿Hay matrícula?", "¿Está abierto?", "Es abierta y pide los pasos completos."),
    sc=[("¿Qué diferencia hay entre pregunta abierta y cerrada?", "La abierta pide explicar y la cerrada un sí, no o dato", "Por eso la abierta entrega más información."),
        ("En una entrevista, ¿a qué llamamos opinión?", "Lo que una persona piensa o valora", "No se comprueba igual que un hecho."),
        ("«Espero terminar», ¿es un hecho cumplido?", "No, es un plan o deseo", "El verbo esperar habla de algo que aún no ocurre.")],
    op=("{F}\nCompleta la pauta (qué se pregunta, qué responde, hecho u opinión) para dos preguntas.",
        "1) Motivo del regreso: cargo que exigía básica; hecho que él relata. 2) Consejo: preguntar en el centro; recomendación.",
        ["analiza dos preguntas", "distingue hecho de recomendación", "usa palabras del texto"],
        ["tabla de tres columnas"],
        ["copiar la respuesta sin clasificarla", "llamar hecho a un consejo"],
        "Pregunta si podrías comprobar lo dicho o si es lo que la persona propone."),
    reinforce="Transforma «¿Trabaja los sábados?» en una pregunta abierta y compara las respuestas posibles.",
    extend="Agrega a la entrevista una cuarta pregunta abierta que complete lo que falta saber.",
)

# 5
build(
    O, 5, F5,
    use="Hoy aplico el análisis a una entrevista de trabajo, una situación frecuente en la vida adulta.",
    prior=["Distingo preguntas abiertas y cerradas.", "Sé que cada entrevista tiene un propósito.", "Conozco las partes de una conversación."],
    explain=[
        "La entrevista de trabajo tiene el mismo juego de preguntar y responder, pero su propósito es decidir si una persona sirve para un puesto. No se publica como las entrevistas de un boletín.",
        "También tiene estructura: un saludo de inicio, un desarrollo con preguntas sobre experiencia y disponibilidad, y un cierre que informa el paso siguiente. Se usa un registro formal, es decir, un modo de hablar cuidado y respetuoso.",
        "Una buena respuesta contesta justo lo que se pregunta y da un ejemplo concreto. Quien postula puede pedir información sobre horarios o condiciones. Para dudas sobre derechos laborales, conviene consultar la institución que corresponda, según la norma vigente.",
    ],
    vocab=[("entrevista de trabajo", "conversación para evaluar a quien postula"), ("registro formal", "modo de hablar cuidado y respetuoso"), ("disponibilidad", "horarios en que alguien puede trabajar"), ("postulante", "persona que pide un puesto")],
    worked=[
        ("Respuesta con ejemplo", "Pregunta de ejemplo: «¿Es ordenado?»", ["Responder solo «sí» dice poco.", "Agrego una situación concreta que lo muestre."], "«Sí; en mi puesto anterior etiquetaba cada caja por fecha»"),
        ("Cambiar al registro formal", "Frase de ejemplo: «Ya po, cuándo me avisan».", ["Quito las expresiones de confianza.", "Pido el dato con cortesía."], "«¿Podría decirme cuándo me informarán el resultado?»"),
    ],
    mistakes=[("Responder con rodeos algo distinto.", "El entrevistador no obtiene el dato que busca.", "Contesta primero lo preguntado y luego agrega un ejemplo."),
              ("Creer que quien postula no puede preguntar.", "Conocer horarios y condiciones es parte de la conversación.", "Prepara una o dos preguntas respetuosas.")],
    T=[
        ("ab", "{F} ¿Cuál es el propósito de esta entrevista?", "Evaluar a quien postula a un puesto", "Publicar la vida de una persona famosa", "Las preguntas sobre experiencia y turnos sirven para decidir una contratación."),
        ("{F} ¿Para qué puesto es? Responde en pocas palabras.", "auxiliar de bodega", "La ficha lo indica al comienzo."),
        ("abc", "{F} ¿Qué parte es «Buenos días. Cuénteme qué experiencia tiene»?", "El inicio", "El cierre", "El título", "Saluda y abre la conversación con la primera consulta."),
        ("abc", "{F} ¿Qué dato demuestra experiencia relacionada con la bodega?", "Anotaba entradas y salidas cada tarde", "Saludó al comenzar", "Recibirá un correo", "Llevar registros es una tarea propia de una bodega."),
        ("ab", "{F} «Cuénteme qué experiencia tiene» invita a:", "explicar con detalles", "responder solo sí o no", "Es una petición abierta que pide un relato."),
        ("{F} ¿Con cuánta anticipación necesita saber el horario? Responde en pocas palabras.", "una semana", "Lo dice al responder sobre los turnos."),
        ("abc", "{F} ¿Qué parte es «Le avisaremos por correo»?", "El cierre, que informa el paso siguiente", "La pregunta principal", "La presentación del puesto", "Termina la conversación y anuncia lo que vendrá."),
        ("ab", "{F} ¿Qué registro usan?", "Formal", "Muy informal", "Se tratan de usted y usan frases cuidadas."),
        ("abc", "{F} ¿Qué hace quien postula al responder sobre los turnos?", "Acepta y señala una condición", "Se niega a trabajar", "Cambia de tema", "La palabra «aunque» introduce lo que necesita saber."),
        ("abc", "A «¿Sabe usar planillas?», ¿cuál respuesta es mejor?", "Sí; registré pedidos durante un año en una planilla", "Las planillas son muy útiles en el mundo", "Mi hermano sabe mucho", "Contesta lo preguntado y aporta un ejemplo propio y concreto."),
        ("ab", "¿Cuál pregunta es adecuada para quien postula?", "¿Cómo se organizan los turnos?", "¿Cuánto gana usted?", "Preguntar por los turnos se relaciona con el puesto; la otra es personal."),
        ("abc", "{F} ¿En qué se diferencia de una entrevista de boletín?", "No busca publicarse sino decidir una contratación", "No tiene preguntas", "No tiene entrevistado", "Cambia el propósito, aunque se mantiene el intercambio de preguntas."),
        ("ab", "Alguien dice: «No he hecho esa tarea, pero aprendo rápido; por ejemplo, aprendí a usar la caja en dos días». ¿Es buena respuesta?", "Sí: es honesta y la apoya con un ejemplo", "No: debía inventar experiencia", "Reconocer con honestidad y dar una prueba genera más confianza que inventar."),
    ],
    ctx=("abc", "Te citan a una entrevista de ejemplo para un puesto de aseo. ¿Qué preparación ayuda más?", "Anotar tareas que sabes hacer y un ejemplo de cada una", "Memorizar un discurso sobre otro oficio", "Pensar respuestas de una sola palabra", "Los ejemplos concretos permiten responder lo que pregunten."),
    sc=[("¿Cuál es el propósito de una entrevista de trabajo?", "Evaluar si la persona sirve para el puesto", "Eso guía qué se pregunta y qué se responde."),
        ("En Lenguaje: ¿qué es el registro formal?", "Un modo de hablar cuidado y respetuoso", "Se usa en trámites y entrevistas de trabajo."),
        ("¿Qué hace más convincente una respuesta?", "Un ejemplo concreto", "Muestra con hechos lo que se afirma.")],
    op=("Un puesto de ejemplo: ayudante de cocina. Escribe dos preguntas de la entrevistadora, respuestas inventadas y una pregunta de quien postula.",
        "¿Qué sabe preparar? Preparo ensaladas; lo hice en un casino. ¿Puede en turno de tarde? Sí. Postulante: ¿Cuántas personas hay en la cocina?",
        ["registro formal", "respuestas con ejemplo", "incluye una pregunta de quien postula"],
        ["diálogo escrito"],
        ["responder solo con sí", "usar trato de confianza"],
        "Lee el diálogo en voz alta y verifica que cada respuesta conteste lo preguntado."),
    reinforce="Pasa a registro formal la frase «Oiga, ¿y la pega es de noche?».",
    extend="Compara por escrito una entrevista de trabajo y una de boletín: propósito, público y cierre.",
)

# 6
build(
    O, 6, F6,
    use="Hoy reviso lo aprendido analizando una entrevista completa y detectando lo que no encaja.",
    prior=["Conozco partes, propósito y tipos de preguntas.", "Distingo hecho de opinión.", "Sé qué es la coherencia."],
    explain=[
        "Para evaluar una entrevista, usa criterios claros. Un criterio es una condición que permite juzgar. Pregúntate: ¿están título, presentación, cuerpo y cierre? ¿Cada pregunta se relaciona con el tema? ¿El orden es lógico? ¿El propósito se cumple?",
        "Una pregunta fuera de tema rompe la coherencia, aunque la respuesta sea simpática. La falta de un cierre deja la sensación de que el texto se cortó.",
        "Revisar también es mirar tu propio avance: qué logras hacer sin ayuda y qué quieres repasar. Eso orienta tu siguiente paso sin juzgarte. Anota una fortaleza y una meta pequeña.",
    ],
    vocab=[("criterio", "condición que permite juzgar un trabajo"), ("pertinente", "que tiene relación con el tema"), ("evaluar", "juzgar con criterios y dar razones"), ("propósito", "finalidad de la entrevista")],
    worked=[
        ("Detectar una pregunta ajena", "En una entrevista de ejemplo sobre un comedor solidario se pregunta: «¿Qué auto prefiere?»", ["El tema es el comedor.", "La pregunta no aporta a ese tema."], "No es pertinente y conviene quitarla"),
        ("Juzgar con un criterio", "Entrevista de ejemplo sin despedida, que termina en una respuesta.", ["Criterio: tener cierre.", "No hay frase que termine la conversación."], "No cumple el criterio; se puede agregar un agradecimiento"),
    ],
    mistakes=[("Decir «está buena» sin dar razones.", "Sin criterio no se puede mejorar.", "Nombra el criterio y la prueba."),
              ("Pensar que toda pregunta simpática sirve.", "Puede distraer del propósito.", "Compara cada pregunta con el tema.")],
    T=[
        ("ab", "{F} ¿Cuál es el tema?", "La biblioteca móvil de la comuna", "Los gatos de la coordinadora", "El título, la presentación y casi todas las preguntas tratan de la biblioteca."),
        ("{F} ¿Qué día visita las plazas? Escribe el día.", "sábado", "Dice que el furgón visita plazas los sábados."),
        ("abc", "{F} ¿Qué parte falta?", "El cierre", "El título", "La presentación", "El texto termina en una respuesta, sin despedida ni resumen."),
        ("abc", "{F} ¿Qué pregunta no es pertinente?", "¿Le gustan los gatos?", "¿Quién puede pedir libros?", "¿Qué viene este año?", "Los gatos no se relacionan con la biblioteca móvil."),
        ("ab", "{F} «¿Quién puede pedir libros?» sirve al propósito porque:", "informa a los vecinos cómo usar el servicio", "habla de la vida privada de Ximena", "Responde algo que el público necesita saber."),
        ("{F} ¿Cuánto cuesta la inscripción en el ejemplo? Responde con una palabra.", "gratis", "La respuesta dice que la inscripción es gratis."),
        ("abc", "{F} ¿Cuál sería un buen cierre?", "Gracias, Ximena; los esperamos el sábado en la plaza", "¿Qué es la biblioteca móvil?", "Ximena Rojo coordina la biblioteca", "Agradece e invita, y así termina la conversación."),
        ("ab", "{F} ¿Dónde conviene ubicar «¿Qué viene este año?»?", "Cerca del final", "Antes de explicar qué es la biblioteca", "Los planes futuros se entienden mejor cuando ya se conoce el servicio."),
        ("abc", "{F} ¿Qué cambio mejora la coherencia?", "Quitar la pregunta sobre gatos", "Quitar la presentación", "Poner el título al final", "Así todas las preguntas tratan del mismo tema."),
        ("abc", "¿Cuál es un criterio útil para evaluar una entrevista?", "Que las preguntas se relacionen con el tema", "Que el texto me haya parecido bonito", "Que tenga muchas páginas", "Es una condición clara que se puede comprobar."),
        ("ab", "{F} «Un furgón con libros que visita plazas» es:", "información sobre el servicio", "una opinión personal de gusto", "Describe qué es, algo que se puede comprobar."),
        ("abc", "{F} Una persona dice que la entrevista «no sirve para nada» por la pregunta de los gatos. ¿Qué juicio es más justo?", "Informa bien, pero esa pregunta sobra y falta el cierre", "Es perfecta tal como está", "No entrega ningún dato", "Reconoce logros y fallas con criterios, sin descartar todo."),
        ("ab", "{F} Si el propósito fuera informar a personas mayores, ¿qué repregunta convendría?", "¿Cómo pueden participar en la lectura en voz alta?", "¿Cómo se llaman sus gatos?", "Profundiza en una actividad dirigida a ese público."),
    ],
    ctx=("abc", "Tu grupo de ejemplo publicará una entrevista en un diario mural y hay poco espacio. ¿Qué quitarías primero?", "La pregunta que no se relaciona con el tema", "La presentación", "La respuesta principal", "Eliminar lo ajeno acorta sin perder información."),
    sc=[("¿Qué es una pregunta pertinente?", "La que tiene relación con el tema", "Ayuda a cumplir el propósito de la entrevista."),
        ("Al evaluar una entrevista, ¿para qué se usa un criterio?", "Para juzgarla con una condición clara", "Permite dar razones y no solo gustos."),
        ("Nombra un efecto de omitir el cierre.", "El texto parece cortado", "No hay una frase que dé término a la conversación.")],
    op=("{F}\nEvalúa la entrevista con tres criterios y escribe una mejora. Termina con una frase sobre qué quieres repasar.",
        "Partes: falta el cierre. Pertinencia: sobran los gatos. Propósito: informa bien. Mejora: agradecer al final. Quiero repasar repreguntas.",
        ["usa tres criterios", "da una prueba por criterio", "propone una mejora y un repaso"],
        ["evaluación escrita"],
        ["juzgar solo por gusto", "no proponer cambios"],
        "Comprueba que cada juicio tenga una frase del texto que lo apoye."),
    reinforce="Ordena en tu cuaderno las preguntas de Ximena y tacha la que no corresponda.",
    extend="Reescribe la entrevista con cierre y con una repregunta sobre la lectura para personas mayores.",
)

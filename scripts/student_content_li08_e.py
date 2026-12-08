"""Cuaderno, 8.º básico, Lengua Indígena. OF E: diversidad lingüística, cultural e interculturalidad.

Comunidades, personas y textos inventados. Las únicas palabras en lengua originaria salen de los diccionarios.
"""
from __future__ import annotations

from li_common import L, T, W, M, ex, cita

OA = "LI08 OF E"
MAT = "Lápiz y hojas. Todas las fichas y los textos necesarios están escritos en este cuaderno."

FERIA = ("Ficha (inventada). Lugar: feria del barrio Los Aromos, en una ciudad. Responsable: Ximena Rojas, presidenta de la junta de feriantes (inventada). "
         "Texto: «En la feria se oyen varias lenguas. Hay puestos con letreros en dos idiomas. Algunas familias hablan una lengua originaria en casa, otras la están aprendiendo "
         "y otras solo hablan castellano.» Permiso: uso escolar. Límite: no se nombra a las familias ni qué habla cada una.")

# ---------------------------------------------------------------- 1
L(
    OA, 1, materials=MAT,
    use="Aprenderé a situar un caso de diversidad lingüística y cultural: dónde ocurre, quién lo cuenta, de quiénes habla y qué no autoriza a decir.",
    prior=["Sé que en un mismo lugar pueden convivir varias lenguas.", "Sé distinguir quién entrega un dato de quién lo lee."],
    explain=[
        "Hay diversidad lingüística cuando en un lugar o en un país conviven distintas lenguas, y también distintas maneras de hablar una misma lengua. La diversidad cultural es la convivencia de distintas formas de vivir, organizarse y entender las cosas. Ninguna de las dos está solo en el campo o en el pasado: hoy se encuentra en ciudades, escuelas, ferias y redes.",
        "La interculturalidad es más que estar juntos. Es relacionarse con respeto y reciprocidad: escuchar, aprender unos de otros y buscar que ninguna lengua o cultura quede tratada como inferior. Por eso valorar la diversidad pide actuar, no solo decir que es bonita.",
        "Antes de opinar hay que situar el caso. Pregunta cuatro cosas: ¿en qué lugar ocurre?, ¿quién lo cuenta y con qué permiso?, ¿de quiénes habla?, ¿qué límite pone? Una ficha sobre una feria permite hablar de esa feria; no permite afirmar cómo viven todos los pueblos ni adivinar qué lengua habla una persona por su apellido o su aspecto.",
    ],
    vocab=[("diversidad lingüística", "convivencia de distintas lenguas y maneras de hablar"), ("interculturalidad", "relación de respeto y aprendizaje mutuo entre culturas"), ("situar", "precisar lugar, fuente, personas referidas y límites"), ("generalizar", "extender lo de un caso a todos")],
    worked=[
        W("Situar la feria", FERIA + " Sitúa el caso.", ["Lugar: la feria del barrio Los Aromos, en una ciudad.", "Quién cuenta: Ximena Rojas, de la junta de feriantes, con permiso de uso escolar.", "De quiénes habla y límite: de familias de la feria, sin nombrarlas."], "Es la mirada de Ximena Rojas sobre las lenguas de una feria urbana, para uso escolar y sin identificar familias."),
        W("Hasta dónde llega un dato", "La ficha de la feria dice que algunas familias están aprendiendo una lengua originaria. Un alumno concluye: «En las ciudades todos están recuperando su lengua». Revisa la conclusión.", ["La ficha habla de algunas familias de una feria.", "La conclusión habla de todos y de todas las ciudades.", "Se reduce al tamaño del dato."], "Conclusión ajustada: «Según Ximena Rojas, en la feria Los Aromos hay familias que están aprendiendo una lengua originaria»."),
    ],
    mistakes=[
        M("Creer que la diversidad lingüística solo existe en zonas rurales.", "Las personas de los pueblos originarios también viven en ciudades.", "Mira el lugar que dice la fuente, sea ciudad o campo."),
        M("Adivinar qué lengua habla alguien por su apellido o su cara.", "Ni el apellido ni el aspecto dicen qué lengua sabe una persona.", "Quédate con lo que la fuente declara y no preguntes datos personales."),
    ],
    R=[
        ex("En la ficha de la feria, ¿quién es la responsable del texto?", "Ximena Rojas", "La ficha la presenta como responsable."),
        ex("La feria Los Aromos está en: A) un pueblo del campo B) un barrio de una ciudad C) una isla", "B", "La ficha dice que el barrio está en una ciudad."),
        ex("¿Qué prohíbe el límite de la ficha: nombrar a las familias o mencionar la feria?", "Nombrar a las familias", "El límite protege quién habla qué."),
    ],
    C=[
        ex("¿Cuál describe interculturalidad? A) dos grupos que comparten una calle todos los días sin hablarse B) dos grupos que se escuchan y aprenden entre sí con respeto C) un grupo que recibe bien al otro solo si este deja su lengua", "B", "Exige relación respetuosa y aprendizaje mutuo."),
        ex("Verdadero o falso: una misma lengua puede hablarse de maneras distintas según el lugar.", "Verdadero", "Esas variantes también son parte de la diversidad."),
        ex("«Hay puestos con letreros en dos idiomas» es: A) un dato de la ficha B) una opinión tuya", "A", "La frase está escrita en el texto de Ximena."),
    ],
    A=[
        ex("Una nota dice: «En el colegio Río Claro (inventado) se escuchan tres lenguas en el recreo». No dice quién la escribió. ¿Qué dato falta para situarla?", "La autoría o responsable", "Sin saber quién lo cuenta no se puede atribuir."),
        ex("Quieres informar sobre la feria. ¿Qué frase respeta el límite? A) «La familia que atiende el puesto 4 de la feria habla otra lengua además del castellano» B) «En la feria conviven familias que hablan y aprenden distintas lenguas» C) «Doña Ximena Rojas habla tres lenguas distintas cuando atiende en su puesto»", "B", "No identifica a nadie ni inventa datos."),
        ex("Completa la ficha de este caso inventado: «Yo, Hugo Paz, bibliotecario de Villa Norte, cuento que tenemos libros en varios idiomas. Pueden citarme en clases». Indica quién, dónde y qué permiso.", "Quién: Hugo Paz; dónde: biblioteca de Villa Norte; permiso: citarlo en clases", "Los tres datos aparecen en sus palabras."),
    ],
    Z=[
        ex("Dos personas leen la ficha. Una dice: «Todas las familias de la feria hablan una lengua originaria». ¿Qué frase de la ficha lo desmiente?", "«otras solo hablan castellano»", "El texto declara situaciones distintas entre las familias."),
        ex("¿Por qué valorar la diversidad no es lo mismo que describirla? A) porque describir una lengua ajena está prohibido para quien no la habla B) porque valorar pide actitudes y acciones que la respeten C) porque valorar consiste en contar con exactitud cuántas lenguas hay", "B", "Contar lenguas no cambia cómo se las trata."),
    ],
    D=[
        ex("¿Cuál reescribe con alcance correcto la frase «Los pueblos originarios viven en la feria y hablan su lengua»? A) «Los pueblos originarios de la ciudad hablan su lengua cuando van a la feria» B) «Según Ximena Rojas, en la feria Los Aromos algunas familias hablan una lengua originaria en casa» C) «Según Ximena Rojas, en la feria Los Aromos todas las familias hablan una lengua originaria en casa»", "B", "Atribuye y limita a lo que la ficha dice."),
        ex("Un cartel de la feria está solo en castellano y los feriantes proponen sumar otras lenguas. ¿A quién habría que pedir los textos: a un traductor automático o a hablantes que acepten ayudar?", "A hablantes que acepten ayudar", "Así se evita inventar o deformar la lengua."),
    ],
    context=[ex("Una compañera nueva llega a tu curso y habla castellano con palabras distintas a las de la zona. Algunos se ríen. ¿Qué acción es intercultural? A) pedirle con amabilidad que aprenda pronto a hablar como el resto B) preguntarle qué significan y contar las tuyas C) no comentar nada y evitar conversar con ella para que no se incomode", "B", "Convierte la diferencia en aprendizaje mutuo.")],
    selfcheck=[
        ex("¿Qué cuatro preguntas sirven para situar un caso?", "Lugar, quién cuenta y permiso, de quiénes habla, límite", "Son las preguntas de la explicación."),
        ex("¿Un caso de una feria vale para todo el país?", "No", "Solo informa sobre ese lugar."),
        ex("¿Puedo participar sin contar qué lengua se habla en mi casa?", "Sí", "No se pide declarar datos familiares."),
    ],
    task=T("Sitúa uno de estos lugares inventados con las cuatro preguntas: (a) «Taller de cocina de la sede Alerce: la monitora Inés Vera cuenta que se anotan recetas en dos lenguas; autoriza uso en el curso y pide no publicar las recetas»; (b) «Radio escolar Ventana: el encargado Luis Soto cuenta que los viernes hay saludos en varios idiomas; autoriza citarlo y pide no nombrar a niños». Luego escribe una frase que el caso permite decir y una que no.", "Radio Ventana, contado por Luis Soto: los viernes hay saludos en varios idiomas. No permite decir que toda la escuela es multilingüe.", ["Responde las cuatro preguntas.", "La frase permitida está atribuida.", "La frase no permitida muestra una generalización o un límite."], "Ficha de cuatro respuestas y dos frases.", "Generalizar o identificar a personas.", "Pedir que subraye en el caso de dónde salió cada respuesta."),
    reinforce="Toma la ficha de la feria y marca con colores lugar, responsable, personas referidas y límite.",
    extend="Compara la ficha de la feria con la de la radio escolar: ¿qué pueden decir juntas y qué sigue sin saberse?",
)

# ---------------------------------------------------------------- 2
AUDIO = ("Transcripción (inventada) de un audio de la radio del liceo Puente Largo, grabado por Dafne Muñoz, estudiante, con permiso para usarlo en clases: "
         "«Yo entiendo la lengua de mi abuela, pero me cuesta hablarla. En el liceo una vez se burlaron y dejé de decir palabras. Este año hicimos un mural de saludos y volví a intentarlo. "
         "Eso me pasa a mí; no sé cómo es para otros.» Nota de la radio: se cortó un tramo donde mencionaba a un familiar, porque no había permiso.")

L(
    OA, 2, materials=MAT,
    use="Aprenderé a leer un testimonio sobre lenguas sin agregarle lo que no dice y declarando qué quedó fuera.",
    prior=["Sé reconocer la autoría y el permiso de un texto.", "Sé que un testimonio cuenta lo que vivió una persona."],
    explain=[
        "Leer o escuchar con límites es reconocer tres zonas: lo que la persona dice, lo que yo infiero y lo que no se puede saber con ese texto. Una inferencia es válida cuando se apoya en pistas del texto y se anuncia como inferencia: «me parece que», «se puede pensar que». Lo que no tiene pistas es invento.",
        "Un testimonio sobre una lengua puede contar vergüenza, orgullo, olvido o ganas de aprender. Entender sin hablar con soltura es una situación real y no hace a nadie menos. Tampoco corresponde medir la identidad de una persona por cuánto habla.",
        "Los límites también están en lo que falta. Si un tramo fue cortado, no se rellena ni se adivina: se informa que hubo un corte y la razón que da quien edita. Y si la hablante advierte que habla solo por sí misma, esa advertencia viaja junto con la cita.",
    ],
    vocab=[("testimonio", "relato de lo que una persona vivió"), ("inferencia", "conclusión apoyada en pistas del texto"), ("corte", "parte que se dejó fuera de un registro"), ("advertencia de alcance", "frase donde la fuente dice hasta dónde vale lo que cuenta")],
    worked=[
        W("Tres zonas", AUDIO + " Clasifica: «dejó de decir palabras por las burlas», «ahora se siente más segura», «el familiar es su abuelo».", ["La primera está dicha en el audio.", "La segunda tiene pista: volvió a intentarlo; es inferencia.", "La tercera no tiene pista y además fue cortada."], "Dicho; inferencia; no se puede saber."),
        W("Citar con su alcance", "Se quiere usar la frase de Dafne sobre el mural. ¿Cómo citarla sin exagerar?", ["Se nombra a la autora y el medio.", "Se conserva que es su experiencia.", "No se convierte en regla sobre los murales."], "Dafne Muñoz cuenta, en la radio de su liceo, que tras el mural de saludos volvió a intentar hablar; aclara que es su caso."),
    ],
    mistakes=[
        M("Rellenar el tramo cortado con lo que «seguro dijo».", "Es inventar palabras de otra persona y saltarse la falta de permiso.", "Escribe que hubo un corte y no lo completes."),
        M("Decir que Dafne «no sabe su lengua».", "Ella dice que la entiende y que le cuesta hablarla.", "Repite la distinción tal como la hace la fuente."),
    ],
    R=[
        ex("¿Quién grabó el audio de la radio del liceo Puente Largo?", "Dafne Muñoz", "La nota inicial la identifica como autora."),
        ex("Según Dafne, su dificultad está en: A) entender B) hablar C) escuchar la radio", "B", "Dice que entiende, pero le cuesta hablar."),
        ex("¿Qué actividad la hizo volver a intentarlo?", "El mural de saludos", "Ella lo menciona como cambio de este año."),
    ],
    C=[
        ex("«Las burlas pueden hacer que alguien deje de usar una lengua en público»: respecto del audio, ¿es dicho textual, inferencia prudente o invento?", "Inferencia prudente", "Se apoya en el caso y usa la palabra pueden."),
        ex("«Dafne se burló de otros» es: A) un dato del audio B) un invento sin apoyo C) una inferencia segura", "B", "El audio dice que se burlaron, no que ella lo hiciera."),
        ex("¿Qué frase del audio es la advertencia de alcance?", "«Eso me pasa a mí; no sé cómo es para otros»", "Con ella limita su testimonio a su caso."),
    ],
    A=[
        ex("Audio inventado de Tomás Lira: «En mi casa se habla poco, así que aprendo con una aplicación y con una vecina que me corrige». ¿Cuál es una inferencia prudente y no un dato dicho ni un invento? A) Tomás aprende con una aplicación y con una vecina B) A Tomás parece interesarle aprender la lengua C) La vecina de Tomás es profesora de la lengua", "B", "Nace de que busca dos apoyos, aunque él no lo declara."),
        ex("Un resumen dice: «Dafne perdió su lengua para siempre». ¿Qué parte del audio muestra que es falso?", "Volvió a intentarlo y todavía la entiende", "Nada indica una pérdida definitiva."),
        ex("Vas a transcribir un audio y hay una palabra que no se entiende. ¿Qué haces? A) escribo la palabra que suena más parecida para no dejar huecos B) marco [no se entiende] y consulto a quien grabó C) borro la oración completa para que el texto se lea sin interrupciones", "B", "Marcar la duda evita inventar."),
    ],
    Z=[
        ex("¿Por qué la radio cortó un tramo? Explica además por qué un lector no debe completarlo.", "Faltaba permiso para mencionar a un familiar; completarlo vulneraría ese límite e inventaría", "La nota de la radio entrega la razón."),
        ex("Un compañero concluye: «Los murales resuelven la vergüenza de hablar». ¿Cuál es el problema? A) que el audio no permite saber si el mural de saludos existió B) que convierte una experiencia en regla C) que Dafne no relaciona en ningún momento el mural con volver a hablar", "B", "Un solo testimonio no demuestra una regla."),
    ],
    D=[
        ex("¿Qué resumen del audio de Dafne conserva el alcance y no inventa? A) Dafne Muñoz cuenta que las burlas hacen que los estudiantes abandonen su lengua y que los murales la recuperan. B) Dafne Muñoz cuenta que dejó de decir palabras por burlas y lo reintentó tras un mural; aclara que habla por ella. C) Dafne Muñoz cuenta que ya habla con soltura la lengua de su abuela gracias al mural de saludos del liceo.", "B", "Incluye los hechos sin exagerar y mantiene la advertencia."),
        ex(f"Un glosario del curso anota {cita(8, 'rapa-nui', 'Haka roŋo')}. ¿Puedes asegurar con esa fila cómo se pronuncia?", "No", "La fila solo entrega significado y fuente."),
    ],
    context=[ex("En tu curso quieren grabar testimonios sobre idiomas. Una persona acepta hablar, pero no que suban el audio a internet. ¿Qué corresponde? A) subirlo a internet cambiando su nombre por otro B) usarlo solo como ella autorizó C) subir a internet solo un tramo corto que no parezca importante", "B", "El permiso define dónde puede circular.")],
    selfcheck=[
        ex("¿Cómo se anuncia una inferencia?", "Con expresiones como «se puede pensar que»", "Así no se confunde con lo dicho."),
        ex("¿Se completa un tramo cortado?", "No", "Se informa el corte sin inventar."),
        ex("¿Hablar poco una lengua hace menos valiosa a una persona?", "No", "La identidad no se mide por la fluidez."),
    ],
    task=T("Lee este audio inventado de Camila Reyes, grabado para la feria de ciencias con permiso escolar: «Saludo en dos lenguas porque en mi taller me enseñaron. No las hablo. Me gusta que la gente conteste». Haz una tabla con tres columnas (dicho, inferido, no se puede saber) y pon al menos una idea en cada una. Si prefieres, usa el audio de Dafne.", "Dicho: saluda en dos lenguas. Inferido: valora el intercambio. No se puede saber: cuáles son esas lenguas.", ["Las tres columnas tienen contenido correcto.", "La inferencia señala su pista.", "No se inventan lenguas ni palabras."], "Tabla de tres columnas.", "Mezclar inferencia con dato.", "Preguntar por cada inferencia en qué frase se apoya."),
    reinforce="Subraya en el audio de Dafne solo lo que ella dice haber vivido.",
    extend="Escribe dos preguntas respetuosas que harías a Dafne y que no pidan datos familiares.",
)

# ---------------------------------------------------------------- 3
LICEO = ("Caso inventado del liceo Puente Largo. Antes: los avisos solo en castellano; la clase de idiomas originarios era a las 17:00, cuando ya no pasaba el bus; en el recreo había burlas. "
         "Después: la clase pasó al horario regular, el centro de estudiantes acordó frenar las burlas y se invitó a hablantes, con pago por su trabajo, a revisar letreros bilingües.")

L(
    OA, 3, materials=MAT,
    use="Aprenderé a relacionar lengua, trato y decisiones de una comunidad escolar: qué favorece la interculturalidad y qué la frena.",
    prior=["Sé situar un caso y atribuir un testimonio.", "Sé distinguir una causa de una consecuencia."],
    explain=[
        "Una lengua se mantiene viva cuando hay personas que la usan, lugares donde usarla y ganas de transmitirla. Por eso las decisiones corrientes importan: un horario, un letrero, una burla o un apoyo pueden acercar o alejar a la gente de una lengua.",
        "Conviene distinguir tres niveles de respuesta ante la diversidad. Tolerar es permitir que exista sin interesarse. Mostrar es exhibirla en una fecha o un mural. Practicar la interculturalidad es relacionarse de ida y vuelta: compartir decisiones, reconocer el trabajo de quienes enseñan y cambiar reglas que perjudican a algunos.",
        "Para relacionar sin inventar, une cada efecto con una condición concreta del caso y usa expresiones prudentes: «pudo influir», «facilita», «dificulta». Que dos cosas ocurran juntas no prueba que una cause la otra; hay que mirar si el texto muestra cómo se conectan. También hay que preguntar quién decidió: si las personas hablantes no participan, la relación sigue siendo desigual.",
    ],
    vocab=[("reciprocidad", "relación en que ambas partes dan y reciben"), ("transmisión", "paso de una lengua o saber a otras personas"), ("condición", "circunstancia que facilita o dificulta algo"), ("bilingüe", "que usa dos lenguas")],
    worked=[
        W("Unir condición y efecto", LICEO + " ¿Qué efecto podía tener el horario de las 17:00?", ["El bus ya no pasaba a esa hora.", "Quienes dependían del bus no podían quedarse.", "Entonces el horario limitaba el acceso a la clase."], "El horario dificultaba que algunos asistieran; no demuestra que no les interesara."),
        W("Mostrar o practicar", "Un colegio pone banderines de muchos países un día al año y mantiene la prohibición de hablar otros idiomas en clases. ¿En qué nivel está?", ["Los banderines exhiben diversidad.", "La prohibición impide usar las lenguas.", "No hay relación de ida y vuelta."], "Muestra la diversidad, pero no practica la interculturalidad."),
    ],
    mistakes=[
        M("Creer que un acto anual basta para decir que hay interculturalidad.", "Mostrar no cambia el trato ni las decisiones de cada día.", "Pregunta qué cambia el resto del año y quién decide."),
        M("Explicar la baja asistencia con «no les interesa su lengua».", "El caso muestra un problema de transporte, no de interés.", "Busca primero las condiciones que el texto describe."),
    ],
    R=[
        ex("En Puente Largo, ¿a qué hora era antes la clase de idiomas originarios?", "A las 17:00", "El caso indica ese horario inicial."),
        ex("¿Qué acordó el centro de estudiantes?", "Frenar las burlas", "Es una de las medidas del caso."),
        ex("A las personas hablantes invitadas se les: A) paga por su trabajo B) pide que lo hagan gratis", "A", "El caso dice que hubo pago."),
    ],
    C=[
        ex("¿Qué es reciprocidad en el trato entre culturas? A) que una enseñe y la otra solo mire B) que ambas aporten, aprendan y decidan C) que todas hablen igual", "B", "La relación va en las dos direcciones."),
        ex("Ordena de menor a mayor relación: practicar, tolerar, mostrar.", "Tolerar, mostrar, practicar", "Solo practicar implica intercambio y decisiones."),
        ex("Pagar a quien revisa los letreros expresa: A) que el liceo pasa a ser dueño de lo que esa persona sabe B) reconocimiento de su saber y su trabajo C) que se desconfía de que revise bien si lo hace gratis", "B", "Valorar incluye reconocer el trabajo."),
    ],
    A=[
        ex("Clasifica en FACILITA o DIFICULTA: a) clase en horario regular b) burlas en el recreo c) letreros revisados por hablantes.", "a facilita, b dificulta, c facilita", "Cada condición acerca o aleja del uso."),
        ex("Un municipio inventado imprime folletos bilingües usando un traductor automático sin consultar a nadie. ¿Qué falla?", "No participan hablantes y el texto puede estar mal", "Falta validación y reciprocidad."),
        ex("Un taller de la lengua tenía 4 asistentes. Cambiaron a un día sin otras actividades y llegaron 11. ¿Qué frase es prudente? A) «El cambio de día prueba que antes nadie quería» B) «El cambio de día pudo facilitar la asistencia» C) «El día no tiene relación posible»", "B", "Reconoce una posible relación sin exagerarla."),
    ],
    Z=[
        ex("¿Por qué un letrero bilingüe puede favorecer la interculturalidad y aun así no bastar? A) porque solo sirve si todas las personas del liceo ya leen ambas lenguas B) porque da visibilidad, pero no asegura uso ni trato C) porque un letrero siempre perjudica a la lengua que queda escrita debajo", "B", "Es una condición entre varias."),
        ex("Tras los cambios hubo menos burlas y también cambió la dirección del liceo. Alguien afirma que la dirección lo logró todo. ¿Qué falta para sostenerlo?", "Información que muestre cómo la nueva dirección influyó", "Coincidir en el tiempo no prueba causa."),
    ],
    D=[
        ex("En una biblioteca inventada, los libros en lenguas originarias están guardados bajo llave. ¿Qué medida cambia directamente esa condición? A) anunciar en un mural que la biblioteca tiene esos libros B) ponerlos en estantes de préstamo C) comprar más ejemplares y guardarlos en el mismo mueble", "B", "Responde a la barrera descrita, que es el acceso."),
        ex("¿Qué decisión muestra más reciprocidad? A) la escuela diseña todo y avisa a los hablantes B) hablantes y escuela diseñan juntos el taller C) la escuela copia un taller de internet", "B", "Comparten la decisión desde el inicio."),
    ],
    context=[ex("El centro de padres quiere «celebrar la diversidad» con comida de varios lugares. Una apoderada propone además revisar que los avisos lleguen en un lenguaje que todos entiendan. ¿Qué aporta su propuesta? A) reemplaza la celebración por otra actividad que también dura un solo día B) cambia una práctica de todos los días C) demuestra que celebrar con comida perjudica a las familias del colegio", "B", "Pasa de mostrar a atender una barrera cotidiana.")],
    selfcheck=[
        ex("¿Un mural basta para practicar interculturalidad?", "No", "Hacen falta trato y decisiones compartidas."),
        ex("¿Qué expresión usar si no hay prueba de causa?", "«Pudo influir»", "Indica posibilidad y no certeza."),
        ex("¿Quién debe participar al escribir en una lengua originaria?", "Personas hablantes de esa lengua", "Evita errores y respeta su autoridad."),
    ],
    task=T("Haz un mapa de relaciones con el caso Puente Largo o con este otro inventado: «Sede Los Jazmines: el taller de lengua es en un segundo piso sin ascensor, la monitora no recibe pago y los vecinos jóvenes piden clases por videollamada». Dibuja tres condiciones, únelas con su efecto posible y propone un cambio.", "Piso sin ascensor → personas con movilidad reducida no llegan → usar una sala del primer piso.", ["Tres condiciones tomadas del caso.", "Cada efecto usa lenguaje prudente.", "El cambio responde a una condición."], "Mapa con flechas y propuesta.", "Atribuir todo a falta de interés.", "Pedir que señale la frase del caso que sostiene cada flecha."),
    reinforce="Vuelve al caso Puente Largo y empareja cada cambio con el problema que atiende.",
    extend="Piensa quién falta en las decisiones del caso y qué pregunta habría que hacerle.",
)

# ---------------------------------------------------------------- 4
OPINIONES = ("Opiniones inventadas recogidas en el liceo Puente Largo, con permiso de uso en clases. Matías Orellana: «Los letreros en dos lenguas me hicieron preguntar y aprendí que no todo se traduce palabra por palabra». "
             "Fernanda Salas: «Si solo ponemos letreros y no usamos las lenguas, queda como adorno».")

L(
    OA, 4, materials=MAT,
    use="Aprenderé a construir una respuesta propia sobre el valor de la diversidad, con razones, citas atribuidas y un límite.",
    prior=["Sé relacionar condiciones y efectos.", "Sé citar a una persona sin cambiar lo que dijo."],
    explain=[
        "Una respuesta atribuida combina mi postura con apoyos ajenos claramente señalados. Puede ordenarse en cuatro partes: postura (qué pienso), razón (por qué), apoyo (quién dijo qué y dónde) y límite (qué no puedo afirmar). Así el lector sabe qué es mío y qué es de otra persona.",
        "Para valorar la diversidad conviene dar razones concretas. «Es importante» no explica nada. En cambio, «permite que más personas participen en su propia manera de hablar» o «nos muestra que hay más de una forma de nombrar y ordenar las ideas» son razones que se pueden discutir.",
        "La cita textual va entre comillas y no se corrige ni se recorta para que diga otra cosa. La paráfrasis cambia las palabras pero conserva el sentido, y también lleva autoría. Si dos personas opinan distinto, se presentan ambas con justicia antes de responder.",
    ],
    vocab=[("postura", "lo que sostengo sobre un tema"), ("argumento", "razón que apoya una postura"), ("cita textual", "palabras exactas de otra persona, entre comillas"), ("paráfrasis", "idea ajena dicha con palabras propias y atribuida")],
    worked=[
        W("Armar la respuesta", OPINIONES + " Responde si los letreros bilingües valen la pena.", ["Postura: sí, como comienzo.", "Razón: pueden despertar preguntas y uso.", "Apoyo y límite: citar a Matías y recoger la objeción de Fernanda."], "Pienso que sí como comienzo, porque invitan a preguntar. Matías Orellana cuenta que así aprendió algo sobre traducir. Como advierte Fernanda Salas, sin uso quedan como adorno; no sé cuánto cambió el resto del liceo."),
        W("Corregir una cita", "Un borrador dice: Fernanda Salas opina que los letreros son «un adorno». ¿Está bien?", ["Se compara con su frase completa.", "Ella puso una condición: si no se usan las lenguas.", "Quitar la condición cambia el sentido."], "No. Debe decir que, según ella, quedan como adorno si no se usan las lenguas."),
    ],
    mistakes=[
        M("Escribir ideas de otra persona como si fueran propias.", "El lector no puede saber de dónde salieron.", "Nombra a quien lo dijo y usa comillas si copias sus palabras."),
        M("Defender la diversidad solo con «es bonita».", "No entrega una razón que se pueda examinar.", "Explica qué permite o qué evita en un caso concreto."),
    ],
    R=[
        ex("¿Qué aprendió Matías según su opinión?", "Que no todo se traduce palabra por palabra", "Lo dice después de contar que preguntó."),
        ex("¿Quién advierte sobre el riesgo del adorno?", "Fernanda Salas", "La segunda opinión es suya."),
        ex("Las cuatro partes de la respuesta son postura, razón, apoyo y ___.", "límite", "El límite cierra lo que no se afirma."),
    ],
    C=[
        ex("¿Cuál es una paráfrasis atribuida? A) Los letreros en dos lenguas sirven para que la gente haga preguntas B) Según Matías, los letreros lo llevaron a preguntar C) Matías dijo: «Los letreros en dos lenguas me hicieron preguntar»", "B", "Dice la idea con otras palabras y la atribuye; la que va entre comillas es cita textual."),
        ex("¿Cuál es una razón y no solo un elogio? A) «Es muy lindo ver el liceo con letreros de colores» B) «Permite que más estudiantes participen» C) «Me encanta la idea y creo que quedó preciosa»", "B", "Señala un efecto que puede discutirse."),
        ex("Verdadero o falso: puedo estar en parte de acuerdo con Fernanda y en parte con Matías.", "Verdadero", "Sus ideas no se excluyen del todo."),
    ],
    A=[
        ex("Ordena para formar un párrafo: (1) Por eso apoyo el cambio. (2) Creo que la clase en horario regular fue acertada. (3) Antes, según el caso, no pasaba el bus a esa hora. Escribe los números.", "2, 3, 1", "Va la postura, luego el apoyo y el cierre."),
        ex("Convierte en cita textual atribuida la idea de Fernanda.", "Fernanda Salas sostiene: «Si solo ponemos letreros y no usamos las lenguas, queda como adorno»", "Conserva las palabras exactas con su autora."),
        ex("Un borrador dice: «Todos los estudiantes aprendieron con los letreros». Corrígelo usando la fuente disponible.", "Matías Orellana cuenta que él aprendió a partir de los letreros", "Solo hay dato sobre una persona."),
    ],
    Z=[
        ex("¿Por qué incluir la objeción de Fernanda mejora una respuesta que apoya los letreros? A) porque demuestra que Matías se equivocó al contar lo que aprendió B) porque obliga a precisar la postura C) porque permite sostener la postura sin tener que dar razones propias", "B", "Muestra un límite real y hace más sólido el argumento."),
        ex("Dos finales posibles: A) «Así queda demostrado para todas las escuelas» B) «Con estas dos opiniones solo puedo hablar de lo que se vive en este liceo». ¿Cuál es adecuado y por qué?", "B, porque dos opiniones de un liceo no demuestran nada general", "El alcance coincide con las fuentes."),
    ],
    D=[
        ex(f"Un afiche cita: {cita(8, 'mapuzugun', 'Zugun')}. Un alumno escribe debajo: «esta palabra la usan todos los pueblos». ¿Qué corriges?", "La fila es del mapuzugun; no dice nada de otros pueblos", "Cada lengua se nombra y atribuye por separado."),
        ex("¿Qué límite es honesto para una respuesta basada solo en las dos opiniones? A) Estas dos opiniones muestran lo que piensa el liceo entero B) No sé qué piensan quienes no fueron consultados C) No puedo opinar porque Matías y Fernanda no dicen lo mismo", "B", "Reconoce las voces que faltan sin renunciar a opinar."),
    ],
    context=[ex("El consejo escolar pide tu opinión en un minuto sobre mantener los letreros. ¿Qué respuesta usarías? A) «Sí, obvio que hay que mantenerlos, porque son muy bonitos y a mí me gustan mucho así» B) «Sí, y usemos los saludos en actos: como dijo una compañera, sin uso son adorno» C) «Sí, porque todos los estudiantes del liceo opinan que gracias a ellos aprendieron las lenguas»", "B", "Da postura, propuesta y apoyo atribuido.")],
    selfcheck=[
        ex("En una respuesta, ¿cómo se marca que unas palabras exactas son de otra persona?", "Con comillas y su nombre", "Permite saber quién sostiene qué."),
        ex("¿Una paráfrasis necesita nombrar al autor?", "Sí", "La idea sigue siendo ajena."),
        ex("¿Qué pasa si recorto la condición de una frase?", "Cambia su sentido", "La cita deja de ser fiel."),
    ],
    task=T("Escribe una respuesta de 80 a 120 palabras a una de estas preguntas: (a) ¿Vale la pena que los avisos del liceo estén en dos lenguas? (b) ¿Debe la clase de lenguas estar en horario regular? Usa el caso Puente Largo, una de las dos opiniones y las cuatro partes.", "Apoyo (b): quienes dependían del bus no podían quedarse a las 17:00, así que el horario regular abre el acceso. No sé si todos quieren participar.", ["Postura clara.", "Al menos una razón concreta y un apoyo atribuido.", "Un límite escrito."], "Texto de cuatro partes.", "Citar sin autoría o generalizar.", "Pedir que marque cada una de las cuatro partes con un color."),
    reinforce="Completa en una línea cada parte: postura, razón, apoyo y límite.",
    extend="Escribe la réplica que podría hacer alguien en desacuerdo contigo y respóndela con respeto.",
)

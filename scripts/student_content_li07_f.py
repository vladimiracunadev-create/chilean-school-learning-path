"""Cuaderno del estudiante, 7.º básico, Lengua Indígena. OF F: lectura de textos tradicionales y actuales.

Todos los textos y autorías son inventados; no se nombra ninguna obra real.
"""
from __future__ import annotations

import itertools

from li_common import L, M, T, W, cita, ex

OA = "LI07 OF F"
MAT = "Lápiz y hojas. Los textos (inventados) están escritos en este cuaderno."


_LETRAS = itertools.cycle("ABCBACCABBCA")


def mc(q, ok, x, y, why):
    letra = next(_LETRAS)
    opciones = [x, y]
    opciones.insert("ABC".index(letra), ok)
    texto = " ".join(f"{k}) {o}" if o.endswith("?") else f"{k}) {o.rstrip('.')}." for k, o in zip("ABC", opciones))
    return ex(f"{q} {texto}", letra, why)


TA = ("Texto A (inventado). «Cómo nos organizamos con el canal». Transcripción de lo contado por Eliana Brito en 1995, publicada en un cuadernillo escolar de 2010 por Pablo Ortiz: "
      "«Antes de limpiar el canal, avisábamos casa por casa. El que no podía ir mandaba pan.»")
TB = ("Texto B (inventado). Columna de Javiera Millar en el diario escolar, 2024: «En mi barrio coordinamos la limpieza del canal por un grupo de mensajes. "
      "Creo que avisar casa por casa juntaba más gente, aunque no tengo datos.»")
TC = ("Texto C (inventado). Aviso de un taller, sin autor ni fecha: «Todos los pueblos originarios limpian canales en comunidad. Ven y vive la tradición.»")

L(
    OA, 1, materials=MAT,
    use="Aprenderé a situar un texto antes de leerlo: autor o narrador, quien transcribe, fecha, soporte y permiso. Sirve para saber qué clase de texto tengo y cuánto confiar.",
    prior=["Sé situar un relato oral.", "Sé distinguir narrador de registrador."],
    explain=[
        "Un texto «tradicional» suele venir de una transmisión oral que alguien puso por escrito; un texto actual puede haber sido escrito directamente por su autor o autora, hoy. Ambos tienen responsables que hay que identificar.",
        "Para situarlo, pregunta: quién lo contó o escribió, quién lo transcribió o publicó, cuándo, en qué soporte, para quién y con qué permiso. Si un dato no aparece, anótalo como faltante.",
        "Los textos de esta clase son inventados y no representan a un pueblo real. Leer textos propios de un pueblo requiere fuentes autorizadas y, si están en su lengua, apoyo de hablantes. Como dato citado: " + cita(7, "mapuzugun", "Werkün") + ".",
    ],
    vocab=[("transcripción", "paso de lo hablado a lo escrito"), ("autoría", "quién creó o contó el texto"), ("soporte", "dónde está publicado"), ("procedencia", "origen y recorrido del texto")],
    worked=[
        W("Situar el texto A", TA, ["Cuenta Eliana Brito (1995).", "Transcribe y publica Pablo Ortiz (2010), en un cuadernillo escolar."], "Es un relato oral transcrito, con dos responsables y dos fechas."),
        W("Datos faltantes", TC, ["No hay autor ni fecha.", "Tampoco fuente de la afirmación general."], "Procedencia desconocida; no sirve como evidencia."),
    ],
    mistakes=[
        M("Anotar 2010 como el año en que se contó.", "Es la fecha visible de la publicación.", "Distingue fecha de narración y de publicación."),
        M("Llamar tradicional a cualquier texto sin autor.", "La falta de firma parece antigüedad.", "Sin procedencia no se puede clasificar."),
    ],
    R=[
        ex(TA + " ¿Quién contó?", "Eliana Brito", "Es la narradora."),
        ex(TA + " ¿En qué año se publicó?", "2010", "Es la fecha del cuadernillo."),
        ex(TB + " ¿En qué soporte aparece?", "El diario escolar", "Lo dice el encabezado."),
    ],
    C=[
        mc(TA + " ¿Quién transcribió?", "Pablo Ortiz", "Eliana Brito", "Javiera Millar", "Él puso por escrito y publicó."),
        mc("¿Cuál texto es una columna de opinión actual?", "El texto B", "El texto A", "El texto C", "Es de 2024, firmado y expresa una opinión."),
        mc(TC + " ¿Cuál es su principal debilidad como fuente?", "No dice quién lo afirma ni cuándo", "Es muy corto", "Usa la palabra tradición para hablar de algo actual", "Sin responsable no se puede verificar."),
    ],
    A=[
        mc("Ficha (inventada): «Poema de Nadia Cruz, escrito y publicado por ella en su blog en 2023». ¿Hay transcriptor?", "No, ella lo escribió directamente", "Sí, el dueño de la plataforma del blog", "Sí, quien lea el poema en voz alta", "No hubo paso de lo oral a lo escrito por otra persona."),
        mc(TB + " ¿Cuál referencia está completa y correcta?", "Javiera Millar, columna, diario escolar, 2024", "Javiera Millar, cuadernillo escolar, 2010", "Pablo Ortiz, columna, diario escolar, 2024", "Reúne autora, tipo de texto, soporte y año."),
        mc(TA + " ¿Cuántos años pasaron entre lo contado y la publicación?", "15 años", "29 años", "14 años", "De 1995 a 2010 hay quince años."),
    ],
    Z=[
        mc(TA + " ¿Por qué importa saber que hubo un transcriptor?", "Porque al escribir pudo seleccionar o cambiar algo", "Porque el transcriptor es el verdadero autor del recuerdo", "Porque así el texto queda libre de cualquier permiso", "Lo escrito puede no ser idéntico a lo contado."),
        ex("Verdadero o falso: «Que un libro esté impreso basta para confiar en su procedencia».", "Falso", "Hay que revisar quién firma, su fuente y permiso."),
    ],
    D=[
        ex(TA + " " + TB + " Indica para cada dato A, B, AMBOS o NINGUNO: 1) hubo transcriptor; 2) tiene fecha de publicación; 3) informa un permiso.", "1 A; 2 ambos; 3 ninguno", "Los vacíos de permiso se registran en los dos."),
        mc(TC + " ¿Qué par de preguntas verifica autoría y respaldo?", "¿Quién lo escribió y en qué se basa para decir «todos»?", "¿Cuánto cuesta el taller, a qué hora empieza y quiénes pueden inscribirse en él?", "¿Qué letra usa el aviso y de qué tamaño es?", "Apuntan a lo que falta para confiar."),
    ],
    context=[
        mc("Para un trabajo debes citar un testimonio de experiencia. " + TC + " ¿Qué haces con este texto C?", "Descartarlo: no tiene autor, fecha ni fuente", "Usarlo: habla de todos los pueblos a la vez", "Usarlo: menciona una tradición y basta", "No se puede atribuir ni verificar."),
    ],
    selfcheck=[
        mc("Quien pone por escrito lo que otra persona contó es:", "quien transcribe", "quien narra", "quien lee", "Es una responsabilidad distinta de narrar."),
        ex("Verdadero o falso: «Un dato que no aparece se anota como no informado».", "Verdadero", "No se completa por suposición."),
        mc("Los textos A, B y C son:", "inventados para practicar", "testimonios de un pueblo real", "documentos históricos verificados", "No representan a ningún pueblo."),
    ],
    task=T("Completa la ficha de procedencia del texto A o del texto B e indica qué preguntarías antes de usarlo.",
           "Texto A: narra Brito 1995; transcribe Ortiz 2010; cuadernillo; permiso no informado. Preguntaría si ella autorizó la publicación.",
           ["datos correctos", "vacíos marcados", "pregunta pertinente"], ["ficha"], ["inventar un permiso"], "Revisar fechas y responsables."),
    reinforce="Di autor y fecha del texto B.",
    extend="Mira la portada de un libro escolar y anota sus datos de procedencia.",
)

L(
    OA, 2, materials=MAT,
    use="Aprenderé a leer comprensivamente: localizar información, inferir y declarar lo que el texto no permite concluir. Sirve para entender sin exagerar.",
    prior=["Sé situar un texto.", "Distingo dato e inferencia."],
    explain=[
        "Comprender es más que repetir. Primero se localiza lo explícito; luego se infiere, uniendo pistas; finalmente se evalúa si el texto alcanza para lo que alguien quiere concluir de él.",
        "Las palabras como «creo», «antes», «aunque» o «no tengo datos» orientan la lectura: muestran opinión, tiempo, contraste o límite. Saltarlas cambia el sentido.",
        "Cuando una lectura trae una palabra que no conoces, mira el contexto y una fuente confiable. Si es de una lengua originaria, no adivines su significado: usa un diccionario o consulta a un hablante, y declara si no lo pudiste confirmar.",
    ],
    vocab=[("explícito", "dicho directamente"), ("implícito", "que se deduce de pistas"), ("conector", "palabra que une ideas, como aunque"), ("concluir", "llegar a una afirmación a partir de datos")],
    worked=[
        W("Inferir con pistas", TA + " ¿Qué hacía quien no podía ir?", ["Lee: mandaba pan.", "Se infiere que aportaba de otro modo."], "Colaboraba con comida aunque no asistiera."),
        W("Atender al conector", TB + " ¿Qué efecto tiene «aunque no tengo datos»?", ["La autora opina que antes iba más gente.", "El conector pone un límite a esa opinión."], "La opinión queda sin comprobar."),
    ],
    mistakes=[
        M("Afirmar que antes iba más gente según el texto B.", "Se omite «creo» y el límite.", "Di que la autora lo cree."),
        M("Leer el texto A como si fuera de hoy.", "No se atiende a «antes».", "Marca las expresiones de tiempo."),
    ],
    R=[
        ex(TA + " ¿Cómo avisaban?", "Casa por casa", "Está dicho directamente."),
        ex(TB + " ¿Por qué medio coordinan ahora?", "Por un grupo de mensajes", "Es información explícita."),
        ex(TB + " ¿Qué palabra marca que es una opinión?", "«Creo»", "Introduce un juicio de la autora."),
    ],
    C=[
        mc(TA + " ¿Qué se infiere sobre la participación?", "Se esperaba que cada casa colaborara de algún modo", "Solo trabajaban quienes sabían hacer pan para los demás", "Nadie podía faltar", "Quien no iba enviaba pan."),
        mc(TB + " ¿Qué no puede concluirse?", "Que la gente participa menos con seguridad", "Que usan mensajes", "Que la autora tiene una opinión sobre la forma de avisar", "Ella declara no tener datos."),
        mc(TC + " ¿Qué conclusión no está respaldada?", "Que todos los pueblos limpian canales en comunidad", "Que hay una invitación", "Que el aviso invita a un taller y usa en él la palabra tradición", "No ofrece evidencia para «todos»."),
    ],
    A=[
        mc(TA + " ¿Qué resumen conserva idea y autora?", "Según Eliana Brito, se avisaba casa por casa y quien faltaba mandaba pan", "Según Eliana Brito, hoy se avisa casa por casa y todos asisten siempre", "Según Pablo Ortiz, faltar al canal estaba prohibido y se castigaba", "No cambia el tiempo ni agrega reglas."),
        mc("Texto (inventado): «La sede estaba oscura; aun así, empezaron a las siete». ¿Qué indica «aun así»?", "Que empezaron a pesar de la oscuridad", "Que empezaron porque estaba oscuro", "Que no empezaron por la oscuridad", "Es un conector de contraste."),
        mc("Texto (inventado): «Rosa apiló las sillas, apagó la luz y cerró con llave». ¿Qué se puede inferir?", "La actividad probablemente había terminado", "La actividad estaba a punto de comenzar", "Rosa es la dueña del edificio", "Las tres acciones son de cierre."),
    ],
    Z=[
        ex("Verdadero o falso: «Si un texto no menciona algo, queda demostrado que no ocurrió».", "Falso", "La ausencia de información no es una prueba."),
        mc(TA + " ¿Por qué no se sabe si hoy siguen avisando así?", "Porque el relato se refiere a «antes» y no al presente", "Porque no dice cuántas casas había en el lugar", "Porque quien transcribió no estaba en la limpieza", "La expresión de tiempo limita la conclusión."),
    ],
    D=[
        ex(TA + " Clasifica cada pregunta como EXPLÍCITA, de INFERENCIA o SIN RESPUESTA: 1) ¿cuántas casas había?; 2) ¿cómo avisaban?; 3) ¿era importante que cada casa aportara?", "1 sin respuesta; 2 explícita; 3 inferencia", "Son los tres niveles de lectura."),
        mc(TB + " ¿Cómo convertir la idea de la autora en algo comprobable?", "Contar asistentes con cada forma de aviso y comparar", "Repetir su opinión con más seguridad en otra columna", "Preguntar a una sola persona si le gustan los mensajes", "Una hipótesis se comprueba con datos."),
    ],
    context=[
        mc("Un compañero lee el texto B y publica «Comprobado: los mensajes dañan la comunidad». ¿Qué le dices?", "El texto da una opinión sin datos y no habla de daño", "Está comprobado, porque salió en el diario escolar", "Es correcto, pero faltó decir que ocurre en todas partes", "La conclusión excede lo leído."),
    ],
    selfcheck=[
        mc("Lo que el texto dice directamente es información:", "explícita", "implícita", "inventada", "No requiere deducirse."),
        ex("Verdadero o falso: «Palabras como “creo” y “aunque” se pueden saltar sin que cambie el sentido».", "Falso", "Marcan opinión y contraste."),
        mc("Ante una palabra de una lengua originaria que no conozco:", "consulto una fuente o a un hablante", "adivino por cómo suena", "la reemplazo por otra parecida", "Adivinar difunde errores."),
    ],
    task=T("Con los textos A y B haz tres columnas: explícito, inferido, no se puede saber. Dos filas por texto.",
           "A explícito: aviso casa por casa; inferido: colaboraban; no se sabe: cuántos. B explícito: mensajes; inferido: hay barrio coordinado; no se sabe: asistencia.",
           ["clasifica bien", "justifica inferencias", "declara vacíos"], ["tabla"], ["tomar opinión como dato"], "Pedir la palabra clave que apoya cada inferencia."),
    reinforce="Subraya las expresiones de tiempo y opinión.",
    extend="Escribe un cuarto texto inventado que sí responda cuánta gente participaba, indicando su fuente inventada.",
)

L(
    OA, 3, materials=MAT,
    use="Aprenderé a relacionar un texto con su contexto, su propósito y otros textos. Sirve para entender por qué dice lo que dice.",
    prior=["Sé comprender un texto con límites.", "Sé comparar."],
    explain=[
        "Los textos se escriben para algo: guardar una memoria, opinar, informar, invitar o vender. El propósito influye en lo que se incluye y se deja fuera.",
        "Dos textos sobre un mismo asunto pueden complementarse, contradecirse o hablar de tiempos distintos. Relacionarlos no es mezclarlos: se mantiene qué viene de cada uno.",
        "El contexto incluye quién escribe, para quién y en qué momento. Un texto actual de una persona de un pueblo no tiene por qué hablar del campo ni del pasado; puede tratar de estudios, trabajo, música, ciudad o tecnología, como cualquier otro.",
    ],
    vocab=[("propósito del texto", "para qué fue escrito"), ("contexto", "circunstancias de producción"), ("complementar", "agregar información compatible"), ("contradecir", "afirmar algo incompatible")],
    worked=[
        W("Reconocer el propósito", TC, ["Dice «Ven y vive la tradición».", "Busca que la gente asista."], "Es una invitación; usa «todos» para convencer."),
        W("Relacionar A y B", TA + " " + TB, ["Ambos hablan de organizar la limpieza.", "Difieren en el medio de aviso y en el tiempo."], "Se complementan al mostrar dos momentos, sin probar cuál reúne más."),
    ],
    mistakes=[
        M("Fundir A y B en «siempre avisan casa por casa y por mensaje».", "Se pierde el tiempo de cada uno.", "Indica qué viene de cada texto."),
        M("Creer que un texto actual de un autor indígena debe hablar del pasado.", "Es un estereotipo.", "Considera cualquier tema actual."),
    ],
    R=[
        ex(TC + " ¿Cuál es el propósito?", "Invitar a un taller", "Llama a asistir."),
        ex(TB + " ¿Quién escribe y en qué año?", "Javiera Millar en 2024", "Es el contexto básico."),
        ex("¿Qué relación hay entre dos textos que afirman cosas incompatibles?", "Se contradicen", "No pueden ser ambas ciertas igual."),
    ],
    C=[
        mc("¿Qué texto busca principalmente guardar una memoria?", "El texto A, una transcripción de lo que se recordaba", "El texto C, un aviso que habla de vivir la tradición", "Ninguno puede guardar memoria", "Recoge cómo se hacía antes."),
        mc(TA + " " + TB + " ¿Qué relación tienen?", "Tratan el mismo asunto en momentos distintos", "Se copian palabra por palabra", "Cuentan el mismo día desde dos puntos de vista", "Comparten la limpieza del canal."),
        mc("Un poema actual sobre un viaje en metro, de una autora indígena inventada, ¿qué muestra?", "Que sus temas pueden ser de la vida urbana de hoy", "Que no es de verdad indígena", "Que dejó atrás su cultura y por eso ahora escribe sobre la ciudad", "La autoría no limita los temas."),
    ],
    A=[
        mc("Texto D (inventado): «Se arrienda sede, consultar precio». ¿Cuál es su propósito y destinatario?", "Ofrecer un arriendo a posibles interesados", "Recordar una historia a los antiguos socios", "Opinar sobre el precio para las autoridades", "Es un anuncio dirigido a clientes."),
        mc(TA + " Texto E (inventado): «En 1995 no se avisaba para limpiar el canal; cada uno llegaba solo». ¿Qué relación hay con el texto A?", "Se contradicen sobre cómo se convocaba", "Se complementan sin ninguna diferencia", "Hablan de asuntos sin vínculo", "Afirman cosas incompatibles sobre lo mismo."),
        mc(TB + " ¿Qué dato de contexto ayuda a entender que mencione mensajes?", "Se escribe en 2024 sobre un barrio que usa ese medio", "Se escribe en un diario que solo publica avisos", "La autora transcribe un recuerdo de 1995", "El momento y la situación explican el medio."),
    ],
    Z=[
        mc("Los textos A y E se contradicen. ¿Qué haces antes de decidir?", "Revisar procedencia y buscar otras fuentes", "Elegir el que está mejor redactado", "Unirlos en una sola versión intermedia", "No basta con preferir uno."),
        ex(TC + " Verdadero o falso: «La palabra “todos” del aviso queda demostrada porque sirve para invitar».", "Falso", "Un propósito persuasivo no prueba la generalización."),
    ],
    D=[
        ex(TA + " " + TB + " Clasifica como COMPARTEN o DIFIEREN: 1) asunto del canal; 2) forma de aviso; 3) época; 4) tipo de texto.", "1 comparten; 2, 3 y 4 difieren", "Relacionar no es mezclar."),
        mc("¿Cuál texto actual (inventado) muestra un tema urbano y declara su propósito?", "«Grabo el sonido del bus al salir». Propósito: compartir una experiencia", "«Antiguamente el campo era silencioso». Propósito: no se declara", "«Todos los jóvenes extrañan el campo». Propósito: informar un hecho", "Habla del presente en la ciudad y dice para qué."),
    ],
    context=[
        mc("La biblioteca arma un estante «textos de pueblos originarios» solo con relatos antiguos. ¿Qué sugieres?", "Sumar textos actuales de autoría verificada y temas variados", "Dejarlo así, porque solamente los relatos antiguos muestran lo auténtico de un pueblo", "Agregar textos sin autor que hablen del pasado", "La producción también es contemporánea."),
    ],
    selfcheck=[
        mc("Invitar, opinar o guardar memoria son:", "propósitos de un texto", "soportes de un texto", "autorías de un texto", "Dicen para qué se escribió."),
        ex("Verdadero o falso: «Al relacionar dos textos conviene mantener qué afirma cada uno».", "Verdadero", "Así no se mezclan las fuentes."),
        mc("Un texto actual de una persona de un pueblo indígena:", "puede tratar cualquier tema", "debe hablar del pasado", "debe hablar del campo", "La autoría no limita los temas."),
    ],
    task=T("Relaciona los textos A, B y C en un cuadro: propósito, contexto y una relación entre ellos.",
           "A: guardar memoria; B: opinar; C: invitar. C generaliza lo que A cuenta de un solo grupo.",
           ["propósitos justificados", "relación explícita", "sin mezclar fuentes"], ["cuadro"], ["dar la generalización por cierta"], "Pedir la frase que revela cada propósito."),
    reinforce="Escribe el propósito de cada texto en una palabra.",
    extend="Agrega un texto de otro propósito, como una receta escolar, y compáralo.",
)

L(
    OA, 4, materials=MAT,
    use="Aprenderé a responder a una lectura con citas correctas y mi interpretación separada. Sirve para comentar un texto sin atribuirle lo que no dice.",
    prior=["Sé relacionar textos.", "Sé citar a un autor."],
    explain=[
        "Una cita textual copia las palabras exactas, entre comillas. Una paráfrasis las dice con tus palabras, sin cambiar el sentido. En ambas se nombra autor y, si se puede, año y soporte.",
        "Después de citar viene tu parte: «esto me hace pensar que…». Esa frontera permite que quien lee sepa qué afirmó el autor y qué agregas tú. El diccionario registra " + cita(7, "quechua", "Chaninchay") + "; comentar con cuidado es una forma escolar de valorar un texto, sin que la glosa diga más que eso.",
        "Los textos de un pueblo pueden tener condiciones de circulación. Además de citar, hay que revisar si está permitido copiar, compartir o adaptar: " + cita(7, "rapa-nui", "Ha'ati'a") + ".",
    ],
    vocab=[("cita textual", "palabras exactas entre comillas"), ("paráfrasis", "la misma idea con otras palabras"), ("interpretación", "lectura propia justificada"), ("condición de uso", "lo que se permite hacer con un texto")],
    worked=[
        W("Citar y comentar", TA + " Comenta la colaboración.", ["Cita: «El que no podía ir mandaba pan».", "Comentario propio: había más de una forma de aportar."], "Eliana Brito cuenta que «el que no podía ir mandaba pan»; me parece que se aceptaban distintos aportes."),
        W("Parafrasear", TB + " Parafrasea la opinión.", ["Conserva que es una creencia.", "Conserva que no hay datos."], "Millar supone que el aviso de puerta en puerta reunía a más personas, pero reconoce que no lo ha comprobado."),
    ],
    mistakes=[
        M("Poner entre comillas una frase que reescribiste.", "Se cree que las comillas solo destacan.", "Usa comillas solo para palabras exactas."),
        M("Parafrasear quitando la duda.", "Se busca una idea más fuerte.", "Mantén «cree» o «supone»."),
    ],
    R=[
        ex("¿Qué signos marcan una cita textual?", "Las comillas", "Indican palabras exactas."),
        ex("¿Qué nombre recibe decir la idea con otras palabras?", "Paráfrasis", "Mantiene el sentido."),
        ex(TA + " Copia textualmente cómo avisaban.", "«avisábamos casa por casa»", "Son las palabras del texto."),
    ],
    C=[
        mc(TB + " ¿Cuál paráfrasis es fiel?", "La autora cree que el aviso antiguo juntaba más gente, sin tener datos", "La autora demostró con su experiencia que antes iba mucha más gente a limpiar el canal", "La autora prefiere no limpiar el canal", "Conserva opinión y límite."),
        mc("¿Cuál separa texto e interpretación?", "Brito cuenta que mandaban pan; yo interpreto que era una manera de colaborar", "Mandar pan era una obligación sagrada", "El texto de Brito prueba sin ninguna duda que ellos eran los vecinos más solidarios de todos", "Marca quién dice cada cosa."),
        mc("Un texto dice «prohibido copiar». ¿Puedes pegarlo completo en tu afiche nombrando al autor?", "No, la atribución no reemplaza el permiso", "Sí, porque nombrar al autor equivale a tener su permiso", "Sí, si cambio la letra", "Respetar la condición de uso es obligatorio."),
    ],
    A=[
        mc("El texto dice: «El que no podía ir mandaba pan». ¿Cuál cita textual es correcta?", "Brito cuenta: «El que no podía ir mandaba pan»", "Brito cuenta: «Quien faltaba enviaba pan»", "Brito cuenta: «El que no quería ir mandaba pan»", "Entre comillas van las palabras exactas."),
        mc(TA + " ¿Cuál paráfrasis de la primera oración es fiel?", "Brito relata que antes de limpiar se avisaba en cada hogar", "Brito relata que después de limpiar se visitaba cada hogar", "Brito dice «antes se avisaba a gritos en cada esquina»", "Cambia las palabras sin cambiar el sentido."),
        ex("Completa la referencia del texto B: «Según ___, en ___ (año ___)». Datos: " + TB, "Javiera Millar; el diario escolar; 2024", "Nombra autora, soporte y fecha."),
    ],
    Z=[
        ex("Verdadero o falso: «Decir “yo interpreto” hace creer que la idea es del autor del texto».", "Falso", "Justamente separa la lectura propia de lo que dijo el autor."),
        mc("El texto dice: «No creo que antes fuera peor». Alguien cita: «antes fuera peor». ¿Qué error comete?", "Recorta la cita y le invierte el sentido", "Agrega una fecha que no estaba", "Usa paráfrasis en vez de comillas", "El recorte debe respetar la idea original."),
    ],
    D=[
        mc(TB + " ¿Qué comentario tiene cita exacta, interpretación marcada y pregunta?", "Millar escribe «no tengo datos»; interpreto honestidad. ¿Cómo medirlo?", "Millar escribe «tengo muchos datos»; interpreto certeza. ¿Quién lo duda?", "Millar demuestra que antes iba más gente; eso está claro para cualquiera.", "La cita coincide con el texto y separa la lectura propia."),
        mc("¿Qué solicitud pide bien permiso para adaptar el cuadernillo (inventado) como historieta?", "¿Autoriza adaptarlo en la escuela, citando a narradora y transcriptor?", "Ya hicimos la historieta citando a todos; le avisamos por si desea verla cuando se publique", "¿Le gustan las historietas que hacen en la escuela?", "Pide un permiso concreto antes de actuar y atribuye."),
    ],
    context=[
        mc("Quieres citar el texto C en el diario mural como prueba de cómo viven los pueblos. " + TC + " ¿Qué haces?", "No usarlo como prueba: generaliza y no tiene autor", "Usarlo entre comillas, porque así queda atribuido", "Parafrasearlo para que suene menos tajante", "Citar no mejora una fuente débil."),
    ],
    selfcheck=[
        mc("Las comillas de una cita textual encierran:", "las palabras exactas", "tu resumen de la idea", "tu opinión sobre el autor", "Se verifican contra el original."),
        ex("Verdadero o falso: «Una paráfrasis puede quitar la duda que tenía el autor si así queda más clara».", "Falso", "Debe conservar el sentido, incluida la duda."),
        mc("Antes de copiar completo un texto, además de citar, reviso:", "la condición de uso o permiso", "el número de líneas y de párrafos que tiene", "el color del soporte", "Atribuir no basta."),
    ],
    task=T("Escribe un comentario de lectura (6 a 8 líneas) sobre el texto A o B con una cita, una paráfrasis, tu interpretación y una pregunta.",
           "Millar (2024) escribe «no tengo datos»; en otras palabras, no puede probar su idea. Pienso que es honesta. ¿Cómo comprobarlo?",
           ["cita exacta", "paráfrasis fiel", "interpretación marcada"], ["comentario"], ["comillas en frases modificadas"], "Comparar cada cita con el original."),
    reinforce="Escribe solo la cita con su autor.",
    extend="Haz una segunda interpretación posible del mismo fragmento.",
)

L(
    OA, 5, materials=MAT,
    use="Aprenderé a contrastar un texto tradicional y uno actual sin decidir cuál vale más. Sirve para leer cómo cambian las voces y los medios.",
    prior=["Sé citar y parafrasear.", "Sé relacionar textos."],
    explain=[
        "Contrastar lecturas es mirar ambas con las mismas preguntas: quién habla, de qué tiempo, con qué forma, para quién y con qué propósito. Después se ven semejanzas y diferencias.",
        "Un texto transcrito puede conservar marcas de la oralidad, como frases cortas o repeticiones; un texto escrito directamente puede ordenar ideas con conectores. Ninguna forma es más correcta que la otra.",
        "El contraste tampoco autoriza a concluir que un pueblo «antes era así y ahora es así»: dos textos muestran dos voces, no la historia completa. Para afirmar un cambio general hacen falta muchas fuentes y la palabra de quienes lo viven.",
    ],
    vocab=[("marca de oralidad", "rasgo del habla que queda en el escrito"), ("contraste", "comparación de dos textos"), ("fuente suficiente", "evidencia que alcanza para una conclusión"), ("voz", "persona o punto de vista que habla en el texto")],
    worked=[
        W("Contrastar forma", TA + " " + TB, ["A: frases breves contadas en plural.", "B: opinión en primera persona con el conector «aunque»."], "A relata un recuerdo; B argumenta con una reserva."),
        W("Conclusión prudente", "«El barrio cambió del aviso en persona al teléfono».", ["Son dos textos de personas y fechas distintas.", "No sabemos si hablan del mismo barrio."], "Solo se puede decir que A recuerda avisos en persona y B describe mensajes."),
    ],
    mistakes=[
        M("Decir que el texto B está mejor escrito que el A.", "Se juzga la oralidad con reglas de la columna.", "Describe la forma y su propósito."),
        M("Concluir un cambio de todo un pueblo con dos textos.", "Parece una historia completa.", "Acota la conclusión a las voces leídas."),
    ],
    R=[
        ex(TA + " ¿Está en primera persona del plural o del singular? Escribe el verbo que lo muestra.", "Del plural: «avisábamos»", "La terminación indica «nosotros»."),
        ex(TB + " ¿Con qué verbo en primera persona del singular comienza la segunda oración?", "«Creo»", "Habla la autora desde sí."),
        ex("¿Cuál texto fue contado oralmente antes de escribirse?", "El texto A", "Es una transcripción."),
    ],
    C=[
        mc("¿Qué contraste no jerarquiza?", "A relata un recuerdo y B expone una opinión", "A es primitivo y B es moderno", "B está mejor construido porque usa conectores", "Describe funciones distintas."),
        mc("¿Qué haría falta para afirmar un cambio general en un pueblo?", "Muchas fuentes y la voz de quienes lo viven", "Un solo texto antiguo", "La opinión bien argumentada de un solo lector atento", "Una conclusión amplia pide evidencia amplia."),
        mc(TA + " " + TB + " ¿Qué comparten?", "La preocupación por organizar la limpieza del canal", "La misma persona que transcribe y publica", "La misma fecha en que cada uno fue publicado por escrito", "El asunto es común."),
    ],
    A=[
        mc(TA + " " + TB + " ¿Cuál oración completa bien «Ambos textos…, pero…»?", "hablan del canal; A recuerda cómo se hacía y B opina", "hablan del canal; A opina sobre el hoy y B recuerda 1995", "son columnas; A es de 2024 y B es una transcripción", "Reúne semejanza y diferencia sin cruzar los textos."),
        mc("¿Cuál reescritura de «El texto oral es desordenado» no jerarquiza?", "El texto transcrito usa frases breves", "El texto transcrito está peor escrito", "El texto transcrito necesita mejorar", "Describe un rasgo observable."),
        mc("¿Qué pregunta común se puede responder con los textos A y B?", "¿Cómo se convoca a las personas?", "¿Cuánta gente asistió cada año?", "¿Qué opina Brito de los mensajes?", "Ambos dan datos sobre el aviso."),
    ],
    Z=[
        ex("Verdadero o falso: «El texto B demuestra que Javiera conoce el relato de Eliana».", "Falso", "B no lo menciona."),
        mc("Alguien prefiere el texto A «porque es más antiguo». ¿Qué respuesta es correcta?", "La antigüedad no decide su valor ni su exactitud", "Tiene razón: lo antiguo es siempre más fiel", "Debe preferir B: lo nuevo es siempre más exacto", "Cada texto se evalúa por procedencia y propósito."),
    ],
    D=[
        ex(TA + " " + TB + " Une cada criterio (1 voz; 2 tiempo en que se cuenta; 3 propósito) con su dato: a) 1995 y 2024; b) recordar y reflexionar; c) «nosotros» y «yo».", "1-c; 2-a; 3-b", "Los mismos criterios se aplican a ambos."),
        mc("¿Qué conclusión contrasta A y B sin exceder lo leído?", "A recuerda avisos en persona; B describe mensajes y duda sobre la asistencia", "Todo el pueblo pasó de avisar en persona a usar mensajes y participa menos", "El barrio progresó, porque ahora los mensajes reemplazan las visitas lentas", "Se limita a dos voces, sin generalizar ni jerarquizar."),
    ],
    context=[
        mc("En una exposición ponen A bajo «Antes» y B bajo «El progreso». ¿Qué título propones para B?", "Una voz de 2024", "Lo moderno y mejor", "Cómo viven todos hoy", "«Progreso» o «mejor» jerarquizan y «todos» generaliza."),
    ],
    selfcheck=[
        mc("Para contrastar dos textos uso:", "las mismas preguntas en ambos", "preguntas favorables al que prefiero", "solo preguntas sobre el más nuevo", "Hace justa la comparación."),
        ex("Verdadero o falso: «Dos textos bastan para contar la historia completa de un pueblo».", "Falso", "Muestran dos voces; se necesitan muchas fuentes."),
        mc("Las frases breves de un texto transcrito:", "pueden ser marcas de la oralidad", "prueban que está mal escrito", "muestran que es falso", "Es un rasgo de forma, no un defecto."),
    ],
    task=T("Contrasta los textos A y B con una tabla de cuatro criterios y redacta una conclusión prudente; indica qué otra fuente buscarías para saber más.",
           "Voz: nosotros / yo; época: 1995 contado / 2024; forma: relato / opinión; propósito: recordar / reflexionar. Fuente extra: preguntar a vecinos con permiso.",
           ["criterios comunes", "conclusión acotada", "propone fuente"], ["tabla y conclusión"], ["jerarquizar o generalizar"], "Señalar adjetivos de valor y pedir descripciones."),
    reinforce="Escribe una semejanza y una diferencia.",
    extend="Escribe un texto F (inventado) que cuente el mismo asunto como noticia y agrégalo al contraste.",
)

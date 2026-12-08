"""Cuaderno, 8.º básico, Lengua Indígena. OF H: escritura sobre cultura y lengua en contexto intercultural.

Casos, personas y textos inventados. Se escribe en castellano; no se construyen oraciones en lengua originaria.
"""
from __future__ import annotations

from li_common import L, T, W, M, ex, arith, cita

OA = "LI08 OF H"
MAT = "Lápiz, hojas y los datos escritos en este cuaderno."

ENCARGO = ("Encargo inventado: la revista del liceo Los Ciruelos pide un texto sobre el taller de lengua que funciona los jueves. Lectores: estudiantes y apoderados. "
           "Datos disponibles: lo dirige Paulina Reyes (educadora inventada); asisten 14 personas; Paulina autoriza contar horario y actividades, pero no publicar los audios.")

# ---------------------------------------------------------------- 1
L(
    OA, 1, materials=MAT,
    use="Aprenderé a planificar un texto situando el tema: propósito, lector, fuentes, permisos y límites, antes de escribir la primera línea.",
    prior=["Sé identificar autoría y permiso.", "Sé que un texto se escribe para alguien."],
    explain=[
        "Escribir sobre cultura y lengua exige decidir primero la situación de escritura: para qué escribo (informar, argumentar, invitar), quién me leerá, qué género conviene (noticia, columna, afiche, carta) y qué sé de verdad.",
        "Luego se sitúa el tema. No se escribe sobre «los indígenas» en general, sino sobre algo delimitado: un taller, una biblioteca, una experiencia contada por alguien. Hay que anotar fuente, permiso y límite de cada dato, porque quien escribe responde por lo que publica.",
        "En un contexto intercultural el lector puede no saber nada del tema o saber mucho más que yo. Por eso conviene explicar sin simplificar en exceso, no presentar como exótico lo que para otros es cotidiano y no escribir palabras de una lengua que no puedo respaldar. Valorar una lengua en un texto es mostrar para qué sirve a quienes la usan o la aprenden.",
    ],
    vocab=[("propósito", "para qué se escribe"), ("destinatario", "quien leerá el texto"), ("género", "tipo de texto según su función y forma"), ("delimitar", "reducir el tema a algo concreto")],
    worked=[
        W("Plan de escritura", ENCARGO, ["Propósito: informar e invitar a conocer.", "Lectores y género: estudiantes y apoderados; noticia breve.", "Datos permitidos: horario, actividades, responsable y asistencia."], "Noticia breve para la revista, con datos autorizados y sin audios."),
        W("Delimitar el tema", "Convierte «La cultura indígena» en un tema escribible.", ["El tema es demasiado amplio.", "Se escoge un lugar, un grupo y un aspecto.", "Se comprueba que haya fuente."], "«Cómo funciona el taller de lengua de los jueves en el liceo Los Ciruelos»."),
    ],
    mistakes=[
        M("Empezar a escribir sin saber quién va a leer.", "El vocabulario y las explicaciones dependen del lector.", "Anota el destinatario en la primera línea del plan."),
        M("Prometer en el título «Todo sobre la lengua».", "Ningún texto breve ni una sola fuente lo cubre.", "Pon un título del tamaño de tus datos."),
    ],
    R=[
        ex("¿Qué día funciona el taller del encargo?", "Los jueves", "Está en la primera oración del encargo."),
        ex("¿Qué no autorizó publicar Paulina Reyes?", "Los audios", "Es el límite declarado."),
        ex("Los destinatarios son: A) turistas de paso B) estudiantes y apoderados C) solo docentes del liceo", "B", "El encargo los nombra."),
    ],
    C=[
        ex("¿Qué propósito tiene un afiche con «Ven al taller, jueves 16:00»? A) argumentar B) invitar C) narrar", "B", "Busca que el lector asista."),
        ex("¿Cuál tema está mejor delimitado? A) las lenguas que se hablan en todo el mundo B) el préstamo de libros bilingües en el liceo C) la cultura y su importancia para las personas", "B", "Indica qué, dónde y un aspecto."),
        ex("Para defender que el taller siga en horario regular conviene un texto: A) argumentativo B) una receta C) una lista de útiles", "A", "Hay que sostener una postura."),
    ],
    A=[
        ex("Encargo: «Invitar a los vecinos a la muestra de la biblioteca el sábado». ¿Qué plan le corresponde? A) Propósito: argumentar; destinatario: dirección; género: columna B) Propósito: invitar; destinatario: vecinos; género: afiche C) Propósito: narrar; destinatario: vecinos; género: cuento", "B", "Cada dato se deduce del encargo."),
        ex("¿Qué dato falta en el encargo del taller para publicar una invitación útil? A) la hora B) el nombre de la revista C) el día", "A", "Se conoce el día pero no la hora."),
        ex("Un autor quiere poner una palabra que «escuchó una vez». ¿Qué corresponde en su plan?", "Verificarla con una fuente o no usarla", "No se publica lo que no se puede respaldar."),
    ],
    Z=[
        ex("¿Por qué el permiso se anota en el plan y no después de publicar? A) porque así la fuente ya no puede retirar lo que autorizó antes B) porque decide qué puede entrar en el texto C) porque la revista solo revisa la ortografía de los permisos", "B", "Después ya no se puede deshacer la difusión."),
        ex("¿Por qué presentar el taller como «una curiosidad exótica» daña el propósito intercultural? A) porque el texto queda demasiado largo para una revista escolar B) porque trata como extraño algo cotidiano para otros C) porque obliga a escribir todo el texto en una lengua originaria", "B", "Aleja en vez de relacionar."),
    ],
    D=[
        ex("¿Qué título del encargo está delimitado y no exagera? A) «Todo sobre las lenguas originarias» B) «Los jueves hay taller en Los Ciruelos» C) «El taller que enseña a hablar a todos»", "B", "Dice lo que los datos sostienen."),
        arith("En la revista caben 150 palabras. El título usa 8 y el pie de foto 12. ¿Cuántas quedan para el cuerpo si todo cuenta?", "150-8-12", "Se descuentan título y pie del total."),
    ],
    context=[ex("Te piden «un reportaje sobre pueblos originarios» para mañana y solo tienes la ficha del taller. ¿Qué haces? A) completar con lo que recuerdas B) proponer acotar el tema al taller C) copiar de un sitio sin autor", "B", "Escribes sobre lo que puedes sostener.")],
    selfcheck=[
        ex("¿Qué decido antes de escribir?", "Propósito, lector, género, fuentes y límites", "Forman la situación de escritura."),
        ex("¿Puedo publicar un dato sin permiso si es interesante?", "No", "El interés no reemplaza la autorización."),
        ex("¿Un tema delimitado es mejor que uno enorme?", "Sí", "Permite escribir con respaldo."),
    ],
    task=T("Escribe el plan (propósito, destinatario, género, tres datos, fuente, permiso y límite) para uno de estos encargos inventados: (a) la noticia sobre el taller de Los Ciruelos; (b) «La biblioteca de Villa Norte presta desde marzo diez libros bilingües; lo informa el bibliotecario Hugo Paz, que autoriza citarlo y pide no fotografiar a lectores».", "(b) Informar a estudiantes con una noticia: diez libros, préstamo desde marzo; límite: sin fotos de lectores.", ["Están los siete elementos.", "Los datos vienen del encargo.", "El género calza con el propósito."], "Plan de escritura.", "Agregar datos de memoria.", "Pedir que marque cada dato con su fuente."),
    reinforce="Responde en tres líneas: ¿para qué?, ¿para quién?, ¿con qué datos?",
    extend="Adapta el mismo plan para niños de 3.º básico y anota qué cambia.",
)

# ---------------------------------------------------------------- 2
INSUMO = ("Insumo inventado. Entrevista a Paulina Reyes, autorizada para la revista: «En el taller escuchamos, jugamos y preguntamos. No prometemos que alguien hable en un semestre. "
          "Yo enseño lo que sé de mi variante; otras personas pueden decirlo distinto.»")

L(
    OA, 2, materials=MAT,
    use="Aprenderé a leer mis fuentes con límites antes de escribir: tomar notas fieles, parafrasear y no estirar lo que dicen.",
    prior=["Sé planificar un texto.", "Sé distinguir cita y paráfrasis."],
    explain=[
        "Un buen texto depende de buenas notas. Al leer una fuente conviene separar tres tipos: cita (palabras exactas, entre comillas), paráfrasis (la idea con mis palabras) e idea mía (comentario o pregunta). Marcarlas con C, P y YO evita confusiones al redactar.",
        "Parafrasear no es cambiar una palabra por un sinónimo ni mejorar lo que alguien dijo. «No prometemos que alguien hable en un semestre» no puede convertirse en «el taller enseña a hablar» ni en «el taller no enseña nada».",
        "Cuando una fuente habla de su variante, se respeta: variante es la manera particular en que se usa una lengua en un lugar o grupo. No se presenta como la única correcta ni se corrige con otra encontrada en internet. Si dos fuentes difieren, se informa y se consulta, sin declarar que una está mal.",
    ],
    vocab=[("nota", "registro breve de lo leído o escuchado"), ("paráfrasis", "idea ajena con palabras propias y atribuida"), ("variante", "manera particular de usar una lengua"), ("fidelidad", "respeto del sentido original")],
    worked=[
        W("Notas con marcas", INSUMO + " Toma tres notas, una de cada tipo.", ["C: «No prometemos que alguien hable en un semestre».", "P: Según Paulina, el taller usa escucha, juego y preguntas.", "YO: ¿Cuánto dura el taller?"], "Una cita, una paráfrasis atribuida y una pregunta propia."),
        W("Paráfrasis fiel", "Parafrasea: «Yo enseño lo que sé de mi variante; otras personas pueden decirlo distinto».", ["Identificar las dos ideas.", "Decirlas con otras palabras.", "Atribuir."], "Paulina Reyes aclara que transmite la manera que conoce y que existen otras formas."),
    ],
    mistakes=[
        M("Escribir en las notas frases ajenas sin comillas.", "Después parecen propias.", "Marca cada nota con C, P o YO al momento."),
        M("Corregir a la educadora con una palabra hallada en internet.", "Puede ser otra variante o un error de la página.", "Anota la diferencia y consúltala."),
    ],
    R=[
        ex("Según Paulina, ¿qué tres cosas hacen en el taller?", "Escuchar, jugar y preguntar", "Las enumera al comenzar."),
        ex("¿Qué no promete el taller?", "Que alguien hable en un semestre", "Ella lo dice expresamente."),
        ex("La marca C en las notas significa: A) cita B) comentario mío C) corrección", "A", "Indica palabras exactas."),
    ],
    C=[
        ex("¿Cuál es paráfrasis fiel de «No prometemos que alguien hable en un semestre»? A) El taller garantiza que en un año ya se habla la lengua B) El taller no asegura hablar en un semestre C) El taller advierte que en un semestre no se aprende nada", "B", "Conserva el sentido sin exagerar."),
        ex("¿Qué es una variante? A) un error frecuente al usar una lengua B) una manera particular de usar una lengua C) la única forma correcta de una lengua", "B", "No implica que esté mal ni que sea la única."),
        ex("Al tomar notas escribes «Quizá podría entrevistar a un asistente». ¿Qué marca le corresponde: cita, paráfrasis o YO?", "YO", "Es una idea de quien toma notas."),
    ],
    A=[
        ex("Hugo Paz dice: «Prestamos diez libros; algunos tienen páginas en dos lenguas». ¿Cuál es paráfrasis fiel y atribuida? A) Hugo Paz informa que prestan diez libros bilingües a los lectores B) Hugo Paz informa que prestan diez libros y que parte es bilingüe C) La biblioteca presta diez libros y varios tienen dos lenguas", "B", "Atribuye y respeta que no son todos."),
        ex("Un borrador dice: «Los diez libros son bilingües». ¿Qué palabra de Hugo lo desmiente?", "«algunos»", "Solo una parte tiene dos lenguas."),
        ex("Dos hablantes dicen una idea de dos formas distintas. ¿Qué escribes? A) que la forma de la persona mayor es la correcta B) las dos formas y quién usa cada una C) solo la forma que aparece primero en internet", "B", "Informa la diferencia con su fuente."),
    ],
    Z=[
        ex("¿Por qué conviene anotar también lo que la fuente dice que no puede asegurar? A) para demostrar en el texto que la fuente sabe poco del tema B) para que el texto no prometa de más C) para reemplazar esa duda por un dato propio más seguro", "B", "Los límites son información."),
        ex("¿Qué riesgo tiene parafrasear de memoria una semana después? A) que la paráfrasis deje de necesitar el nombre de la autora B) cambiar el sentido o mezclar ideas propias C) que las palabras exactas se vuelvan una cita más fiel", "B", "La memoria completa huecos."),
    ],
    D=[
        ex("¿Qué oración reúne fielmente el método y el límite que señala Paulina? A) Según Paulina Reyes, el taller usa escucha, juego y preguntas para que se hable en un semestre B) Según Paulina Reyes, hay escucha, juego y preguntas, sin promesa de hablar en un semestre C) El taller usa solo la escucha y, por eso, Paulina no cree que alguien llegue a hablar", "B", "Reúne las dos ideas atribuidas sin torcerlas."),
        ex(f"En tus notas copias {cita(8, 'rapa-nui', 'Kupu vānaŋa')}. ¿Qué marca llevan las palabras del significado: C, P o YO?", "C", "Se copian exactas desde la fuente."),
    ],
    context=[ex("Entrevistas a una persona y al final dice: «Eso último no lo pongas». ¿Qué haces con la nota? A) la publicas sin su nombre B) la dejas fuera del texto C) la guardas para otra revista", "B", "Retiró el permiso para publicarlo.")],
    selfcheck=[
        ex("¿Con qué marca se anota una idea ajena dicha con palabras propias: C, P o YO?", "P", "P corresponde a la paráfrasis."),
        ex("¿Una variante distinta es un error?", "No", "Las lenguas se usan de varias maneras."),
        ex("Si la fuente dice «algunos», ¿puede la paráfrasis decir «todos»?", "No", "Cambiaría el sentido."),
    ],
    task=T("Toma seis notas (dos C, dos P y dos YO) de este insumo inventado de Hugo Paz, bibliotecario, autorizado para la revista: «Llegaron diez libros. Algunos tienen páginas en dos lenguas. Se prestan por una semana. No sé pronunciar los títulos; vamos a invitar a alguien que sepa.» Alternativa: usa la entrevista a Paulina.", "P: Hugo Paz señala que el préstamo dura una semana. YO: ¿a quién invitarán?", ["Seis notas bien marcadas.", "Las citas son exactas.", "Las paráfrasis no estiran el sentido."], "Hoja de notas.", "Presentar ideas propias como de la fuente.", "Pedir que contraste cada nota C con el insumo."),
    reinforce="Copia una frase exacta y luego dila con tus palabras, nombrando a la autora.",
    extend="Escribe dos preguntas de seguimiento que cubran lo que el insumo no responde.",
)

# ---------------------------------------------------------------- 3
IDEAS = ("Ideas sueltas (inventadas) para una columna: (1) El taller de lengua abrió en marzo. (2) Algunos estudiantes ahora preguntan por el origen de los nombres de los lugares. "
         "(3) El horario es los jueves, después de clases. (4) Varias personas no pueden quedarse porque deben tomar el bus. (5) Aprender sobre otra lengua nos hace mirar la propia.")

L(
    OA, 3, materials=MAT,
    use="Aprenderé a organizar ideas por sus relaciones y a unirlas en párrafos con conectores que digan lo que de verdad ocurre.",
    prior=["Sé tomar notas fieles.", "Sé usar «porque» y «por eso»."],
    explain=[
        "Antes de redactar conviene agrupar las ideas. Unas describen (qué hay), otras explican un problema, otras muestran un efecto y otras opinan. Cada grupo puede formar un párrafo con una idea principal y detalles que la apoyan.",
        "Los conectores muestran la relación: «porque» indica causa; «por lo tanto» o «por eso», consecuencia; «además», suma; «sin embargo», oposición. Un conector mal elegido afirma algo que no es cierto, aunque las dos frases lo sean.",
        "En un texto intercultural la relación entre cultura y lengua se muestra con situaciones: para qué se usa, qué preguntas abre, qué cambia en el trato. Eso es más convincente que repetir que «la lengua es cultura». Y la idea de que conocer otra lengua ayuda a pensar la propia debe presentarse como opinión o como experiencia de alguien.",
    ],
    vocab=[("párrafo", "conjunto de oraciones sobre una idea"), ("idea principal", "lo central de un párrafo"), ("conector", "palabra que muestra la relación entre ideas"), ("coherencia", "que las partes tengan sentido juntas")],
    worked=[
        W("Agrupar", IDEAS, ["Descripción: 1 y 3.", "Efecto: 2; problema: 4.", "Opinión: 5."], "Párrafo del taller (1, 3), de lo que despierta (2, 5) y del problema (4)."),
        W("Elegir el conector", "Une «El taller despierta preguntas» con «varias personas no pueden asistir».", ["La primera es positiva.", "La segunda limita ese alcance.", "La relación es de oposición."], "El taller despierta preguntas; sin embargo, varias personas no pueden asistir."),
    ],
    mistakes=[
        M("Escribir «El taller es los jueves, por eso la lengua es importante».", "El día no es causa de la importancia.", "Usa un conector solo si la relación existe."),
        M("Poner todas las ideas en un único párrafo sin orden.", "El lector no distingue descripción, problema y opinión.", "Haz un párrafo por idea principal."),
    ],
    R=[
        ex("¿En qué mes abrió el taller según las ideas sueltas?", "En marzo", "Es la idea número uno."),
        ex("¿Qué idea presenta un problema? Escribe su número.", "4", "Cuenta que hay quienes no pueden quedarse."),
        ex("El conector «además» indica: A) oposición B) suma C) causa", "B", "Agrega una idea a otra."),
    ],
    C=[
        ex("La idea 5 es principalmente: A) un horario B) una opinión C) una cifra", "B", "Es un juicio que se puede discutir."),
        ex("¿Qué conector expresa causa? A) sin embargo B) porque C) en cambio", "B", "Introduce el motivo."),
        ex("¿Cuál sería idea principal del párrafo con 1 y 3?", "El taller y cuándo funciona", "Ambas describen la actividad."),
    ],
    A=[
        ex("Completa: «Algunos no asisten ___ deben tomar el bus». A) porque B) aunque C) por eso", "A", "El bus es el motivo."),
        ex("Completa: «Deben tomar el bus a esa hora; ___, proponemos adelantar el taller». A) sin embargo B) por eso C) porque", "B", "La propuesta es consecuencia del problema."),
        ex("¿Qué párrafo usa las ideas 2 y 5 distinguiendo el dato de la opinión? A) Está comprobado que aprender otra lengua nos hace mirar la propia, porque algunos preguntan por nombres. B) Algunos estudiantes preguntan por nombres de lugares. A mi juicio, aprender otra lengua hace mirar la propia. C) A mi juicio, algunos estudiantes preguntan por nombres. Todos miran su lengua de otra manera.", "B", "El hecho se informa y la opinión se anuncia."),
    ],
    Z=[
        ex("Un borrador va en este orden: problema, descripción del taller, solución. ¿Qué conviene cambiar? A) poner la solución primero, para no tener que explicar el problema B) poner primero la descripción del taller C) borrar la descripción, porque el lector ya la puede imaginar", "B", "El lector necesita saber a qué afecta el problema."),
        ex("«El taller abrió en marzo y los estudiantes preguntan por los nombres; el taller causó todo interés por la lengua». ¿Qué está mal?", "Atribuye al taller más de lo que los datos muestran", "No se sabe si había interés antes."),
    ],
    D=[
        ex("¿Qué cierre une el problema del bus con el valor del taller? A) Por eso el taller no le interesa a quienes viajan en bus. B) Como abre preguntas, vale que también entre quien toma bus. C) Además, el taller abrió en marzo y funciona los jueves.", "B", "Relaciona valor y acceso."),
        arith("La columna tendrá 4 párrafos de 45 palabras cada uno. ¿Cuántas palabras tendrá en total?", "4*45", "Se multiplica la cantidad de párrafos por su extensión."),
    ],
    context=[ex("Tu texto para el diario mural tiene los datos mezclados y un lector no entiende el problema. ¿Qué mejora primero? A) poner el título y los datos con letras de distintos colores B) agrupar las ideas y revisar los conectores C) agregar más adjetivos para que el problema suene grave", "B", "El orden y las relaciones aclaran el sentido.")],
    selfcheck=[
        ex("¿Cuántas ideas principales conviene que tenga cada párrafo?", "Una", "Ayuda a seguir el texto."),
        ex("«El taller es los jueves, por eso la lengua es importante»: ¿ese conector afirma una relación verdadera?", "No", "El día no causa la importancia."),
        ex("¿Se nota cuándo opino?", "Sí, con expresiones como «a mi juicio»", "Separa opinión de dato."),
    ],
    task=T("Organiza en tres párrafos estas ideas inventadas sobre la biblioteca de Villa Norte: llegaron diez libros; se prestan una semana; algunos son bilingües; los lectores no saben pronunciar los títulos; se invitará a un hablante; (opinión) tener esos libros a mano invita a preguntar. Usa tres conectores distintos. Alternativa: usa las ideas del taller.", "Llegaron diez libros y, además, algunos son bilingües... Sin embargo, no sabemos pronunciar los títulos; por eso se invitará a un hablante.", ["Tres párrafos con idea clara.", "Conectores usados correctamente.", "La opinión se reconoce."], "Texto de tres párrafos.", "Usar conectores como adorno.", "Pedir que reemplace cada conector por su significado y verifique."),
    reinforce="Une pares de ideas diciendo primero la relación y después el conector.",
    extend="Cambia el orden de los párrafos y explica qué efecto produce en el lector.",
)

# ---------------------------------------------------------------- 4
BORRADOR = ("Borrador (inventado): «El taller de Los Ciruelos es genial. Dicen que todos aprenden altiro. La profe dijo que su forma es la correcta. Hay que ir porque sí.» "
            "Fuente real del curso (inventada): Paulina Reyes dijo que enseña su variante, que otras personas pueden decirlo distinto y que no promete que alguien hable en un semestre.")

L(
    OA, 4, materials=MAT,
    use="Aprenderé a escribir y revisar un texto que valore la lengua con razones, atribuya sus datos y use un registro adecuado.",
    prior=["Sé organizar párrafos.", "Sé parafrasear sin torcer."],
    explain=[
        "Redactar una respuesta atribuida es poner en el texto de dónde sale cada afirmación: «según Paulina Reyes», «de acuerdo con el aviso de la biblioteca». La atribución no es un adorno: permite al lector confiar o revisar.",
        "El registro es el nivel de formalidad que se ajusta a la situación. En una revista escolar conviene un lenguaje claro y respetuoso: no «altiro» ni «porque sí». Un mensaje entre amigos puede ser informal, y eso no lo hace incorrecto; simplemente es otra situación.",
        "Revisar se hace por capas. Primero el contenido: ¿es cierto y está autorizado? Luego la organización: ¿se entiende? Al final, ortografía y puntuación. Corregir tildes en un texto que afirma algo falso no lo mejora. Una pauta breve de preguntas ayuda a revisar el propio trabajo y el de un compañero con respeto.",
    ],
    vocab=[("registro", "grado de formalidad según la situación"), ("atribuir", "decir de quién es un dato o idea"), ("borrador", "versión previa que se puede mejorar"), ("revisar", "volver sobre el texto para mejorarlo")],
    worked=[
        W("Revisar contenido", BORRADOR, ["«Todos aprenden altiro» contradice la fuente.", "«Su forma es la correcta» invierte lo dicho.", "«Porque sí» no es razón."], "Hay dos errores de contenido y una invitación sin argumento."),
        W("Versión corregida", "Reescribe el borrador.", ["Quitar la promesa.", "Atribuir la idea sobre la variante.", "Dar una razón."], "El taller de Los Ciruelos invita a escuchar, jugar y preguntar. Su educadora, Paulina Reyes, enseña la variante que conoce y recuerda que hay otras. Vale la pena asistir para acercarse a la lengua sin apuro."),
    ],
    mistakes=[
        M("Corregir solo la ortografía y dejar datos falsos.", "El problema principal queda intacto.", "Revisa primero la verdad y el permiso."),
        M("Escribir «como se sabe» en lugar de la fuente.", "Esconde de dónde salió el dato.", "Nombra la fuente o elimina la afirmación."),
    ],
    R=[
        ex("¿Qué palabra del borrador es de registro informal?", "«altiro»", "Es una expresión coloquial."),
        ex("¿Qué capa se revisa primero?", "El contenido", "Importa que sea cierto y autorizado."),
        ex("Según la fuente, la educadora dice que su variante es: A) la única que vale B) la que ella conoce C) la menos correcta", "B", "Aclara que otras personas pueden decirlo distinto."),
    ],
    C=[
        ex("¿Cuál frase está atribuida? A) Se comenta que en el taller se juega y se pregunta B) Paulina Reyes explica que en el taller se juega C) Es sabido por todos que en el taller se aprende", "B", "Nombra quién entrega el dato."),
        ex("¿Cuál se ajusta a una revista escolar? A) «Cachen el medio taller que armaron» B) «Les invitamos a conocer el taller» C) «Vayan al taller porque sí, no más»", "B", "Es clara y respetuosa."),
        ex("Verdadero o falso: el registro informal es siempre un error.", "Falso", "Depende de la situación y los destinatarios."),
    ],
    A=[
        ex("¿Qué frase corrige «Todos los que van terminan hablando» según la fuente? A) Casi todos los que van terminan hablando en un semestre B) El taller no promete que se hable en un semestre C) Ninguno de los que van llega a hablar en un semestre", "B", "Ajusta la frase a lo que Paulina dijo."),
        ex("¿Cuál lleva a registro formal «La profe dijo que igual hay otras formas» sin cambiar el sentido? A) La profe comentó que, filo, hay otras formas B) La educadora señaló que también existen otras formas C) La educadora determinó que las demás formas son inferiores", "B", "Cuida el lenguaje y conserva la idea."),
        ex("¿Qué reemplazo de «Hay que ir porque sí» entrega una razón respaldada por la fuente? A) porque todas las personas dicen que es genial B) porque permite escuchar, jugar y preguntar C) porque asegura hablar la lengua en pocos meses", "B", "Se basa en las actividades que Paulina describe."),
    ],
    Z=[
        ex("¿Por qué «su forma es la correcta» puede perjudicar a hablantes de otras variantes?", "Sugiere que hablan mal", "Convierte una diferencia en error."),
        ex("Un compañero comenta tu texto: «Está malo». ¿Cómo debe decirlo para que ayude?", "Señalando qué parte, por qué y una sugerencia", "La revisión útil es específica y respetuosa."),
    ],
    D=[
        ex("¿Qué cierre valora el taller sin prometer resultados? A) «Quien asista los jueves saldrá hablando antes de fin de año» B) «Ir los jueves es darle a la lengua un lugar en el liceo» C) «Solo en este taller se aprende la forma correcta de la lengua»", "B", "Valora sin asegurar aprendizajes."),
        ex(f"Quieres abrir tu texto con {cita(8, 'quechua', 'Qillqay')}. ¿Puedes agregar que Paulina enseña quechua?", "No", "La fuente no dice qué lengua enseña."),
    ],
    context=[ex("Vas a mandar el texto a la revista y descubres que una cifra no tiene fuente. ¿Qué haces? A) la dejas si suena creíble B) la verificas o la quitas C) la redondeas hacia arriba", "B", "Solo se publica lo respaldado.")],
    selfcheck=[
        ex("¿Sirve «como se sabe» para atribuir un dato?", "No", "No dice de quién viene."),
        ex("¿De qué depende que convenga un registro formal o informal?", "De la situación y los destinatarios", "La formalidad se ajusta a quién lee."),
        ex("¿Prometo algo que la fuente no promete?", "No debo hacerlo", "Sería informar algo falso."),
    ],
    task=T("Reescribe en 90 a 120 palabras este borrador inventado: «La biblio tiene libros bacanes en lengua. Son todos bilingües y se leen solos. Vayan.» Datos de Hugo Paz (autorizados): diez libros; algunos con páginas en dos lenguas; préstamo de una semana; se invitará a alguien que sepa pronunciar. Alternativa: mejora el borrador del taller.", "La biblioteca de Villa Norte presta diez libros; según Hugo Paz, algunos incluyen páginas en dos lenguas.", ["Datos fieles y atribuidos.", "Registro adecuado.", "Una razón para visitar."], "Texto revisado y lista de dos cambios.", "Mantener «todos bilingües».", "Pedir que explique cada cambio con una pregunta de la pauta."),
    reinforce="Tacha en el borrador lo que no puedes respaldar.",
    extend="Escribe el mismo contenido como mensaje a un amigo y compara los registros.",
)

# ---------------------------------------------------------------- 5
DOSGEN = ("Dos textos inventados sobre el mismo taller. Texto 1, noticia: «Desde marzo, el liceo Los Ciruelos ofrece un taller de lengua los jueves, a cargo de Paulina Reyes.» "
          "Texto 2, columna de Sofía Leal: «Para mí, el jueves es el mejor día: salgo del liceo habiendo escuchado algo que no sabía.»")

L(
    OA, 5, materials=MAT,
    use="Aprenderé a comparar dos maneras de escribir sobre un mismo asunto y a elegir según propósito, sin considerar una superior.",
    prior=["Sé redactar con atribución.", "Sé distinguir informar de opinar."],
    explain=[
        "Un mismo asunto puede escribirse de muchas formas: noticia, columna, carta, poema, afiche, mensaje. Cada género cumple una función. La noticia informa en tercera persona; la columna defiende o comenta desde un «yo»; el afiche invita con pocas palabras.",
        "Contrastar géneros es mirar qué incluye cada uno, qué deja fuera, quién habla y qué efecto busca. Ninguno es mejor en general: es más adecuado o menos para un propósito. Para saber el horario sirve la noticia; para conocer qué sintió alguien, la columna.",
        "En un contexto intercultural también se comparan puntos de vista: quien participa, quien mira desde fuera y quien enseña pueden destacar cosas distintas. No corresponde decidir cuál voz «sabe de verdad» sobre la experiencia de otra. Si vas a combinar textos, mantén identificada cada autoría.",
    ],
    vocab=[("noticia", "texto que informa un hecho"), ("columna", "texto de opinión firmado"), ("primera persona", "voz que habla como «yo»"), ("función", "para qué sirve un texto")],
    worked=[
        W("Comparar dos textos", DOSGEN, ["La noticia da mes, lugar, día y responsable.", "La columna cuenta una vivencia con «para mí».", "Una informa y la otra comenta."], "Comparten el taller; difieren en voz, datos y propósito."),
        W("Elegir según propósito", "Un apoderado quiere saber quién dirige el taller. ¿Qué texto le sirve?", ["Busca un dato.", "La noticia nombra a la responsable.", "La columna no la menciona."], "El texto 1, porque entrega ese dato."),
    ],
    mistakes=[
        M("Decir que la columna «miente» porque dice «el mejor día».", "Es una valoración personal anunciada como tal.", "Distingue opinión declarada de dato falso."),
        M("Creer que la noticia vale más porque no usa «yo».", "Cada género responde a un propósito distinto.", "Pregunta primero para qué se lee."),
    ],
    R=[
        ex("¿Quién firma la columna?", "Sofía Leal", "El enunciado la identifica."),
        ex("La noticia dice que el taller existe desde: A) marzo B) junio C) agosto", "A", "Es el primer dato del texto 1."),
        ex("¿Qué expresión de Sofía muestra que opina?", "«Para mí»", "Anuncia un punto de vista."),
    ],
    C=[
        ex("¿Qué función principal tiene el texto 2? A) dar un horario oficial B) comentar una experiencia C) dictar normas", "B", "Cuenta lo que la autora valora."),
        ex("¿Qué dato aparece solo en la noticia?", "La responsable, Paulina Reyes", "Sofía no la nombra."),
        ex("Verdadero o falso: ambos textos mencionan el jueves.", "Verdadero", "Los dos aluden a ese día."),
    ],
    A=[
        ex("¿Qué afiche usa solo datos de la noticia? A) Taller de lengua, jueves 16:00, sala 3, con Paulina Reyes B) Taller de lengua, jueves, Los Ciruelos, con Paulina Reyes C) Taller de lengua, viernes, Los Ciruelos, con Sofía Leal", "B", "No agrega hora ni sala, que la noticia no entrega."),
        ex("¿Cuál transforma «el taller es los jueves» en una frase propia de columna? A) El taller se realiza cada semana el día jueves B) A mí los jueves se me hacen cortos con el taller C) Taller los jueves: inscríbase en el liceo", "B", "Usa la primera persona y valora."),
        ex("Para pedir un cambio de horario a dirección, ¿qué género conviene? A) carta formal B) poema C) lista de compras", "A", "Permite solicitar y argumentar."),
    ],
    Z=[
        ex("¿Qué se pierde si se cuenta el taller solo con noticias?", "Las vivencias y valoraciones de quienes participan", "La noticia prioriza datos."),
        ex("¿Qué se pierde si solo hay columnas?", "Datos precisos como responsable o inicio", "La opinión no siempre los entrega."),
    ],
    D=[
        ex("¿Qué texto combina la noticia y la columna manteniendo las autorías? A) Desde marzo hay taller los jueves, el mejor día, a cargo de Paulina Reyes, y siempre se aprende algo nuevo. B) Según la noticia, hay taller los jueves desde marzo con Paulina Reyes. Sofía Leal escribe que, para ella, es el mejor día. C) Sofía Leal informa que desde marzo hay taller con Paulina Reyes. Según la noticia, el jueves es el mejor día.", "B", "No presenta la opinión como dato ni cruza las autorías."),
        ex("Si otra columna dice «el jueves es el peor día porque pierdo el bus», ¿se contradice con Sofía? Explica.", "No; son experiencias distintas de dos personas", "Cada opinión vale para quien la vive."),
    ],
    context=[ex("Para la web del liceo quieren «una sola versión correcta» sobre el taller. ¿Qué propones? A) publicar solo la columna, porque cuenta cómo se siente de verdad el taller B) una nota con datos y opiniones firmadas aparte C) mezclar los textos en uno sin firmas para que parezca la opinión de todos", "B", "Separa información de experiencias.")],
    selfcheck=[
        ex("¿Qué miro al comparar géneros?", "Voz, datos, omisiones y propósito", "Son los criterios de la clase."),
        ex("¿Un género es siempre mejor que otro?", "No", "Depende de lo que se necesite."),
        ex("¿Conservo quién opinó al combinar textos?", "Sí", "Evita convertir opiniones en hechos."),
    ],
    task=T("Escribe dos versiones de 40 a 60 palabras sobre este hecho inventado: «La biblioteca de Villa Norte presta desde marzo diez libros, algunos bilingües». Una como noticia y otra como columna firmada por ti o con seudónimo. Agrega una línea que compare sus funciones.", "Noticia: Desde marzo... Columna: Me llevé uno y, aunque no entiendo una de las páginas, quiero preguntar.", ["La noticia informa sin «yo».", "La columna opina con razón.", "La comparación no jerarquiza."], "Dos textos y una comparación.", "Agregar datos nuevos en la noticia.", "Pedir que subraye en cada versión las marcas de su género."),
    reinforce="Rotula en los dos textos de la clase quién habla y para qué.",
    extend="Crea una tercera versión como carta y explica qué cambia en el trato al lector.",
)

# ---------------------------------------------------------------- 6
FINAL = ("Texto casi listo (inventado), para el diario mural: «El taller de los jueves nos acerca a la lengua. Paulina Reyes enseña la variante que conoce. En la foto: Tomás, de 8.º B. Lo copiamos también en la página pública del liceo.» "
         "Permisos: Paulina autorizó nombrarla en el diario mural; no se consultó sobre la página pública ni a Tomás sobre su foto.")

L(
    OA, 6, materials=MAT,
    use="Aprenderé a validar y publicar un texto: revisar permisos para cada medio, pedir lectura a quien corresponde y corregir antes de difundir.",
    prior=["Sé revisar contenido y registro.", "Sé que un permiso tiene condiciones."],
    explain=[
        "Comunicar es el momento en que el texto sale de mi cuaderno. Antes hay que validar: pedir a la fuente o a la persona que enseña que revise lo que se le atribuye y las cuestiones de lengua o cultura. Validar no es pedir que escriban por mí, sino confirmar que no hay errores ni abusos.",
        "El permiso depende del medio y del uso. Autorizar un diario mural dentro del colegio no autoriza una página pública que cualquiera puede copiar. La imagen y el nombre de un estudiante requieren cuidado especial: si no hay autorización, se quita.",
        "Si la validación pide cambios, se hacen y se vuelve a mostrar cuando sea necesario. Si alguien dice que no, se respeta: se publica otra cosa o no se publica. También se declara honestamente el estado del texto, por ejemplo «pendiente de revisión», en vez de fingir que fue aprobado.",
    ],
    vocab=[("validar", "confirmar con quien corresponde antes de difundir"), ("medio", "lugar o soporte donde circula un texto"), ("autorización", "permiso para un uso determinado"), ("fe de erratas", "aviso que corrige un error publicado")],
    worked=[
        W("Revisar permisos", FINAL, ["Nombre de Paulina: autorizado en el mural.", "Página pública: no consultada.", "Foto de Tomás: sin permiso."], "Puede ir al mural sin la foto; la página pública queda en espera."),
        W("Pedir validación", "Redacta el mensaje a Paulina.", ["Saludar y explicar el medio.", "Adjuntar el texto exacto.", "Preguntar por errores y permiso, aceptando un no."], "Estimada Paulina: le envío el texto para el diario mural. ¿Está bien lo que le atribuimos y autoriza su publicación? Si prefiere cambios o no aparecer, lo respetaremos."),
    ],
    mistakes=[
        M("Pensar «me dejó usarlo una vez, sirve para todo».", "El permiso vale para el uso acordado.", "Pregunta otra vez cuando cambie el medio."),
        M("Poner «revisado por la educadora» antes de recibir su respuesta.", "Es declarar algo que no ocurrió.", "Escribe «pendiente de revisión» o espera."),
    ],
    R=[
        ex("¿Para qué medio autorizó Paulina que la nombraran?", "El diario mural", "La nota de permisos lo precisa."),
        ex("¿A quién no se consultó sobre la foto?", "A Tomás", "No hay permiso sobre su imagen."),
        ex("Validar significa: A) pedir a otra persona que escriba por mí B) confirmar con quien corresponde antes C) publicar rápido y corregir si reclaman", "B", "Es una revisión previa a la difusión."),
    ],
    C=[
        ex("¿El permiso del mural alcanza para la página pública?", "No", "Es otro medio, con otra circulación."),
        ex("¿Qué se hace con la foto sin autorización? A) se publica pequeña B) se retira C) se publica sin pie", "B", "La imagen sigue identificando a la persona."),
        ex("Verdadero o falso: una fuente puede pedir cambios en lo que se le atribuye.", "Verdadero", "Se trata de sus palabras e ideas."),
    ],
    A=[
        ex("Ordena: (1) publicar (2) enviar el texto a la fuente (3) corregir (4) redactar. Escribe los números.", "4, 2, 3, 1", "Se publica solo después de revisar y corregir."),
        ex("La fuente responde: «Sí, pero quiten mi apellido». ¿Cómo queda la atribución? A) Paulina Reyes, educadora del taller B) Paulina, educadora del taller C) Según se comenta en el liceo", "B", "Cumple la condición sin perder la atribución."),
        ex("Aún no hay respuesta de la fuente. ¿Qué pie corresponde al texto? A) Revisado y aprobado por la educadora B) Pendiente de revisión; no difundir C) Publicado con permiso de todas las personas", "B", "Declara el estado real."),
    ],
    Z=[
        ex("Se publicó «16 libros» y eran 10. ¿Qué conviene? A) borrar sin decir nada y negar B) corregir e informar la corrección C) dejarlo", "B", "Quien leyó el error necesita saberlo."),
        ex("¿Por qué retirar la foto no arruina el propósito del texto?", "El propósito es contar el taller, y eso no depende de identificar a un estudiante", "La foto no era necesaria."),
    ],
    D=[
        ex("Se publicó que había 16 libros y eran 10. ¿Qué nota de corrección es adecuada? A) «Actualizamos nuestro texto sobre la biblioteca» B) «Corrección: son 10 libros y no 16, como publicamos» C) «Algunos lectores entendieron mal la cantidad de libros»", "B", "Dice el dato correcto y reconoce el error."),
        arith("Para validar, la fuente pide 5 días y el diario cierra el día 20. ¿Qué día, como máximo, debes enviarle el texto?", "20-5", "Se restan los días de revisión al cierre."),
    ],
    context=[ex("El profesor quiere subir hoy el texto a la red del liceo y Paulina solo autorizó el mural. ¿Qué dices? A) que se puede subir, porque la red también pertenece al mismo liceo B) que antes hay que pedirle permiso para la red C) que se suba hoy y se borre después si ella llega a enterarse y reclama", "B", "El nuevo medio requiere nueva autorización.")],
    selfcheck=[
        ex("¿Una autorización dada para un medio sirve automáticamente para otro?", "No", "La autorización es específica."),
        ex("¿En qué momento se muestra a la fuente lo que se le atribuye?", "Antes de publicar", "Previene errores sobre sus palabras."),
        ex("¿Puedo aceptar un no?", "Sí, y ajustar o no publicar", "La decisión de la fuente se respeta."),
    ],
    task=T("Prepara la publicación de un texto tuyo de esta unidad (o este: «La biblioteca de Villa Norte presta diez libros; según Hugo Paz, algunos son bilingües»). Entrega: texto final, lista de permisos por medio, mensaje de validación y qué harás si responden que no.", "Medio: diario mural. Permiso: Hugo Paz autorizó citarlo; sin fotos de lectores. Si dice que no, publico solo el horario de la biblioteca, con su acuerdo.", ["Texto fiel y atribuido.", "Permiso revisado por medio.", "Mensaje respetuoso y plan alternativo."], "Carpeta de publicación de cuatro partes.", "Dar el permiso por supuesto.", "Preguntar qué cambiaría si el texto se subiera a internet."),
    reinforce="Haz una lista de verificación de tres casillas: fuente, permiso, corrección.",
    extend="Escribe las condiciones de uso que pondrías al pie del texto publicado.",
)

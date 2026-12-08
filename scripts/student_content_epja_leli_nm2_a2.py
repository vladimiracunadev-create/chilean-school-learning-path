"""Lengua y Literatura EPJA Media Nivel 2, módulo 1: OAD-02, escribir un comentario basado en la interpretación colaborativa de temas y motivos. Relatos originales; «El collar», de Maupassant, resumido con palabras propias."""
from __future__ import annotations

from epja_leli_nm2_a_common import build

O = "EPJA-LELI-NM2-OAD-02"

F1 = ("Relato (original) «El delantal». Cada mañana, antes de abrir la panadería, Eusebio se ponía el delantal de su padre, que le quedaba grande. "
      "Un día su hija le regaló uno nuevo, a su medida. Eusebio lo agradeció, lo dobló y lo guardó en la repisa. Después se ató el viejo, dando dos vueltas a la cinta. "
      "La hija no preguntó nada. Esa tarde cosió en el delantal nuevo un bolsillo igual al del abuelo.")

build(
    O, 1, F1,
    use="Hoy descubro temas y motivos en un relato partiendo de objetos y costumbres que conozco.",
    prior=["Sé que algunos objetos guardan recuerdos.", "Cuento historias de mi familia o de mi trabajo.", "Puedo decir de qué trata un relato."],
    explain=[
        "El tema es la gran idea humana que recorre una obra: la memoria, el amor, la ambición, la muerte. Casi nunca se dice con esa palabra; hay que descubrirlo en lo que hacen los personajes.",
        "El motivo es un elemento concreto que aparece en la historia y que también se repite en otras: un objeto heredado, un viaje, un regreso, un regalo. El motivo se puede señalar con el dedo; el tema se formula como idea.",
        "En una conversación sobre lectura, cada persona aporta lo que notó. La interpretación colaborativa se construye así: se escucha, se pregunta por la pista que sostiene cada idea y se integra lo que otros vieron.",
    ],
    vocab=[("tema", "gran idea humana que recorre una obra"), ("motivo", "elemento concreto que reaparece en muchas historias"), ("interpretación colaborativa", "lectura que un grupo construye al compartir y discutir pistas"), ("comentario", "texto breve que explica y valora una lectura con argumentos")],
    worked=[
        ("Distinguir tema y motivo", "Caso: en un relato, un marinero guarda una llave de la casa que dejó.", ["La llave es algo concreto que se puede señalar: motivo.", "La añoranza del hogar es la idea: tema."], "Motivo: la llave guardada. Tema: la nostalgia por el hogar"),
        ("Integrar dos miradas", "Ana dice: «Es sobre el trabajo». Luis dice: «Es sobre su papá».", ["Pido a cada uno su pista.", "Veo que el trabajo se aprendió del padre.", "Reúno ambas ideas."], "El relato habla de un oficio que mantiene vivo el recuerdo del padre"),
    ],
    mistakes=[("Responder el tema con el nombre de un objeto.", "El objeto es lo más visible del relato.", "Pregunta qué idea representa ese objeto."),
              ("Defender la propia idea sin escuchar otras.", "Se cree que conversar es ganar.", "Pide la pista del otro y busca qué puedes sumar.")],
    T=[
        ("abc", "{F} ¿Dónde trabaja Eusebio?", "En una panadería", "En una sastrería", "En una ferretería", "El relato dice que abre la panadería cada mañana."),
        ("{F} ¿De quién era el delantal viejo? Responde con una palabra.", "padre", "El texto indica que era el delantal de su padre."),
        ("ab", "{F} ¿Qué hace Eusebio con el delantal nuevo?", "Lo dobla y lo guarda en la repisa", "Se lo pone para abrir la panadería", "El relato dice que lo agradece, lo dobla y lo guarda."),
        ("abc", "{F} ¿Cuál es el motivo principal del relato?", "Una prenda heredada", "Un viaje por mar", "Una carta perdida", "El delantal del padre es el elemento concreto que se repite."),
        ("abc", "{F} ¿Qué tema desarrolla ese motivo?", "La memoria de quienes nos formaron", "La competencia entre dos panaderías", "El precio de la ropa de trabajo", "Usar la prenda mantiene presente al padre."),
        ("ab", "{F} Que el delantal le quede grande sugiere que:", "lo usa por su valor afectivo y no por comodidad", "se equivocó de talla y todavía no se ha dado cuenta", "Si no le acomoda, la razón para usarlo es otra."),
        ("abc", "{F} ¿Qué muestra la hija al coser un bolsillo igual al del abuelo?", "Que entendió lo que importa y quiere unir lo viejo y lo nuevo", "Que se molestó y quiere que el regalo deje de parecer nuevo", "Que piensa vender el delantal nuevo en la panadería", "Copia un rasgo del abuelo en su propio regalo."),
        ("abc", "{F} En el grupo, Rita dice «la hija se ofendió». ¿Qué pregunta ayuda a revisar esa idea?", "¿Qué parte del relato te hace pensar que se ofendió?", "¿Por qué siempre interpretas las cosas tan mal?", "¿Cuánto cuesta un delantal en tu barrio?", "Pide la pista sin atacar a quien opina."),
        ("ab", "{F} Rita revisa el texto: la hija no pregunta y después cose un bolsillo. ¿Qué lectura se sostiene mejor?", "Aceptó la elección de su padre y buscó acercarse a ella", "Rechazó la elección de su padre y quiso dañar el regalo", "Coser un bolsillo como el del abuelo es un gesto de acercamiento."),
        ("abc", "Relato (original): «Todas las noches Berta deja una luz encendida en la ventana, aunque su hermano partió hace años». ¿Cuál es el motivo?", "La luz en la ventana", "La esperanza del regreso", "La tristeza de Berta", "La luz es el elemento concreto; lo demás son ideas."),
        ("{F} ¿Cuántas vueltas da Eusebio a la cinta? Escribe el número en palabras.", "dos", "El relato dice que ata el delantal viejo dando dos vueltas."),
        ("abc", "{F} Dos lectores proponen «la memoria» y «el amor entre padre e hija». ¿Cómo integrarlos?", "El recuerdo del abuelo termina uniendo a Eusebio con su hija", "Hay que descartar uno, porque solo cabe un tema por relato", "Se suman las palabras sin explicar ninguna relación entre ellas", "Relaciona ambas ideas con lo que ocurre al final."),
        ("ab", "{F} ¿Qué cambia si Eusebio botara el delantal viejo sin pensarlo?", "El relato dejaría de mostrar el apego a la memoria del padre", "El relato mostraría con más fuerza el apego a su padre", "El motivo sostiene el tema; sin él la idea se pierde."),
    ],
    ctx=("abc", "En una conversación de ejemplo en el trabajo, una compañera cuenta que usa las herramientas de su abuela aunque hay nuevas. ¿Qué tema comparte con el relato?", "La memoria que se conserva en los objetos", "La falta de dinero para comprar cosas", "El mal funcionamiento de las herramientas", "Ambas historias muestran un objeto que mantiene un recuerdo."),
    sc=[("En Lengua y Literatura: ¿cómo se diferencia un motivo de un tema?", "El motivo es concreto; el tema es la idea que ayuda a desarrollar", "El motivo se señala en la historia y el tema se formula."),
        ("En Lengua y Literatura: ¿qué hace colaborativa una interpretación?", "Que se construye compartiendo pistas y escuchando otras lecturas", "Cada aporte permite ver algo que otro no notó."),
        ("En Lengua y Literatura: ¿qué se pide a quien propone una idea?", "La pista del texto que la sostiene", "Así la conversación se apoya en la lectura.")],
    op=("Lee el relato: {F} Escribe un motivo, un tema y la pista que los une. Después imagina qué diría otra persona del grupo y cómo integrarías su idea.",
        "Motivo: el delantal del padre. Tema: la memoria familiar, porque Eusebio lo usa aunque le queda grande. Otra persona diría que es sobre la hija; lo integraría diciendo que ella se suma a esa memoria al coser el bolsillo.",
        ["distingue motivo y tema", "apoya con una pista", "integra otra mirada"], ["cuatro oraciones"], ["dar un objeto como tema", "ignorar la otra idea"], "Pregunta: «¿Qué agrega la mirada de la otra persona?»."),
    reinforce="Nombra un objeto de una historia que conozcas y la idea que representa.",
    extend="Pide a otra persona que lea el relato y anota una cosa que ella vio y tú no.",
)

F2 = ("Resumen de «El collar», cuento de Guy de Maupassant, escritor francés del siglo XIX (con palabras propias). Matilde, esposa de un empleado modesto, sueña con una vida de lujo. "
      "Invitada a una fiesta del ministerio, pide prestado a su amiga, la señora Forestier, un collar de diamantes. Brilla en el baile, pero al volver descubre que lo perdió. "
      "Ella y su marido compran otro igual endeudándose, sin avisar a la amiga. Durante diez años trabajan duramente para pagar. Un día Matilde se encuentra con la señora Forestier, le cuenta la verdad y se entera de que el collar prestado era falso.")

build(
    O, 2, F2,
    use="Hoy reconozco temas, motivos y recursos literarios en un cuento conocido.",
    prior=["Distingo motivo y tema.", "Sé lo que es pedir algo prestado o endeudarse.", "Reconozco finales inesperados."],
    explain=[
        "Un recurso literario es una manera especial de usar el lenguaje o de organizar la historia para producir un efecto. Algunos están en las frases, como la comparación; otros en la estructura, como el giro final.",
        "La ironía de situación aparece cuando ocurre lo contrario de lo que se esperaba y eso cambia el sentido de todo. Un símbolo es un objeto que representa algo más que sí mismo.",
        "En el realismo, corriente del siglo XIX, los relatos observan la vida cotidiana y las diferencias sociales. Saber esto ayuda a leer «El collar»: el dinero, las apariencias y el trabajo pesan en las decisiones.",
    ],
    vocab=[("recurso literario", "modo especial de usar el lenguaje o la estructura para producir un efecto"), ("ironía de situación", "resultado contrario a lo esperado que cambia el sentido"), ("símbolo", "elemento que representa algo más que sí mismo"), ("realismo", "corriente literaria que observa la vida cotidiana y social")],
    worked=[
        ("Reconocer un símbolo", "Caso: en un cuento, un hombre lustra cada día unos zapatos que no usa para no perder su aire de señor.", ["Los zapatos son un objeto concreto.", "Representan la apariencia de una posición que quiere mostrar."], "Los zapatos simbolizan la apariencia social"),
        ("Reconocer ironía de situación", "Caso: alguien cierra con tres candados una caja que resulta estar vacía.", ["Se esperaba que guardara algo valioso.", "Ocurre lo contrario y el cuidado parece inútil."], "Es ironía: tanto cuidado protegía nada"),
    ],
    mistakes=[("Quedarse con la moraleja «no pidas prestado».", "Se busca una lección rápida.", "Pregunta qué muestra sobre las apariencias, el orgullo y el costo de callar."),
              ("Nombrar un recurso sin decir su efecto.", "Se cree que identificarlo es suficiente.", "Agrega: «esto hace que quien lee...».")],
    T=[
        ("abc", "{F} ¿Qué pide prestado Matilde?", "Un collar", "Un vestido", "Un carruaje", "Pide a su amiga un collar de diamantes."),
        ("{F} ¿Cuántos años trabajan para pagar la deuda? Escribe el número en palabras.", "diez", "El resumen dice que trabajan durante diez años."),
        ("ab", "{F} ¿Le cuentan a la amiga que el collar se perdió?", "No, compran otro sin avisarle", "Sí, la misma noche del baile", "El resumen señala que no le avisan."),
        ("abc", "{F} ¿Qué se descubre al final?", "Que el collar prestado era falso", "Que el marido lo había escondido", "Que la amiga nunca tuvo un collar", "La señora Forestier revela que no era de diamantes verdaderos."),
        ("abc", "{F} ¿Qué simboliza mejor el collar?", "Las apariencias de riqueza", "El cariño entre los esposos", "La paciencia en el trabajo", "Parece valioso y no lo es, como el lujo que Matilde quiere mostrar."),
        ("ab", "{F} El final es una ironía de situación porque:", "el sacrificio se hizo para reponer algo de poco valor", "Matilde asiste a una fiesta elegante del ministerio", "Ocurre lo contrario de lo que todo el relato hacía suponer."),
        ("abc", "{F} ¿Qué tema se relaciona con el sueño de Matilde?", "La ambición por pertenecer a otra clase social", "La amistad entre vecinos de la infancia", "La vida de quienes viajan lejos de su país", "Sueña con un lujo que no tiene."),
        ("abc", "{F} ¿Qué motivo literario es el eje de la historia?", "Un objeto prestado que se pierde", "Un hijo que vuelve a su casa", "Una batalla entre dos ejércitos", "La pérdida del collar desencadena todo lo demás."),
        ("ab", "{F} ¿Qué efecto produce que la verdad aparezca solo al final?", "Sorprende y obliga a releer los diez años de esfuerzo", "Confirma algo que se sabía desde el comienzo del cuento", "El dato reservado cambia el sentido de lo anterior."),
        ("abc", "{F} ¿Qué decisión de los personajes hace posible el desenlace irónico?", "Reponer el collar en silencio sin hablar con la amiga", "Aceptar la invitación a la fiesta del ministerio", "Volver a casa después de terminar el baile", "Si hubieran contado la pérdida, habrían sabido que era falso."),
        ("ab", "{F} ¿Por qué ayuda saber que el cuento es realista?", "Invita a fijarse en el dinero y las diferencias sociales", "Obliga a creer que Matilde y su marido existieron de verdad", "Realismo describe una mirada atenta a la vida social, no un hecho real."),
        ("abc", "{F} Alguien dice: «El tema es un baile». ¿Qué respuesta lo corrige mejor?", "El baile es una escena; el tema es cuánto cuesta sostener apariencias", "El baile es el tema, porque allí Matilde brilla con el collar de su amiga", "No hay tema, porque el cuento solo entrega una sorpresa", "Separa la escena de la idea que la historia desarrolla."),
        ("abc", "{F} ¿Qué recurso de comparación usaría un narrador para mostrar lo que significa el collar para Matilde?", "El collar brillaba como la vida que siempre le habían negado", "El collar tenía varias piedras y se cerraba con un broche", "El collar estaba guardado en una caja de la señora", "La palabra «como» une el objeto con un deseo."),
    ],
    ctx=("abc", "Una persona de ejemplo piensa endeudarse para una celebración «que se vea importante» y recuerda el cuento. ¿Qué pregunta deja la lectura, sin decidir por ella?", "¿Qué costo tiene sostener una apariencia?", "¿Qué collar conviene usar en la fiesta?", "¿Cuál es la fiesta más elegante de la ciudad?", "El cuento invita a pensar en el precio de aparentar."),
    sc=[("En Lengua y Literatura: ¿qué es un símbolo?", "Un elemento que representa algo más que sí mismo", "El contexto de la obra permite reconocer lo representado."),
        ("En Lengua y Literatura: ¿qué es la ironía de situación?", "Un resultado contrario a lo esperado que cambia el sentido", "Produce sorpresa y obliga a mirar de nuevo los hechos."),
        ("En Lengua y Literatura: ¿qué observa el realismo?", "La vida cotidiana y las diferencias sociales", "Por eso el dinero y el trabajo suelen pesar en sus relatos.")],
    op=("Lee el resumen: {F} Elige un tema y escribe cómo lo muestran el collar y el final. Menciona un recurso y su efecto.",
        "El tema es el costo de las apariencias. El collar parece de diamantes y es falso, igual que el lujo que Matilde persigue. El final irónico impacta porque diez años de trabajo repusieron algo de poco valor.",
        ["formula un tema como idea", "usa hechos del resumen", "nombra un recurso y su efecto"], ["tres o cuatro oraciones"], ["solo recontar el cuento", "dar una moraleja sin pistas"], "Pregunta: «¿Qué hace sentir ese recurso a quien lee?»."),
    reinforce="Escribe un final irónico de dos líneas para una situación cotidiana inventada.",
    extend="Imagina que Matilde cuenta la pérdida la misma noche y explica qué tema quedaría y cuál se perdería.",
)

F3 = ("Comentario modelo (original) sobre «El collar», de Maupassant, cuento donde una mujer pierde un collar prestado, se endeuda diez años para reponerlo y al final sabe que era falso. "
      "[1] «El collar», de Guy de Maupassant, muestra lo caro que puede ser sostener una apariencia. "
      "[2] Matilde pide una joya para parecer rica, y al perderla prefiere endeudarse antes que reconocerlo. "
      "[3] Que el collar resulte falso al final revela que el sacrificio protegía solo una imagen. "
      "[4] En un grupo, una compañera propuso que también habla del silencio: una conversación a tiempo habría cambiado todo. "
      "[5] Por eso creo que el cuento sigue vigente: hoy también se paga mucho por aparentar.")

build(
    O, 3, F3,
    use="Hoy veo paso a paso cómo se arma un comentario literario.",
    prior=["Reconozco temas, motivos y recursos.", "Sé escribir una afirmación y apoyarla.", "He opinado sobre una historia con otras personas."],
    explain=[
        "Un comentario literario presenta una obra y propone una lectura de ella. Tiene una introducción que nombra la obra, el autor y la idea principal; un desarrollo con evidencias y explicación; y un cierre que proyecta la idea.",
        "No es un resumen: de la historia se cuenta solo lo necesario para apoyar la tesis. Tampoco es solo un gusto personal, aunque puede incluir una valoración argumentada.",
        "Cuando la lectura se hizo en grupo, el comentario puede recoger un aporte ajeno diciendo de quién viene la idea: «una compañera propuso...». Reconocerlo es honesto y enriquece el texto.",
    ],
    vocab=[("introducción", "inicio que presenta la obra y la idea principal"), ("desarrollo", "parte que entrega evidencias y las explica"), ("cierre", "final que retoma la idea y la proyecta"), ("conector", "palabra que une ideas y muestra su relación")],
    worked=[
        ("Escribir la introducción", "Datos de ejemplo: cuento «La red», autora inventada Ema Soto, idea: la solidaridad entre pescadores.", ["Nombro obra y autora.", "Agrego un verbo que anuncie la lectura: muestra.", "Cierro con la idea."], "«La red», de Ema Soto, muestra que en el mar nadie se salva solo"),
        ("Unir evidencia y explicación", "Evidencia de ejemplo: un pescador comparte su única red.", ["Escribo la evidencia.", "Agrego «esto muestra que» y explico."], "Un pescador comparte su única red; esto muestra que pone al grupo antes que su ventaja"),
    ],
    mistakes=[("Dedicar casi todo el texto a recontar la historia.", "Contar es más fácil que explicar.", "Cuenta solo el hecho que necesitas y explica qué muestra."),
              ("Presentar como propia la idea de otra persona.", "No se ve necesario decir de quién vino.", "Menciona el aporte: «en la conversación se propuso...».")],
    T=[
        ("abc", "{F} ¿Qué fragmento presenta la obra, el autor y la tesis?", "El [1]", "El [3]", "El [5]", "Allí se nombran la obra y el autor junto a la idea central."),
        ("{F} ¿Qué número de fragmento recoge el aporte de otra persona?", "4", "El fragmento 4 dice que una compañera propuso una idea."),
        ("ab", "{F} El fragmento [5] funciona como:", "cierre que proyecta la idea al presente", "introducción que presenta al autor", "Retoma la tesis y la conecta con hoy."),
        ("abc", "{F} ¿Cuál es la tesis del comentario?", "Sostener una apariencia puede ser muy caro", "Matilde pide prestada una joya a su amiga", "Una compañera habló del silencio", "Es la idea que los demás fragmentos apoyan."),
        ("abc", "{F} ¿Qué función cumple el fragmento [2]?", "Entregar un hecho de la obra como evidencia", "Despedirse de quienes leen el texto", "Presentar una biografía de la compañera", "Cuenta solo lo necesario para sostener la tesis."),
        ("ab", "{F} En el fragmento [3], la palabra «revela» introduce:", "una explicación de lo que significa el hecho", "un nuevo hecho de la historia que no se había contado", "Después de ella se interpreta el descubrimiento final."),
        ("abc", "{F} ¿Por qué no es un simple resumen?", "Porque explica qué significan los hechos que menciona", "Porque da una opinión sin mencionar hechos del cuento", "Porque está dividido en fragmentos numerados", "La explicación lo convierte en comentario."),
        ("abc", "{F} ¿Qué conector abre el cierre?", "«Por eso»", "«En un grupo»", "«Al perderla»", "El fragmento 5 comienza con «Por eso» y saca una conclusión."),
        ("ab", "{F} ¿Qué oración reconoce honestamente un aporte del grupo?", "«Un compañero notó que el marido también calla.»", "«Yo solo descubrí, sin ayuda, que el marido calla.»", "Dice de quién viene la observación."),
        ("abc", "Datos: poema inventado «Andén», autora inventada Rosa Mena, trata de la espera. ¿Cuál introducción está completa?", "El poema «Andén», de Rosa Mena, retrata lo larga que se vuelve la espera", "Este poema es muy bonito y a mí me hizo recordar muchas cosas de antes", "La autora escribió varias cosas sobre distintos lugares", "Tiene título, autora y una idea que se puede desarrollar."),
        ("ab", "{F} Si se borrara el fragmento [3], ¿qué perdería el comentario?", "La explicación del final, que es la prueba más fuerte", "La presentación de la obra, de su autor y de la idea central", "El descubrimiento final apoya con más fuerza la idea."),
        ("abc", "{F} ¿Qué oración agregaría mejor evidencia después del fragmento [2]?", "El matrimonio trabaja diez años para pagar la deuda", "A muchas personas les gustan las fiestas elegantes", "Los diamantes son piedras que brillan con la luz", "Es un hecho del cuento que muestra el costo."),
        ("abc", "{F} Para la audiencia de un boletín vecinal que no conoce el cuento, ¿qué conviene agregar al inicio?", "Una línea que cuente la situación de Matilde", "Una lista de todos los cuentos del autor", "El número de páginas de cada edición", "Sin ese contexto mínimo no se entenderían las evidencias."),
    ],
    ctx=("abc", "En el boletín de un sindicato de ejemplo piden un comentario breve de un cuento leído en grupo. ¿Qué estructura conviene entregar?", "Presentación con tesis, evidencias explicadas y un cierre", "Solo el relato completo, contado con todos sus detalles", "Una lista de quién asistió a la reunión de lectura", "Es la forma propia de un comentario que otros puedan seguir."),
    sc=[("En Lengua y Literatura: ¿qué partes tiene un comentario literario?", "Introducción, desarrollo y cierre", "Cada parte cumple una función distinta en el texto."),
        ("En Lengua y Literatura: ¿cuánto de la historia se cuenta en un comentario?", "Solo lo necesario para apoyar la tesis", "El resto del espacio es para explicar."),
        ("En Lengua y Literatura: ¿cómo se incorpora una idea ajena?", "Diciendo que fue propuesta por otra persona", "Reconocer el aporte es parte de la honestidad al escribir.")],
    op=("Lee el modelo: {F} Escribe tu propio comentario sobre otro tema del mismo cuento, por ejemplo la ambición o el silencio, con las tres partes.",
        "«El collar», de Maupassant, muestra el peso del silencio. Matilde y su marido reponen la joya sin hablar con la amiga, y trabajan diez años. Al final saben que bastaba preguntar. Por eso creo que callar por orgullo puede salir muy caro.",
        ["presenta obra, autor y tesis", "usa un hecho como evidencia", "cierra proyectando la idea"], ["un texto de cuatro o cinco oraciones"], ["copiar el modelo", "omitir la explicación"], "Marca con I, D y C las tres partes y revisa que estén."),
    reinforce="Reescribe solo la introducción del modelo con otras palabras.",
    extend="Agrega al comentario un fragmento que recoja una idea contraria y respóndela con respeto.",
)

F4 = ("Relato (original) «El bus de las seis». Todas las mañanas, don Hernán guardaba el asiento junto a la ventana para la señora Lidia, que subía tres paraderos después. Nunca conversaban más que «buenos días». "
      "Un lunes Lidia no subió, ni el martes. El miércoles Hernán bajó en el paradero de ella y preguntó en el almacén. «Está con licencia, vive en la casa verde», le dijeron. "
      "Dejó en la puerta una bolsa con pan y se fue sin tocar el timbre. Llegó tarde al trabajo y no dio explicaciones. "
      "Conversación del grupo (ejemplo). Pía: «Es una historia de amor». Omar: «Es sobre no estar solo en la ciudad».")

build(
    O, 4, F4,
    use="Hoy practico una interpretación en grupo y la convierto en comentario.",
    prior=["Conozco las partes de un comentario.", "Distingo tema y motivo.", "He compartido rutinas con personas que casi no conozco."],
    explain=[
        "Conversar para interpretar tiene reglas simples: cada idea se acompaña de una pista, se escucha completa y se responde a la idea, no a la persona. Así dos lecturas distintas se pueden afinar mutuamente, sin que nadie tenga que quedar como ganador.",
        "Hay expresiones útiles: «estoy de acuerdo en... porque», «yo agregaría», «no lo veo así, porque el texto dice...». Ayudan a disentir sin cortar la conversación.",
        "Después se escribe. El grupo puede llegar a una tesis común o registrar el desacuerdo. En ambos casos el comentario debe sostenerse en lo que el relato muestra.",
    ],
    vocab=[("pista textual", "palabra o hecho del texto que apoya una idea"), ("disentir", "pensar distinto y explicarlo"), ("consenso", "acuerdo al que llega un grupo"), ("matizar", "precisar una idea para que no sea tan absoluta")],
    worked=[
        ("Responder a una idea", "Idea de ejemplo: «El personaje es egoísta».", ["Reconozco qué observó la persona.", "Agrego una pista distinta.", "Propongo matizar."], "«Veo que pensó en sí mismo al principio, pero después presta su abrigo: yo diría que cambia»"),
        ("Llegar a una tesis común", "Idea A: trata del miedo. Idea B: trata del valor.", ["Busco cómo se conectan.", "Formulo una frase que incluya ambas."], "El relato muestra que el valor aparece cuando se actúa a pesar del miedo"),
    ],
    mistakes=[("Descalificar a quien piensa distinto.", "Se toma el desacuerdo como ataque.", "Habla de la idea y vuelve al texto."),
              ("Aceptar todo sin revisar para evitar discutir.", "Se confunde respeto con silencio.", "Pregunta por la pista y di con calma si no la ves.")],
    T=[
        ("abc", "{F} ¿Qué hacía Hernán cada mañana?", "Guardaba un asiento para Lidia", "Compraba el diario para Lidia", "Conducía el bus hasta el centro", "El relato abre con ese gesto repetido."),
        ("{F} ¿Cuántos paraderos después subía Lidia? Escribe el número en palabras.", "tres", "El texto dice que subía tres paraderos después."),
        ("ab", "{F} ¿Tocó Hernán el timbre de la casa verde?", "No, dejó la bolsa y se fue", "Sí, y conversó con ella", "El final del relato lo dice expresamente."),
        ("abc", "{F} ¿Qué pista apoya a Omar, que habla de no estar solo?", "Un saludo diario basta para que alguien note una ausencia", "El bus pasa a las seis de la mañana por el barrio", "En el almacén saben cuál es la casa donde ella vive", "Muestra que había un vínculo que acompañaba."),
        ("abc", "{F} ¿Qué pista debilita afirmar con seguridad que es amor de pareja?", "Nunca conversaban más que para saludarse", "Hernán llegó atrasado a su trabajo ese miércoles", "Lidia estaba con licencia", "El texto no muestra declaración ni sentimientos de pareja."),
        ("ab", "{F} ¿Cómo puede responder Omar a Pía?", "«Veo mucho cariño; yo lo llamaría cuidado, porque casi no se hablan.»", "«Tú siempre ves romances donde no hay nada; parece que no sabes leer bien.»", "Responde a la idea y aporta una pista."),
        ("abc", "{F} ¿Qué tesis podría reunir ambas lecturas?", "Un gesto pequeño y repetido puede convertirse en afecto que cuida", "El bus de las seis es un medio de transporte muy usado en la ciudad", "Una persona dice una cosa y la otra dice algo distinto", "Incluye el cariño y la compañía sin exagerar."),
        ("abc", "{F} ¿Cuál es el motivo concreto del relato?", "El asiento guardado", "La soledad urbana", "El cuidado mutuo", "El asiento es el elemento que se repite y se puede señalar."),
        ("ab", "{F} Que Hernán no dé explicaciones en el trabajo sugiere que:", "considera su gesto algo íntimo", "olvidó dónde había estado", "Prefiere guardarse lo que hizo por Lidia."),
        ("abc", "{F} ¿Qué oración matiza la afirmación «en la ciudad nadie se preocupa por nadie»?", "A veces la ciudad parece indiferente, pero el relato muestra una excepción", "En la ciudad absolutamente nadie se preocupa jamás por otra persona", "La ciudad tiene muchos buses y mucha gente que viaja temprano cada mañana", "Limita la idea y la contrasta con el relato."),
        ("ab", "{F} En el grupo no logran acuerdo sobre si hay amor. ¿Qué pueden escribir?", "Que hay dos lecturas, con la pista que sostiene cada una", "Que, como no hay acuerdo, todavía no se puede escribir nada", "Registrar el desacuerdo fundamentado también es válido."),
        ("abc", "{F} ¿Qué inicio de comentario recoge el trabajo del grupo?", "«Al conversar sobre “El bus de las seis” vimos que trata del cuidado entre casi desconocidos.»", "«Ayer nos juntamos y estuvo bueno porque hablamos harto rato de varias cosas.»", "«Pía y Omar son dos personas que participan en un grupo de lectura y que piensan distinto.»", "Nombra la obra y entrega una idea que se desarrollará."),
        ("abc", "{F} ¿Qué pregunta ayudaría al grupo a profundizar?", "¿Por qué Hernán se va sin tocar el timbre?", "¿De qué marca era el bus de la línea?", "¿Cuánto costaba el pasaje ese lunes?", "Apunta a una decisión que se puede interpretar con el texto."),
    ],
    ctx=("abc", "En una reunión de lectura de ejemplo, una persona tímida propone una idea con voz baja y otra la interrumpe. ¿Qué ayuda más a la interpretación colaborativa?", "Pedir que termine y preguntarle en qué parte lo notó", "Seguir con la idea de quien habla más fuerte", "Anotar solo las ideas que coinciden con la propia", "Escuchar completo y pedir la pista suma lecturas."),
    sc=[("En Lengua y Literatura: ¿a qué se responde al disentir?", "A la idea y sus pistas, no a la persona", "Así el desacuerdo ayuda a leer mejor."),
        ("En Lengua y Literatura: ¿qué significa matizar?", "Precisar una idea para que no sea tan absoluta", "Palabras como «a veces» o «en parte» ayudan a hacerlo."),
        ("En Lengua y Literatura: ¿qué se escribe si el grupo no llega a acuerdo?", "Las distintas lecturas con la pista de cada una", "El desacuerdo fundamentado también es un resultado.")],
    op=("Lee el relato y la conversación: {F} Escribe lo que responderías a Pía o a Omar y luego un comentario de tres partes que recoja su idea.",
        "A Pía le diría: veo el cariño, pero como casi no se hablan, lo llamaría cuidado. «El bus de las seis» muestra que un gesto repetido crea un vínculo: cuando Lidia falta, Hernán la busca y le deja pan. Como propuso Omar, así la ciudad se vuelve menos solitaria.",
        ["responde con una pista", "escribe tesis, evidencia y cierre", "reconoce el aporte del grupo"], ["una respuesta y un texto breve"], ["responder sin pista", "borrar la idea ajena"], "Pregunta: «¿Dónde se ve en el relato lo que dices?»."),
    reinforce="Escribe tres expresiones que podrías usar para disentir con respeto.",
    extend="Inventa una tercera lectura del relato y señala la pista que la sostiene.",
)

F5 = ("Microrrelato (original) «Turno compartido». En la lavandería del hospital, dos mujeres doblan sábanas, una frente a la otra. No hablan el mismo idioma. Para doblar una sábana grande se necesitan cuatro manos: "
      "una levanta, la otra entiende; una tira, la otra espera. A fin de mes, cuando Nadège recibe una mala noticia de su país, Juana no le pregunta nada. Le acerca la punta de una sábana. Nadège la toma. Siguen doblando. "
      "Encargo (ejemplo): el comité de bienestar pide un comentario para el diario mural del personal.")

build(
    O, 5, F5,
    use="Hoy aplico el comentario a un texto sobre el trabajo, pensando en quienes lo van a leer.",
    prior=["Escribo comentarios con tres partes.", "Integro ideas de otras personas.", "Conozco la ayuda que se da sin palabras en un trabajo."],
    explain=[
        "Escribir para una audiencia concreta obliga a decidir. En un diario mural se lee de pie y rápido: conviene un título claro, frases cortas, una sola idea fuerte y la obra presentada en una línea.",
        "La adecuación es ajustar el texto a la situación: quién lee, dónde y para qué. Un comentario para compañeros puede cerrar con una invitación a conversar, sin exponer experiencias privadas de nadie.",
        "En este microrrelato hay un motivo muy antiguo, el de la ayuda silenciosa, y recursos como la oposición en frases paralelas: una levanta, la otra entiende. Esa repetición de la forma produce un ritmo parecido al movimiento de doblar.",
    ],
    vocab=[("adecuación", "ajuste del texto a quien lee y a la situación"), ("paralelismo", "frases construidas de modo parecido, una junto a otra"), ("microrrelato", "relato muy breve que sugiere más de lo que cuenta"), ("elipsis", "dato que el texto calla y quien lee completa")],
    worked=[
        ("Reconocer una elipsis", "Frase de ejemplo: «Volvió del médico y guardó la cuna.»", ["El texto no dice qué ocurrió en la consulta.", "Quien lee completa que fue una mala noticia."], "El silencio sobre la noticia es una elipsis que invita a deducir"),
        ("Titular para un mural", "Idea de ejemplo: el relato trata de acompañarse sin hablar.", ["Busco pocas palabras.", "Evito contar el final."], "Título: «Acompañar sin palabras»"),
    ],
    mistakes=[("Escribir para un mural un texto largo y enredado.", "Se piensa que más palabras se ven mejor.", "Deja una idea, una evidencia y un cierre breve."),
              ("Usar el comentario para contar problemas de compañeros reales.", "El relato recuerda casos conocidos.", "Habla del texto; las historias ajenas no se publican.")],
    T=[
        ("abc", "{F} ¿Dónde trabajan las dos mujeres?", "En la lavandería de un hospital", "En la cocina de un restorán", "En una fábrica de telas", "La primera frase del relato lo indica."),
        ("{F} ¿Cuántas manos se necesitan para doblar una sábana grande? Escribe el número en palabras.", "cuatro", "El relato dice que se necesitan cuatro manos."),
        ("ab", "{F} ¿Se comunican con el mismo idioma?", "No, hablan idiomas distintos", "Sí, conversan durante el turno", "El texto dice que no comparten idioma."),
        ("abc", "{F} ¿Qué tema desarrolla mejor el microrrelato?", "La solidaridad que no necesita palabras", "El aprendizaje de un idioma extranjero", "La higiene dentro de los hospitales", "El acompañamiento ocurre a través del trabajo compartido."),
        ("abc", "{F} ¿Qué recurso aparece en «una levanta, la otra entiende; una tira, la otra espera»?", "Paralelismo", "Hipérbole", "Onomatopeya", "Son frases construidas con la misma forma."),
        ("ab", "{F} ¿Qué efecto produce esa repetición de forma?", "Un ritmo que recuerda el movimiento coordinado de doblar", "Una confusión que impide saber cuál de las dos hace cada cosa", "La forma imita la coordinación de las dos."),
        ("abc", "{F} ¿Qué información calla el relato?", "Cuál es la mala noticia", "Dónde trabaja Nadège", "Quién le acerca la sábana", "Esa omisión deja que quien lee complete."),
        ("abc", "{F} Acercar la punta de la sábana puede interpretarse como:", "ofrecer compañía y seguir juntas", "apurar el trabajo atrasado", "pedir que deje de pensar", "Ocurre justo después de la mala noticia, sin exigir explicaciones."),
        ("ab", "{F} ¿Cuál título conviene para el mural?", "«Cuatro manos, sin palabras»", "«Reflexiones generales sobre diversos asuntos que pasan»", "Es breve, claro y se relaciona con el relato."),
        ("abc", "{F} ¿Qué primera oración se adecua mejor a ese mural?", "«“Turno compartido” cuenta cómo dos compañeras se acompañan mientras doblan sábanas.»", "«El presente documento tiene por finalidad exponer ciertas consideraciones preliminares.»", "«Como dijo alguien de la sección el otro día, a una colega le pasó algo muy parecido.»", "Presenta la obra con claridad sin exponer a nadie."),
        ("ab", "{F} Un borrador del mural incluye el problema familiar de una trabajadora real. ¿Qué corresponde?", "Quitarlo: el comentario habla del texto y cuida la privacidad", "Dejarlo: así el texto se vuelve más cercano e interesante", "Nadie debe quedar expuesto por un comentario literario."),
        ("abc", "{F} ¿Qué cierre invita a conversar sin imponer?", "«¿Qué gesto de tu turno acompaña sin hablar?»", "«Quien no esté de acuerdo no entendió nada.»", "«Todos deben ayudar o serán mal mirados.»", "Abre una pregunta respetuosa a quienes leen."),
        ("abc", "{F} ¿Con qué motivo conocido de muchas historias se relaciona?", "El de la ayuda entre quienes son distintos", "El del viaje en busca de un tesoro escondido", "El del duelo entre dos rivales", "Dos personas de distinto idioma se apoyan."),
    ],
    ctx=("abc", "En un casino de ejemplo quieren pegar tu comentario junto al reloj de marcar, donde la gente se detiene poco rato. ¿Qué versión conviene?", "Título, tres oraciones y una pregunta final", "Dos páginas con todo el análisis en letra chica", "Solo el nombre del relato, sin ninguna idea", "Se adapta a una lectura breve sin perder la idea."),
    sc=[("En Lengua y Literatura: ¿qué es adecuar un texto?", "Ajustarlo a quien lee, al lugar y al propósito", "El mismo contenido cambia de forma según la situación."),
        ("En Lengua y Literatura: ¿qué es una elipsis?", "Algo que el texto calla y quien lee completa", "En un microrrelato la elipsis concentra mucho sentido."),
        ("En Lengua y Literatura: ¿qué es el paralelismo?", "Frases construidas de forma parecida y puestas juntas", "Produce ritmo y permite comparar sus contenidos.")],
    op=("Lee el microrrelato y el encargo: {F} Escribe el comentario para el mural: título, presentación, tesis con una evidencia y una pregunta final.",
        "Cuatro manos, sin palabras. «Turno compartido» muestra a dos compañeras que no hablan el mismo idioma. Creo que enseña que acompañar es posible sin discursos: tras la mala noticia, Juana solo acerca la sábana y Nadège la toma. ¿Qué gesto acompaña en tu trabajo?",
        ["se adapta a un mural", "tiene tesis y evidencia", "cierra con una pregunta respetuosa"], ["cuatro a seis oraciones con título"], ["texto demasiado largo", "contar casos de personas reales"], "Léelo en menos de un minuto: ¿se entiende la idea?"),
    reinforce="Escribe dos frases paralelas sobre un trabajo hecho entre dos.",
    extend="Reescribe tu comentario para leerlo en una reunión y anota qué cambiaste y por qué.",
)

F6 = ("Borrador de un estudiante (ejemplo) sobre el microrrelato «La banca» (original), en que un anciano pinta cada primavera la banca donde se sentaba con su esposa fallecida, y los vecinos empiezan a ayudarle: "
      "«[1] El cuento es de un señor que pinta una banca. [2] Despues la pinta otra vez. [3] Los vecinos llegan con brochas. [4] Me gustó harto. [5] El tema es la banca.»")

build(
    O, 6, F6,
    use="Hoy reviso un comentario, lo reescribo y evalúo mi propio avance.",
    prior=["Conozco las partes de un comentario.", "Distingo tema, motivo y recurso.", "Sé revisar pensando en quien lee."],
    explain=[
        "Revisar empieza por las ideas: ¿hay una tesis?, ¿el tema está formulado como idea?, ¿las evidencias la apoyan? Después se mira la organización y al final la ortografía y la puntuación. Corregir solo tildes deja intactos los problemas mayores.",
        "Algunas señales de alerta son: puro resumen, un tema que es un objeto, un «me gustó» sin razones y oraciones sueltas sin conectores.",
        "Evaluar el propio avance es nombrar con precisión qué ya logras y qué sigue. «Escribo mejor» dice poco; «ya formulo la tesis, me falta explicar las evidencias» orienta el próximo paso.",
    ],
    vocab=[("borrador", "primera versión que se puede mejorar"), ("reescritura", "nueva versión que cambia ideas, orden o expresión"), ("retroalimentación", "comentario que señala logros y mejoras"), ("autoevaluación", "revisión del propio trabajo con criterios")],
    worked=[
        ("Reparar un tema mal formulado", "Frase de ejemplo: «El tema es la maleta».", ["La maleta es un objeto: es un motivo.", "Pregunto qué idea representa en la historia: partir y recomenzar."], "El tema es la posibilidad de recomenzar; la maleta es el motivo"),
        ("Corregir en orden", "Borrador de ejemplo con puro resumen y una tilde ausente.", ["Primero agrego la tesis.", "Luego conecto las ideas.", "Al final pongo la tilde."], "Se corrige de las ideas a la ortografía"),
    ],
    mistakes=[("Revisar únicamente la ortografía.", "Son los errores más fáciles de ver.", "Comienza por la tesis y las evidencias."),
              ("Borrar todo lo escrito al recibir una observación.", "Se toma la observación como fracaso.", "Conserva lo que sirve y cambia lo señalado.")],
    T=[
        ("abc", "{F} ¿Qué hacen los vecinos en el microrrelato?", "Ayudan a pintar con sus brochas", "Se llevan la banca a otro lugar", "Piden que deje de pintar", "El resumen dice que empiezan a ayudarle."),
        ("{F} Una palabra del fragmento [2] necesita tilde. Escríbela correctamente.", "Después", "La palabra «Después» lleva tilde en la última sílaba."),
        ("ab", "{F} El fragmento [4] es:", "una valoración sin razones", "una evidencia del texto", "Solo declara gusto y no explica por qué."),
        ("abc", "{F} ¿Cuál es el principal problema del borrador?", "Resume y no propone una lectura", "Usa demasiadas palabras difíciles", "Cita demasiadas obras distintas", "Casi todas las oraciones solo cuentan lo que pasa."),
        ("abc", "{F} ¿Qué es en realidad la banca?", "Un motivo", "Un tema", "Un narrador", "Es el objeto concreto en torno al que gira la historia."),
        ("ab", "{F} ¿Cuál formula mejor el tema?", "El recuerdo compartido ayuda a sobrellevar una pérdida", "La manera en que se pinta una banca de madera en primavera", "La primera es una idea humana; la otra, una acción."),
        ("abc", "{F} ¿Qué evidencia apoya que el duelo se vuelve compartido?", "Los vecinos llegan con brochas", "El señor vuelve a pintar solo", "La banca está hecha para sentarse", "La llegada de otros muestra que ya no está solo en su rito."),
        ("abc", "{F} ¿Qué conector une mejor «pinta la banca para recordar» y «los vecinos convierten ese rito en algo común»?", "«y con el tiempo»", "«por lo tanto nunca»", "«o en cambio ninguno»", "Marca el paso del gesto personal al compartido."),
        ("ab", "{F} ¿En qué orden conviene revisar?", "Ideas, organización y después ortografía", "Ortografía, tipo de letra y después ideas", "Lo que más cambia el sentido se revisa primero."),
        ("abc", "{F} ¿Qué retroalimentación es útil para el autor del borrador?", "«Cuentas bien los hechos; agrega qué significan y por qué»", "«Está todo mal planteado; mejor no sigas con este texto»", "«Muy bonito, no le cambies absolutamente nada»", "Reconoce un logro y señala una mejora concreta."),
        ("ab", "{F} ¿Cuál autoevaluación orienta mejor?", "«Ya presento la obra; me falta explicar mis evidencias»", "«Creo que más o menos me salió, aunque no sé bien por qué»", "Nombra un logro y un paso específico."),
        ("abc", "{F} ¿Qué relación con otra historia conocida podría enriquecer el comentario sin forzarlo?", "Un relato de alguien que cuida un árbol en memoria de otra persona", "Una guía que entrega las medidas para construir muebles de jardín", "Una nota sobre el precio de distintos tipos de pintura", "Comparte el motivo de cuidar algo para recordar."),
        ("abc", "{F} ¿Qué cierre completa mejor el comentario reescrito?", "«Así, “La banca” sugiere que recordar con otros alivia la pérdida.»", "«Y eso es todo lo que pasa en este cuento de la banca.»", "«Por eso las bancas de las plazas deberían pintarse más seguido.»", "Retoma la tesis y la deja clara."),
    ],
    ctx=("abc", "Una compañera de ejemplo te pide revisar su comentario antes de publicarlo en un boletín. ¿Qué haces primero?", "Buscar su tesis y decirle si la entiendes", "Marcar con rojo cada coma que cambiarías", "Reescribirlo completo con tus propias ideas", "Revisar la idea central respeta su autoría y ataca lo principal."),
    sc=[("En Lengua y Literatura: ¿qué se revisa antes que la ortografía?", "La tesis, las evidencias y la organización", "Son las que determinan si el texto comunica una lectura."),
        ("En Lengua y Literatura: ¿qué tiene una buena retroalimentación?", "Un logro reconocido y una mejora concreta", "Así quien escribe sabe qué mantener y qué cambiar."),
        ("En Lengua y Literatura: ¿qué señal muestra que un texto es solo resumen?", "Cuenta hechos y no dice qué significan", "Falta la lectura propia sostenida en pistas.")],
    op=("Lee el borrador: {F} Reescríbelo con introducción, desarrollo y cierre. Después anota un logro tuyo y un paso siguiente.",
        "«La banca» muestra que el recuerdo compartido ayuda a vivir una pérdida. Un anciano pinta cada primavera la banca donde se sentaba con su esposa; después los vecinos llegan con brochas. Así su rito deja de ser solitario. Logro: formulo la tesis. Sigo con los conectores.",
        ["incluye las tres partes", "formula el tema como idea", "declara logro y paso siguiente"], ["un comentario de cuatro oraciones y dos de autoevaluación"], ["solo corregir tildes", "dejar el objeto como tema"], "Compara tu versión con el borrador y marca tres mejoras."),
    reinforce="Corrige en una frase tuya primero la idea y luego la ortografía.",
    extend="Intercambia comentarios con otra persona y entrégale un logro y una mejora.",
)

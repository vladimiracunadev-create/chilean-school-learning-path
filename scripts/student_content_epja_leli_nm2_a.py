"""Lengua y Literatura EPJA Media Nivel 2, módulo 1: OAD-01, interpretar una obra dramática según sus contextos de producción y recepción. Escenas originales; Otelo se resume con palabras propias."""
from __future__ import annotations

from epja_leli_nm2_a_common import build

O = "EPJA-LELI-NM2-OAD-01"

F1 = ("Escena (original) «La silla». ELBA entra al comedor y ve la silla de la cabecera corrida contra la pared. ELBA: ¿Quién corrió la silla de papá? "
      "TOMÁS (sin levantar la vista): Yo. Hacía falta espacio. ELBA: Hace falta él. TOMÁS: Se fue a trabajar al norte hace dos años, Elba. "
      "(ELBA devuelve la silla a su lugar, lentamente. TOMÁS la mira y no dice nada.)")

build(
    O, 1, F1,
    use="Hoy interpreto: doy un sentido a lo que ocurre en una escena y lo respaldo con pistas.",
    prior=["Interpreto gestos y silencios en el trabajo y en la casa.", "Sé contar de qué trata una historia.", "He visto teatro, teleseries o escenas actuadas."],
    explain=[
        "Interpretar es dar un significado a algo y explicar por qué. Lo haces a diario: si una compañera llega callada, piensas que algo le pasa y te fijas en señales. Con una obra literaria ocurre lo mismo, pero las señales están en el texto.",
        "Una obra dramática se escribe para ser actuada. Tiene diálogos, que son las palabras de los personajes, y acotaciones, que son indicaciones entre paréntesis o en cursiva sobre gestos, lugar o tono. Ambas entregan pistas.",
        "Una buena interpretación sigue tres pasos: elegir qué elemento interpretar, proponer un significado coherente y respaldarlo con algo que el texto dice o muestra. Puede haber más de una interpretación válida, pero ninguna puede contradecir el texto.",
    ],
    vocab=[("interpretación", "significado que se propone y se respalda con pistas"), ("obra dramática", "texto escrito para ser representado"), ("diálogo", "palabras que dicen los personajes"), ("acotación", "indicación sobre gestos, tono o lugar que no se dice en voz alta")],
    worked=[
        ("Interpretar una situación diaria", "Caso de ejemplo: en una oficina, la puerta tiene pegado un círculo rojo y nadie explica nada.", ["Elijo qué interpretar: el círculo rojo.", "Propongo un significado: por ahora no se debe entrar.", "Respaldo: el rojo suele usarse para detener o advertir."], "El círculo indica esperar o no entrar, porque el rojo suele advertir"),
        ("Interpretar una acotación", "Fragmento (original): ANA: Estoy bien. (Dobla una y otra vez el mismo paño.)", ["Las palabras dicen que está bien.", "La acotación muestra un gesto repetido.", "Junto ambas pistas."], "Ana probablemente está inquieta aunque diga lo contrario"),
    ],
    mistakes=[("Opinar sin apoyarse en lo que dice el texto.", "Se parte de lo que uno imaginó y no de las pistas.", "Termina cada idea con «lo sé porque el texto muestra...»."),
              ("Leer solo los diálogos y saltarse las acotaciones.", "Se cree que lo escrito entre paréntesis no importa.", "Lee las acotaciones: muestran lo que los personajes no dicen.")],
    T=[
        ("abc", "{F} ¿Qué objeto provoca la discusión?", "La silla de la cabecera", "La mesa del comedor", "La puerta de la casa", "Elba pregunta quién corrió la silla de su papá."),
        ("{F} ¿Cuántos años hace que el padre se fue, según Tomás? Escribe el número en palabras.", "dos", "Tomás dice que se fue al norte hace dos años."),
        ("ab", "{F} Las palabras «sin levantar la vista» son:", "una acotación sobre el gesto de Tomás", "un diálogo que Tomás le dice a Elba", "Están entre paréntesis y describen un gesto que no se pronuncia."),
        ("abc", "{F} Elba responde «Hace falta él». ¿Qué quiere decir?", "Que echa de menos a su padre, no el espacio", "Que falta una persona para mover muebles", "Que el comedor quedó demasiado pequeño", "Cambia la frase de Tomás: lo que falta es el padre."),
        ("abc", "{F} ¿Qué puede significar la silla en la escena?", "El lugar del padre que Elba no quiere perder", "Un mueble viejo que conviene vender pronto", "El premio para quien llegue primero a comer", "La silla representa a quien se sentaba en ella."),
        ("ab", "{F} Elba devuelve la silla «lentamente». ¿Qué aporta esa palabra?", "Muestra que el gesto tiene peso y cuidado para ella", "Muestra que la silla pesa demasiado para sus brazos", "El modo de hacerlo indica que le importa lo que la silla recuerda."),
        ("abc", "{F} ¿Qué respaldo sirve para decir que Elba extraña a su padre?", "Dice «Hace falta él» y repone la silla", "Entra al comedor y hace una pregunta", "Tomás habla sin levantar la vista", "Esas dos pistas hablan directamente de lo que Elba siente."),
        ("abc", "Escena (original): JEFE: Quédate hasta las nueve. ROSA: (mira el reloj, guarda la foto de su hija) Claro. ¿Qué interpretación se apoya mejor en las pistas?", "Rosa acepta, pero quisiera estar con su hija", "Rosa está feliz de quedarse hasta muy tarde", "Rosa no entendió lo que le pidió su jefe", "Mirar el reloj y guardar la foto sugieren que piensa en su hija."),
        ("ab", "{F} Un lector dice: «Tomás odia a su padre». ¿Está respaldado?", "No: el texto muestra que corrió la silla, no que lo odie", "Sí: quien mueve una silla demuestra odio por su dueño", "Una acción pequeña no alcanza para afirmar un sentimiento tan fuerte."),
        ("abc", "{F} Tomás mira a Elba y calla. ¿Qué lectura de ese silencio es coherente?", "Nota que a ella le duele y prefiere no discutir", "Está celebrando que acaba de ganar la discusión", "No se dio cuenta de que Elba movió la silla", "La mira, así que ve el gesto; callar puede ser respeto o duda."),
        ("ab", "{F} Una persona cree que Tomás quiere seguir adelante; otra, que le duele recordar. ¿Pueden ser válidas ambas?", "Sí, si cada una se apoya en pistas y no contradice el texto", "No, porque toda obra admite un solo significado correcto", "La interpretación admite variedad siempre que tenga respaldo en el texto."),
        ("abc", "Escena (original): PADRE: Apaga la luz. HIJA: (la deja encendida y se sienta junto a la puerta). ¿Qué significado es más coherente?", "La hija espera a alguien que aún no llega", "La hija obedece de inmediato a su padre", "La hija quiere gastar menos en electricidad", "Deja la luz y se queda junto a la puerta, como quien espera."),
        ("{F} Escribe el nombre del personaje que corrió la silla.", "Tomás", "Él responde «Yo» a la pregunta que hace Elba."),
    ],
    ctx=("abc", "En una reunión de ejemplo, una persona cruza los brazos, mira la puerta y dice «sí, todo perfecto». ¿Qué interpretación es prudente?", "Quizás no está de acuerdo; conviene preguntarle", "Es seguro que está furiosa con todos los presentes", "Está de acuerdo y no hay nada más que observar", "Las señales no calzan con las palabras, pero no bastan para asegurar."),
    sc=[("En Lengua y Literatura: ¿qué es interpretar un texto?", "Proponer un significado y respaldarlo con pistas del texto", "Sin respaldo es solo una impresión personal sobre la obra."),
        ("En Lengua y Literatura: ¿qué es una acotación?", "Una indicación de gestos, tono o lugar en una obra dramática", "No se dice en voz alta, pero orienta la representación."),
        ("En Lengua y Literatura: ¿para qué se escribe una obra dramática?", "Para ser representada ante un público", "Por eso usa diálogos y acotaciones para mostrar la acción.")],
    op=("Lee la escena: {F} Escribe una interpretación de lo que significa que Elba devuelva la silla. Usa los tres pasos: elemento, significado y dos pistas del texto.",
        "Elemento: la silla repuesta. Significado: Elba quiere que su padre siga teniendo un lugar. Pistas: dice «Hace falta él» y mueve la silla lentamente.",
        ["propone un significado claro", "usa dos pistas del texto", "no contradice la escena"], ["tres o cuatro oraciones"], ["resumir sin interpretar", "inventar hechos que no están"], "Pregunta: «¿Qué parte de la escena te hace pensar eso?»."),
    reinforce="Describe un gesto que hayas visto hoy y escribe dos significados posibles, cada uno con una pista.",
    extend="Agrega a la escena dos réplicas y una acotación que cambien tu interpretación, y explica por qué cambia.",
)

F2 = ("Escena (original) «Horas extra». Bodega de una empresa, de noche. DON RAMIRO, jefe, está de pie junto a una pila de cajas. "
      "RAMIRO: Se quedan hasta que salga el camión. NELLY (se saca los guantes): Llevamos once horas. RAMIRO: El que no pueda, que no vuelva mañana. "
      "(Silencio. LUCHO, que cargaba una caja, la deja en el suelo. NELLY lo mira. Después, otros dos hacen lo mismo.)")

build(
    O, 2, F2,
    use="Hoy reconozco los elementos del género dramático y el tema de una escena.",
    prior=["Distingo diálogo y acotación.", "Propongo un significado con pistas.", "He visto o escuchado conflictos en un trabajo o en un grupo."],
    explain=[
        "El motor de una obra dramática es el conflicto: el choque entre voluntades o fuerzas que quieren cosas distintas. Sin conflicto no hay tensión que mantenga atento al público.",
        "Los personajes actúan para lograr algo; eso es su motivación. El momento de mayor tensión se llama clímax y la forma en que se resuelve, o queda sin resolver, es el desenlace. El tema es la gran idea de la que trata la obra, como la justicia, el poder o la dignidad.",
        "Un motivo es una situación o imagen más concreta que se repite en muchas historias y ayuda a desarrollar el tema: la espera, el regreso, la traición. Para nombrar el tema no basta con contar lo que pasa: hay que decir de qué idea humana habla.",
    ],
    vocab=[("conflicto", "choque entre fuerzas o voluntades opuestas"), ("clímax", "momento de mayor tensión"), ("tema", "gran idea humana que trata la obra"), ("motivo", "situación o imagen concreta que reaparece en muchas historias")],
    worked=[
        ("Reconocer el conflicto", "Escena (original): MADRE: Venderemos la casa. HIJO: Aquí nací. No firmo.", ["Veo qué quiere cada uno: vender y conservar.", "Las dos voluntades chocan."], "Conflicto: la madre quiere vender y el hijo quiere conservar la casa"),
        ("Pasar del hecho al tema", "Hecho de ejemplo: un joven devuelve un dinero que encontró, aunque lo necesita.", ["El hecho es devolver el dinero.", "Pregunto de qué idea humana habla: actuar bien aun cuando cuesta."], "Tema: la honradez frente a la necesidad"),
    ],
    mistakes=[("Nombrar como tema lo que ocurre.", "Se confunde la anécdota con la idea.", "Di el tema con un concepto, como dignidad, lealtad o poder."),
              ("Creer que conflicto significa solo gritos o golpes.", "Se asocia conflicto con violencia.", "Busca voluntades opuestas, aunque se digan en voz baja.")],
    T=[
        ("abc", "{F} ¿Dónde y cuándo ocurre la acción?", "En una bodega, de noche", "En una oficina, de mañana", "En un camión, a mediodía", "La primera acotación ubica la acción en la bodega y de noche."),
        ("{F} ¿Cuántas horas llevan trabajando según Nelly? Escribe el número en palabras.", "once", "Nelly responde que llevan once horas de trabajo."),
        ("ab", "{F} ¿Qué quiere lograr Don Ramiro?", "Que sigan trabajando hasta que salga el camión", "Que todos se vayan a descansar de inmediato", "Su primera réplica lo ordena de manera directa."),
        ("abc", "{F} ¿Cuál es el conflicto?", "El jefe exige seguir y el equipo resiste", "Nelly y Lucho pelean por unos guantes", "El camión no cabe dentro de la bodega", "Chocan la orden del jefe y el cansancio de quienes trabajan."),
        ("abc", "{F} ¿Cuál es el momento de mayor tensión?", "La amenaza y el silencio que la sigue", "La descripción de las cajas apiladas", "La primera mención del camión", "La amenaza obliga a decidir y el silencio sostiene la espera."),
        ("ab", "{F} Cuando Lucho deja la caja en el suelo, ese gesto es:", "una respuesta sin palabras a la amenaza", "un descuido que no se relaciona con nada", "Ocurre justo después de la amenaza y otros lo imitan."),
        ("abc", "{F} ¿Qué tema trata mejor esta escena?", "La dignidad frente al abuso de poder", "La forma correcta de cargar cajas", "El horario de salida de un camión", "Es la idea humana que hay detrás de la discusión."),
        ("abc", "{F} ¿Qué motivo aparece cuando otros dos imitan a Lucho?", "Un grupo que se une ante una injusticia", "Un héroe que regresa después de años", "Un amor que se mantiene en secreto", "Uno actúa primero y los demás lo acompañan."),
        ("Escena (original): HERMANA: El anillo es mío, mamá me lo prometió. HERMANO: A mí también. ¿Qué objeto quieren ambos? Responde con una palabra.", "anillo", "Los dos afirman que la madre se lo prometió."),
        ("ab", "{F} Si la escena terminara antes de que Lucho dejara la caja, ¿cómo quedaría el desenlace?", "Abierto: no sabríamos cómo responde el equipo", "Cerrado: sabríamos que todos aceptan la orden", "Sin ese gesto la amenaza queda sin respuesta."),
        ("abc", "{F} Alguien propone como tema «un camión que sale tarde». ¿Por qué es insuficiente?", "Cuenta un detalle y no la idea humana en juego", "Es demasiado abstracto para una escena corta", "Menciona un objeto que no aparece en el texto", "El camión es parte de la anécdota, no la idea central."),
        ("abc", "{F} Una actriz quiere que se note el cansancio de Nelly sin agregar palabras. ¿Qué acotación conviene?", "(Se apoya en las cajas y respira hondo)", "(Salta y aplaude con gran entusiasmo)", "(Canta mientras ordena la bodega)", "El gesto muestra agotamiento y es compatible con la escena."),
        ("ab", "{F} Si Ramiro dijera «Gracias, descansen» en vez de exigir, ¿qué pasaría con el conflicto?", "Casi desaparecería, porque ya no chocarían voluntades", "Aumentaría, porque el equipo querría seguir cargando", "El conflicto nace de la exigencia; sin ella pierde fuerza."),
    ],
    ctx=("abc", "Un grupo de vecinos prepara una escena: una persona quiere cerrar el pasaje y otra necesita pasar en silla de ruedas. ¿Cuál es el tema más preciso?", "El derecho de una persona frente al interés de otras", "El precio de los portones metálicos del barrio", "El horario de las reuniones de los vecinos", "El choque pone en juego derechos y convivencia."),
    sc=[("En Lengua y Literatura: ¿qué es el conflicto dramático?", "El choque entre fuerzas o voluntades opuestas", "Es lo que genera la tensión que mueve la obra."),
        ("En Lengua y Literatura: ¿en qué se distinguen tema y anécdota?", "El tema es la idea humana; la anécdota es lo que ocurre", "Varias anécdotas distintas pueden tratar el mismo tema."),
        ("En Lengua y Literatura: ¿qué es el clímax?", "El momento de mayor tensión de la obra", "Desde allí la acción se encamina al desenlace.")],
    op=("Lee la escena: {F} Escribe cuál es el conflicto, cuál el momento de mayor tensión y qué tema propones. Respalda el tema con una pista.",
        "Conflicto: Ramiro exige seguir y el equipo está agotado. Clímax: la amenaza y el silencio. Tema: la dignidad en el trabajo, porque Lucho y otros dejan las cajas.",
        ["identifica las dos voluntades", "ubica el momento de tensión", "nombra un tema como idea y lo respalda"], ["cuatro oraciones"], ["contar la historia entera", "dar un tema sin pista"], "Pregunta: «¿Qué quiere cada personaje?»."),
    reinforce="Piensa en una película o teleserie y escribe en una línea quién quiere qué y quién se opone.",
    extend="Escribe un desenlace de seis réplicas para la escena y explica cómo cambia o confirma el tema.",
)

F3 = ("Ficha de «Otelo», de William Shakespeare (resumen con palabras propias). Tragedia inglesa escrita a comienzos del siglo XVII. "
      "Otelo es un general moro, de origen norteafricano, al servicio de Venecia, y se casa con Desdémona. Yago, su alférez, resentido porque Otelo ascendió a Casio y no a él, "
      "le hace creer que Desdémona lo engaña con Casio y usa un pañuelo como falsa prueba. Otelo, dominado por los celos, mata a Desdémona. Al descubrir la verdad, se quita la vida. "
      "Cuando le preguntan a Yago por qué lo hizo, se niega a explicarlo.")

build(
    O, 3, F3,
    use="Hoy veo paso a paso cómo se formula una interpretación del final de una tragedia.",
    prior=["Reconozco conflicto, clímax y tema.", "Sé respaldar una idea con pistas.", "Conozco historias en que los celos causan daño."],
    explain=[
        "La tragedia es un género dramático en que los personajes enfrentan un conflicto grave que termina en desgracia. El público suele ver venir el daño antes que el protagonista, y eso produce angustia.",
        "Para interpretar un final conviene preguntarse qué hace el personaje, qué sabe en ese momento y qué consecuencia tiene. En «Otelo», Yago se niega a explicar sus razones: ese silencio es un elemento que se puede interpretar.",
        "Una interpretación se escribe con una tesis, que es la afirmación central, y con evidencias de la obra. La fórmula «creo que..., porque en la obra...» ayuda a no quedarse en la opinión. Además, un buen texto reconoce que otra lectura es posible. Esta historia incluye violencia contra una mujer: analizarla no es justificarla.",
    ],
    vocab=[("tragedia", "obra dramática cuyo conflicto grave termina en desgracia"), ("tesis", "afirmación central que se quiere sostener"), ("evidencia", "hecho o palabra de la obra que apoya la tesis"), ("alférez", "oficial militar que en la obra sirve a las órdenes de Otelo")],
    worked=[
        ("Interpretar el silencio de Yago", "Elemento: al final Yago se niega a explicar por qué actuó así.", ["Tesis: el silencio muestra que quiere conservar poder sobre los demás.", "Evidencia: durante la obra manejó lo que otros creían.", "Reconozco otra lectura: quizás ni él entiende del todo su odio."], "El silencio de Yago puede leerse como un último modo de controlar a los otros"),
        ("Interpretar el pañuelo", "Elemento: un pañuelo sirve como falsa prueba.", ["Tesis: un objeto pequeño basta cuando la desconfianza ya creció.", "Evidencia: Otelo toma el pañuelo como prueba de un engaño que no existe."], "El pañuelo muestra cómo los celos convierten un indicio débil en certeza"),
    ],
    mistakes=[("Contar el argumento y creer que eso es interpretar.", "Resumir parece seguro porque no exige tomar postura.", "Después de contar un hecho, agrega qué significa y por qué."),
              ("Afirmar sobre la obra cosas que la ficha no dice.", "Se completa con recuerdos o suposiciones.", "Usa solo evidencias que puedas señalar en la ficha.")],
    T=[
        ("abc", "{F} ¿A qué género pertenece «Otelo»?", "Tragedia", "Comedia de enredos", "Novela policial", "La ficha la presenta como una tragedia inglesa."),
        ("{F} Escribe el nombre del personaje que engaña a Otelo.", "Yago", "El alférez es quien inventa la infidelidad de Desdémona."),
        ("ab", "{F} ¿Qué objeto se usa como falsa prueba?", "Un pañuelo", "Una carta firmada", "La ficha menciona el pañuelo como prueba engañosa."),
        ("abc", "{F} Según la ficha, ¿qué resentimiento tiene Yago?", "Que Casio fue ascendido y él no", "Que Desdémona le debe un dinero", "Que Venecia lo expulsó del ejército", "La ficha señala el ascenso de Casio como motivo de rencor."),
        ("abc", "{F} ¿Cuál de estas opciones es una tesis y no un resumen?", "Los celos impiden a Otelo buscar la verdad", "Otelo es un general que sirve a Venecia", "Yago es el alférez que acompaña a Otelo", "La tesis afirma un significado que se puede discutir."),
        ("ab", "{F} ¿Qué hecho sirve como evidencia de una tesis sobre el poder destructivo de los celos?", "Otelo mata a Desdémona creyendo un engaño falso", "Otelo es de origen norteafricano y sirve a Venecia", "Los celos lo llevan a actuar sobre una mentira."),
        ("abc", "{F} ¿Qué sabe quien mira la obra y Otelo ignora?", "Que Yago está inventando el engaño", "Que Otelo es general de Venecia", "Que Desdémona se casó con Otelo", "Esa ventaja del público produce angustia en la tragedia."),
        ("abc", "{F} Una lectora escribe: «El final deja al público sin saber el porqué». ¿Qué evidencia le sirve?", "Yago se niega a explicar sus razones", "Casio fue ascendido antes que Yago", "Otelo se casó con Desdémona", "La tesis habla de la falta de explicación, así que la evidencia es esa negativa."),
        ("ab", "{F} «Otelo mata a Desdémona y después se quita la vida». Esa oración es:", "un resumen de hechos", "una interpretación del final", "Cuenta lo que ocurre sin proponer qué significa."),
        ("abc", "{F} ¿Qué tema universal se relaciona más con la ficha?", "Los celos y la manipulación", "El viaje de aventura por el mar", "La vida tranquila en el campo", "La trama gira en torno a un engaño que despierta celos."),
        ("ab", "{F} Un lector afirma que Desdémona sí engañó a Otelo. ¿Se puede sostener?", "No: según la ficha, Yago inventa el engaño con una falsa prueba", "Sí: cualquier opinión personal es igual de válida sobre la obra", "Una lectura no puede contradecir lo que la obra establece."),
        ("abc", "{F} ¿Qué frase reconoce otra lectura sin abandonar la propia tesis?", "Aunque podría verse como simple maldad, veo en su silencio un deseo de control", "No existe ninguna otra forma de entender lo que significa el silencio de Yago", "Cada persona piensa lo que quiere, así que da lo mismo lo que signifique", "Admite otra posibilidad y mantiene la postura propia."),
        ("{F} ¿A comienzos de qué siglo se escribió la obra? Escribe el número romano.", "XVII", "La ficha la ubica a comienzos del siglo XVII."),
    ],
    ctx=("abc", "En un grupo de mensajes de ejemplo alguien reenvía una foto recortada y asegura que una compañera miente. ¿Qué enseñanza de «Otelo» sirve aquí?", "Un indicio débil puede engañar; conviene comprobar", "Una foto siempre demuestra lo que de verdad pasó", "Es mejor decidir rápido antes de hacer preguntas", "Como el pañuelo, la foto recortada puede parecer prueba sin serlo."),
    sc=[("En Lengua y Literatura: ¿qué es una tesis interpretativa?", "La afirmación central sobre el significado de la obra", "Se sostiene con evidencias y puede discutirse."),
        ("En Lengua y Literatura: ¿qué caracteriza a la tragedia?", "Un conflicto grave que termina en desgracia", "Produce angustia porque el daño se ve acercarse."),
        ("En Lengua y Literatura: ¿qué sirve como evidencia?", "Un hecho o palabra de la obra que apoya la idea", "La evidencia permite que otra persona revise tu lectura.")],
    op=("Lee la ficha: {F} Elige el pañuelo, los celos de Otelo o el silencio de Yago. Escribe un párrafo con tesis, una evidencia y una frase que reconozca otra lectura.",
        "Los celos de Otelo muestran que quien desconfía puede dejar de buscar la verdad. En la obra cree una falsa prueba y mata a Desdémona. Aunque Yago preparó el engaño, Otelo es responsable de la violencia que ejerce.",
        ["tiene una tesis clara", "usa un hecho de la ficha", "reconoce otra lectura"], ["un párrafo de tres a cinco oraciones"], ["resumir la obra completa", "justificar la violencia como si fuera inevitable"], "Pregunta: «¿Cuál es tu afirmación y con qué hecho la sostienes?»."),
    reinforce="Escribe tres oraciones sobre una película: una de resumen, una tesis y una evidencia.",
    extend="Escribe una segunda interpretación del silencio de Yago distinta de la del ejemplo y respáldala con la ficha.",
)

F4 = ("Contextos de «Otelo», de Shakespeare. Argumento: un general extranjero mata a su esposa, Desdémona, tras creer una mentira sobre ella. "
      "Producción: se escribió en Inglaterra a comienzos del siglo XVII, cuando el teatro era un espectáculo popular y los papeles femeninos los actuaban varones jóvenes. "
      "La obra muestra a un hombre admirado por sus hazañas militares y a la vez insultado por su origen. "
      "Recepción (ejemplo inventado): en un taller actual, Marta, que es migrante, se fija en los insultos a Otelo; Julio, que trabaja en prevención de violencia, ve en el final un femicidio, es decir, el asesinato de una mujer por razones de género.")

build(
    O, 4, F4,
    use="Hoy practico cómo el contexto de producción y el de recepción influyen en una interpretación.",
    prior=["Conozco historias en que una mentira provoca un daño.", "Escribo una tesis con evidencia.", "Sé que dos personas pueden leer distinto la misma historia."],
    explain=[
        "El contexto de producción es el conjunto de circunstancias en que se creó una obra: la época, el lugar, las costumbres y las ideas de ese momento. El contexto de recepción son las circunstancias de quien la lee o la ve, que puede estar muy lejos en el tiempo.",
        "Los contextos no cambian las palabras de la obra, pero sí lo que cada lector destaca. Una persona de hoy puede nombrar como violencia de género algo que en otra época se nombraba de otro modo.",
        "Para relacionar contextos usa dos preguntas: ¿qué de la época ayuda a entender la obra?, ¿qué de mi mundo me hace fijarme en esto? Cuidado: leer desde hoy es legítimo, siempre que no inventes que el autor pensaba igual que tú.",
    ],
    vocab=[("contexto de producción", "circunstancias en que se creó la obra"), ("contexto de recepción", "circunstancias de quien la lee o la ve"), ("prejuicio", "juicio negativo formado antes de conocer a alguien"), ("femicidio", "asesinato de una mujer por razones de género")],
    worked=[
        ("Usar el contexto de producción", "Dato: en ese teatro los papeles femeninos los actuaban varones jóvenes.", ["Es un dato sobre cómo se representaba la obra en su época.", "Ayuda a imaginar que a Desdémona no la interpretaba una actriz."], "Es información del contexto de producción"),
        ("Usar el contexto de recepción", "Caso inventado: un lector que sufrió burlas por su acento se fija en los insultos a Otelo.", ["Su experiencia lo lleva a destacar ese aspecto.", "Debe respaldarlo en la obra, donde hay insultos por su origen."], "Su recepción destaca el prejuicio y lo apoya en la obra"),
    ],
    mistakes=[("Creer que solo importa lo que pasaba en la época del autor.", "Se piensa que quien lee no aporta nada.", "Considera ambos contextos y di cuál estás usando."),
              ("Atribuir al autor las ideas de quien lee hoy.", "Se confunde lo que yo veo con lo que él quiso decir.", "Escribe «hoy puede leerse como...» y no «el autor quiso decir...» sin pruebas.")],
    T=[
        ("abc", "{F} ¿Dónde se escribió «Otelo»?", "En Inglaterra", "En Venecia", "En el norte de África", "La ficha de producción indica que se escribió en Inglaterra."),
        ("ab", "{F} ¿Quiénes actuaban los papeles femeninos en ese teatro?", "Varones jóvenes", "Actrices adultas", "La ficha lo señala como una costumbre de la época."),
        ("{F} Completa con una palabra: lo que rodea a quien lee o ve la obra es el contexto de ...", "recepción", "La ficha usa ese nombre para el contexto de quienes leen."),
        ("abc", "{F} ¿Qué dato pertenece al contexto de producción?", "El teatro era un espectáculo popular", "Julio trabaja en prevención de violencia", "Marta participa en un taller actual", "Describe la época en que se creó la obra."),
        ("abc", "{F} ¿Por qué Marta puede fijarse en los insultos a Otelo?", "Su experiencia como migrante la sensibiliza al prejuicio", "Porque la obra fue escrita pensando en su taller actual", "Porque en el taller se prohíbe hablar del final", "Lo que vive quien lee influye en lo que destaca."),
        ("ab", "{F} La palabra «femicidio» que usa Julio proviene de:", "su contexto de recepción actual", "el propio texto escrito en el siglo XVII", "Es una categoría de hoy para nombrar lo que ocurre en el final."),
        ("abc", "{F} ¿Qué oración relaciona correctamente contexto y obra?", "Hoy el final puede leerse como violencia contra las mujeres", "Shakespeare redactó en la obra una ley sobre femicidio", "El final no admite ninguna lectura desde el presente", "Aclara que es una lectura actual sin atribuirla al autor."),
        ("abc", "{F} ¿Qué explica que Marta y Julio destaquen cosas distintas?", "Sus contextos de recepción son distintos", "Cada uno leyó una obra de otro autor", "La obra cambia sus palabras para cada uno", "La obra es la misma; cambia quién la lee."),
        ("ab", "{F} Julio dice: «Shakespeare escribió esto para apoyar las campañas de hoy». ¿Está bien dicho?", "No: el autor no podía conocer campañas de siglos después", "Sí: toda lectura actual estaba prevista por el autor", "Mezcla la recepción actual con la intención del autor."),
        ("abc", "{F} ¿Qué contraste muestra la obra sobre Otelo?", "Es admirado como militar y a la vez sufre prejuicio", "Es muy pobre y a la vez gobierna toda Venecia", "Es desconocido y a la vez famoso como cantante", "La ficha opone la admiración por sus hazañas y los insultos."),
        ("ab", "Un cuento de una época sin teléfonos muestra a una mujer que espera cartas durante meses. ¿Qué ayuda a entender su espera?", "El contexto de producción: las noticias tardaban en llegar", "El contexto del lector: hoy los mensajes llegan al instante", "Conocer la época evita juzgar la espera como algo absurdo."),
        ("abc", "{F} ¿Qué pregunta ayuda a revisar tu propio contexto de recepción?", "¿Qué de mi vida o mi época me hace fijarme en esto?", "¿En qué año y en qué ciudad nació el autor?", "¿Cuántos actos y escenas tiene la obra completa?", "La pregunta se dirige a lo que aporta quien lee."),
        ("abc", "{F} ¿Qué tesis integra ambos contextos?", "Escrita hace siglos, la obra permite hoy discutir el prejuicio y la violencia", "La obra es muy antigua y por eso ya no tiene nada que decir a nadie", "La obra se actuaba con varones jóvenes y hoy dos personas la comentan en un taller", "Reconoce el origen antiguo y propone una lectura presente."),
    ],
    ctx=("abc", "En un centro comunitario de ejemplo se comenta una obra antigua donde un padre decide con quién se casa su hija. ¿Qué intervención usa bien los contextos?", "Entonces podía ser costumbre; hoy la vemos como falta de libertad", "Como en ese tiempo era costumbre, hoy no corresponde opinar sobre la obra", "El autor pensaba exactamente igual que pensamos nosotros", "Explica la época y declara la mirada actual sin confundirlas."),
    sc=[("En Lengua y Literatura: ¿qué es el contexto de producción?", "Las circunstancias en que se creó la obra", "Incluye la época, el lugar, las costumbres y las ideas."),
        ("En Lengua y Literatura: ¿puede cambiar la interpretación según quién lee?", "Sí, porque cada contexto destaca aspectos distintos del texto", "El texto es el mismo, pero la mirada cambia."),
        ("En Lengua y Literatura: ¿qué cuidado exige leer desde el presente?", "No atribuir al autor ideas que no se pueden comprobar", "Conviene decir claramente que es una lectura de hoy.")],
    op=("Lee la ficha: {F} Escribe dos oraciones sobre el contexto de producción y dos sobre tu propia recepción: qué aspecto destacarías y por qué.",
        "La obra se escribió en Inglaterra a comienzos del siglo XVII. Entonces el teatro era popular. Hoy yo destacaría la mentira, porque ahora los rumores circulan muy rápido. Por eso me importa comprobar antes de creer.",
        ["distingue los dos contextos", "usa datos de la ficha", "explica por qué destaca un aspecto"], ["cuatro oraciones"], ["mezclar la época del autor con la propia", "no decir por qué"], "Pregunta: «¿Esto viene de la época de la obra o de tu mirada?»."),
    reinforce="Elige una historia antigua que recuerdes y escribe una cosa que hoy se vería distinto.",
    extend="Imagina cómo leería «Otelo» una persona de otro oficio y escribe qué destacaría y con qué hecho de la obra.",
)

F5 = ("Escena (original) «La asamblea». Sede de una cooperativa de recicladores. IRMA, presidenta, tiene una carta en la mano. IRMA: Nos ofrecen contrato, pero solo para doce. Somos quince. "
      "BETO: Firmemos. Doce con sueldo es mejor que quince sin nada. CARMEN: ¿Y a quién dejas fuera? ¿A mí, que ya tengo la espalda mala? "
      "IRMA (dobla la carta sin guardarla): Cuando empezamos, nadie preguntó quién cargaba menos. "
      "BETO: Cuando empezamos no había contrato. (CARMEN se queda de pie junto a la puerta. No sale. La luz se apaga.)")

build(
    O, 5, F5,
    use="Hoy aplico la interpretación a un conflicto de comunidad y reconozco una relación intertextual.",
    prior=["Interpreto con tesis y evidencia.", "Distingo contexto de producción y de recepción.", "Conozco decisiones de grupo en que no todos ganan."],
    explain=[
        "Los temas universales son preguntas que se repiten en distintas épocas, como la lealtad, la justicia o la ambición. Una escena de una cooperativa puede tratar un dilema parecido al de obras antiguas: elegir entre dos bienes que no se pueden tener juntos.",
        "La intertextualidad es la relación de un texto con otros textos o referentes culturales. Puede ser una cita, una mención indirecta o una historia que se parece a otra. Reconocerla enriquece la lectura porque ilumina semejanzas y diferencias.",
        "Un referente conocido es el lema «uno para todos y todos para uno», de «Los tres mosqueteros», de Alexandre Dumas. Si una escena sobre un grupo lo recuerda o lo contradice, la comparación ayuda a interpretar qué está en juego.",
    ],
    vocab=[("tema universal", "pregunta humana que se repite en distintas épocas"), ("dilema", "elección difícil entre opciones que tienen un costo"), ("intertextualidad", "relación de un texto con otros textos o referentes"), ("lema", "frase breve que resume una idea de un grupo")],
    worked=[
        ("Nombrar un dilema", "Caso de ejemplo: una enfermera solo puede hacer una cosa esa noche: cubrir el turno o cuidar a su madre.", ["Las dos opciones son buenas: cumplir y cuidar.", "Elegir una tiene un costo."], "Dilema entre la responsabilidad laboral y el cuidado familiar"),
        ("Usar un referente", "Caso: en un equipo de ejemplo alguien dice «aquí cada uno para sí mismo».", ["Recuerdo el lema «uno para todos y todos para uno».", "La frase del equipo dice lo contrario."], "La comparación muestra que el grupo perdió la idea de apoyarse"),
    ],
    mistakes=[("Elegir quién tiene la razón sin entender el dilema.", "Es más fácil juzgar que explicar.", "Escribe qué gana y qué pierde cada postura antes de opinar."),
              ("Decir que dos textos se relacionan sin explicar en qué.", "Se cree que basta con nombrar el referente.", "Agrega en qué se parecen o en qué se distinguen.")],
    T=[
        ("{F} ¿Cuántas personas quedarían sin contrato? Escribe el número en palabras.", "tres", "Son quince y el contrato alcanza solo para doce."),
        ("abc", "{F} ¿Qué cargo tiene Irma?", "Presidenta de la cooperativa", "Representante de la empresa", "Inspectora de la municipalidad", "La acotación la presenta como presidenta."),
        ("ab", "{F} ¿Qué propone Beto?", "Firmar aunque no entren todos", "Rechazar el contrato de inmediato", "Defiende que doce con sueldo es mejor que nada."),
        ("abc", "{F} ¿Cuál es el dilema central?", "Asegurar ingresos para algunos o mantenerse unidos", "Elegir una sede más grande o mudar la cooperativa de barrio", "Pagar la cuenta de luz o comprar un camión", "Ambas opciones tienen valor y cada una cuesta algo."),
        ("abc", "{F} ¿Qué recuerda Irma al hablar del comienzo?", "Que antes no se medía cuánto aportaba cada cual", "Que antes el contrato alcanzaba para todos", "Que antes Carmen era la presidenta", "Dice que nadie preguntó quién cargaba menos."),
        ("ab", "{F} Irma dobla la carta «sin guardarla». ¿Qué sugiere?", "Que la decisión sigue pendiente para ella", "Que ya decidió olvidar por completo la oferta", "La carta queda en la mano, ni aceptada ni descartada."),
        ("abc", "{F} Carmen queda junto a la puerta y no sale. ¿Qué significado es coherente?", "Se siente casi fuera, pero aún pertenece al grupo", "Quiere dejar la cooperativa y ya no le importa el grupo", "Ya firmó y espera recibir su primer pago", "Su posición muestra que está entre quedarse y quedar fuera."),
        ("abc", "{F} ¿Qué relación tiene la escena con el lema «uno para todos y todos para uno»?", "Lo pone a prueba: el contrato obligaría a dejar a algunos", "Lo repite palabra por palabra en boca de Beto", "No se relaciona, porque en la escena no hay espadas", "El referente trata de solidaridad y la escena la tensiona."),
        ("ab", "{F} Comparar la escena con ese lema es intertextualidad porque:", "conecta la escena con un referente cultural conocido", "usa palabras difíciles que están en el diccionario", "La intertextualidad vincula un texto con otros referentes."),
        ("abc", "{F} ¿Qué frase apoya la tesis «Beto piensa en lo práctico»?", "«Doce con sueldo es mejor que quince sin nada»", "«¿Y a quién dejas fuera?»", "«Nadie preguntó quién cargaba menos»", "La frase compara resultados concretos de ingreso."),
        ("ab", "{F} La luz se apaga sin que haya votación. ¿Qué efecto tiene?", "Deja el dilema abierto para que el público lo piense", "Confirma que todo el grupo ya aceptó el contrato", "No se muestra ninguna decisión tomada por el grupo."),
        ("abc", "{F} Una directora quiere que se note que Irma duda. ¿Qué indicación lo logra sin cambiar el diálogo?", "(Abre otra vez la carta y la mira en silencio)", "(Rompe la carta en pedazos y se ríe)", "(Firma de inmediato y reparte las copias al grupo)", "Releer en silencio muestra duda sin decidir."),
        ("abc", "{F} ¿Cuál es un tema universal en esta escena?", "La solidaridad frente a la necesidad", "El reciclaje de botellas plásticas", "La redacción correcta de las cartas", "Es una pregunta humana que va más allá del caso."),
    ],
    ctx=("abc", "En una comunidad de ejemplo hay menos cupos de capacitación que postulantes, y una vecina propone usar la escena para conversar. ¿Qué pregunta abre mejor el diálogo?", "¿Cómo repartir sin dejar de cuidar a quien queda fuera?", "¿Quién es la persona menos simpática de la reunión?", "¿Cuánto mide la sede donde se reúne la cooperativa?", "Lleva el dilema de la escena a la situación sin atacar a nadie."),
    sc=[("En Lengua y Literatura: ¿qué es un dilema?", "Una elección entre opciones que tienen un costo", "Por eso no basta decir cuál es buena y cuál mala."),
        ("En Lengua y Literatura: ¿qué es la intertextualidad?", "La relación de un texto con otros textos o referentes", "Permite comparar semejanzas y diferencias entre ellos."),
        ("En Lengua y Literatura: ¿qué efecto puede tener un final abierto?", "Invitar al público a pensar cómo debería resolverse", "La obra no entrega la respuesta y la traslada a quien mira.")],
    op=("Lee la escena: {F} Escribe una interpretación del final que mencione el dilema, la posición de Carmen y una comparación con el lema «uno para todos y todos para uno».",
        "El final deja abierto el dilema entre sueldo y unidad. Carmen, junto a la puerta, parece casi excluida. A diferencia del lema «uno para todos», aquí algunos podrían quedar solos.",
        ["nombra el dilema", "usa la acotación final", "explica la comparación"], ["un párrafo de tres a cinco oraciones"], ["resolver el final sin apoyo", "nombrar el lema sin explicarlo"], "Pregunta: «¿En qué se parece o se diferencia tu referente?»."),
    reinforce="Escribe un dilema inventado de un barrio con lo que gana y pierde cada opción.",
    extend="Escribe la intervención de un personaje nuevo que proponga una salida y explica qué tema refuerza.",
)

F6 = ("Escena (original) «La llave». Pasillo de un edificio, de madrugada. DOÑA OLGA, conserje, tiene un manojo de llaves. UN JOVEN, con un bolso, toca la puerta 4. "
      "JOVEN: Mi mamá cambió la chapa. OLGA: Me pidió que no le abriera a nadie. JOVEN: Soy su hijo. OLGA: Anoche usted también era su hijo. "
      "(Pausa larga. El JOVEN se sienta sobre el bolso. OLGA vacila, saca su termo y le sirve té. No le entrega la llave.) "
      "Comentario de un estudiante (ejemplo): «La obra trata de un joven que llega a su casa. La conserje le sirve té. Me gustó mucho.»")

build(
    O, 6, F6,
    use="Hoy reviso una interpretación, la mejoro y decido qué debo seguir practicando.",
    prior=["Formulo tesis con evidencia.", "Reconozco tema, conflicto y contextos.", "Sé comparar con otros referentes."],
    explain=[
        "Revisar una interpretación es comprobar que tenga una tesis, evidencias y una explicación que las una. Un comentario que solo cuenta la historia o dice «me gustó» todavía no interpreta.",
        "También se revisa pensando en la audiencia: quién leerá el texto. Para un diario mural conviene un lenguaje claro, presentar la obra en una línea y explicar los términos poco comunes.",
        "Una pauta simple ayuda: ¿afirmo algo sobre el significado?, ¿muestro dónde se ve?, ¿explico por qué esa pista apoya mi idea?, ¿se entiende para alguien que no leyó la escena? Cada respuesta negativa indica el siguiente paso.",
    ],
    vocab=[("pauta de revisión", "lista de preguntas para comprobar la calidad de un texto"), ("audiencia", "personas que leerán o escucharán el texto"), ("coherencia", "que las ideas se relacionen y no se contradigan"), ("cohesión", "que las oraciones estén bien conectadas")],
    worked=[
        ("Convertir una opinión en tesis", "Opinión de ejemplo: «La escena es triste».", ["Pregunto qué la hace triste y qué significa.", "Escribo una afirmación sobre el sentido."], "Tesis: la escena muestra que la confianza rota no se repara en una noche"),
        ("Agregar un conector", "Oraciones: «Olga no abre. Olga acompaña al joven.»", ["Hay un contraste entre ambas acciones.", "Las uno con «pero» para mostrarlo."], "Olga no abre, pero acompaña al joven"),
    ],
    mistakes=[("Corregir solo la ortografía al revisar.", "Los errores de letras se ven más fácil que los de ideas.", "Revisa primero tesis, evidencia y explicación; después la ortografía."),
              ("Dar por sabido que quien lee conoce la obra.", "Uno la tiene fresca en la mente.", "Presenta en una línea la obra y la situación.")],
    T=[
        ("{F} ¿Qué número tiene la puerta que toca el joven?", "4", "La acotación inicial menciona la puerta 4."),
        ("abc", "{F} ¿Qué oficio tiene Olga?", "Conserje", "Enfermera", "Cerrajera", "La escena la presenta como conserje del edificio."),
        ("ab", "{F} ¿Le entrega Olga la llave al joven?", "No, aunque le sirve té", "Sí, después de la pausa", "La última acotación lo dice expresamente."),
        ("abc", "{F} ¿Qué falta en el comentario del estudiante?", "Una tesis sobre el significado y una explicación", "Un resumen más largo con el nombre de cada personaje", "La mención de que alguien sirve un té", "Solo cuenta hechos y declara un gusto."),
        ("abc", "{F} La réplica «Anoche usted también era su hijo» sugiere que:", "algo pasó anoche que no se arregla por ser hijo", "el joven nació durante la noche anterior", "Olga no tiene la menor idea de quién es ese joven", "Ser hijo ya era cierto antes, así que no cambia lo ocurrido."),
        ("ab", "{F} El té que sirve Olga puede interpretarse como:", "cuidado que no rompe su compromiso con la madre", "permiso para que el joven entre al departamento", "Ofrece abrigo, pero conserva la llave consigo."),
        ("abc", "{F} ¿Qué tesis mejora el comentario?", "La escena muestra que se puede cuidar a alguien sin ceder en un límite", "La escena ocurre en el pasillo de un edificio, de madrugada, junto a una puerta", "A mí me pareció una escena entretenida y bastante bien escrita", "Afirma un significado que se apoya en el té y la llave."),
        ("abc", "{F} ¿Qué dos pistas apoyan una tesis sobre cuidar sin ceder?", "Le sirve té y no entrega la llave", "Tiene un manojo y es de madrugada", "Toca la puerta y lleva un bolso", "Una muestra el cuidado y la otra el límite."),
        ("ab", "{F} Para un mural, ¿cuál inicio conviene?", "«En la escena “La llave”, un joven no puede entrar a la casa de su madre.»", "«Como ya saben todos, pasó lo del joven aquel con la señora de las llaves esa.»", "Presenta la obra a quien todavía no la ha leído."),
        ("abc", "{F} ¿Qué oración conecta mejor las ideas?", "Olga respeta el pedido de la madre; sin embargo, acompaña al joven", "Olga respeta el pedido, porque o sea acompaña, y además llaves", "Olga pedido de la madre. Joven con té. Llave no. Pasillo.", "«Sin embargo» marca el contraste de forma clara."),
        ("ab", "{F} Un comentario dice «Olga es cruel» y luego «Olga actúa con ternura», sin aclarar nada. ¿Qué problema tiene?", "Falta de coherencia entre sus ideas", "Exceso de evidencias de la escena", "Las dos afirmaciones chocan sin que se explique cómo conviven."),
        ("abc", "{F} Tu texto tiene tesis y pistas, pero no dice por qué las pistas la apoyan. ¿Cuál es el siguiente paso?", "Agregar la explicación que une pistas y tesis", "Copiar de nuevo la escena completa al final", "Cambiar el color del lápiz con que escribes", "La explicación es la parte que todavía falta."),
        ("abc", "{F} ¿Qué relación intertextual se puede proponer sin forzar la escena?", "Con la parábola del hijo que vuelve y pide ser recibido", "Con un manual que explica cómo reparar chapas antiguas", "Con una receta para preparar infusiones", "La parábola del hijo pródigo comparte el motivo del regreso."),
    ],
    ctx=("abc", "Publicarás tu interpretación en un mural de ejemplo que leen personas muy distintas. ¿Qué conviene revisar primero?", "Que se entienda la idea y su respaldo sin conocer la escena", "Que las letras tengan el mismo tamaño en cada línea", "Que el texto use las palabras más largas y difíciles posibles", "La audiencia necesita comprender antes que admirar la forma."),
    sc=[("En Lengua y Literatura: ¿qué tres partes tiene una interpretación bien armada?", "Tesis, evidencias y explicación que las une", "Si falta una, quien lee no puede seguir el razonamiento."),
        ("En Lengua y Literatura: ¿por qué pensar en la audiencia?", "Para decidir qué explicar y qué lenguaje usar", "El mismo contenido se adapta a quien lo lee."),
        ("En Lengua y Literatura: ¿«me gustó» es una interpretación?", "No, es una valoración sin significado ni respaldo", "Puede agregarse después, pero no reemplaza la tesis.")],
    op=("Lee la escena y el comentario: {F} Reescribe el comentario para un mural: presenta la obra, formula una tesis, usa dos pistas y explica. Al final anota qué debes practicar más.",
        "En «La llave», un joven pide entrar y la conserje se niega. La escena muestra que se puede cuidar sin ceder un límite: Olga sirve té, pero guarda la llave. Así cumple con la madre sin abandonar al hijo. Debo practicar el uso de conectores.",
        ["presenta la obra", "tiene tesis, dos pistas y explicación", "declara un paso siguiente"], ["un texto de cuatro a seis oraciones"], ["repetir el resumen original", "no explicar la relación entre pistas y tesis"], "Revisa con las cuatro preguntas de la pauta y marca lo que falta."),
    reinforce="Subraya en tu texto la tesis y encierra en un círculo cada evidencia.",
    extend="Lee tu texto a otra persona y reescribe la parte que no haya entendido.",
)

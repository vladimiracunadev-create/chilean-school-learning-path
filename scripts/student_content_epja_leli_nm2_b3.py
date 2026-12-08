"""Lengua y Literatura EPJA Media Nivel 2, módulo 2: OAD-07, interpretar colaborativamente un poema y consensuar una lectura. Poemas originales."""
from __future__ import annotations

from epja_leli_nm2_b_common import build

O = "EPJA-LELI-NM2-OAD-07"

# ============================================================ clase 1
F = ("Poema (original), «Días»: «Hay días en que amanezco liviano, / como camisa colgada al viento. / Hay días en que soy de piedra / y no me mueve ni mi propio nombre.»")
build(
    O, 1, F,
    use="Hoy me acerco a un poema desde los estados de ánimo y reconozco sus versos y estrofas.",
    prior=["Sé reconocer cómo me siento en distintos momentos.", "He escuchado canciones que hablan de ánimos.", "Distingo un poema de un cuento por su forma."],
    explain=[
        "Un poema suele estar escrito en versos, que son cada una de sus líneas. Un grupo de versos separado de otro se llama estrofa. Esa forma invita a leer despacio y a escuchar las pausas.",
        "La voz que habla es el hablante lírico. A menudo expresa un estado de ánimo, es decir, cómo se siente en un momento: ligero, cansado, esperanzado, confundido.",
        "No necesitas entender cada palabra de golpe. Lee dos veces, una en voz alta, y pregunta: ¿qué sensación me deja?, ¿qué palabras la provocan? Con eso ya empieza una interpretación. Nadie tiene que contar sus propios estados de ánimo para conversar.",
    ],
    vocab=[("verso", "cada línea de un poema"), ("estrofa", "grupo de versos que forman una unidad"), ("estado de ánimo", "manera de sentirse en un momento dado")],
    worked=[
        ("Contar versos", "Estrofa (inventada): «Llueve. / La calle brilla. / Nadie pasa.»", ["Cada línea separada por la barra es un verso.", "Cuento: uno, dos, tres."], "La estrofa tiene tres versos"),
        ("Nombrar un ánimo", "Verso (inventado): «Arrastro la tarde como un saco».", ["La palabra «arrastro» muestra esfuerzo.", "El saco sugiere peso."], "Un ánimo de cansancio"),
    ],
    mistakes=[("Creer que si no entiendo todo, no puedo decir nada.", "Se espera un significado único y completo desde la primera lectura.", "Parte por una palabra que te llame la atención."),
              ("Decir que el poema trata de quien lo escribió sin saberlo.", "Se confunde hablante con autor.", "Di «el hablante siente...».")],
    T=[
        ("=", "{F} ¿Cuántos versos tiene el poema?", "4", "Hay cuatro líneas separadas por barras."),
        ("abc", "{F} ¿Con qué se compara el hablante cuando amanece liviano?", "Con una camisa colgada al viento", "Con una piedra del camino que nadie mueve", "Con su propio nombre", "El segundo verso contiene la comparación."),
        ("{F} ¿De qué material dice ser otros días?", "piedra", "El tercer verso dice «soy de piedra»."),
        ("abc", "{F} ¿Qué estado de ánimo sugiere la camisa al viento?", "Ligereza y soltura", "Rabia contenida", "Miedo intenso", "Una prenda que el viento mueve evoca levedad."),
        ("abc", "{F} ¿Qué ánimo sugiere «soy de piedra»?", "Inmovilidad y desgano", "Alegría ruidosa", "Curiosidad inquieta", "La piedra no se mueve ni responde."),
        ("ab", "{F} ¿Qué recurso hay en «como camisa colgada al viento»?", "Comparación", "Personificación", "Usa el nexo «como» para unir dos elementos."),
        ("abc", "{F} ¿Y en «soy de piedra»?", "Metáfora", "Comparación", "Rima", "Identifica al hablante con la piedra sin nexo."),
        ("abc", "{F} ¿Qué relación hay entre la primera y la segunda parte?", "Oponen dos maneras de amanecer o de estar", "Repiten la misma idea con palabras iguales", "Cuentan una historia con tres personajes", "Liviandad y piedra son imágenes contrarias."),
        ("abc", "{F} ¿Qué efecto produce que se repita «Hay días en que»?", "Marca que los ánimos van y vienen", "Indica que el poema tiene un error", "Anuncia el nombre del hablante", "La repetición organiza el contraste entre días."),
        ("abc", "{F} ¿Qué significa que «no me mueve ni mi propio nombre»?", "Que ni siquiera cuando lo llaman logra reaccionar", "Que ha olvidado cómo se escribe su nombre completo", "Que cambió de nombre hace muy poco tiempo", "El nombre es lo que más suele hacer reaccionar."),
        ("abc", "{F} Una lectora dice: «habla de lo cambiante que es una persona». ¿Qué la apoya?", "El contraste entre días livianos y días de piedra", "El hecho de que haya una camisa en el poema colgada", "La cantidad de letras que tiene el título", "El contraste muestra variación del ánimo."),
        ("abc", "{F} ¿Qué título cambiaría menos el sentido?", "Mareas del ánimo", "Cómo tender ropa", "Piedras del río", "Alude al vaivén entre estados de ánimo."),
        ("=", "{F} Si cada estrofa tuviera 4 versos y el poema creciera a 3 estrofas, ¿cuántos versos tendría?", "4*3", "Tres grupos de cuatro versos se multiplican."),
    ],
    ctx=("abc", "En la radio comunitaria piden recomendar un poema sobre días difíciles. ¿Qué presentación es clara?", "Es un poema sobre cómo el ánimo cambia de un día a otro", "Es un poema que tiene palabras, versos y puntos finales", "Es un poema que no sé de qué trata, pero se los dejo", "Anuncia el tema en palabras simples."),
    sc=[("En Lengua y Literatura de adultos: ¿qué nombre recibe cada línea de un poema?", "verso", "Es la unidad de escritura del poema."),
        ("ab", "Un grupo de versos separado de otro es una...", "estrofa", "oración", "Es la unidad mayor dentro del poema."),
        ("abc", "¿Qué ayuda en una primera lectura?", "Leer dos veces y una en voz alta", "Leer solo el último verso", "Saltar las palabras difíciles", "El sonido y la relectura aclaran el sentido.")],
    op=("{F} Lee en voz alta y di qué ánimo domina en cada mitad y con qué palabras lo sabes.", "En la primera hay ligereza por «liviano» y «viento». En la segunda, peso, por «piedra» y «no me mueve».",
        ["Nombra un ánimo por mitad", "Cita palabras", "Lee con pausas"], "Ánimos y palabras anotados", "Hablar solo de la propia semana", "Vuelve a las palabras del poema."),
    reinforce="Copia dos palabras del poema que sugieran peso o levedad.",
    extend="Escribe dos versos que empiecen con «Hay días en que» sobre un tercer ánimo.",
)

# ============================================================ clase 2
F = ("Poema (original), «Río de turnos»: «La vida es un río que ficha a las ocho, / pasa por la fábrica sin mirar atrás. / Ayer tenía veinte y cantaba en la micro; / hoy cuento las canas y canto igual.»")
build(
    O, 2, F,
    use="Hoy reconozco tópicos literarios sobre el tiempo y la vida, y relaciono un poema con otros textos.",
    prior=["Reconozco verso y estrofa.", "Distingo comparación y metáfora.", "He escuchado decir que el tiempo pasa volando."],
    explain=[
        "Un tópico es una idea que la literatura ha repetido durante siglos. Varios hablan del tiempo. La vida como río o camino presenta la existencia como algo que avanza hacia un final.",
        "El tiempo que huye, llamado en latín «tempus fugit», lamenta que los días se van. Aprovecha el día, o «carpe diem», invita a disfrutar el presente. Son ideas distintas sobre un mismo asunto.",
        "Jorge Manrique, poeta español del siglo XV, escribió en sus Coplas que nuestras vidas son los ríos que van a dar en la mar, que es el morir. Reconocer ese eco enriquece la lectura de un poema actual.",
    ],
    vocab=[("tópico literario", "en poesía, idea tradicional que muchos autores retoman"), ("tempus fugit", "tópico que dice que el tiempo huye"), ("carpe diem", "tópico que invita a aprovechar el presente")],
    worked=[
        ("Reconocer carpe diem", "Verso (inventado): «Baila esta noche, que mañana es lunes».", ["Invita a hacer algo ahora.", "La razón es que el momento pasará."], "Carpe diem"),
        ("Relacionar con Manrique", "Verso (inventado): «Mi vida es un estero buscando el mar».", ["Ambos usan agua que corre hacia el mar.", "El mar en las Coplas representa la muerte."], "Retoma el tópico de la vida como río"),
    ],
    mistakes=[("Confundir carpe diem con tempus fugit.", "Ambos hablan del tiempo.", "Pregunta si el texto lamenta la huida o invita a gozar el presente."),
              ("Decir que dos textos se relacionan sin señalar en qué.", "Se nombra la obra como adorno.", "Muestra la imagen o idea compartida.")],
    T=[
        ("{F} ¿Con qué se identifica la vida en el primer verso?", "con un río", "El poema afirma que la vida es un río."),
        ("abc", "{F} ¿Qué edad dice haber tenido el hablante ayer?", "Veinte años", "Ocho años", "Cincuenta años", "El tercer verso menciona los veinte."),
        ("{F} ¿Qué cuenta hoy el hablante?", "las canas", "El último verso dice que cuenta las canas."),
        ("abc", "{F} ¿Qué recurso es «La vida es un río»?", "Metáfora", "Comparación", "Enumeración", "No usa «como» para unir los elementos."),
        ("abc", "{F} ¿Qué tópico aparece en «Ayer tenía veinte»?", "El tiempo que huye", "El lugar ideal", "El amor secreto", "El «ayer» muestra qué rápido pasaron los años."),
        ("abc", "{F} ¿Qué rasgo humano tiene el río del poema?", "Marca su entrada al trabajo", "Corre hacia abajo por la ladera", "Lleva agua dulce", "Fichar es una acción propia de quien trabaja."),
        ("ab", "{F} ¿Qué se mantiene entre los veinte y las canas?", "El canto", "La micro", "El último verso dice «canto igual»."),
        ("abc", "{F} ¿Qué lectura del final está mejor apoyada?", "Pese al paso del tiempo, conserva la alegría de cantar", "Por culpa de las canas ha dejado para siempre de cantar", "Nunca trabajó, por eso todavía le gusta tanto cantar", "La frase «canto igual» afirma que algo continúa."),
        ("{F} ¿Qué poeta del siglo XV comparó las vidas con ríos que van al mar? Escribe su apellido.", "Manrique", "Jorge Manrique lo hizo en sus Coplas."),
        ("abc", "{F} ¿Qué diferencia tiene este río con el de las Coplas?", "Aquí pasa por la fábrica; allí se destaca su llegada al mar, el morir", "Aquí no avanza nunca; allí corre desde el mar hacia las montañas", "Aquí habla de reyes; allí solamente de una trabajadora de turno", "El poema actual sitúa el tópico en la vida laboral."),
        ("abc", "«Come hoy la fruta, que mañana se pasa» corresponde sobre todo a...", "carpe diem", "tempus fugit sin invitación", "el viaje de regreso", "Invita a aprovechar el presente antes de que pase."),
        ("=", "{F} Si el hablante tenía 20 años y han pasado 32, ¿cuántos años tiene ahora en este supuesto?", "20+32", "Se suman los años transcurridos a la edad inicial."),
        ("abc", "{F} ¿Qué efecto estético produce mezclar «río» y «ficha»?", "Une una imagen antigua con la rutina actual y sorprende", "Convierte el poema en un reglamento de la fábrica", "Elimina toda idea sobre el paso del tiempo", "El choque de registros renueva un tópico conocido."),
    ],
    ctx=("abc", "En un aniversario de trabajo quieren una frase con «carpe diem». ¿Cuál sirve?", "Celebremos hoy, que estamos todos juntos", "Qué rápido se fueron estos años, qué pena", "Mañana entraremos a la hora de siempre", "Invita a aprovechar el momento presente."),
    sc=[("De los tópicos sobre el tiempo, ¿cuál nos invita a aprovechar el día de hoy?", "carpe diem", "Es la expresión latina para vivir el día."),
        ("ab", "En las Coplas de Manrique, el mar representa...", "la muerte", "la infancia", "El poema dice que la mar es el morir."),
        ("abc", "La vida como camino es...", "un tópico literario", "una forma de rima", "un tipo de estrofa", "Es una idea tradicional retomada muchas veces.")],
    op=("{F} Identifica un tópico, cita el verso y relaciónalo en voz alta con una canción, refrán u obra que conozcas.", "Tiempo que huye: «Ayer tenía veinte». Lo relaciono con el refrán «el tiempo vuela»: ambos muestran rapidez.",
        ["Nombra el tópico", "Cita el verso", "Explica la relación"], "Tópico, cita y relación", "Solo nombrar el refrán", "Di qué idea comparten."),
    reinforce="Escribe un verso de carpe diem y otro de tiempo que huye.",
    extend="Compara el tono de «canto igual» con el de un lamento por la edad.",
)

# ============================================================ clase 3
F = ("Poema (original), «Estaciones»: «En marzo soy la puerta que se cierra, / guardo el sol en frascos de conserva. / En septiembre soy la misma puerta / y no sé quién me dejó abierta.»")
build(
    O, 3, F,
    use="Hoy sigo paso a paso un método para interpretar una estrofa y luego integrarla con otra en grupo.",
    prior=["Reconozco tópicos del tiempo.", "Identifico metáforas.", "He trabajado repartiendo partes de una tarea."],
    explain=[
        "Método en cuatro pasos. Uno: leo la estrofa dos veces. Dos: marco imágenes, que son palabras que hacen ver, oír o sentir. Tres: pregunto qué ánimo o idea sugieren juntas. Cuatro: escribo una frase de interpretación y su evidencia.",
        "Cuando el grupo trabaja por partes, cada estrofa se interpreta primero por separado. Luego se comparan para ver qué se repite y qué cambia.",
        "Una antítesis opone dos ideas o imágenes, como frío y calor, cerrar y abrir. Suele señalar dónde está el giro del poema. En Chile, marzo inicia el otoño y septiembre trae la primavera.",
    ],
    vocab=[("imagen poética", "expresión que hace ver, oír o sentir algo"), ("antítesis", "oposición de dos ideas o imágenes"), ("integrar", "unir las partes en una explicación del conjunto")],
    worked=[
        ("Aplicar los cuatro pasos", "Estrofa (inventada): «La mesa larga, / una sola taza».", ["Imágenes: mesa larga y una taza.", "Juntas sugieren compañía que falta."], "Habla de soledad, porque en una mesa grande hay una taza"),
        ("Integrar dos estrofas", "Estrofa 1 (inventada): «cierro las cortinas». Estrofa 2: «abro de par en par».", ["Comparo: cerrar y abrir se oponen.", "Describo el recorrido."], "El poema va del encierro a la apertura"),
    ],
    mistakes=[("Interpretar un verso suelto como si fuera todo el poema.", "No se mira el conjunto.", "Comprueba que la idea funcione con las demás estrofas."),
              ("Sumar las frases de cada integrante sin unirlas.", "Integrar no es pegar.", "Busca la relación: contraste, avance o repetición.")],
    T=[
        ("{F} ¿Qué guarda el hablante en frascos de conserva?", "el sol", "El segundo verso lo dice de forma directa."),
        ("abc", "{F} ¿Qué es el hablante en marzo?", "Una puerta que se cierra", "Un frasco vacío", "Una ventana rota en la cocina", "El primer verso presenta esa metáfora."),
        ("{F} ¿En qué mes es «la misma puerta»? Escribe el mes.", "septiembre", "El tercer verso nombra el mes de septiembre."),
        ("abc", "{F} ¿Qué antítesis organiza el poema?", "Puerta que se cierra y puerta abierta", "Sol guardado y frasco de conserva", "El mes de marzo y el nombre del poema", "Cerrar y abrir son acciones opuestas."),
        ("abc", "{F} ¿Qué sugiere guardar el sol en frascos?", "Reservar algo cálido para tiempos fríos", "Vender conservas en una feria libre", "Apagar la luz para dormir temprano", "En otoño se guarda lo del verano."),
        ("ab", "{F} ¿Qué estación se relaciona con septiembre en Chile?", "Primavera", "Otoño", "En el hemisferio sur la primavera comienza en septiembre."),
        ("abc", "{F} ¿Qué interpretación integra las dos estrofas?", "El ánimo se cierra para protegerse y luego se abre casi sin darse cuenta", "El hablante vende frascos en marzo y cambia de negocio en septiembre", "Alguien entró a robar porque la puerta quedó abierta en primavera", "Une el cierre, la apertura y la sorpresa final."),
        ("abc", "{F} ¿Qué aporta «no sé quién me dejó abierta»?", "La apertura llega sin haberla decidido", "El hablante conoce muy bien al culpable", "La puerta nunca llegó a moverse de su sitio", "El hablante declara no saber cómo ocurrió."),
        ("abc", "{F} ¿Cuál es el paso dos del método?", "Marcar las imágenes", "Escribir la frase final", "Votar la mejor lectura", "Después de releer se marcan las imágenes."),
        ("abc", "{F} Un grupo escribe: «Estrofa 1: puerta. Estrofa 2: puerta». ¿Qué falta?", "Explicar qué cambia entre una puerta y la otra", "Copiar de nuevo el poema completo en la hoja", "Contar las letras de la palabra puerta", "Integrar exige mostrar la relación entre las partes."),
        ("{F} ¿Cómo se llama la figura que opone dos ideas o imágenes?", "antítesis", "La explicación la define como oposición."),
        ("abc", "{F} ¿Qué cambiaría si el último verso fuera «y yo misma me dejé abierta»?", "La apertura pasaría a ser una decisión", "El poema dejaría de tener una puerta", "El mes de septiembre sería otoño", "Cambia el responsable de la acción."),
        ("abc", "{F} ¿Con qué tópico se relaciona el paso de marzo a septiembre?", "El ciclo de las estaciones como imagen de la vida", "La búsqueda de un tesoro en una tierra lejana", "El combate de un héroe contra un monstruo", "Las estaciones representan etapas que vuelven."),
    ],
    ctx=("abc", "Un grupo prepara la lectura del poema y una persona terminó antes su estrofa. ¿Qué puede hacer?", "Revisar si su idea calza con la otra estrofa", "Decidir sola la interpretación de todo", "Guardar su hoja y salir de la actividad", "Preparar la integración ayuda al grupo."),
    sc=[("¿Cómo se llama una expresión que hace ver u oír algo?", "imagen poética", "Apela a los sentidos del lector."),
        ("ab", "Integrar interpretaciones es...", "relacionar las partes del poema", "ponerlas una detrás de otra", "Se explica cómo se conectan entre sí."),
        ("abc", "¿Qué suele señalar una antítesis?", "Un contraste importante del poema", "El final de la hora de clase", "El nombre real del autor", "La oposición destaca un giro de sentido.")],
    op=("{F} Aplica los cuatro pasos a cada mitad y di en voz alta una frase que las integre.", "En marzo se protege guardando calor. En septiembre aparece abierta. Integro: el ánimo vuelve a abrirse sin pedir permiso.",
        ["Marca imágenes", "Interpreta cada mitad", "Las une en una frase"], "Los cuatro pasos anotados", "Saltarse la evidencia", "Agrega la imagen que apoya cada idea."),
    reinforce="Subraya todas las imágenes del poema y nombra el sentido que usa cada una.",
    extend="Propón una estrofa para diciembre que continúe la imagen de la puerta.",
)

# ============================================================ clase 4
F = ("Poema (original), «Madrugada»: «El pan sube a oscuras en la artesa, / nadie lo aplaude todavía. / Yo amaso lo que otros morderán / cuando ya esté dormida.» "
     "Lectura de Beto: «Habla de un trabajo que no se ve». Lectura de Cleo: «Habla de la soledad».")
build(
    O, 4, F,
    use="Hoy practico con apoyo cómo dialogar en grupo y construir una interpretación consensuada.",
    prior=["Aplico cuatro pasos para interpretar.", "Conozco roles de un grupo.", "He tenido que llegar a un acuerdo con otras personas."],
    explain=[
        "Consensuar es llegar a un acuerdo que el grupo acepta porque considera las razones de sus integrantes. No es lo mismo que votar: en una votación gana la mayoría y la otra idea se descarta.",
        "Para consensuar: se escuchan las lecturas, se busca qué evidencia usa cada una, se identifica lo común y se redacta una frase que lo recoja. Si algo no se resuelve, se anota como desacuerdo.",
        "En el grupo, una persona modera, otra registra, otra busca evidencias y otra integra las ideas. Las fórmulas «coincido en...», «yo agregaría...» y «¿podemos decirlo así?» ayudan a acercar posturas.",
    ],
    vocab=[("consenso", "acuerdo construido considerando las razones de quienes participan"), ("votación", "decisión según la cantidad de apoyos a cada opción"), ("integrador o integradora", "integrante que une las ideas del grupo")],
    worked=[
        ("Buscar lo común", "Lecturas (inventadas): A) «es un poema de despedida»; B) «es un poema de gratitud».", ["Pregunto qué evidencia usa cada una.", "Ambas notan que alguien se va y dejó algo."], "Es una despedida agradecida"),
        ("Distinguir consenso de voto", "Caso (inventado): tres apoyan A y uno apoya B con una buena cita.", ["Votar descartaría la cita.", "Consensuar la incorpora o explica por qué no."], "El consenso toma en cuenta la cita de B"),
    ],
    mistakes=[("Aceptar por cansancio la idea de quien insiste más.", "Se confunde ceder con acordar.", "Pide la evidencia antes de aceptar."),
              ("Redactar un acuerdo tan amplio que no dice nada.", "Se quiere contentar a todos con «habla de la vida».", "Nombra algo propio del poema.")],
    T=[
        ("{F} ¿Dónde sube el pan?", "en la artesa", "El primer verso nombra la artesa."),
        ("abc", "{F} ¿Cuándo morderán otros el pan?", "Cuando quien amasa ya esté dormida", "Antes de que ella empiece a amasar", "Mientras todos aplauden en la cocina", "Los dos últimos versos lo indican."),
        ("abc", "{F} ¿Qué dice el segundo verso?", "Que nadie aplaude todavía al pan", "Que el pan ya fue vendido entero", "Que el horno está apagado", "Se destaca la falta de reconocimiento."),
        ("abc", "{F} ¿Qué evidencia apoya la lectura de Beto?", "«nadie lo aplaude todavía»", "«El pan sube»", "«en la artesa»", "La falta de aplauso muestra un trabajo no visto."),
        ("abc", "{F} ¿Qué evidencia apoya la lectura de Cleo?", "Trabaja a oscuras y duerme cuando otros comen", "El pan es un alimento que muchos conocen y compran", "El poema está formado por cuatro versos", "Sus horarios la separan de los demás."),
        ("ab", "{F} ¿Qué frase consensúa a Beto y Cleo?", "Muestra un trabajo solitario que otros disfrutan sin verlo", "Muestra la vida, las cosas y todo lo que pasa en el mundo", "Recoge la invisibilidad y la soledad de forma precisa."),
        ("abc", "{F} ¿Por qué «habla de la vida» es un mal consenso?", "Es tan general que sirve para cualquier poema", "Es demasiado exacto y excluye a muchas personas", "Usa una palabra que está prohibida en poesía", "No dice nada propio de este texto."),
        ("abc", "{F} Dena dice: «Hay orgullo en amasar». ¿Cómo sumarla al acuerdo?", "Preguntar en qué verso lo ve y probar si calza", "Ignorarla porque el grupo ya había hablado antes", "Cambiar todo el acuerdo sin pedir su evidencia", "El consenso toma en cuenta las razones nuevas."),
        ("abc", "{F} ¿Qué diferencia al consenso de la votación?", "El consenso integra razones; el voto cuenta apoyos", "El consenso es escrito; el voto siempre es cantado", "El consenso lo decide una persona; el voto ninguna", "La explicación distingue acordar de contar."),
        ("{F} ¿Qué integrante vuelve al poema a buscar apoyo? Responde «quien busca ___».", "quien busca evidencias", "Su función es localizar versos que sostengan las ideas."),
        ("abc", "{F} ¿Qué fórmula acerca posturas?", "Coincido en la soledad y yo agregaría el cansancio", "Lo tuyo no sirve, quedémonos solo con lo mío", "Da lo mismo, escriban cualquier cosa nomás", "Reconoce un acuerdo y suma una idea."),
        ("abc", "{F} ¿Qué efecto produce «cuando ya esté dormida»?", "Deja ver una distancia callada entre quien hace y quien disfruta", "Anuncia que la panadera abandonará para siempre su oficio nocturno", "Vuelve cómico el trabajo que se describe en los versos", "El final subraya el desencuentro de horarios."),
        ("abc", "{F} ¿Qué oficio conocido comparte el motivo del trabajo nocturno?", "El de quien limpia las calles mientras la ciudad duerme", "El de quien atiende una tienda al mediodía con público", "El de quien da clases por la tarde", "También se hace cuando pocos lo ven."),
    ],
    ctx=("abc", "En tu comunidad deben acordar un texto para una placa. Hay dos propuestas. ¿Qué paso busca consenso?", "Preguntar qué quiere destacar cada propuesta y qué comparten", "Elegir la que presentó la persona más antigua del grupo", "Sortear entre las dos para terminar lo antes posible", "Conocer las razones permite construir un acuerdo."),
    sc=[("¿Cómo se llama el acuerdo construido considerando las razones?", "consenso", "Nace del diálogo y no del conteo."),
        ("ab", "Un desacuerdo que no se resuelve...", "se puede dejar anotado", "se debe esconder del informe", "Registrarlo es honesto con la conversación."),
        ("abc", "¿Qué se busca primero para consensuar?", "La evidencia de cada lectura", "La edad de cada integrante", "La frase más corta posible", "Comparar los apoyos muestra lo que hay en común.")],
    op=("{F} Redacta y di una interpretación consensuada que recoja a Beto y Cleo, con un verso de apoyo.", "El poema muestra a una persona que trabaja sola y sin reconocimiento: amasa lo que otros morderán.",
        ["Recoge ambas lecturas", "Cita un verso", "Es específica"], "Frase de consenso anotada", "Elegir una y borrar la otra", "Busca lo que comparten antes de redactar."),
    reinforce="Escribe una frase demasiado general y luego mejórala.",
    extend="Formula un desacuerdo posible sobre si hay orgullo o pena, con evidencia para cada lado.",
)

# ============================================================ clase 5
F = ("Poema (original), «Paradero»: «Mi barrio es una mesa de patas desparejas: / cojea cuando llueve, canta cuando hay feria. / Nadie la arregla sola; / cada cual le pone un papel doblado.»")
build(
    O, 5, F,
    use="Hoy aplico lo aprendido: interpretamos en grupo un poema sobre la comunidad y organizamos el trabajo.",
    prior=["Busco consensos.", "Interpreto por estrofas.", "Conozco problemas y alegrías de un barrio."],
    explain=[
        "Un poema sobre la comunidad permite relacionar imágenes con experiencias de vida, sin dejar de leer el texto. La experiencia ayuda a entender; el poema pone los límites.",
        "Antes de empezar, el grupo reparte roles y tiempo: unos minutos para leer, otros para proponer, otros para acordar y otros para preparar la presentación.",
        "La alegoría o metáfora extendida mantiene una comparación a lo largo de varios versos: cada detalle de la imagen representa algo de la realidad que se quiere mostrar. Aquí la mesa continúa desde el primer verso hasta el último.",
    ],
    vocab=[("metáfora extendida", "imagen figurada que se desarrolla a lo largo de varios versos"), ("rol", "tarea que asume cada integrante de un grupo"), ("comunidad", "grupo de personas que comparten un lugar o intereses")],
    worked=[
        ("Seguir una metáfora extendida", "Versos (inventados): «El equipo es un bote: / unos reman, otro achica el agua».", ["La imagen base es el bote.", "Remar y achicar representan tareas distintas."], "Cada acción del bote representa una labor del equipo"),
        ("Repartir el tiempo", "Caso (inventado): 40 minutos y cuatro momentos iguales.", ["Divido 40 en 4.", "Cada momento tiene 10 minutos."], "10 minutos por momento"),
    ],
    mistakes=[("Hablar del barrio propio y olvidar el poema.", "La experiencia atrae y se pierde el texto.", "Después de cada ejemplo, vuelve a un verso."),
              ("Leer la metáfora de forma literal.", "Se cree que habla de arreglar un mueble.", "Mira qué representa la mesa según el primer verso.")],
    T=[
        ("{F} ¿Con qué se identifica el barrio?", "con una mesa", "El primer verso lo declara de forma directa."),
        ("abc", "{F} ¿Cuándo cojea la mesa?", "Cuando llueve", "Cuando hay feria", "Cuando alguien canta", "El segundo verso asocia la cojera con la lluvia."),
        ("abc", "{F} ¿Qué pone cada cual?", "Un papel doblado", "Una pata nueva", "Un mantel limpio", "El último verso del poema lo menciona."),
        ("abc", "{F} ¿Qué representan las patas desparejas?", "Las desigualdades o fallas del barrio", "Las medidas exactas de un carpintero", "Los días de la semana con feria", "Una mesa dispareja se mueve, como un lugar con problemas."),
        ("abc", "{F} ¿Qué puede representar el papel doblado?", "El aporte pequeño de cada vecino", "El dinero que cobra la municipalidad", "La carta de alguien que se mudó", "Es un arreglo modesto que cada uno hace."),
        ("ab", "{F} ¿Qué figura recorre todo el poema?", "Metáfora extendida", "Rima consonante", "La imagen de la mesa se mantiene hasta el final."),
        ("abc", "{F} ¿Qué idea destaca «Nadie la arregla sola»?", "El problema necesita de varias personas", "La mesa está abandonada en la calle", "Solo una persona sabe de carpintería", "Niega que baste el esfuerzo de una sola."),
        ("abc", "{F} ¿Qué contraste presenta el segundo verso?", "Dificultad con lluvia y alegría con feria", "Silencio de noche y ruido de mañana", "Riqueza antigua y pobreza actual", "Las palabras «cojea» y «canta» se oponen."),
        ("=", "{F} Si el grupo tiene 60 minutos y cuatro momentos iguales, ¿cuántos minutos dura cada uno?", "60/4", "El total se divide entre los cuatro momentos.", " minutos"),
        ("abc", "{F} Un integrante cuenta una inundación de su calle. ¿Cómo aprovecharlo?", "Relacionarlo con «cojea cuando llueve» y seguir leyendo", "Dejar el poema y dedicar la hora a las inundaciones", "Pedirle que no hable de nada que haya vivido", "La experiencia ilumina un verso sin reemplazarlo."),
        ("abc", "{F} ¿Qué interpretación consensuada está mejor formulada?", "El barrio es imperfecto y se sostiene con pequeños aportes de todos", "El poema trata de cómo reparar muebles viejos con restos de papel", "El barrio es perfecto porque en la feria siempre se canta muy fuerte", "Considera la falla, la alegría y la colaboración."),
        ("abc", "{F} ¿Con qué referente cultural se puede relacionar?", "La minga chilota, donde la comunidad ayuda en una tarea común", "La boleta de la feria, donde se anotan los precios del día", "El pronóstico, donde se avisa cuántos milímetros lloverá", "Comparte la idea de colaboración colectiva."),
        ("{F} Cuando cada integrante asume una tarea distinta se dice que se reparten los ___.", "roles", "El rol es la función de cada integrante."),
    ],
    ctx=("abc", "Tu equipo presentará la lectura en un acto de la sede. ¿Qué orden conviene?", "Leer el poema, decir el acuerdo y mostrar dos versos", "Discutir en público desde cero y luego leerlo", "Dar solo opiniones sin que se escuche el poema", "El público necesita oír el texto antes de la lectura."),
    sc=[("¿Cómo se llama la metáfora que se desarrolla en varios versos?", "metáfora extendida", "Mantiene la misma imagen a lo largo del texto."),
        ("ab", "La experiencia propia al leer...", "ayuda, si se vuelve al texto", "reemplaza lo que dice el poema", "El texto sigue marcando los límites."),
        ("abc", "¿Qué conviene repartir antes de trabajar en grupo?", "Roles y tiempo", "Notas y premios", "Culpas y turnos de salida", "Organizarse permite que todas las personas aporten.")],
    op=("{F} Prepara una presentación oral breve: lee el poema, di la interpretación del grupo (o la tuya, si trabajas sola o solo) y apóyala en dos versos.", "El barrio cojea y canta; no se arregla solo. Lo vemos en «Nadie la arregla sola» y en el papel doblado.",
        ["Lectura clara", "Interpretación precisa", "Dos versos de apoyo"], "Guion de la presentación", "Olvidar la alegría de la feria", "Revisa que tu idea incluya todo el poema."),
    reinforce="Haz una tabla: imagen de la mesa y lo que representa.",
    extend="Agrega dos versos que continúen la metáfora de la mesa.",
)

# ============================================================ clase 6
F = ("Poema (original), «Regreso»: «Volví a la casa y la casa era chica, / el níspero daba la misma sombra. / Busqué mi voz de entonces en el patio: / me contestó un perro que no me nombra.» "
     "Acuerdo del grupo (de ejemplo): «El poema habla de que la casa es chica».")
build(
    O, 6, F,
    use="Hoy reviso un acuerdo de interpretación, lo mejoro y evalúo cómo participé.",
    prior=["Redacto consensos.", "Reconozco metáforas, antítesis y tópicos.", "He vuelto a un lugar después de mucho tiempo, o lo he oído contar."],
    explain=[
        "Un acuerdo se revisa con tres preguntas: ¿da cuenta de todo el poema?, ¿se apoya en versos?, ¿dice algo más que lo literal?",
        "El regreso es un motivo muy antiguo. En la Odisea, Ulises vuelve a Ítaca después de muchos años, disfrazado, y su perro Argos lo reconoce. Comparar ese regreso con otro puede mostrar semejanzas y diferencias.",
        "Para evaluar la participación, pregúntate si escuchaste, si aportaste evidencia y si cambiaste o precisaste alguna idea. Luego anota una cosa concreta que harás distinto la próxima vez que trabajes en grupo.",
    ],
    vocab=[("motivo del regreso", "vuelta de un personaje a su lugar de origen"), ("nostalgia", "pena al recordar algo que ya no está"), ("coevaluación", "revisión entre las personas que trabajaron juntas")],
    worked=[
        ("Revisar un acuerdo", "Acuerdo (inventado) sobre un poema de despedida: «Hay un tren».", ["Es literal: solo nombra una cosa.", "Agrego el sentido y la evidencia."], "«El tren muestra una partida sin vuelta, porque nadie baja»"),
        ("Comparar regresos", "Verso (inventado): «volví y nadie preguntó mi nombre».", ["En la Odisea, Argos reconoce a Ulises.", "En el verso no hay reconocimiento."], "Mismo motivo, resultado opuesto"),
    ],
    mistakes=[("Dar por bueno el acuerdo porque ya está escrito.", "Se cree que revisar es retroceder.", "Aplica las tres preguntas antes de presentar."),
              ("Buscar semejanzas y ocultar las diferencias.", "Se quiere que los textos calcen del todo.", "Di también en qué se separan.")],
    T=[
        ("{F} ¿Cómo encontró la casa al volver?", "chica", "El primer verso dice que la casa era chica."),
        ("abc", "{F} ¿Qué árbol daba la misma sombra?", "El níspero", "El sauce", "El nogal", "El segundo verso del poema lo nombra."),
        ("abc", "{F} ¿Qué buscó en el patio?", "Su voz de entonces", "Un juguete perdido", "La llave de la casa", "El tercer verso del poema lo expresa."),
        ("abc", "{F} ¿Quién contestó?", "Un perro que no lo nombra", "Un antiguo vecino de la cuadra", "Su propia familia", "El último verso presenta al perro."),
        ("abc", "{F} ¿Qué le falta al acuerdo del grupo?", "Un sentido que vaya más allá de lo literal", "Repetir dos veces que la casa es chica", "El número de habitaciones de la casa", "Solo copia un dato del primer verso."),
        ("abc", "{F} ¿Qué acuerdo mejorado responde las tres preguntas?", "Al volver, el lugar sigue, pero quien fue ya no está: nadie contesta su voz", "Al volver, la casa es chica y además se ve un árbol que se llama níspero", "Volver siempre es hermoso, porque los lugares nunca cambian para nadie", "Interpreta, apoya y abarca el conjunto."),
        ("ab", "{F} ¿Qué antítesis hay entre la casa y el níspero?", "Algo se ve cambiado y algo permanece igual", "Algo es de madera y algo es de ladrillo", "La casa parece distinta; la sombra, la misma."),
        ("abc", "{F} ¿Por qué puede verse chica la casa?", "Porque quien mira cambió desde que vivía allí", "Porque el poema dice que la demolieron hace años", "Porque el perro ocupa todo el patio", "El recuerdo suele agrandar los lugares de antes."),
        ("{F} En la Odisea, ¿cómo se llama el perro que reconoce a Ulises?", "Argos", "La explicación de la clase nombra a Argos."),
        ("abc", "{F} ¿Qué diferencia hay entre Argos y el perro del poema?", "Argos reconoce a quien vuelve; este no lo nombra", "Argos ladra de noche; este duerme todo el día", "Argos vive en el patio; este viaja por el mar", "El reconocimiento ocurre en un caso y en otro no."),
        ("abc", "{F} ¿Qué efecto domina el poema?", "Nostalgia y extrañeza", "Euforia y triunfo", "Rabia y venganza", "El lugar conocido ya no responde como antes."),
        ("abc", "{F} ¿Qué pregunta de revisión sirve para notar que el acuerdo de ejemplo se queda en lo evidente?", "¿Dice algo más que lo literal?", "¿Está escrito con buena letra?", "¿Lo firmaron todas las personas?", "El acuerdo solo repite un dato del primer verso y no propone un sentido."),
        ("abc", "{F} ¿Qué meta de participación es observable?", "Citaré un verso cada vez que proponga algo", "Seré una persona más simpática en el grupo", "Entenderé toda la poesía que exista", "Se puede comprobar si se hizo."),
    ],
    ctx=("abc", "Tu grupo debe entregar el acuerdo y un integrante no está conforme. ¿Qué corresponde?", "Escuchar su razón y anotar la diferencia si se mantiene", "Borrar su nombre de la hoja del grupo", "Entregar sin acuerdo ninguno y sin avisar a nadie", "El desacuerdo fundamentado también se registra."),
    sc=[("¿Cómo se llama la pena al recordar algo que ya no está?", "nostalgia", "Es un sentimiento ligado al recuerdo."),
        ("ab", "Un buen acuerdo sobre un poema...", "interpreta y cita versos", "copia el primer verso", "Debe aportar un sentido y apoyarlo en versos."),
        ("abc", "La coevaluación la realizan...", "quienes trabajaron juntos", "personas que no participaron", "solo quien escribió el poema", "Es una revisión que se hace entre integrantes.")],
    op=("{F} Reescribe el acuerdo, defiéndelo en voz alta y completa: escuché..., aporté..., la próxima vez...", "El lugar permanece, pero la persona ya es otra: «me contestó un perro que no me nombra». Escuché; aporté un verso; la próxima citaré antes.",
        ["Acuerdo más allá de lo literal", "Verso de apoyo", "Meta concreta"], "Acuerdo y autoevaluación", "Mantener la frase literal", "Pregunta qué significa que la casa se vea chica."),
    reinforce="Aplica las tres preguntas a un acuerdo de la clase anterior.",
    extend="Compara este regreso con el de Ulises en tres líneas: semejanza, diferencia y efecto.",
)

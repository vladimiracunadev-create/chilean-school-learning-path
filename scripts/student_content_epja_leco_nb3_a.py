"""Lenguaje y Comunicación EPJA Nivel 3 básico, módulo 1, OAD-01: analizar textos literarios desde sus personajes. Textos inventados, en papel."""
from __future__ import annotations

from hc_common import make_build

build = make_build(
    "Lápiz, goma y cuaderno. Los cuentos, escenas y fichas son inventados y están escritos aquí: no necesitas libros, audio, video ni internet. "
    "Para conversar puedes hacerlo con otra persona o escribir los turnos en tu cuaderno. No anotes datos personales reales."
)
O = "EPJA-LECO-NB3-OAD-01"

F1 = ("Cuento (inventado), «La billetera»: Al terminar su turno, Nelson encontró una billetera en el asiento del bus. Tenía dinero y una receta médica. "
      "Pensó en el arriendo atrasado y la guardó en su mochila. En su casa no pudo comer. A las once de la noche caminó hasta la dirección de la receta. "
      "Abrió la puerta la señora Berta, que llevaba horas llorando. Nelson le entregó todo sin sacar un peso.")
build(O, 1, F1,
    use="Hoy parto de las historias que ya conozco para mirar quién es y cómo actúa un personaje.",
    prior=["Puedo contar una anécdota.", "Sé decir cómo es una persona que conozco.", "Distingo una historia de un aviso."],
    explain=[
        "Si alguien cuenta que una persona cubrió un turno ajeno sin que se lo pidieran, hace algo parecido a la literatura: muestras cómo es alguien por lo que hace. En un cuento ocurre lo mismo con los personajes.",
        "Hay tres grandes formas de literatura. La narrativa cuenta hechos mediante un narrador. La poesía expresa en versos lo que vive una voz. La obra dramática presenta a personajes que hablan para ser representados.",
        "El personaje principal es aquel en torno al cual gira el conflicto. Los personajes secundarios acompañan, ayudan o se oponen. Para saber cómo es alguien, mira lo que hace, lo que dice y lo que piensa, además de lo que otros dicen de esa persona.",
    ],
    vocab=[("personaje principal", "quien vive el conflicto central de la historia"), ("personaje secundario", "quien participa sin ser el centro"), ("conflicto", "problema o tensión que mueve la historia"), ("rasgo", "característica de una persona o personaje")],
    worked=[
        ("Rasgo a partir de una acción", "«Inés vio que su vecino no podía cargar el gas y bajó a ayudarlo antes de que él pidiera nada».", ["Miro la acción: baja a ayudar.", "Miro la condición: nadie se lo pidió."], "Rasgo: solidaria, atenta a los demás"),
        ("Encontrar al personaje principal", "«Raúl debía decidir si aceptaba el turno de noche. Su hermana le sirvió té mientras él pensaba».", ["Busco quién tiene el problema: Raúl.", "La hermana acompaña, pero no decide."], "Principal: Raúl; secundaria: la hermana"),
    ],
    mistakes=[("Decir que el personaje principal es quien aparece primero.", "El orden de aparición no define su importancia.", "Pregunta quién vive el conflicto central."),
              ("Atribuir un rasgo sin apoyo en el texto.", "Es una suposición propia, no un análisis.", "Señala la acción o frase que lo muestra.")],
    T=[
        ("abc", "{F} ¿Quién es el personaje principal?", "Nelson", "La señora Berta", "El conductor del bus", "Nelson vive el conflicto de devolver o guardar la billetera."),
        ("abc", "{F} ¿Qué encontró Nelson además de dinero?", "Una receta médica", "Una cédula", "Un boleto de viaje", "El cuento nombra el dinero y una receta médica."),
        ("abc", "{F} ¿En qué forma literaria está escrito?", "Narrativa", "Poesía", "Obra dramática", "Un narrador cuenta hechos ocurridos a un personaje."),
        ("abc", "{F} ¿Cuál es el conflicto de Nelson?", "Necesita dinero, pero sabe que no es suyo", "No tiene cómo volver a su casa", "La señora Berta lo acusa de robo", "La tensión está entre su necesidad y devolver lo ajeno."),
        ("ab", "{F} ¿Qué muestra que Nelson no pudiera comer?", "Que la decisión de guardar la billetera lo inquietaba", "Que la comida de su casa estaba fría", "El texto relaciona su malestar con la billetera guardada."),
        ("abc", "{F} ¿Qué función cumple la señora Berta?", "Es la dueña afectada, y permite que el conflicto se resuelva", "Es la narradora de todo el cuento", "Es quien se opone a Nelson hasta el final", "Ella recibe la billetera y cierra la tensión de la historia."),
        ("abc", "{F} ¿Qué rasgo de Nelson se apoya mejor en el final?", "Honrado", "Indiferente", "Presumido", "Devuelve todo sin sacar dinero, aunque lo necesitaba."),
        ("abc", "Lee: «Rosa contó tres veces la caja y, aunque faltaban cinco minutos para salir, no se fue hasta que cuadró». ¿Qué rasgo muestra?", "Responsable", "Distraída", "Impaciente", "Se queda hasta terminar bien su tarea de caja."),
        ("abc", "Lee: «JUAN: ¿Quién tomó mi casco? / ELSA: Yo, para limpiarlo.» ¿Qué forma literaria es?", "Obra dramática", "Poesía", "Narrativa con narrador", "Los personajes hablan directamente y se indica quién dice cada frase."),
        ("abc", "{F} Si Nelson hubiera sacado el dinero, ¿qué cambiaría en su caracterización?", "Ya no se podría sostener con ese final que es honrado", "Dejaría de ser el personaje principal", "El cuento pasaría a ser un poema", "Los rasgos se deducen de las acciones; otra acción los modifica."),
        ("ab", "{F} Un lector dice: «Nelson es mala persona porque guardó la billetera». ¿Qué respuesta considera todo el cuento?", "Dudó, pero terminó devolviéndola completa, así que es más que ese momento", "Tiene razón, porque solo importa lo primero que hizo", "Un personaje se analiza con todas sus acciones, no con una sola."),
        ("abc", "{F} ¿Qué pregunta ayuda más a conversar sobre Nelson?", "¿Qué lo hizo cambiar de idea? Apóyalo con una parte del cuento", "¿De qué color era su mochila?", "¿A qué hora pasa el bus en tu barrio?", "Invita a explicar con evidencia una decisión del personaje."),
        ("abc", "Dos lectores discrepan sobre Nelson, que dudó y luego devolvió una billetera: uno lo ve débil; otro, valiente. ¿Qué acuerdo respeta ambas ideas?", "Dudó antes de actuar, y aun así eligió devolver", "Nadie puede opinar sobre un personaje", "Gana quien hable más fuerte", "El acuerdo reconoce la duda y también la decisión final."),
    ],
    ctx=("abc", "{F} En un taller de lectura alguien pide describir a Nelson en una frase con apoyo. ¿Cuál sirve?", "Es honrado, porque devolvió la billetera aunque tenía el arriendo atrasado", "Es honrado, porque me cae bien", "Es un hombre que viaja en bus", "Une un rasgo con una acción concreta del cuento."),
    sc=[("abc", "En Lenguaje: ¿cuál es el personaje principal de una narración?", "Quien vive el conflicto central", "Quien se nombra primero", "Quien habla menos", "El conflicto central organiza la historia en torno a él."),
        ("abc", "En Lenguaje: ¿de dónde se obtienen los rasgos de un personaje?", "De lo que hace, dice, piensa y de lo que dicen de él", "Del largo del cuento", "De la opinión del lector sin mirar el texto", "El texto entrega acciones y palabras que permiten caracterizar."),
        ("abc", "En Lenguaje: ¿qué forma literaria usa versos?", "La poesía", "El aviso", "El instructivo", "El verso es la línea propia del poema.")],
    op=("{F} Escribe tres o cuatro oraciones que caractericen a Nelson con dos rasgos y su apoyo en el texto.",
        "Nelson está preocupado por el dinero, pues piensa en el arriendo atrasado. También es honrado: camina de noche hasta la dirección y entrega todo.",
        ["nombra dos rasgos", "cada rasgo tiene una acción o pensamiento del cuento"], ["párrafo de tres o cuatro oraciones"],
        ["dar rasgos sin apoyo", "volver a contar todo el cuento"], "Pregunta: «¿Qué parte del cuento muestra ese rasgo?»."),
    reinforce="Elige a una persona de una historia conocida y di un rasgo y la acción que lo muestra.",
    extend="Escribe cómo contaría la señora Berta esa noche, en cinco oraciones.")

F2 = ("Cuento (inventado), «Turno de lluvia»: Me llamo Pilar y limpio oficinas de noche. Esa vez llovía y don Aurelio, el guardia, un hombre flaco de bigote canoso, "
      "me esperaba con su termo abollado. «Mijita, primero se seca, después trabaja», me dijo. El supervisor, Ramiro, miró el reloj y anotó mi atraso sin saludar. "
      "Aurelio le habló despacio: «Venía caminando, no había micro». Ramiro borró la anotación.")
build(O, 2, F2,
    use="Hoy aprendo las palabras para analizar un personaje: función, rasgos físicos, perfil psicológico y voz propia.",
    prior=["Reconozco al personaje principal.", "Deduzco rasgos desde las acciones.", "Sé que alguien cuenta la historia."],
    explain=[
        "Para analizar personajes usamos cuatro miradas. La función en la trama dice para qué está en la historia: protagonista, ayudante u opositor. Los rasgos físicos describen su apariencia. El perfil psicológico reúne su carácter y emociones. La voz propia es su manera particular de hablar.",
        "El narrador es la voz que cuenta. Si participa en los hechos y dice «yo», es un narrador personaje. Si cuenta desde fuera, es un narrador externo. El narrador no es lo mismo que el autor, que es la persona que escribe.",
        "En la descripción trabajan dos clases de palabras. El sustantivo nombra personas, cosas o ideas: guardia, termo, lluvia. El adjetivo dice cómo es ese sustantivo: flaco, canoso, abollado.",
    ],
    vocab=[("función en la trama", "papel que cumple el personaje en la historia"), ("voz propia", "manera particular de hablar de un personaje"), ("sustantivo", "palabra que nombra"), ("adjetivo", "palabra que describe a un sustantivo")],
    worked=[
        ("Cuatro miradas", "«Doña Meche, bajita y de manos gruesas, gritó desde su puesto: ¡Casero, no se me vaya sin probar!».", ["Física: bajita, manos gruesas.", "Voz: «casero», «no se me vaya».", "Carácter: entusiasta al vender."], "Perfil con apoyo en el texto"),
        ("Sustantivo y adjetivo", "«un casco amarillo»", ["«Casco» nombra una cosa.", "«Amarillo» dice cómo es."], "Sustantivo: casco; adjetivo: amarillo"),
    ],
    mistakes=[("Confundir narrador con autor.", "El narrador existe dentro del relato; el autor es quien lo escribió.", "Pregunta quién habla en el texto."),
              ("Poner un rasgo de carácter como rasgo físico.", "«Amable» no se ve en el cuerpo.", "Físico es apariencia; psicológico es forma de ser.")],
    T=[
        ("abc", "{F} ¿Quién narra?", "Pilar, que participa en los hechos", "Aurelio, que recuerda su turno", "Una voz externa que no participa", "La voz dice «me llamo Pilar» y cuenta lo que vivió."),
        ("abc", "{F} ¿Qué expresión es un rasgo físico de Aurelio?", "Bigote canoso", "Habla despacio", "Se preocupa por Pilar", "El bigote canoso describe su apariencia externa."),
        ("abc", "{F} ¿Qué función cumple Aurelio?", "Ayudante de la protagonista", "Opositor de la protagonista", "Narrador externo", "La recibe, la cuida y la defiende ante el supervisor."),
        ("abc", "{F} ¿Qué frase muestra mejor la voz propia de Aurelio?", "«Mijita, primero se seca, después trabaja»", "«Anotó mi atraso»", "«Esa vez llovía»", "Son sus palabras, con su manera cariñosa de hablar."),
        ("ab", "{F} ¿Cómo es Ramiro al comienzo?", "Estricto y distante", "Cariñoso y conversador", "Mira el reloj, anota y no saluda a Pilar."),
        ("abc", "{F} ¿Qué indica que Ramiro borre la anotación?", "Que puede cambiar de opinión al conocer la razón", "Que nunca le importa la hora", "Que Pilar dejó de trabajar", "Escucha la explicación de Aurelio y modifica lo que hizo."),
        ("abc", "{F} En «termo abollado», ¿cuál es el adjetivo?", "abollado", "termo", "su", "Abollado indica cómo es el termo del guardia."),
        ("abc", "En «La cocinera paciente revolvió la olla», ¿qué palabra es un adjetivo?", "paciente", "cocinera", "olla", "Paciente describe la forma de ser de la cocinera."),
        ("En Lenguaje, escribe el sustantivo de la expresión «mochila pesada».", "mochila", "Mochila nombra la cosa; pesada la describe."),
        ("abc", "{F} Si el cuento comenzara «Pilar limpiaba oficinas de noche», ¿qué cambiaría?", "El narrador pasaría a ser externo", "Aurelio sería el protagonista", "El texto sería dramático", "La voz hablaría de Pilar en tercera persona, sin decir «yo»."),
        ("ab", "Un cuento dice «Yo limpio oficinas». Alguien afirma: «Entonces quien lo escribió limpia oficinas». ¿Es correcto?", "No: quien dice «yo» es la voz narradora, un ser del relato", "Sí: el «yo» siempre es la vida del autor", "El autor puede inventar una voz muy distinta de la suya."),
        ("abc", "{F} ¿Qué visión del trabajo transmite la ayuda de Aurelio?", "Las personas importan además del horario", "El atraso nunca debe explicarse", "En la noche nadie se saluda", "La historia valora el cuidado entre compañeros de turno."),
        ("abc", "{F} ¿Qué efecto produce el detalle del «termo abollado»?", "Sugiere un objeto muy usado que acompaña sus largos turnos", "Prueba que el termo no sirve", "Anuncia que habrá un accidente", "El detalle permite imaginar la vida diaria del guardia."),
    ],
    ctx=("abc", "{F} Para una cartelera quieres describir a Aurelio con un rasgo físico y uno psicológico. ¿Cuál lo hace?", "Flaco y protector", "Flaco y de bigote", "Protector y atento", "Combina apariencia con forma de ser, como se pide."),
    sc=[("abc", "En Lenguaje: ¿qué es la voz propia de un personaje?", "Su manera particular de hablar", "El volumen con que se lee", "El nombre del autor", "Cada personaje se expresa con palabras que lo definen."),
        ("abc", "¿Cuál de estas palabras nombra a alguien: «guardia», «canoso» o «despacio»?", "guardia", "canoso", "despacio", "Guardia es sustantivo porque nombra a una persona."),
        ("abc", "En Lenguaje: ¿cómo se reconoce a un narrador personaje?", "Participa en los hechos y suele decir «yo»", "Nunca aparece en la historia", "Habla solo en versos", "Cuenta lo que le tocó vivir desde dentro.")],
    op=("{F} Completa la ficha de Pilar o de Ramiro: función, rasgos físicos (si el texto no los da, escríbelo), perfil psicológico y voz propia.",
        "Ramiro: opositor al inicio; el texto no da rasgos físicos; estricto, pero capaz de corregirse; casi no habla: actúa mirando el reloj y anotando.",
        ["completa las cuatro miradas", "no inventa rasgos físicos", "apoya el perfil en acciones"], ["ficha de cuatro líneas"],
        ["inventar la apariencia", "poner opiniones sin apoyo"], "Pregunta: «¿Eso lo dice el texto o lo imaginaste?»."),
    reinforce="Describe una herramienta de trabajo con un sustantivo y dos adjetivos.",
    extend="Escribe lo que Ramiro podría haber pensado al borrar la anotación, con su propia voz.")

F3 = ("Cuento (inventado), «La olla común»: Cuando cerró la fábrica, Herminia sacó su olla grande a la vereda. Ella nunca dijo que tenía miedo. "
      "Pelaba papas rápidamente y se secaba los ojos con el delantal. «Es la cebolla», repetía, aunque ese día no había cebolla. "
      "A la hora de almuerzo llegaron doce vecinos. Herminia les sirvió primero y comió al final, de pie.")
build(O, 3, F3,
    use="Hoy veo paso a paso cómo se pasa de lo que el texto dice a lo que se puede inferir de un personaje.",
    prior=["Uso las cuatro miradas sobre un personaje.", "Reconozco sustantivos y adjetivos.", "Sé apoyar un rasgo con una acción."],
    explain=[
        "Un texto entrega información explícita, que se lee tal cual, e información implícita, que hay que inferir. Inferir es sacar una conclusión usando pistas del texto y lo que ya sabes de la vida.",
        "Los pasos son: primero, marco lo que el personaje hace y dice. Segundo, busco algo que no calce o que se repita. Tercero, pregunto por qué. Cuarto, escribo el rasgo y la pista que lo sostiene. Si no hay pista, no escribo el rasgo.",
        "El adverbio agrega cómo, cuándo o dónde ocurre algo: rápidamente, ayer, allí. El pronombre reemplaza o señala a un nombre: ella, les, nosotros. Ambos ayudan a seguir quién hace qué y de qué manera.",
    ],
    vocab=[("explícito", "dicho claramente en el texto"), ("inferir", "concluir a partir de pistas"), ("adverbio", "palabra que indica cómo, cuándo o dónde"), ("pronombre", "palabra que reemplaza o señala a un nombre")],
    worked=[
        ("Inferir una emoción", "«Leo revisó el celular cada dos minutos y no escuchó la pregunta».", ["Hechos: mira el celular, no escucha.", "Pista que se repite: cada dos minutos."], "Se infiere que espera algo con inquietud"),
        ("Adverbio y pronombre", "«Nosotros llegamos temprano».", ["«Nosotros» está en lugar de nombres.", "«Temprano» dice cuándo llegamos."], "Pronombre: nosotros; adverbio: temprano"),
    ],
    mistakes=[("Creer que si no se dice «tiene miedo», no lo tiene.", "Muchos sentimientos se muestran con acciones.", "Busca pistas en gestos y contradicciones."),
              ("Inferir sin pistas.", "La conclusión queda como invento.", "Escribe junto a cada inferencia la frase que la apoya.")],
    T=[
        ("abc", "{F} ¿Qué información es explícita?", "Llegaron doce vecinos a almorzar", "Herminia está asustada", "Herminia es generosa", "El número de vecinos se lee directamente en el texto."),
        ("{F} ¿Cuántos vecinos llegaron? Escribe el número.", "12", "El cuento dice que llegaron doce vecinos."),
        ("abc", "{F} ¿Qué sacó Herminia a la vereda?", "Su olla grande", "Una mesa de la fábrica", "Un saco de cebollas", "La primera oración lo dice claramente."),
        ("abc", "{F} ¿Qué se infiere de «Es la cebolla» si no había cebolla?", "Oculta que está llorando por preocupación", "Se equivocó de receta", "Quiere comprar cebolla", "La contradicción es la pista de que disimula su pena."),
        ("abc", "{F} ¿Qué acción muestra que Herminia es generosa?", "Sirve primero a los demás y come al final", "Pela papas rápido", "Se seca con el delantal", "Pone la necesidad de los vecinos antes que la suya."),
        ("ab", "{F} «Ella nunca dijo que tenía miedo» significa que:", "No lo expresó con palabras, aunque puede notarse en sus gestos", "Es seguro que no sentía ningún miedo", "Callar un sentimiento no equivale a no tenerlo."),
        ("abc", "{F} En «Pelaba papas rápidamente», ¿cuál es el adverbio?", "rápidamente", "pelaba", "papas", "Indica de qué manera pelaba las papas."),
        ("abc", "{F} En «Herminia les sirvió primero», ¿a quiénes reemplaza «les»?", "A los vecinos", "A las papas", "A Herminia", "El pronombre señala a quienes recibieron la comida."),
        ("abc", "«Don Tito trabaja allí». ¿Qué indica «allí»?", "Lugar", "Tiempo", "Manera", "Es un adverbio que responde dónde trabaja."),
        ("abc", "{F} ¿Qué visión de mundo representa Herminia?", "En una crisis, la comunidad se sostiene compartiendo", "Cada uno debe arreglárselas solo", "El trabajo perdido no afecta a nadie", "Su olla en la vereda reúne y alimenta a otros."),
        ("ab", "{F} Un lector escribe: «Herminia es rica, porque da comida». ¿La inferencia se sostiene?", "No: el cierre de la fábrica y sus lágrimas apuntan a lo contrario", "Sí: quien comparte siempre tiene de sobra", "Una inferencia debe ser coherente con todas las pistas."),
        ("abc", "{F} ¿Qué efecto produce el detalle «comió al final, de pie»?", "Muestra su entrega y que no se permite descansar", "Indica que no le gustó la comida", "Anuncia que se irá del barrio", "El gesto resume cómo pone a los otros primero."),
        ("abc", "¿Qué orden conviene al analizar un personaje por pistas?", "Marcar acciones, buscar pistas, preguntar por qué y escribir el rasgo", "Escribir el rasgo y después inventar la pista", "Contar las palabras y poner un título", "El rasgo se escribe al final, apoyado en las pistas."),
    ],
    ctx=("abc", "Un compañero de turno dice «todo bien», pero lleva rato mirando el suelo. Usando la idea de inferir, ¿qué harías primero?", "Considerar que quizá algo le pasa y preguntar con respeto, sin asegurarlo", "Afirmar delante de todos que está triste", "Concluir que no pasa nada porque lo dijo", "Una pista permite sospechar, pero no afirmar con certeza."),
    sc=[("abc", "En Lenguaje: ¿qué es inferir?", "Concluir a partir de pistas del texto", "Copiar una frase del texto", "Inventar un final", "La conclusión se apoya en pistas y conocimiento previo."),
        ("abc", "En Lenguaje: ¿qué palabra es un adverbio de tiempo?", "ayer", "olla", "grande", "Ayer indica cuándo ocurre una acción."),
        ("abc", "En Lenguaje: ¿qué hace un pronombre?", "Reemplaza o señala a un nombre", "Describe cómo ocurre una acción", "Une dos palabras iguales", "Palabras como ella o les remiten a un nombre.")],
    op=("{F} Escribe un párrafo con dos rasgos inferidos de Herminia. Usa la forma: «Es ___ porque ___».",
        "Herminia es reservada porque nunca dice que tiene miedo y culpa a una cebolla que no existe. Es generosa porque sirve primero a los vecinos.",
        ["los rasgos son inferidos", "cada uno tiene su pista"], ["dos oraciones con porque"], ["copiar solo datos explícitos", "omitir la pista"], "Pregunta: «¿Qué pista te hizo pensarlo?»."),
    reinforce="Subraya en el cuento tres cosas explícitas y una que debas inferir.",
    extend="Escribe una escena corta donde un personaje muestre alegría sin decir que está alegre.")

F4 = ("Escena (inventada), «La reja»: MARCELA (presidenta de la junta, firme): La reja del pasaje se cierra a las diez. / "
      "OCTAVIO (repartidor, cansado): Yo llego a las once desde el trabajo y no tengo llave. / MARCELA: Entonces pida una. / "
      "OCTAVIO: La pedí, pero cuesta y este mes no puedo. / DOÑA LUZ (vecina, tranquila): ¿Y si la junta presta una hasta fin de mes? / "
      "MARCELA (después de pensar): Con registro de quién la tiene, me parece.")
build(O, 4, F4,
    use="Hoy practico el diálogo para conversar sobre personajes: tomar turnos, reformular y buscar acuerdos.",
    prior=["Infiero rasgos con pistas.", "He participado en reuniones o conversaciones de grupo.", "Sé que las obras dramáticas muestran personajes hablando."],
    explain=[
        "En una obra dramática no suele haber un narrador que explique todo: conocemos a los personajes por sus palabras y por las acotaciones, que son las indicaciones entre paréntesis sobre cómo actúan o hablan.",
        "Dialogar constructivamente tiene tres movimientos. Respetar el turno: escuchar sin interrumpir. Reformular: decir con tus palabras lo que entendiste, para comprobarlo: «O sea, tú piensas que...». Buscar acuerdo: proponer algo que recoja lo importante para cada parte.",
        "Las preposiciones unen y relacionan: a, de, con, desde, hasta, para, por, sin. Las conjunciones unen ideas: y suma; pero opone; porque explica; aunque admite una dificultad. Con ellas puedes opinar con precisión.",
    ],
    vocab=[("acotación", "indicación sobre gestos o tono en una obra dramática"), ("reformular", "repetir con tus palabras lo que otro dijo"), ("preposición", "palabra que relaciona: de, con, para, sin"), ("conjunción", "palabra que une ideas: y, pero, porque, aunque")],
    worked=[
        ("Reformular", "Persona A: «No quiero el turno del sábado, tengo que cuidar a mi mamá».", ["Recojo la idea sin juzgar.", "La digo con otras palabras y pregunto."], "«O sea, el sábado te toca cuidarla, ¿es así?»"),
        ("Unir con conjunción", "Ideas: «el horario nuevo ayuda» y «a algunos les complica».", ["Quiero admitir las dos.", "Elijo «aunque» o «pero»."], "«El horario nuevo ayuda, aunque a algunos les complica»"),
    ],
    mistakes=[("Reformular cambiando lo que el otro dijo.", "Se le atribuye algo que no pensó.", "Pregunta al final: «¿Es así?»."),
              ("Usar «pero» para unir ideas que no se oponen.", "Confunde a quien escucha.", "Usa «y» para sumar y «pero» para contrastar.")],
    T=[
        ("abc", "{F} ¿Quién propone una solución intermedia?", "Doña Luz", "Marcela", "Octavio", "Ella sugiere prestar una llave hasta fin de mes."),
        ("abc", "{F} ¿Qué información da la acotación de Octavio?", "Que está cansado y trabaja repartiendo", "Que vive fuera del pasaje", "Que preside la junta", "El paréntesis indica su oficio y su estado."),
        ("abc", "{F} ¿Cuál es el conflicto?", "La hora de cierre deja a Octavio sin poder entrar", "Doña Luz quiere quitar la reja", "Marcela perdió la llave", "La norma choca con el horario de trabajo de Octavio."),
        ("abc", "{F} ¿Cómo cambia Marcela?", "Pasa de exigir a aceptar con una condición", "Pasa de aceptar a prohibir", "No modifica nada de lo dicho", "Al final acepta prestar la llave si hay registro."),
        ("abc", "{F} ¿Cuál reformula bien a Octavio?", "«Usted no puede pagar la llave este mes y llega después del cierre»", "«Usted no quiere la llave»", "«Usted pide que quiten la reja»", "Recoge sus dos razones sin agregar otras."),
        ("ab", "{F} ¿Qué respeta mejor el turno de habla?", "Esperar que Octavio termine y luego responder a su razón", "Cortarlo apenas se anticipa lo que dirá", "Escuchar completo permite responder a lo que realmente dijo."),
        ("abc", "«Octavio llega tarde ___ trabaja lejos». ¿Qué conjunción explica la causa?", "porque", "pero", "aunque", "Porque introduce la razón de que llegue tarde."),
        ("abc", "«La junta presta la llave ___ un registro». ¿Qué preposición indica que va acompañada de él?", "con", "sin", "contra", "Con indica que el préstamo va acompañado del registro."),
        ("abc", "«La reja da seguridad, ___ complica a quienes llegan tarde». Elige la conjunción que contrasta.", "pero", "porque", "o", "Pero opone una ventaja con un problema."),
        ("abc", "{F} ¿Por qué el acuerdo final es constructivo?", "Cuida la seguridad y también el problema de Octavio", "Da la razón completa a una sola persona", "Evita hablar del problema", "Recoge lo que importa a ambas partes."),
        ("ab", "{F} Alguien dice: «Marcela es una mala persona». ¿Qué aporte mejora la conversación?", "«Al principio es rígida, pero acepta una salida cuando la escucha»", "«Sí, y no hay nada más que decir»", "Matiza el juicio con cambios que muestra la escena."),
        ("abc", "{F} ¿Qué rasgo de Doña Luz se infiere de su intervención?", "Mediadora", "Indiferente", "Desafiante", "Propone una salida que acerca a las dos partes."),
        ("abc", "{F} Si Marcela hubiera dicho «No es mi problema», ¿qué pasaría con el diálogo?", "Sería más difícil llegar a un acuerdo", "Quedaría resuelto el conflicto", "Dejaría de ser una obra dramática", "Cerrar la escucha impide buscar una salida común."),
    ],
    ctx=("abc", "En un lugar de trabajo dos personas discuten por el uso del casino. Quieres ayudar. ¿Cómo empiezas?", "Pides que hablen por turnos y repites cada postura para confirmarla", "Eliges de inmediato quién tiene razón", "Propones que nadie use el casino", "Turnos y reformulación permiten entender antes de acordar."),
    sc=[("abc", "En Lenguaje: ¿qué es una acotación?", "Indicación sobre gestos, tono o situación", "El verso final de un poema", "La opinión del lector", "Orienta cómo representar o imaginar la escena."),
        ("abc", "En Lenguaje: ¿qué es reformular?", "Decir con tus palabras lo que el otro planteó", "Cambiar de tema", "Repetir tu opinión más fuerte", "Sirve para comprobar que entendiste bien."),
        ("abc", "En Lenguaje: ¿cuál de estas palabras es una conjunción?", "aunque", "desde", "firme", "Aunque une ideas y admite una dificultad.")],
    op=("{F} Escribe tres turnos más: Octavio responde, Marcela reformula y los dos cierran el acuerdo. Usa «pero», «porque» y una preposición.",
        "OCTAVIO: Acepto, porque así puedo entrar. / MARCELA: O sea, usted firma el registro y la devuelve a fin de mes. / OCTAVIO: Sí, pero avíseme dónde se anota.",
        ["respeta los turnos", "incluye una reformulación", "usa los conectores pedidos"], ["tres turnos escritos"], ["no reformular", "romper el acuerdo sin razón"], "Pregunta: «¿Qué entendió Marcela de Octavio?»."),
    reinforce="En una conversación de la semana, repite con tus palabras una idea antes de opinar.",
    extend="Agrega acotaciones que cambien el tono de la escena y explica el efecto.")

F5 = ("Ficha (inventada): el cuento «El último pan» fue escrito por Elena Soto, autora inventada y panadera jubilada, en un año en que muchos talleres de su barrio cerraron. "
      "Lo leyó por primera vez en la sede vecinal. "
      "Fragmento: «Mi abuelo amasaba de noche. Yo amaso todavía. Mañana entregaré la llave del local y no amasaré más para vender. Pero esta noche haré pan para toda la cuadra».")
build(O, 5, F5,
    use="Hoy aplico el análisis a un cuento ligado a una comunidad, mirando cuándo se escribió, para quién y cómo se recibe.",
    prior=["Caracterizo personajes con apoyo.", "Converso por turnos y reformulo.", "Sé ubicar hechos en pasado, presente y futuro."],
    explain=[
        "El contexto de producción son las circunstancias en que se escribió una obra: quién la escribió, cuándo, dónde y qué pasaba. El contexto de recepción son las circunstancias de quien la lee o escucha. Un mismo cuento puede sonar distinto a una persona que perdió un trabajo.",
        "El contexto ayuda a entender, pero no reemplaza al texto: lo que afirmes sobre el personaje debe verse en lo que se cuenta. Tampoco supongas que todo lo narrado le pasó a quien escribe.",
        "El verbo cambia según quién actúa y cuándo. Amasaba cuenta algo habitual en el pasado; amaso ocurre en el presente; amasaré anuncia el futuro. Estas formas permiten ver cómo el personaje une su historia, su hoy y lo que viene.",
    ],
    vocab=[("contexto de producción", "circunstancias en que se creó la obra"), ("contexto de recepción", "circunstancias de quien la lee o escucha"), ("conjugación", "forma que toma el verbo según persona y tiempo"), ("identidad", "lo que hace que alguien sea quien es")],
    worked=[
        ("Separar contextos", "Un poema se escribió tras una inundación; hoy lo lee un grupo de jóvenes de otra ciudad.", ["Producción: lo que pasaba al escribirlo.", "Recepción: quiénes lo leen ahora."], "Producción: tras la inundación; recepción: el grupo actual"),
        ("Conjugar", "Verbo «cocinar», persona «yo».", ["Pasado habitual: cocinaba.", "Presente: cocino.", "Futuro: cocinaré."], "cocinaba, cocino, cocinaré"),
    ],
    mistakes=[("Creer que contexto es el resumen del cuento.", "El resumen cuenta los hechos narrados; el contexto está fuera de ellos.", "Pregunta quién, cuándo y para quién."),
              ("Confundir «amasaba» con «amasaré».", "Una es pasado y la otra futuro.", "Agrega «antes» o «mañana» para comprobar.")],
    T=[
        ("abc", "{F} ¿Qué dato pertenece al contexto de producción?", "Muchos talleres del barrio habían cerrado", "El abuelo amasaba de noche", "Habrá pan para la cuadra", "Describe lo que pasaba cuando se escribió el cuento."),
        ("abc", "{F} ¿Dónde se leyó por primera vez?", "En la sede vecinal", "En la panadería", "En una escuela", "La ficha indica que fue en la sede vecinal."),
        ("abc", "{F} ¿Quién escribió el cuento según la ficha?", "Elena Soto, panadera jubilada", "El abuelo del narrador", "La junta de vecinos", "La ficha la presenta como autora inventada."),
        ("abc", "{F} ¿Qué forma verbal habla del pasado?", "amasaba", "amaso", "haré", "Amasaba cuenta una costumbre anterior del abuelo."),
        ("abc", "{F} ¿Qué forma verbal anuncia el futuro?", "entregaré", "amaso", "amasaba", "Entregaré se refiere a lo que pasará mañana."),
        ("Completa con el futuro de «vender» para «yo»: «Mañana ___ el último saco».", "venderé", "La persona yo en futuro termina en -ré."),
        ("abc", "{F} ¿Qué hecho define la identidad de quien narra?", "Continuar el oficio de su abuelo", "Vivir lejos del barrio", "No haber trabajado nunca", "Dice que su abuelo amasaba y que sigue amasando."),
        ("abc", "{F} ¿Qué sentimiento se infiere?", "Pena por cerrar y deseo de despedirse compartiendo", "Alegría por dejar un trabajo odiado", "Enojo con la cuadra", "Entrega la llave, pero hace pan para sus vecinos."),
        ("abc", "{F} ¿Cuál es el conflicto?", "Debe dejar un oficio que es parte de su historia", "No sabe preparar masa", "Los vecinos rechazan el pan", "El cierre del local choca con su vida en el oficio."),
        ("ab", "{F} Una persona que cerró su taller escucha el cuento. ¿Qué es probable en la recepción?", "Que lo relacione con su experiencia y le dé un sentido personal", "Que entienda exactamente lo mismo que cualquier otro lector", "La experiencia de quien escucha influye en la lectura."),
        ("ab", "{F} Alguien afirma: «Todo el cuento le pasó a la autora». ¿Se puede asegurar?", "No: el narrador es una voz del relato, aunque haya parecidos", "Sí: una autora solo puede contar su vida", "El parecido entre autora y narrador no prueba que sea biografía."),
        ("abc", "{F} ¿Qué efecto tiene la palabra «Pero» al comenzar la última oración?", "Contrapone el final del negocio con un gesto generoso", "Anuncia que no habrá pan", "Une dos ideas iguales", "Pero marca un giro entre la pérdida y el regalo."),
        ("abc", "{F} ¿Qué visión de mundo expresa el cuento?", "Un oficio también es un lazo con la comunidad", "El trabajo solo vale por el dinero", "El pasado no tiene importancia", "La despedida se hace compartiendo con toda la cuadra."),
    ],
    ctx=("abc", "Una junta de vecinos quiere leer cuentos sobre oficios del barrio. ¿Qué dato conviene entregar como contexto de producción?", "Quién escribió el relato, cuándo y qué ocurría entonces", "El número de páginas", "El color de la portada", "Esos datos ayudan a entender desde dónde se escribió."),
    sc=[("abc", "En Lenguaje: ¿qué es el contexto de recepción?", "Las circunstancias de quien lee o escucha", "El lugar donde ocurre el cuento", "El título de la obra", "Se refiere al lector y su momento."),
        ("abc", "En Lenguaje: ¿cuál de estas formas verbales está en presente?", "amaso", "amasaré", "amasaba", "Amaso indica lo que ocurre ahora."),
        ("abc", "En Lenguaje: ¿qué afirmaciones sobre un personaje son válidas?", "Las que se sostienen en el texto", "Las que solo vienen del contexto", "Cualquiera que suene bien", "El contexto ayuda, pero el texto es la evidencia.")],
    op=("{F} Escribe cómo es quien narra y cómo recibiría este cuento una persona inventada de tu comunidad. Usa un verbo en pasado, uno en presente y uno en futuro.",
        "Quien narra ama su oficio: su abuelo amasaba de noche. Un vendedor inventado lo escucha y piensa en su puesto. Mañana quizá comentará el cuento.",
        ["caracteriza con apoyo", "usa los tres tiempos", "distingue narrador de autora"], ["párrafo de tres oraciones o más"], ["resumir sin caracterizar", "usar un solo tiempo"], "Pregunta: «¿Qué parte del texto muestra eso?»."),
    reinforce="Conjuga «trabajar» con «yo» en pasado, presente y futuro.",
    extend="Piensa en un oficio de tu zona y crea un personaje inventado que lo ejerza.")

F6 = ("Cuento (inventado), «La carta»: Ernesto, maestro albañil de manos partidas, nunca aprendió a escribir bien. Su hija vive lejos. "
      "Durante años le mandó recados con otras personas. Este invierno se sentó junto a la estufa y escribió solo, lentamente, cinco líneas torcidas. "
      "«Que se note que son mías», le dijo a su vecina Olga cuando ella quiso corregirlas.")
build(O, 6, F6,
    use="Hoy reviso lo logrado: caracterizo un personaje completo y decido qué quiero repasar.",
    prior=["Uso las cuatro miradas.", "Infiero con pistas y converso con respeto.", "Reconozco clases de palabras."],
    explain=[
        "Un buen perfil de personaje se escribe en orden: quién es y qué función cumple; sus rasgos físicos si el texto los da; su carácter, con pistas; su manera de hablar; y la relación con el conflicto.",
        "Antes de entregarlo, revisa tres cosas. Primero, que cada rasgo tenga apoyo. Segundo, que no hayas contado todo el cuento en vez de analizar. Tercero, que las palabras concuerden: manos partidas, líneas torcidas, ella quiso, ellos quisieron.",
        "Para decidir los pasos siguientes, mira qué te resultó fácil y qué no. Quizá necesites practicar la inferencia, reconocer clases de palabras o dialogar sin interrumpir. Saber qué repasar es una parte del aprendizaje.",
    ],
    vocab=[("perfil de personaje", "texto que reúne sus características con apoyo"), ("evidencia", "parte del texto que sostiene una idea"), ("concordancia", "acuerdo en género y número, o entre sujeto y verbo"), ("revisar", "volver a mirar un texto para mejorarlo")],
    worked=[
        ("De apuntes a perfil", "Apuntes: Marta, cajera; se queda a ayudar a un cliente que no entiende la boleta.", ["Dato: se queda a ayudar.", "Rasgo inferido: servicial.", "Uno el rasgo y la pista en una oración."], "«Marta es servicial: se queda a explicar la boleta»"),
        ("Revisar concordancia", "«Las pared pintada quedó bonita».", ["Plural: las paredes pintadas.", "El verbo y el adjetivo también en plural."], "«Las paredes pintadas quedaron bonitas»"),
    ],
    mistakes=[("Entregar un resumen en lugar de un perfil.", "El resumen dice qué pasa, no cómo es el personaje.", "Empieza cada idea con un rasgo."),
              ("Juzgar al personaje por no escribir bien.", "Confunde escolaridad con capacidad o carácter.", "Mira su esfuerzo y sus decisiones en el texto.")],
    T=[
        ("abc", "{F} ¿Quién es el personaje principal?", "Ernesto", "La hija", "Olga", "El conflicto de escribir la carta es suyo."),
        ("abc", "{F} ¿Cuál es un rasgo físico explícito?", "Manos partidas", "Orgulloso", "Perseverante", "Las manos partidas describen su apariencia."),
        ("{F} ¿Cuántas líneas escribió Ernesto? Escribe el número.", "5", "El cuento menciona cinco líneas torcidas."),
        ("abc", "{F} ¿Qué rasgo se infiere de escribir solo, lentamente?", "Perseverante", "Descuidado", "Burlón", "Se esfuerza aunque la tarea le cuesta."),
        ("abc", "{F} ¿Qué revela «Que se note que son mías»?", "Que quiere que la carta muestre su propio esfuerzo", "Que no le interesa su hija", "Que Olga escribió la carta", "Prefiere su letra imperfecta porque es personal."),
        ("abc", "{F} ¿Qué función cumple Olga?", "Ayudante que ofrece apoyo", "Narradora personaje", "Protagonista", "Quiere corregir, sin ser el centro del conflicto."),
        ("abc", "{F} ¿Qué narrador tiene el cuento?", "Externo", "Ernesto", "La hija", "La voz habla de Ernesto en tercera persona."),
        ("abc", "{F} En «escribió solo, lentamente», ¿cuál es el adverbio terminado en -mente?", "lentamente", "escribió", "solo", "Lentamente indica la manera de escribir."),
        ("En Lenguaje, escribe en plural: «la línea torcida».", "las líneas torcidas", "Artículo, nombre y adjetivo cambian juntos al plural."),
        ("abc", "{F} ¿Cuál es el mejor comienzo para un perfil?", "«Ernesto es un albañil perseverante que quiere hablarle a su hija por sí mismo»", "«El cuento tiene varias oraciones»", "«Un invierno Ernesto se sentó junto a la estufa»", "Presenta al personaje, un rasgo y su propósito."),
        ("ab", "{F} Un perfil dice que Ernesto es «ignorante». ¿Conviene mantenerlo?", "No: el texto muestra a alguien con un oficio, que se esfuerza por escribir", "Sí: escribir con dificultad define toda su persona", "El juicio no se sostiene en lo que cuenta el relato."),
        ("abc", "{F} ¿Qué visión de mundo transmite el final?", "Lo propio y sincero vale más que la forma perfecta", "Solo deben escribir quienes lo hacen sin errores", "Las cartas ya no sirven", "Ernesto elige que su carta sea reconociblemente suya."),
        ("abc", "{F} En un grupo, alguien opina que Olga no debió ofrecer corregir. ¿Qué respuesta dialoga mejor?", "«Entiendo que te pareció invasivo; yo creo que quería ayudar, y él pudo decidir»", "«No sabes leer este cuento»", "«Cambiemos de tema»", "Reconoce la otra postura y aporta la propia con razón."),
    ],
    ctx=("abc", "Una persona te muestra un mensaje que escribió con esfuerzo y pide opinión. ¿Qué respuesta respeta que el texto es suyo?", "Valoras lo que quiso decir y preguntas si desea ayuda con la escritura", "Lo corriges todo sin preguntar", "Te ríes de los errores", "Respeta su autoría y deja que decida sobre la ayuda."),
    sc=[("abc", "En Lenguaje: ¿qué sostiene un rasgo en un perfil?", "La evidencia del texto", "La longitud del perfil", "El gusto de quien lee", "Sin evidencia el rasgo es una suposición."),
        ("abc", "En Lenguaje: ¿qué oración tiene buena concordancia?", "Ellas escribieron cartas largas", "Ellas escribió cartas larga", "Ella escribieron carta largas", "Sujeto, verbo y adjetivo concuerdan en número."),
        ("abc", "En Lenguaje: ¿qué diferencia un perfil de un resumen?", "El perfil explica cómo es el personaje; el resumen, qué ocurre", "El perfil siempre es un poema", "No hay ninguna diferencia", "Cada texto responde a una pregunta distinta.")],
    op=("{F} Escribe el perfil de Ernesto (función, rasgos, carácter, voz) y anota qué quieres repasar.",
        "Ernesto es el protagonista, un albañil de manos partidas. Es perseverante porque escribe solo y lentamente. Habla con sencillez y firmeza: «Que se note que son mías». Quiero repasar la inferencia.",
        ["cubre función, rasgos y voz", "apoya cada rasgo", "indica algo que repasar"], ["párrafo de cinco oraciones aproximadamente"], ["resumir el cuento", "usar juicios sin evidencia"], "Pregunta: «¿Qué rasgo puedes apoyar mejor y cuál te falta?»."),
    reinforce="Elige un cuento de las clases anteriores y repite las cuatro miradas con un personaje.",
    extend="Compara en un párrafo a Ernesto con Herminia, de «La olla común».")

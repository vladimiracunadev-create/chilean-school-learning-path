"""Cuaderno del estudiante, 7.º básico, Lengua Indígena. OF A: relatos tradicionales y sus actualizaciones.

Los relatos, comunidades y personas son inventados. Las voces originarias se citan con `cita()`.
"""
from __future__ import annotations

import itertools

from li_common import L, M, T, W, cita, ex

OA = "LI07 OF A"
MAT = "Lápiz y hojas. Las fichas y los relatos (inventados) están escritos en este cuaderno."


_LETRAS = itertools.cycle("BCACABBACCBA")


def mc(q, ok, x, y, why):
    letra = next(_LETRAS)
    opciones = [x, y]
    opciones.insert("ABC".index(letra), ok)
    texto = " ".join(f"{k}) {o}" if o.endswith("?") else f"{k}) {o.rstrip('.')}." for k, o in zip("ABC", opciones))
    return ex(f"{q} {texto}", letra, why)


FP = ("Ficha (inventada). Relato «El puente de tablas». Narra: Marta Soto, vecina de Villa Los Aromos (inventada). "
      "Registró: un curso de 7.º, con grabadora. Permiso: usar dentro de la escuela. Límite: no publicar la grabación.")
RP = ("Relato (inventado): «Cuando el río subió, el puente de tablas quedó suelto. Los vecinos se turnaron para cruzar cuerdas de una orilla a otra. "
      "Mi tía dice que fueron tres días; mi padre dice que fue una semana. Desde entonces, cada marzo alguien revisa las tablas.»")
RH = ("Versión antigua (inventada), contada en una cocina por Raúl Pino: «El huerto de la escuela se secó porque nadie sabía a quién le tocaba regar. "
      "Entonces hicimos una lista y desde ahí no faltó el agua.»")
RN = ("Actualización (inventada), un audio de la radio escolar hecho por Inés Pino, nieta de Raúl, con su permiso: «El huerto se secó porque nadie miraba el grupo de mensajes. "
      "Ahora un aviso en el teléfono dice a quién le toca regar.»")

L(
    OA, 1, materials=MAT,
    use="Aprenderé a situar un relato antes de opinar sobre él: quién lo narra, dónde, quién lo registró y qué permiso tiene. Sirve para no atribuir a todo un pueblo lo que contó una persona.",
    prior=["Sé que un relato es una narración de hechos con personajes.", "Sé que una fuente es la persona o el texto del que viene un dato."],
    explain=[
        "Un relato de tradición oral se transmite hablando y escuchando. Cada vez que alguien lo cuenta, lo hace en un lugar, ante ciertas personas y con una intención. Por eso, antes de apreciarlo, hay que preguntar quién narra, desde qué territorio y en qué ocasión.",
        "Situar no es un trámite. Sin esos datos se puede creer que un relato pertenece a todos los pueblos indígenas, cuando cada pueblo y cada comunidad tiene los suyos, con variantes propias. La palabra «indígena» no basta como fuente.",
        "Además del narrador están quien registra, el permiso y el límite. El permiso dice qué se autorizó; el límite, qué no se puede hacer. En este cuaderno no se aprenden relatos reales de ningún pueblo: practicas la forma de situarlos con ejemplos inventados. Como dato citado, " + cita(7, "quechua", "Willanakuna") + ".",
    ],
    vocab=[("narrador", "persona que cuenta el relato"), ("registro", "forma en que se guardó lo contado: audio, apunte, video"), ("permiso", "lo que la persona autoriza hacer con su relato"), ("límite", "lo que no se debe hacer o difundir")],
    worked=[
        W("Completar los datos de situación", FP + " ¿Quién narra y quién registra?", ["Narra quien cuenta la historia: Marta Soto.", "Registra quien la guardó: el curso de 7.º."], "Narra Marta Soto y registra el curso; son papeles distintos."),
        W("Decidir un uso", FP + " ¿Se puede subir el audio a una red social?", ["El permiso habla de usar dentro de la escuela.", "El límite dice no publicar la grabación."], "No. Subirlo rompe el límite acordado."),
    ],
    mistakes=[
        M("Escribir como fuente «un relato indígena».", "Se cree que la palabra indígena identifica el origen.", "Anota persona, comunidad, fecha y permiso."),
        M("Confundir al que graba con el autor del relato.", "El nombre de quien registra aparece en el archivo.", "Separa en la ficha narrador y registro."),
    ],
    R=[
        ex(FP + " ¿De qué comunidad inventada es la narradora?", "Villa Los Aromos", "La ficha lo dice junto a su nombre."),
        ex(FP + " ¿Con qué herramienta se registró?", "Con grabadora", "Figura en la línea de registro."),
        ex(FP + " Escribe el límite indicado.", "No publicar la grabación", "Es la última condición de la ficha."),
    ],
    C=[
        mc("¿Qué dato sirve para situar un relato?", "Quién lo narra y en qué lugar", "Cuántas palabras tiene", "Si le gustó al curso", "Situar es saber de quién y de dónde viene."),
        mc("Una ficha tiene narrador y lugar, pero no permiso. ¿Qué corresponde?", "Preguntar por el permiso antes de difundir", "Suponer que está permitido", "Cambiar el nombre del narrador y publicarlo", "Sin permiso explícito no se puede asumir autorización."),
        mc("¿Por qué no basta decir «así cuentan los pueblos originarios»?", "Porque cada pueblo y comunidad tiene relatos y variantes propias", "Porque los pueblos originarios no narran", "Porque los relatos orales pierden todo valor cuando se les pone un lugar", "Esa frase generaliza y borra la fuente concreta."),
    ],
    A=[
        mc("Dato (inventado): «Lo contó Luis Vera en la feria de Barrio Norte; lo anotó Ana Ruiz; Ana pidió copia del apunte a su profesor». ¿Qué línea de la ficha es correcta?", "Narra Luis Vera; registra Ana Ruiz", "Narra Ana Ruiz; registra Luis Vera", "Narra Luis Vera; registra el profesor", "Narrador es quien cuenta; el profesor solo entrega una copia."),
        ex("Ficha (inventada): «Permiso: leer en clase. Límite: sin nombres de niños». Planes: 1) leer en clase sin nombres; 2) leer en clase con nombres; 3) leer en la radio del barrio sin nombres. Escribe el número del único plan autorizado.", "1", "El plan 2 rompe el límite y el 3 excede el permiso."),
        mc("Datos (inventados): narra Marta Soto, de Villa Los Aromos; transcribe Ema Díaz; el puente se soltó. ¿Qué cita está bien atribuida?", "Según Marta Soto, de Villa Los Aromos, el puente se soltó", "Según Ema Díaz, autora del relato, el puente se soltó en la villa", "Según un relato muy antiguo de la zona, el puente se soltó", "Solo una nombra a quien narra y su lugar sin cambiar los papeles."),
    ],
    Z=[
        mc("Dos fichas (inventadas) del mismo suceso: en una narra Marta en Los Aromos; en otra, Pedro en El Molino, y cambian los detalles. ¿Cómo se registran?", "Como dos versiones, cada una con su fuente", "Como una sola, eligiendo los detalles que coinciden", "Como una sola, firmada por Marta y Pedro juntos", "Fundirlas crearía un relato que ninguno contó."),
        ex("Verdadero o falso: «Si la narradora autorizó leer su relato en la clase, también autorizó leerlo en una feria abierta al público».", "Falso", "Un permiso cubre el uso que se pidió, no otro más amplio."),
    ],
    D=[
        ex("Clasifica cada pregunta como PERMISO, PÚBLICO o ATRIBUCIÓN: 1) «¿Quiere que aparezca su nombre?»; 2) «¿Me autoriza a grabar?»; 3) «¿Quiénes podrán escuchar el audio?».", "1 atribución; 2 permiso; 3 público", "Cada pregunta resguarda un aspecto distinto del registro."),
        mc("Un blog (inventado) titula «leyenda indígena» un texto sin narrador, lugar, fecha ni permiso, escrito con buena ortografía. ¿Qué diagnóstico es completo?", "No se puede verificar su origen y además generaliza a muchos pueblos", "Es confiable porque está bien escrito, aunque le falta la fecha", "Solo falta la fecha, ya que el título aclara de quién es", "La buena redacción no reemplaza la procedencia ni la autorización."),
    ],
    context=[
        mc("Tu curso hará un mural con el relato del puente. " + FP + " ¿Cuál de estas ideas respeta la ficha?", "Escribir un resumen atribuido en el pasillo de la escuela", "Poner en el mural un código para oír la grabación en internet", "Llevar el mural con el resumen a la plaza del pueblo", "El resumen queda dentro de la escuela y no publica la grabación."),
    ],
    selfcheck=[
        mc("Ficha (inventada): «Cuenta Sara Luna; filma Joel Mora». ¿Quién es el registrador?", "Joel Mora", "Sara Luna", "Ambos por igual", "Registra quien guarda lo contado."),
        ex("Verdadero o falso: «El límite de una ficha indica lo que no se debe hacer con el relato».", "Verdadero", "Es la condición que protege lo no autorizado."),
        mc("No quieres contar nada de tu familia. ¿Qué puedes hacer en esta clase?", "Trabajar con los relatos inventados del cuaderno", "Inventar que un relato real es de tu familia", "Quedar fuera de la actividad", "Participar nunca exige exponer datos familiares."),
    ],
    task=T("Arma la ficha de situación de uno de estos casos inventados: (1) «Lo contó Rosa Lillo en la biblioteca de Puerto Claro y autorizó leerlo en clase»; (2) «Lo contó Hugo Mena en una feria y pidió que no se use su apellido». Incluye narrador, lugar, registro (propón uno), permiso y límite, marcando lo que falta preguntar.",
           "Narrador: Hugo (sin apellido). Lugar: una feria. Registro: apuntes. Permiso: falta preguntar. Límite: no usar apellido.",
           ["separa narrador y registro", "no inventa permisos", "respeta el límite"], ["ficha escrita"], ["completar el permiso por suposición"], "Revisar que cada dato venga del enunciado o quede marcado como pendiente."),
    reinforce="Toma la ficha del puente y di en voz alta quién narra, quién registra y qué no se puede hacer.",
    extend="Diseña una ficha en blanco con una casilla para «lo que todavía no sé».",
)

L(
    OA, 2, materials=MAT,
    use="Aprenderé a leer un relato distinguiendo lo que dice, lo que yo infiero y lo que no se puede saber. Sirve para comprender sin rellenar los vacíos con invenciones.",
    prior=["Sé situar un relato con narrador y permiso.", "Sé encontrar información escrita en un texto."],
    explain=[
        "Escuchar o leer con atención es distinguir tres cosas. El dato es lo que el texto dice con sus palabras. La inferencia es lo que se deduce a partir de pistas del texto. Lo desconocido es lo que el relato no permite saber, aunque tengamos curiosidad.",
        "En la oralidad es común que haya dudas dentro del mismo relato: «unos dicen tres días, otros una semana». No es un error que debas corregir: es parte de la memoria de quienes cuentan, y se informa así, mostrando las dos voces.",
        "Leer con límites declarados significa decir hasta dónde llega tu comprensión: qué versión leíste, quién la contó y qué parte no entendiste o no te corresponde explicar. Si un relato real tuviera partes reservadas, no se completan; se consulta a quien tiene autoridad para decidirlo.",
    ],
    vocab=[("dato", "lo que el texto dice expresamente"), ("inferencia", "conclusión apoyada en pistas del texto"), ("vacío", "lo que el texto no dice"), ("variante", "forma distinta de contar lo mismo")],
    worked=[
        W("Separar dato e inferencia", RP + " «Los vecinos colaboraron». ¿Es dato o inferencia?", ["El texto dice que se turnaron para cruzar cuerdas.", "La palabra «colaboraron» no aparece, pero se deduce de los turnos."], "Es una inferencia bien apoyada."),
        W("Informar una duda", RP + " ¿Cuánto duró el problema?", ["La tía dice tres días y el padre, una semana.", "El relato no decide entre ambos."], "No hay un solo dato: se informan las dos versiones."),
    ],
    mistakes=[
        M("Escribir «duró tres días» como hecho.", "Se toma la primera versión que aparece.", "Anota quién dice cada duración."),
        M("Agregar que el puente se rompió por castigo.", "Se completa el relato con una explicación propia.", "Quédate con lo que el texto dice: el río subió."),
    ],
    R=[
        ex(RP + " ¿Qué hizo que el puente quedara suelto?", "La subida del río", "La primera oración lo señala."),
        ex(RP + " ¿Qué usaron los vecinos para cruzar de orilla a orilla?", "Cuerdas", "Se turnaron para cruzar cuerdas."),
        ex(RP + " ¿Cuándo revisan ahora las tablas?", "Cada marzo", "Lo dice la última oración."),
    ],
    C=[
        mc(RP + " ¿Cuál es una inferencia apoyada?", "El suceso dejó una costumbre de cuidar el puente", "El puente quedó suelto porque los vecinos nunca lo habían revisado", "El río nunca volvió a subir", "La revisión anual comienza desde ese suceso."),
        mc(RP + " ¿Qué es imposible saber con este texto?", "El nombre del río", "Que el río subió", "Que se revisan las tablas", "El relato nunca nombra el río."),
        mc(RP + " ¿Cómo se informa la duración?", "La tía habla de tres días y el padre de una semana", "Duró tres días, porque la tía es quien se menciona primero", "El narrador miente sobre la duración", "Se muestran ambas voces sin promediarlas."),
    ],
    A=[
        mc("Relato (inventado): «La campana de la feria sonó antes de la hora; varios puestos aún estaban vacíos y cubiertos con lonas». ¿Qué inferencia está apoyada?", "Algunos feriantes todavía no instalaban sus puestos", "Los feriantes decidieron no volver nunca a la feria", "La campana está descompuesta desde hace años", "Los puestos vacíos y cubiertos son la pista."),
        ex("Relato (inventado): «Don Jaime dice que él plantó el árbol; su vecina dice que ya estaba». Clasifica como SE SABE o NO SE SABE: 1) que hay dos versiones; 2) quién plantó el árbol.", "1 se sabe; 2 no se sabe", "El texto muestra el desacuerdo, pero no lo resuelve."),
        ex("Apunte de escucha (inventado): «a) puente suelto; b) usaron cuerdas; c) creo que fue de noche». Escribe la letra que debe marcarse como no confirmada.", "c", "La palabra «creo» muestra una suposición de quien anotó."),
    ],
    Z=[
        mc(RP + " Un compañero afirma: «Como dos personas no coinciden en la duración, todo es falso». ¿Qué respuesta evalúa mejor?", "No: la discrepancia afecta la duración y no los demás hechos", "Sí: una sola diferencia basta para descartar todo lo contado", "No: la duración correcta es la que dijo la persona mayor", "Una duda puntual no anula el resto ni autoriza a elegir ganador."),
        ex("Verdadero o falso: «Empezar un resumen con “según esta versión” avisa que otras personas pueden contarlo de otro modo».", "Verdadero", "La expresión declara el alcance del resumen."),
    ],
    D=[
        mc(RP + " ¿Qué resumen conserva hechos, duda y consecuencia sin agregar nada?", "El río soltó el puente; se discute cuánto duró y hoy se revisan las tablas cada marzo", "El río soltó el puente durante tres días y desde entonces se revisan las tablas cada marzo", "El río rompió el puente por descuido y se discute cuánto tardó la reparación pagada", "Las otras dos fijan la duración o agregan causas que el relato no dice."),
        ex(RP + " Clasifica como DATO, INFERENCIA o INVENCIÓN: 1) «a los vecinos les importaba poder cruzar»; 2) «el alcalde pagó las cuerdas»; 3) «cada marzo alguien revisa las tablas».", "1 inferencia; 2 invención; 3 dato", "Solo la tercera está escrita; la primera tiene pistas y la segunda ninguna."),
    ],
    context=[
        mc("En la radio escolar preguntan cuánto duró el corte del puente. " + RP + " ¿Qué respondes al aire?", "Una persona habla de tres días y otra de una semana", "Duró unos cinco días, que es el punto medio", "Duró una semana, porque es lo último que se menciona", "Así no se oculta ni se promedia la discrepancia."),
    ],
    selfcheck=[
        mc("Una conclusión que no está escrita, pero se apoya en pistas del texto, es:", "una inferencia", "un dato explícito", "una invención", "Se puede justificar señalando la pista."),
        ex("Verdadero o falso: «Si el relato no dice algo, conviene completarlo con lo más probable y presentarlo como dato».", "Falso", "Rellenar el vacío sería inventar."),
        mc("Dos versiones distintas de un suceso se registran:", "juntas, atribuyendo cada una", "dejando solo la más larga", "mezcladas sin decir quién dijo qué", "Así ninguna voz desaparece."),
    ],
    task=T("Con el relato del puente o con este otro (inventado) «La biblioteca cerró una semana porque el techo goteaba; algunos dicen que se perdieron libros, otros que no», haz una tabla de tres columnas: dato, inferencia, no se sabe. Escribe al menos dos filas en cada una.",
           "Dato: el techo goteaba; cerró una semana. Inferencia: querían proteger los libros; hubo que reparar. No se sabe: cuántos libros; quién reparó.",
           ["no mezcla inferencias con datos", "justifica cada inferencia", "respeta la discrepancia"], ["tabla de tres columnas"], ["presentar una suposición como dato"], "Pedir que señale la frase que apoya cada inferencia."),
    reinforce="Subraya en el relato del puente solo lo que está escrito.",
    extend="Reescribe el relato marcando entre paréntesis quién sostiene cada afirmación.",
)

L(
    OA, 3, materials=MAT,
    use="Aprenderé a reconocer relaciones dentro de un relato: personas, lugar, problema, acciones y consecuencias. Sirve para apreciarlo por lo que construye y no solo por su final.",
    prior=["Sé distinguir dato de inferencia.", "Sé reconocer problema y solución en una narración."],
    explain=[
        "Un relato no es una lista de hechos sueltos. Las acciones responden a un problema, ocurren en un lugar y dejan consecuencias. Preguntar qué cambia entre el comienzo y el final ayuda a ver esas relaciones.",
        "También hay relaciones entre quienes participan: quién ayuda, quién decide, quién recuerda. En un relato vivo, además, importa la relación entre lo contado y el presente: por qué alguien sigue contándolo hoy y a quién.",
        "Apreciar críticamente no es decir si «es bonito». Es explicar con evidencia qué hace el relato, qué valora quien lo cuenta según sus propias palabras y qué preguntas deja abiertas. No debes asignarle una «enseñanza ancestral» que nadie dijo: si el sentido no está claro, se pregunta a quien narra.",
    ],
    vocab=[("consecuencia", "lo que sucede a causa de una acción"), ("relación", "vínculo entre personas, hechos o lugares"), ("apreciar críticamente", "valorar explicando con evidencia")],
    worked=[
        W("Cadena de causas", RP + " Ordena causa, acción y consecuencia.", ["Causa: el río subió y soltó el puente.", "Acción: los vecinos se turnaron con cuerdas.", "Consecuencia: ahora revisan las tablas cada marzo."], "Crecida, trabajo por turnos y revisión anual."),
        W("Apreciar con evidencia", RP + " «El relato da importancia al trabajo compartido». Justifica.", ["Busca una acción que muestre esa idea.", "La acción es turnarse para cruzar cuerdas."], "La opinión se apoya en los turnos de los vecinos."),
    ],
    mistakes=[
        M("Decir que la enseñanza es «respetar la naturaleza».", "Se aplica una frase hecha a cualquier relato indígena o rural.", "Busca qué acciones muestra el texto y qué dijo quien narra."),
        M("Contar los hechos sin unirlos.", "Se resume como lista.", "Usa porque, entonces y desde entonces."),
    ],
    R=[
        ex(RH + " ¿Cuál era el problema?", "Nadie sabía a quién le tocaba regar", "Por eso se secó el huerto."),
        ex(RH + " ¿Qué solución encontraron?", "Hacer una lista", "La lista organizó el riego."),
        ex(RH + " ¿En qué lugar ocurrió lo contado?", "En el huerto de la escuela", "El texto nombra ese lugar."),
    ],
    C=[
        mc(RH + " ¿Qué relación une la lista con el agua?", "La lista ordenó los turnos y por eso no faltó el riego", "La lista reemplazó el riego, así que ya nadie tuvo que llevar agua", "El agua obligó a borrar la lista", "La solución organiza quién actúa y cuándo."),
        mc("¿Qué es apreciar críticamente un relato?", "Valorarlo explicando con partes del texto", "Decir que es entretenido y nada más", "Corregirlo para que suene mejor", "La apreciación necesita razones verificables."),
        mc(RH + " ¿Qué valoración tiene apoyo?", "Muestra que organizarse resolvió un problema común", "Muestra que los adultos nunca se equivocan", "Muestra que el huerto se secó solamente por la falta de lluvias", "La lista es la evidencia de la organización."),
    ],
    A=[
        ex("Relato (inventado): «La radio del curso se quedó sin voces. Pilar invitó a los de 8.º y el programa volvió». Ordena causa, acción y consecuencia: x) el programa volvió; y) la radio se quedó sin voces; z) Pilar invitó a los de 8.º.", "y, z, x", "El problema provoca la invitación y esta permite el regreso."),
        mc("Relato (inventado): «Tomás prestó su carretilla y la señora Elvira le enseñó a injertar». ¿Qué relación muestra el texto?", "Un intercambio de ayudas entre dos personas", "Una venta de herramientas con un precio fijado", "Una orden que Elvira le da a Tomás en el trabajo", "Cada uno entrega algo y no aparecen dinero ni órdenes."),
        mc("Relato (inventado): «Antes el aviso se daba a gritos; ahora, por parlante». ¿Qué opción distingue bien cambio y permanencia?", "Cambia el medio y se mantiene la necesidad de avisar", "Cambia la necesidad de avisar y se mantiene el medio", "Cambian el medio y también el motivo de avisar", "El texto solo informa un cambio en la forma de transmitir."),
    ],
    Z=[
        ex(RH + " Verdadero o falso: «Este relato demuestra que hacer listas resuelve cualquier problema».", "Falso", "Habla de un solo caso, el del huerto."),
        mc(RH + " Quieres saber por qué Raúl sigue contando este relato. ¿Qué pregunta es la más adecuada?", "¿Qué le interesa a usted que se recuerde de esto?", "¿Verdad que lo cuenta para enseñar respeto?", "¿Cuántos litros de agua necesitaba el huerto?", "Es abierta: no pone la respuesta en boca de quien narra."),
    ],
    D=[
        ex(RH + " Ordena la cadena causal: 1) hacen una lista; 2) nadie sabe a quién le toca regar; 3) no falta el agua; 4) el huerto se seca.", "2, 4, 1, 3", "El desorden de turnos seca el huerto y la lista lo remedia."),
        mc(RH + " ¿Qué apreciación tiene juicio, evidencia del texto y una pregunta abierta?", "Valoro la solución compartida: hicieron una lista. ¿Quién la propuso?", "Es un relato muy bonito y entretenido, que a todo el curso le gustaría escuchar.", "Enseña a respetar la naturaleza, como todos los relatos antiguos. ¿Verdad que sí?", "Las otras carecen de evidencia o agregan una enseñanza que nadie dijo."),
    ],
    context=[
        mc("En el consejo de curso quieren usar el relato del huerto para decidir turnos de aseo. " + RH + " ¿Qué uso no agrega nada al relato?", "Proponer anotar turnos, como idea que se puede votar", "Afirmar que el relato obliga a todos a hacer listas", "Decir que Raúl pidió que el curso hiciera esos turnos", "El relato puede inspirar, pero no impone una norma ni contiene ese pedido."),
    ],
    selfcheck=[
        ex("Verdadero o falso: «Buscar relaciones es mirar causas, consecuencias y vínculos entre quienes participan».", "Verdadero", "Son los lazos que conectan los hechos."),
        mc("Una valoración de un relato se apoya en:", "una parte concreta del texto", "cuánto le gustó al grupo", "lo que suele decirse de los relatos", "Sin evidencia es solo un gusto."),
        mc("Si el sentido de un relato no está claro, corresponde:", "dejarlo como pregunta para quien narra", "elegir la enseñanza más conocida", "escribir que no tiene ningún sentido", "Atribuir un sentido sería hablar por otra persona."),
    ],
    task=T("Elige el relato del puente o el del huerto. Haz un mapa de relaciones (problema, quiénes actúan, acciones, consecuencia) y agrega una apreciación con evidencia.",
           "Huerto: problema, sin turnos; actúan los de la escuela; acción, lista; consecuencia, hay agua. Valoro que la solución fue compartida.",
           ["relaciona causa y efecto", "apoya la apreciación", "no agrega enseñanzas inventadas"], ["mapa y apreciación"], ["lista de hechos sin vínculo"], "Preguntar qué flecha explica cada cambio."),
    reinforce="Completa la frase «El huerto se secó porque…».",
    extend="Compara los problemas de los relatos del puente y del huerto en tres líneas.",
)

L(
    OA, 4, materials=MAT,
    use="Aprenderé a volver a contar o responder a un relato diciendo qué es de la fuente y qué es mío. Sirve para recrear sin apropiarme.",
    prior=["Sé situar un relato.", "Sé relacionar sus hechos."],
    explain=[
        "Reproducir es volver a contar respetando lo que la fuente dijo. Recrear es hacer algo nuevo a partir de ello. Apropiarse es presentar lo ajeno como propio. En una respuesta atribuida se nota siempre de dónde viene cada parte.",
        "Una respuesta puede ser un resumen, un dibujo descrito, un audio o un comentario. En todas se indica narrador, lugar y permiso, y se avisa cuando se cambió algo: un nombre, un final o el medio.",
        "Reproducir relatos reales de un pueblo requiere a quienes tienen el derecho y el saber para contarlos; eso no se aprende en este cuaderno. Aquí practicas con relatos inventados la manera responsable de hacerlo: pedir permiso, mantener lo esencial, marcar tus aportes y aceptar un no.",
    ],
    vocab=[("reproducir", "volver a contar respetando lo dicho"), ("recrear", "crear algo nuevo desde un relato, avisándolo"), ("atribuir", "decir de quién es cada parte"), ("apropiarse", "presentar como propio lo ajeno")],
    worked=[
        W("Encabezado atribuido", RH + " Escribe el inicio de tu versión.", ["Nombra al narrador y que es un relato inventado.", "Indica que la vas a contar con tus palabras."], "Esto lo contó Raúl Pino (inventado); lo cuento con mis palabras."),
        W("Marcar un cambio", "Quieres que en tu versión el huerto sea de flores. ¿Cómo lo señalas?", ["Reconoce que la fuente no habló de flores.", "Agrega una nota con el cambio."], "Nota: en mi recreación el huerto es de flores; en la versión de Raúl solo se dice huerto."),
    ],
    mistakes=[
        M("Poner «autor: yo» a un relato que escuché.", "Se confunde escribirlo con crearlo.", "Escribe «contado por… y redactado por…»."),
        M("Cambiar el final sin avisar.", "Parece que una recreación no necesita aclarar nada.", "Añade una nota de cambios."),
    ],
    R=[
        ex("¿Cómo se llama volver a contar respetando lo dicho por la fuente?", "Reproducir", "Se mantiene lo que contó la persona."),
        ex("¿Cómo se llama presentar como propio un relato ajeno?", "Apropiarse", "Se borra a quien lo contó."),
        ex(RH + " ¿A quién se atribuye esta versión?", "A Raúl Pino", "Es quien la contó en la cocina."),
    ],
    C=[
        mc("¿Cuál es una respuesta atribuida?", "Según Raúl Pino, la lista resolvió el riego; yo pienso que ayudó a todos", "Es sabido por todos que las listas resuelven el riego, y yo también lo creo así", "Yo inventé la historia del huerto", "Separa lo que dijo la fuente de la opinión propia."),
        mc("Un estudiante agrega un personaje nuevo. ¿Qué está haciendo?", "Recrear, y debe avisarlo", "Reproducir fielmente", "Citar textualmente", "Agregar elementos crea una obra distinta."),
        mc("La narradora pide que su relato no se grabe. ¿Qué respuesta respeta eso?", "Escuchar y no grabar", "Grabar a escondidas para ser fiel", "Grabar y borrar su nombre", "La negativa es un límite válido."),
    ],
    A=[
        mc("Raúl Pino (inventado) dijo: «Hicimos una lista y desde ahí no faltó el agua». ¿Cuál es el estilo indirecto fiel?", "Raúl Pino cuenta que hicieron una lista y desde entonces no faltó el agua", "Raúl Pino asegura que su lista impedirá siempre que falte el agua", "Se cuenta por ahí que alguien hizo una vez una lista para que nunca faltara el agua", "Conserva el contenido, el tiempo y la autoría."),
        mc("Ficha con error (inventada): «El huerto. Autora: Camila». Camila transcribió lo que contó Raúl Pino. ¿Cuál es la corrección?", "Contado por Raúl Pino; transcrito por Camila", "Autores: Camila y Raúl Pino, en partes iguales", "Adaptado por Camila a partir de un relato anónimo", "Transcribir no convierte a nadie en autora del relato."),
        ex("Harás una historieta del relato del puente de Marta Soto (inventado), con permiso escolar. Pie propuesto: 1) «Relato contado por Marta Soto»; 2) «Idea original mía»; 3) «Dibujos y diálogos míos, para uso escolar». ¿Qué dos líneas van? Escribe los números.", "1 y 3", "Atribuyen la fuente y marcan lo propio; la 2 se apropia del relato."),
    ],
    Z=[
        ex("Verdadero o falso: «Escribir “inspirado en un relato antiguo” basta como atribución».", "Falso", "No dice quién lo contó, dónde ni con qué permiso."),
        mc("Un grupo copia un relato palabra por palabra y nombra al narrador, pero no le pidió permiso. ¿Cómo se evalúa?", "Mal: nombrar a la persona no reemplaza su autorización", "Bien: la copia exacta es la forma más respetuosa", "Bien: basta con que aparezca el nombre de la fuente", "Atribuir y autorizar son condiciones distintas."),
    ],
    D=[
        mc("Quieres recrear el relato del huerto de Raúl Pino cambiándolo por un jardín de flores. ¿Qué versión es una recreación declarada?", "Nota: base en el relato de Raúl Pino (inventado); cambié el huerto por flores", "Relato de Raúl Pino (inventado): el jardín de flores se secó sin turnos", "Cuento mío sobre un jardín de flores, con un final que pensé solo", "Es la única que dice la fuente y el cambio."),
        mc("¿Qué mensaje pide bien permiso a Marta Soto (inventada) para hacer teatro con su relato?", "¿Autoriza representarlo en la escuela, nombrándola? Puede decir que no", "Representaremos su relato el viernes; avise solo si le molesta mucho", "¿Le gusta el teatro? Estamos preparando varias obras en el curso", "Explica el uso, la atribución y deja libre la negativa."),
    ],
    context=[
        mc("La biblioteca invita a leer relatos reescritos. Llevas uno basado en el de Raúl Pino, al que cambiaste el final. ¿Qué dices antes de leer?", "Lo contó Raúl Pino y el final es un cambio mío", "Es un relato de Raúl Pino tal como lo contó", "Es un relato que escribí yo desde cero", "El público necesita distinguir fuente y aporte."),
    ],
    selfcheck=[
        ex("Verdadero o falso: «En una recreación conviene dejar visible qué parte es mía».", "Verdadero", "Así no se confunde con lo que dijo la fuente."),
        mc("Si la persona que narra no da permiso para difundir:", "no difundo y uso otra opción escolar", "difundo el relato, pero cambiando su nombre y el lugar", "insisto hasta que acepte", "La negativa se respeta sin presionar."),
        mc("Practicar con relatos inventados sirve para:", "ensayar cómo tratar un relato con responsabilidad", "aprender relatos propios de un pueblo", "quedar autorizado para contar relatos ajenos sin tener que preguntar", "Los relatos reales los enseñan quienes tienen ese saber."),
    ],
    task=T("Elige: contar de nuevo el relato del huerto (reproducción) o hacer una versión en un lugar distinto, como una radio escolar (recreación). Escríbelo en 5 a 8 líneas con encabezado de atribución y nota de cambios.",
           "Contado por Raúl Pino (inventado), versión mía en una radio: Nadie sabía quién abría el estudio… Nota: cambié huerto por radio.",
           ["atribuye", "declara cambios", "mantiene la cadena de problema y solución"], ["texto con encabezado"], ["presentarse como autor del relato"], "Subrayar con dos colores lo de la fuente y lo propio."),
    reinforce="Escribe solo el encabezado de atribución de tu versión.",
    extend="Prepara una lectura en voz alta de tu versión y di las notas antes de comenzar.",
)

L(
    OA, 5, materials=MAT,
    use="Aprenderé a comparar un relato con su actualización sin decidir que uno es «el verdadero» o «el mejor». Sirve para entender que las tradiciones cambian y siguen vivas.",
    prior=["Sé atribuir un relato.", "Sé identificar causas y consecuencias."],
    explain=[
        "Una actualización es una forma nueva de contar algo que ya se contaba: cambia el medio, el lenguaje o algunos detalles. Puede ser un audio, un video o un texto en redes, hecho por personas de hoy, en el campo o en la ciudad.",
        "Contrastar es mirar qué se mantiene y qué cambia, y preguntar para qué sirven los cambios. No hay que ordenar las versiones de buena a mala. Lo antiguo no es automáticamente más auténtico ni lo nuevo más avanzado.",
        "Sí hay que preguntar quién hizo la actualización y con qué permiso: una versión nueva hecha sin autorización puede dañar a quienes la cuentan. Para hablar del presente, el diccionario registra: " + cita(7, "mapuzugun", "Fantepu") + ". Citamos solo esa fila.",
    ],
    vocab=[("actualización", "nueva forma de contar un relato en el presente"), ("contraste", "comparación de semejanzas y diferencias"), ("jerarquizar", "poner una cosa por encima de otra"), ("medio", "soporte por el que se comunica")],
    worked=[
        W("Qué se mantiene y qué cambia", RH + " " + RN, ["Se mantiene: el huerto se seca por falta de turnos claros.", "Cambia: la lista pasa a ser un aviso en el teléfono."], "El problema continúa; cambia la herramienta."),
        W("Reformular un juicio", "Corrige: «La versión de Inés es peor porque usa teléfono».", ["Quita la jerarquía.", "Describe la diferencia y su posible función."], "La versión de Inés usa teléfono, lo que acerca el problema a su público actual."),
    ],
    mistakes=[
        M("Llamar «falsa» a la actualización.", "Se supone que solo la primera versión escuchada vale.", "Describe diferencias y pregunta por quién la hizo."),
        M("Creer que usar tecnología deja de ser parte de una cultura.", "Se imagina a los pueblos solo en el pasado.", "Recuerda que las personas viven hoy y crean con los medios de hoy."),
    ],
    R=[
        ex(RN + " ¿Quién hizo la actualización?", "Inés Pino", "Es la nieta de Raúl."),
        ex(RN + " ¿Por qué medio se difunde?", "Un audio de la radio escolar", "El encabezado lo indica."),
        ex(RN + " ¿Tuvo permiso?", "Sí, el de Raúl", "El texto dice «con su permiso»."),
    ],
    C=[
        mc(RH + " " + RN + " ¿Qué se mantiene?", "Un huerto que se seca porque no se sabe a quién le toca", "El uso de una lista escrita en papel para anotar los turnos de riego", "La cocina como lugar del relato", "El problema central es igual en ambas."),
        mc("¿Qué es contrastar sin jerarquizar?", "Describir semejanzas y diferencias sin declarar una superior", "Elegir la versión ganadora", "Unir ambas versiones en una sola y borrar las diferencias que tengan", "Se comparan para comprender, no para premiar."),
        mc(RN + " ¿Qué indica el cambio al aviso del teléfono?", "Que quien actualiza usa algo cercano a su presente", "Que la versión de Raúl ya no se puede volver a contar en ningún lugar", "Que el huerto ya no existe", "El cambio de herramienta responde al tiempo del público."),
    ],
    A=[
        mc(RH + " " + RN + " ¿Qué oración reúne una semejanza y una diferencia correctas?", "En ambas el huerto se seca, pero en la de Inés avisa un teléfono", "En ambas se usa una lista, pero en la de Inés el huerto no se seca", "En ambas narra Raúl, pero en la de Inés cambia el huerto por una radio", "Solo esta coincide con lo que dicen las dos versiones."),
        mc("Versión A (inventada): «Perdimos la llave del casillero y esperamos». Versión B (inventada): «Perdimos la clave del casillero y pedimos otra». ¿Qué cambia de objeto?", "La llave pasa a ser una clave", "El casillero pasa a ser una mochila", "La pérdida pasa a ser un regalo", "Los demás elementos del suceso se mantienen o solo cambia la acción final."),
        mc("Un video (inventado) resume el relato de Raúl sin nombrarlo. Indica que dura un minuto y usa música propia. ¿Qué dato le falta con urgencia?", "La autoría del relato y el permiso", "La duración exacta en segundos", "El nombre de la aplicación usada", "Una actualización también debe atribuir y estar autorizada."),
    ],
    Z=[
        mc("Alguien dice: «Si cambia, ya no se mantiene nada». ¿Qué respuesta usa evidencia de los relatos del huerto?", "Sigue el problema de los turnos, aunque cambie la lista por un aviso", "La versión nueva es mejor, porque el teléfono resulta más rápido", "La versión antigua es la única válida, porque se contó primero", "Responde con lo que permanece, sin jerarquizar."),
        ex("Verdadero o falso: «Preguntar a Raúl qué le parece el audio de Inés aporta a la comparación, porque él puede señalar lo que le importa conservar».", "Verdadero", "Su opinión es parte de una comparación respetuosa."),
    ],
    D=[
        ex(RH + " " + RN + " Clasifica como SE MANTIENE o CAMBIA: 1) huerto seco; 2) forma de saber a quién le toca; 3) medio por el que se cuenta; 4) importancia de saber los turnos.", "1 y 4 se mantienen; 2 y 3 cambian", "El problema continúa y cambian las herramientas."),
        mc("¿Qué conclusión contrasta las dos versiones sin jerarquizar?", "Ambas muestran un problema de turnos con medios de momentos distintos", "La versión de la cocina es la verdadera y el audio solo la repite", "El audio supera al relato antiguo porque usa herramientas actuales", "Describe sin declarar una versión superior ni única."),
    ],
    context=[
        mc("Para la semana de la lectura un jurado quiere premiar «la versión más auténtica» del huerto. " + RN + " ¿Qué propones?", "Presentar ambas con autoría y explicar diferencias, sin premio", "Premiar la de Raúl, porque se contó antes y eso la hace más fiel que cualquier otra", "Premiar la de Inés porque llega a más oyentes", "La autenticidad no la decide un jurado escolar."),
    ],
    selfcheck=[
        mc("En un contraste se compara:", "lo que se mantiene y lo que cambia", "solo lo que cambia", "cuál de las versiones es la correcta", "Son las dos caras de la comparación."),
        ex("Verdadero o falso: «Una versión nueva hecha con el relato de otra persona no necesita permiso, porque es distinta».", "Falso", "Actualizar no borra los derechos de quien contó."),
        mc("¿Qué frase evita jerarquizar?", "Una se contó en la cocina y otra se grabó para radio", "La grabada está más avanzada", "La de la cocina es la única que se puede considerar seria y completa", "Solo describe las circunstancias."),
    ],
    task=T("Compara la versión de Raúl con la de Inés, o inventa una tercera versión rotulada (inventada) en forma de mensaje corto y compárala con la de Raúl. Presenta una tabla y una conclusión.",
           "Se mantiene: huerto seco y turnos. Cambia: lista por aviso. Conclusión: ambas muestran el mismo problema con herramientas distintas.",
           ["criterios comunes", "sin jerarquía", "atribución de cada versión"], ["tabla y conclusión"], ["declarar una versión como la única válida"], "Revisar adjetivos que ordenen por valor y reemplazarlos por descripciones."),
    reinforce="Di una cosa que se mantiene y una que cambia.",
    extend="Piensa qué perdería y qué ganaría el relato al pasar de la cocina a la radio, sin decidir cuál es superior.",
)

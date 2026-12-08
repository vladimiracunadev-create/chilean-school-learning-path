"""Cuaderno, 8.º básico, Lengua Indígena. OF G: lectura de autorías indígenas contemporáneas.

No se nombra ni cita ninguna autora, autor u obra real. Todas las autorías y los textos son inventados.
"""
from __future__ import annotations

from li_common import L, T, W, M, ex, cita

OA = "LI08 OF G"
MAT = "Lápiz y hojas. Los textos son inventados y están completos aquí; no reemplazan obras de autoras y autores reales."

SOLAPA = ("Ficha de libro (inventada). Título: «Paradero 14». Autora (inventada): Lorena Quiroz, de la comunidad inventada Los Álamos, vive en una ciudad y trabaja como contadora. "
          "Escribe en castellano y a veces incluye palabras de la lengua que aprende. Publicado por una editorial escolar inventada, año de ejemplo 2024. Nota: «Estos poemas cuentan mi experiencia, no la de todo mi pueblo».")

# ---------------------------------------------------------------- 1
L(
    OA, 1, materials=MAT,
    use="Aprenderé a situar una autoría contemporánea y a comprobar autoría, fuente, permiso y fecha antes de leer un texto como obra de alguien.",
    prior=["Sé identificar autor, título y fecha de un texto.", "Sé que quien escribe puede contar experiencias propias o imaginadas."],
    explain=[
        "Leer autorías indígenas contemporáneas es leer a personas que escriben hoy: poesía, cuento, crónica, ensayo, guion o publicaciones digitales. No escriben todas sobre los mismos temas ni de la misma manera. Pueden hablar de la ciudad, el trabajo, el amor, el humor, la memoria o cualquier otro asunto. Este cuaderno usa autorías inventadas para practicar; las obras reales las eligen contigo tu docente y quienes educan en la lengua.",
        "Antes de leer se verifican cuatro datos. Autoría: quién escribió, según el libro o la publicación. Fuente: dónde se publicó. Permiso: si se puede copiar o compartir. Fecha: cuándo apareció. Si alguno falta, se dice que falta; no se completa de memoria.",
        "También conviene separar a la autora de la voz que habla dentro del texto. En un poema, el «yo» puede parecerse a quien escribe, pero es una construcción literaria. Y una autora representa su propia mirada, salvo que una organización la haya designado expresamente para hablar por otros.",
    ],
    vocab=[("autoría", "quién creó la obra"), ("contemporáneo", "de nuestro tiempo"), ("hablante lírico", "voz que habla en un poema"), ("editorial", "entidad que publica libros")],
    worked=[
        W("Cuatro datos", SOLAPA, ["Autoría: Lorena Quiroz.", "Fuente y fecha: libro «Paradero 14», editorial escolar inventada, 2024.", "Permiso: la ficha no lo dice."], "Constan autoría, fuente y fecha; el permiso de copia no aparece y debe averiguarse."),
        W("Alcance de la nota", "Un lector escribe: «Paradero 14 muestra cómo vive su pueblo». ¿Es correcto?", ["La autora advierte que cuenta su experiencia.", "La frase del lector habla de todo el pueblo.", "Se corrige el alcance."], "No. Muestra la mirada de Lorena Quiroz, como ella misma señala."),
    ],
    mistakes=[
        M("Pensar que un autor indígena solo puede escribir sobre el campo o el pasado.", "Las personas escriben hoy sobre muchos temas y desde muchos lugares.", "Deja que el texto diga su tema antes de suponerlo."),
        M("Copiar un poema de internet sin nombre y atribuirlo a «un poeta indígena».", "Sin autoría ni fuente puede ser falso o usarse sin permiso.", "Compártelo solo si puedes identificar quién lo escribió y dónde."),
    ],
    R=[
        ex("¿Cómo se titula el libro de la ficha?", "«Paradero 14»", "Es el título que encabeza la ficha."),
        ex("Además de escribir, Lorena Quiroz trabaja como: A) contadora B) conductora C) profesora", "A", "La ficha indica ese oficio."),
        ex("¿Qué dato de los cuatro falta en la ficha?", "El permiso", "No dice si se puede copiar."),
    ],
    C=[
        ex("El «yo» de un poema es: A) siempre idéntico a la autora B) una voz construida en el texto C) el lector", "B", "Es el hablante lírico."),
        ex("¿Qué advierte la nota de la autora?", "Que los poemas cuentan su experiencia y no la de todo su pueblo", "Delimita lo que representan."),
        ex("Verdadero o falso: una obra contemporánea en castellano puede ser de una autora indígena.", "Verdadero", "La lengua de escritura no decide quién es."),
    ],
    A=[
        ex("Una publicación dice: «Poema bellísimo de una autora originaria. Compartan». No hay nombre ni lugar. ¿Qué dos datos faltan primero?", "Autoría y fuente", "Sin ellos no se puede verificar nada."),
        ex("¿Cuál es la referencia breve correcta del libro de la ficha? A) Los Álamos. «Paradero 14». Poemas de una comunidad, 2024 B) Quiroz, Lorena. «Paradero 14». Editorial escolar (inventada), 2024 C) Quiroz, Lorena. «Turno de noche». Editorial escolar (inventada), sin año", "B", "Reúne autora, título, editorial y año de la ficha."),
        ex("¿Dónde es más confiable verificar una autoría? A) en una imagen reenviada muchas veces B) en el libro o en su editorial C) en un comentario sin firma de la red", "B", "Son fuentes responsables e identificables."),
    ],
    Z=[
        ex("¿Por qué no se debe «completar» una fecha que no aparece?", "Sería inventar un dato sobre la obra", "Es preferible declarar que falta."),
        ex("Lorena escribe sobre un paradero urbano. Alguien dice que por eso «no es literatura indígena». ¿Qué supuesto equivocado hay?", "Que esa literatura solo trata temas rurales o antiguos", "El tema no decide la autoría."),
    ],
    D=[
        ex("¿Qué presentación de la autora usa solo datos de la ficha? A) Lorena Quiroz, voz de la comunidad Los Álamos, vive en una ciudad y en «Paradero 14» cuenta cómo vive su pueblo. B) Lorena Quiroz, de Los Álamos, vive en una ciudad y es contadora; en «Paradero 14» cuenta su experiencia. C) Lorena Quiroz, de Los Álamos, vive en una ciudad, habla con fluidez la lengua y publicó «Paradero 14».", "B", "No agrega datos ni la convierte en vocera."),
        ex("¿A quién consultarías para saber si puedes imprimir un poema del libro para el curso?", "A la editorial o a la autora", "Ellos conocen los permisos de la obra."),
    ],
    context=[ex("Para el diario mural quieren un poema «de un autor indígena» sacado de una imagen sin créditos. ¿Qué propones? A) publicarlo igual, aclarando que se encontró en internet y es muy bonito B) buscar un libro con autoría y revisar el permiso C) firmarlo como anónimo antiguo para que nadie tenga que responder por él", "B", "Garantiza atribución y uso correcto.")],
    selfcheck=[
        ex("¿Cuáles son los cuatro datos que verifico?", "Autoría, fuente, permiso y fecha", "Permiten atribuir la obra."),
        ex("¿Una autora habla automáticamente por todo su pueblo?", "No", "Entrega su propia mirada."),
        ex("¿Estos textos inventados son obras reales?", "No", "Sirven solo para practicar la lectura."),
    ],
    task=T("Completa la ficha de verificación de este libro inventado: «Turno de noche», crónicas de Felipe Araya (autor inventado de la comunidad inventada Río Manso), sin año en la portada; en la contraportada se lee «prohibida su reproducción sin permiso del autor». Anota los cuatro datos, lo que falta y una frase de presentación. Alternativa: usa «Paradero 14».", "Autoría: Felipe Araya; fuente: libro «Turno de noche»; permiso: se debe pedir; fecha: no consta.", ["Registra los cuatro datos.", "Declara lo que falta.", "La presentación no generaliza."], "Ficha y frase.", "Inventar el año o presentarlo como vocero.", "Preguntar de qué parte del libro salió cada dato."),
    reinforce="Marca en la ficha de Lorena dónde está cada uno de los cuatro datos.",
    extend="Escribe tres preguntas que harías en la biblioteca para encontrar autorías reales identificadas.",
)

# ---------------------------------------------------------------- 2
PARADERO = ("Poema (inventado) de Lorena Quiroz, «Paradero 14»: «En el paradero catorce / repito bajito una palabra nueva. / El bus no la entiende, / la señora del lado sonríe. / "
            "Llego tarde a la oficina / con la palabra tibia en la boca.»")

L(
    OA, 2, materials=MAT,
    use="Aprenderé a leer un poema distinguiendo lo que dice, lo que sugiere y lo que no permite afirmar sobre quien lo escribió.",
    prior=["Sé distinguir autora de hablante.", "Sé reconocer versos."],
    explain=[
        "Un poema no se lee como una noticia. Puede decir algo con imágenes: «la palabra tibia en la boca» no habla de temperatura real, sino que sugiere que la palabra sigue presente, recién usada, quizá cuidada. Interpretar es proponer un sentido apoyado en versos concretos.",
        "Puede haber más de una interpretación válida, pero no todas valen. Una interpretación se sostiene si puedes mostrar los versos que la apoyan y ninguno la contradice. «Es sobre alguien que aprende una palabra» se sostiene; «es sobre un viaje al mar» no tiene apoyo.",
        "Leer con límites es no convertir el poema en biografía ni en documento sobre un pueblo. No sabemos qué palabra es, en qué lengua está, ni si a Lorena le ocurrió. El texto la deja sin nombrar y no corresponde adivinarla.",
    ],
    vocab=[("verso", "cada línea de un poema"), ("imagen poética", "expresión que sugiere más de lo literal"), ("interpretación", "sentido propuesto y apoyado en el texto"), ("tono", "actitud que transmite la voz")],
    worked=[
        W("Interpretar una imagen", PARADERO + " ¿Qué sugiere «la señora del lado sonríe»?", ["Ocurre mientras la voz repite la palabra.", "Sonreír suele indicar una reacción amable.", "No se dice que entienda la palabra."], "Sugiere una acogida amable; no permite afirmar que la señora hable esa lengua."),
        W("Poner a prueba una lectura", "Lectura: «La voz se avergüenza y esconde la palabra». ¿Se sostiene?", ["La voz la repite bajito.", "Pero la lleva consigo hasta la oficina.", "Bajito puede ser ensayo; nada habla de esconder."], "Es débil: «bajito» no basta y el final muestra que la conserva."),
    ],
    mistakes=[
        M("Afirmar cuál es la palabra y en qué lengua está.", "El poema no la nombra.", "Di que se trata de una palabra nueva para la voz."),
        M("Defender una lectura sin citar ningún verso.", "Nadie puede revisar de dónde sale.", "Copia el verso que apoya tu idea."),
    ],
    R=[
        ex("¿Dónde repite la voz la palabra?", "En el paradero catorce", "Lo dicen los dos primeros versos."),
        ex("¿Quién sonríe en el poema?", "La señora del lado", "Aparece en el cuarto verso."),
        ex("La voz llega tarde a: A) la escuela B) la oficina C) la sede", "B", "El quinto verso nombra la oficina."),
    ],
    C=[
        ex("«El bus no la entiende» es: A) un dato técnico sobre cómo funciona el bus B) una imagen de un entorno ajeno a la palabra C) un error de redacción que habría que corregir", "B", "Un bus no entiende; la expresión sugiere."),
        ex("¿Qué tono predomina? A) furioso B) íntimo y sereno C) publicitario", "B", "Son gestos pequeños y cotidianos."),
        ex("Verdadero o falso: el poema informa que Lorena habla con fluidez la lengua.", "Falso", "Habla de una palabra nueva y de una voz poética."),
    ],
    A=[
        ex("Copia el verso que mejor apoya que la palabra sigue presente al final.", "«con la palabra tibia en la boca»", "La imagen la muestra recién usada."),
        ex("Poema inventado de Mauro Lillo: «Guardé el saludo en el teléfono / y lo escucho antes de dormir». ¿Qué interpretación se apoya en los versos? A) la voz enseña ese saludo a otras personas B) la voz quiere tener cerca ese saludo C) la voz ya olvidó quién le enseñó el saludo", "B", "Guardarlo y escucharlo antes de dormir muestra interés."),
        ex("¿Cuál interpretación de «Paradero 14» carece de apoyo? A) aprender ocurre en lo cotidiano B) la voz huye de la ciudad C) la voz practica en voz baja", "B", "Ningún verso habla de huir."),
    ],
    Z=[
        ex("¿Por qué el escenario de bus y oficina importa para la lectura?", "Muestra la lengua en la vida urbana y diaria de la voz", "La práctica ocurre en medio de la rutina."),
        ex("Dos lecturas: «llega tarde porque se distrae con la palabra» y «llega tarde por el bus». ¿Puede decidirse con seguridad?", "No, el poema no explica la causa del atraso", "Ambas son posibles y ninguna está probada."),
    ],
    D=[
        ex("¿Qué par de versos continúa «Paradero 14» manteniendo su tono íntimo y cotidiano? A) «¡Compre ya su pasaje, / la gran oferta del año!» B) «En la tarde, de vuelta, / la dejo sobre la mesa» C) «¡Que tiemble la ciudad entera / con mi grito de guerra!»", "B", "Sigue el gesto pequeño y sereno de la voz."),
        ex("¿Qué pregunta sobre el poema solo podría responder la autora? A) ¿Quién sonríe en el cuarto verso? B) ¿Le ocurrió algo así en un paradero? C) ¿Adónde llega tarde la voz?", "B", "El texto no dice si la autora lo vivió."),
    ],
    context=[ex("Un compañero lee el poema y dice: «Así sufren todos los indígenas en la ciudad». ¿Qué le respondes con el texto? A) que tiene razón, porque la voz repite la palabra bajito y llega tarde B) que muestra un momento de una voz, sin hablar de todos C) que el poema prueba lo contrario: nadie tiene dificultades en la ciudad", "B", "Su frase agrega sufrimiento y generaliza.")],
    selfcheck=[
        ex("¿Qué debo citar del poema para apoyar una interpretación?", "Al menos un verso", "Así otros pueden revisarla."),
        ex("¿Hay una sola interpretación posible?", "No, pero cada una necesita apoyo", "La poesía admite varias lecturas fundadas."),
        ex("¿Puedo adivinar la palabra del poema?", "No", "El texto no la entrega."),
    ],
    task=T("Lee este poema inventado de Mauro Lillo, «Turno»: «Cierro la caja del supermercado, / cuento monedas, cuento sílabas. / Nadie en la fila sabe / que hoy aprendí a despedirme.» Escribe una interpretación de 60 a 90 palabras con dos versos citados y una cosa que el poema no dice. Alternativa: usa «Paradero 14».", "El aprendizaje convive con el trabajo: «cuento monedas, cuento sílabas». No dice en qué lengua aprendió a despedirse.", ["Propone un sentido.", "Cita dos versos exactos.", "Señala un límite."], "Comentario breve.", "Tomar el poema como biografía comprobada.", "Pedir que relea los versos citados y compruebe que apoyan la idea."),
    reinforce="Subraya las acciones de la voz y di cuál se repite.",
    extend="Compara cómo aparece la rutina en «Paradero 14» y en «Turno» sin decidir cuál es mejor.",
)

# ---------------------------------------------------------------- 3
CRONICA = ("Fragmento de crónica (inventada), «Turno de noche», de Felipe Araya: «Soy enfermero. En el hospital nadie me pregunta de dónde vengo hasta que ven mi apellido; ahí quieren que les enseñe un saludo mientras reviso un suero. "
           "A veces lo hago con gusto. Otras veces solo quiero terminar mi turno. Los domingos, en cambio, voy al taller y pregunto yo.»")

L(
    OA, 3, materials=MAT,
    use="Aprenderé a relacionar en un texto la identidad, el trabajo, la lengua y las expectativas de otras personas.",
    prior=["Sé interpretar con apoyo en el texto.", "Sé que una crónica cuenta hechos desde la mirada de quien escribe."],
    explain=[
        "Una crónica narra experiencias y las comenta. En la autoría contemporánea indígena, como en cualquier otra, un mismo texto puede unir varios ámbitos: el empleo, la ciudad, la familia, la lengua y la forma en que otros miran a la persona. Relacionar es ver cómo un ámbito afecta a otro.",
        "Las expectativas son lo que otros esperan de alguien. A veces se espera que una persona, por su apellido, sepa y enseñe todo sobre una lengua o represente a su pueblo en cualquier momento. El texto puede mostrar que eso se recibe de maneras distintas: con gusto un día, con cansancio otro.",
        "Los contrastes internos ayudan a comprender. Palabras como «en cambio», «a veces» y «otras veces» avisan que no hay una sola actitud. Un buen lector conserva esa complejidad y no reduce al narrador a una etiqueta como «orgulloso» o «avergonzado».",
    ],
    vocab=[("crónica", "relato de hechos con la mirada de quien escribe"), ("expectativa", "lo que alguien espera de otra persona"), ("contraste", "oposición entre dos situaciones o actitudes"), ("narrador", "voz que cuenta")],
    worked=[
        W("Relacionar ámbitos", CRONICA + " ¿Cómo se cruzan trabajo y lengua?", ["En el trabajo le piden un saludo mientras atiende.", "Eso mezcla su tarea con una expectativa sobre él.", "Los domingos busca aprender en el taller."], "En el hospital la lengua le llega como pedido de otros; en el taller es una búsqueda propia."),
        W("Leer el contraste", "¿Qué indica «en cambio» en la última oración?", ["Antes, otros preguntan y él responde.", "El domingo, él es quien pregunta.", "Se invierte el rol."], "Opone el trabajo, donde lo tratan como maestro, al taller, donde es aprendiz."),
    ],
    mistakes=[
        M("Concluir que a Felipe le molesta su origen.", "Dice que a veces enseña con gusto y que va al taller.", "Distingue el cansancio de un momento del rechazo."),
        M("Suponer que por su apellido sabe hablar la lengua.", "El texto muestra que él también pregunta y aprende.", "No deduzcas saberes de un apellido."),
    ],
    R=[
        ex("¿Cuál es el oficio del narrador?", "Enfermero", "Lo declara en la primera oración."),
        ex("Los pacientes o colegas preguntan después de ver: A) su apellido B) su uniforme C) su horario", "A", "El texto dice que ahí cambian las preguntas."),
        ex("¿Qué hace los domingos?", "Va al taller y pregunta", "Es el cierre del fragmento."),
    ],
    C=[
        ex("¿Qué expectativa recae sobre él en el hospital?", "Que enseñe un saludo", "Otros lo esperan por su apellido."),
        ex("Su actitud ante el pedido es: A) siempre de agrado y entusiasmo B) variable según el momento C) siempre de molestia y rechazo", "B", "Usa «a veces» y «otras veces»."),
        ex("En el taller, Felipe ocupa el lugar de: A) quien aprende B) quien evalúa C) quien cobra", "A", "Allí es él quien pregunta."),
    ],
    A=[
        ex("Completa: «El pedido de un saludo interrumpe ___ del narrador».", "el trabajo", "Se lo piden mientras revisa un suero."),
        ex("Texto inventado: «En la universidad me piden exponer sobre mi pueblo; yo estudio geología». ¿Qué relación muestra?", "Una expectativa ajena se suma a sus estudios de otra materia", "Se le pide algo distinto de su carrera."),
        ex("¿Qué pregunta ayuda a relacionar y no a juzgar? A) ¿Por qué no contesta siempre con alegría? B) ¿Qué cambia del hospital al taller? C) ¿Es o no un buen representante de otros?", "B", "Busca conexiones dentro del texto."),
    ],
    Z=[
        ex("Según el contraste de la crónica, ¿por qué alguien puede aprender una lengua con ganas y no querer enseñarla en cierto momento? A) porque en el fondo rechaza la lengua aunque diga lo contrario B) porque el momento y la tarea que realiza importan C) porque quien todavía aprende no puede disfrutar al compartir", "B", "Querer algo no obliga a hacerlo siempre."),
        ex("¿Qué se perdería al resumir: «Felipe disfruta enseñar saludos»?", "Que otras veces solo quiere terminar su turno", "El resumen borra el contraste."),
    ],
    D=[
        ex("¿Qué consejo respetuoso, basado en la crónica, darías a un colega del hospital que quiera aprender? A) pedirle el saludo mientras revisa un suero, para no quitarle tiempo libre B) preguntarle en un momento libre y aceptar un no C) insistir cada día hasta que acepte, porque a veces lo hace con gusto", "B", "El pedido durante la tarea puede pesar."),
        ex(f"En la nota de un lector aparece {cita(8, 'mapuzugun', 'Allkütuwün')}. ¿Se puede afirmar que Felipe usaba esa palabra en el taller?", "No", "El fragmento no nombra su lengua ni palabras."),
    ],
    context=[ex("Llega a tu curso un estudiante nuevo y alguien le pide, por su apellido, que «cante algo en su lengua» para el acto. ¿Qué corresponde? A) insistirle con cariño, porque seguro que en su casa aprendió alguna canción B) decir que no se le puede suponer ni exigir eso C) someterlo a votación del curso para que decida si le toca cantar en el acto", "B", "Evita imponer una expectativa y exponerlo.")],
    selfcheck=[
        ex("¿Qué palabras me avisan de un contraste?", "«En cambio», «a veces», «otras veces»", "Introducen actitudes distintas."),
        ex("¿Puedo reducir al narrador a una sola actitud?", "No", "El texto muestra varias."),
        ex("¿Un apellido prueba qué sabe una persona?", "No", "El saber no se hereda con el nombre."),
    ],
    task=T("Dibuja una red con cuatro nodos (trabajo, lengua, otras personas, el narrador) para este fragmento inventado de Nadia Torres: «Programo páginas web. Mi jefe me pidió poner un saludo originario en la portada porque se ve bien. Le propuse consultar antes a una asociación y pagar esa asesoría. Lo está pensando». Escribe en cada flecha la relación. Alternativa: usa la crónica de Felipe.", "Jefe → narradora: pide un adorno; narradora → asociación: propone consultar y pagar.", ["Las flechas salen del texto.", "Muestra una expectativa y una respuesta.", "No agrega actitudes no escritas."], "Red con relaciones rotuladas.", "Juzgar a la narradora o inventar el desenlace.", "Pedir que lea cada flecha como una oración completa."),
    reinforce="Haz dos columnas: lo que pasa en el hospital y lo que pasa en el taller.",
    extend="Reescribe el fragmento desde un colega que pide el saludo, sin ridiculizarlo.",
)

# ---------------------------------------------------------------- 4
RESENA = ("Borrador de reseña (inventado) de un estudiante: «Turno de noche es un libro de los indígenas. Felipe Araya dice que está feliz de enseñar. Es muy bueno. Léanlo». Fragmento reseñado, «Turno de noche», de Felipe Araya (inventado): «Soy enfermero. En el hospital nadie me pregunta de dónde vengo hasta que ven mi apellido; ahí quieren que les enseñe un saludo mientras reviso un suero. A veces lo hago con gusto. Otras veces solo quiero terminar mi turno. Los domingos, en cambio, voy al taller y pregunto yo.»")

L(
    OA, 4, materials=MAT,
    use="Aprenderé a escribir una reseña breve de una lectura, con referencia, resumen fiel, opinión fundada y citas atribuidas.",
    prior=["Sé interpretar con apoyo.", "Sé distinguir cita y paráfrasis."],
    explain=[
        "Una reseña presenta una obra a posibles lectores. Suele tener referencia (autor, título, tipo de texto), un resumen sin contar todo, una opinión con razones y una recomendación honesta. Es una respuesta atribuida: muestra qué dijo la obra y qué pienso yo.",
        "El resumen no debe torcer el texto. Si un narrador vive algo con gusto algunas veces y con cansancio otras, escribir solo «está feliz» es falso. La cita textual debe ser breve, exacta y entre comillas; no se publican textos completos de otra persona sin permiso.",
        "La opinión necesita criterios: ¿cómo está contado?, ¿qué me hizo pensar?, ¿qué contraste logra? «Es bueno» no ayuda a nadie a decidir. Además, una reseña sobre una autora indígena trata de su obra; no la convierte en ejemplo de cómo es todo un pueblo.",
    ],
    vocab=[("reseña", "texto que presenta y comenta una obra"), ("referencia", "datos que identifican la obra"), ("criterio", "aspecto en que baso mi opinión"), ("recomendación", "sugerencia sobre a quién puede interesar")],
    worked=[
        W("Diagnosticar el borrador", RESENA, ["«Un libro de los indígenas» generaliza.", "«Está feliz de enseñar» recorta el contraste.", "«Es muy bueno» no da razón."], "Tiene tres fallas: alcance, resumen infiel y opinión sin fundamento."),
        W("Rehacerlo", "Reescribe la reseña con la crónica leída en el curso.", ["Referencia: Felipe Araya, «Turno de noche», crónica inventada.", "Resumen: un enfermero recibe pedidos de saludos y los domingos aprende.", "Opinión con razón."], "En «Turno de noche», Felipe Araya narra cómo un enfermero a veces enseña con gusto un saludo y otras solo quiere terminar. Me interesó porque muestra el cambio de rol: «voy al taller y pregunto yo»."),
    ],
    mistakes=[
        M("Copiar el texto completo dentro de la reseña.", "La reseña comenta; reproducir la obra requiere permiso.", "Cita solo una frase breve."),
        M("Opinar sin decir en qué te basas.", "El lector no puede evaluar tu juicio.", "Une cada opinión con un rasgo del texto."),
    ],
    R=[
        ex("¿Qué lista contiene solo partes de una reseña? A) texto completo de la obra, autoría y moraleja B) referencia, resumen y opinión C) título inventado, rumor y texto completo", "B", "Son partes descritas en la explicación."),
        ex("En el borrador, ¿qué frase generaliza?", "«Es un libro de los indígenas»", "Atribuye el libro a un conjunto entero."),
        ex("Una cita textual va: A) sin comillas y sin autor B) entre comillas y atribuida C) reescrita a gusto propio", "B", "Se respetan las palabras y su origen."),
    ],
    C=[
        ex("¿Cuál identifica mejor la obra? A) «Un libro muy bueno que leí hace poco» B) «Felipe Araya, Turno de noche, crónica» C) «Una crónica sobre un hospital y un taller»", "B", "Identifica autor, título y tipo."),
        ex("¿Cuál es una opinión con criterio? A) «Me gustó muchísimo, de principio a fin» B) «El final invierte el rol del narrador» C) «Es bastante corto y se lee muy rápido»", "B", "Señala qué logra el texto con un rasgo concreto."),
        ex("Verdadero o falso: un resumen puede omitir detalles, pero no cambiar el sentido.", "Verdadero", "Resumir es seleccionar sin torcer."),
    ],
    A=[
        ex("Ordena: (1) recomendación (2) referencia (3) opinión con razón (4) resumen. Escribe los números.", "2, 4, 3, 1", "Primero se presenta y al final se recomienda."),
        ex("La crónica dice: «Los domingos, en cambio, voy al taller y pregunto yo». Corrige esta cita mal copiada: «voy a la sede y enseño yo».", "«voy al taller y pregunto yo»", "La cita debe ser exacta."),
        ex("¿Qué recomendación de «Turno de noche» es honesta tras leer solo el fragmento? A) «Recomiendo el libro completo: su final es lo mejor que tiene» B) «Del fragmento destaco el cambio de rol del narrador» C) «Recomiendo el libro porque explica cómo vive todo un pueblo»", "B", "No promete sobre partes no leídas ni generaliza."),
    ],
    Z=[
        ex("¿Por qué «está feliz de enseñar» es más grave que olvidar el día del taller?", "Cambia el sentido de la experiencia narrada", "El olvido omite; esa frase deforma."),
        ex("¿Qué conviene escribir si solo se leyó un fragmento? A) una opinión firme sobre el libro entero B) que la reseña se basa en un fragmento C) un final probable para completar la idea", "B", "El alcance de la lectura debe verse."),
    ],
    D=[
        ex("«Paradero 14», poema inventado de Lorena Quiroz, muestra a una voz que repite una palabra camino a la oficina. ¿Qué primer párrafo da referencia y resumen sin agregar? A) En el libro de su pueblo, Lorena Quiroz enseña una palabra de su lengua a la gente que viaja en bus. B) En el poema «Paradero 14», Lorena Quiroz presenta una voz que repite una palabra nueva camino a la oficina. C) Hay un poema muy bueno sobre un paradero que todos deberían leer antes de ir a la oficina.", "B", "Identifica y resume sin añadir datos."),
        ex("¿Qué reserva está fundada en haber leído solo un fragmento de «Turno de noche»? A) El libro completo termina de manera aburrida B) No permite saber cómo sigue la historia C) El autor escribe así porque no sabe su lengua", "B", "Es una observación limitada a lo leído."),
    ],
    context=[ex("La biblioteca pide recomendaciones de 40 palabras. ¿Cuál sirve? A) «Léanlo ya mismo: es lo mejor que ha pasado por esta biblioteca en años, no se van a arrepentir de llevarlo» B) «Crónica inventada de Felipe Araya: un enfermero a quien piden saludos cambia de rol en el taller» C) «Un libro que explica cómo viven, trabajan y sienten todos los pueblos originarios que están hoy en la ciudad»", "B", "Informa, atribuye y da un rasgo concreto.")],
    selfcheck=[
        ex("¿Qué dos datos mínimos identifican la obra en una reseña?", "Autoría y título", "El lector necesita encontrarla."),
        ex("¿Di una razón para mi opinión?", "Sí, ligada a un rasgo del texto", "Una opinión fundada orienta."),
        ex("¿Puedo publicar la obra entera junto a la reseña?", "No sin permiso", "Reproducirla es distinto de comentarla."),
    ],
    task=T("Escribe una reseña de 90 a 120 palabras de uno de estos textos inventados (acláralo en la reseña): (a) poema «Paradero 14», de Lorena Quiroz: «En el paradero catorce / repito bajito una palabra nueva. / El bus no la entiende, / la señora del lado sonríe. / Llego tarde a la oficina / con la palabra tibia en la boca.»; (b) fragmento de la crónica «Turno de noche», de Felipe Araya, copiado en el primer ejemplo de esta clase. Debe incluir referencia, resumen, una cita breve, opinión con criterio y recomendación.", "«Paradero 14», poema inventado de Lorena Quiroz... Destaco la imagen «con la palabra tibia en la boca» porque...", ["Referencia completa.", "Resumen fiel y cita exacta.", "Opinión con razón sin generalizar."], "Reseña con sus partes.", "Contar el texto sin opinar u opinar sin leer.", "Pedir que compare su cita con el texto, palabra por palabra."),
    reinforce="Completa: autor, título, de qué trata, qué me hizo pensar.",
    extend="Prepara una versión oral de 30 segundos de tu reseña conservando la atribución.",
)

# ---------------------------------------------------------------- 5
PAR = ("Dos poemas inventados sobre la ciudad. De Lorena Quiroz: «En el paradero catorce / repito bajito una palabra nueva». De Nadia Torres: «Subo la música en el balcón: / mi barrio también habla fuerte, / no pide permiso para reírse».")

L(
    OA, 5, materials=MAT,
    use="Aprenderé a contrastar dos voces literarias sin decidir cuál es más indígena, más verdadera o más valiosa.",
    prior=["Sé reconocer el tono de un poema.", "Sé comparar con los mismos criterios."],
    explain=[
        "Dos autorías pueden tratar un mismo tema de formas muy distintas: una en voz baja y otra a carcajadas; una con versos cortos y otra con prosa; una nombrando la lengua y otra sin mencionarla. Esa variedad es justamente lo que muestra una literatura viva.",
        "Para contrastar se usan criterios sobre el texto: tema, voz, tono, imágenes, escenario y forma. Con ellos se describe cada obra y se señalan parecidos y diferencias, siempre con versos como apoyo.",
        "Jerarquizar sería decir que un texto es más auténtico porque habla de la lengua, o menos valioso porque habla de música y balcones. Nadie tiene que demostrar quién es escribiendo sobre ciertos temas. Puedo tener una preferencia, si la presento como mía y con razones literarias, no como una medida de identidad.",
    ],
    vocab=[("tono", "actitud que transmite la voz"), ("escenario", "lugar donde ocurre lo que se dice"), ("forma", "cómo está construido el texto"), ("preferencia", "gusto propio que no obliga a otros")],
    worked=[
        W("Tabla de contraste", PAR, ["Escenario: paradero frente a balcón.", "Tono: íntimo frente a alegre y desafiante.", "Parecido: ambos ocurren en la ciudad."], "Comparten el entorno urbano y difieren en volumen, tono y lo que hace la voz."),
        W("Separar gusto de juicio de identidad", "Alguien dice: «El primero es el verdadero porque habla de la lengua». Corrígelo.", ["Mencionar la lengua es un rasgo del tema.", "No mide la autoría ni la identidad.", "El gusto puede expresarse con razones."], "Puedo preferir el primero por su intimidad, pero ambos son textos de su autora y ninguno es más verdadero."),
    ],
    mistakes=[
        M("Medir un poema por cuántas palabras originarias tiene.", "La calidad y la identidad no se cuentan así.", "Compara voz, imágenes, tono y forma."),
        M("Comparar solo las diferencias.", "También hay puntos en común que ayudan a entender.", "Escribe al menos un parecido."),
    ],
    R=[
        ex("¿Quién escribe sobre el balcón?", "Nadia Torres", "El segundo poema es suyo."),
        ex("La voz de Lorena repite la palabra: A) a gritos B) bajito C) cantando", "B", "El verso dice «bajito»."),
        ex("¿Qué escenario general comparten?", "La ciudad", "Paradero y balcón de barrio son urbanos."),
    ],
    C=[
        ex("El tono del poema de Nadia es: A) alegre y firme B) triste y callado C) neutro como un manual", "A", "Música, risa y no pedir permiso lo muestran."),
        ex("¿Qué imagen del segundo poema personifica al barrio?", "«mi barrio también habla fuerte»", "El barrio recibe una acción humana."),
        ex("Verdadero o falso: si un poema no menciona una lengua, no puede ser de una autora indígena.", "Falso", "La autoría no depende del tema."),
    ],
    A=[
        ex("¿Qué oración compara los dos poemas sin premiar a ninguno? A) Mientras Quiroz habla de lo importante, Torres solo habla de ruido B) Mientras la voz de Quiroz habla bajito, la de Torres suena fuerte C) Mientras Torres se atreve a más, Quiroz apenas se deja escuchar", "B", "Pone ambas en paralelo con rasgos del texto."),
        ex("¿Cuál es un criterio literario? A) apellido de la autora B) tipo de imágenes C) cuánto sabe de su lengua", "B", "Se observa en el texto."),
        ex("¿Cuál reformula sin jerarquía «El de Torres es solo un poema de barrio, no es serio»? A) El de Torres es entretenido, aunque le falta profundidad B) El de Torres usa un tono festivo para hablar del barrio C) El de Torres sirve para reír, pero el otro es el valioso", "B", "Describe en vez de descalificar."),
    ],
    Z=[
        ex("¿Por qué conviene leer varias autorías y no una sola? A) para descubrir cuál de todas representa de verdad a las demás B) para no creer que todas escriben igual C) para elegir los temas que una autora indígena debería tratar", "B", "Una sola voz no representa a todas."),
        ex("«Prefiero el de Quiroz porque me gustan las imágenes pequeñas». ¿Es una jerarquía indebida?", "No, es una preferencia propia con razón literaria", "No juzga identidad ni valor de otros."),
    ],
    D=[
        ex("¿Qué título para una antología con ambos poemas no reduce sus diferencias? A) «Silencios de la ciudad» B) «Maneras de sonar en la ciudad» C) «Fiestas ruidosas de mi barrio»", "B", "Admite tanto la voz baja como la fuerte."),
        ex("¿Qué se necesitaría para afirmar que estos poemas representan la poesía actual de un pueblo? A) que los dos poemas coincidieran en su tema y en su tono B) muchos más textos y un estudio que lo fundamente C) que uno de ellos mencionara de forma expresa una lengua", "B", "La muestra es mínima y además inventada."),
    ],
    context=[ex("Para el recital hay que decidir el orden. Un compañero propone «primero lo auténtico y al final lo otro». ¿Qué propones? A) poner primero los poemas que mencionan una lengua, por ser más propios B) ordenar por tono, sin llamar a unos auténticos C) dejar fuera los poemas sobre música o barrio para evitar la discusión", "B", "Ordena con un criterio del texto.")],
    selfcheck=[
        ex("¿Qué parecido de escenario tienen los poemas de Quiroz y Torres citados en la clase?", "Ambos ocurren en la ciudad", "El contraste mira también lo común."),
        ex("«Prefiero el de Torres porque me gusta su energía»: ¿está presentado como gusto propio o como verdad general?", "Como gusto propio", "El verbo «prefiero» lo atribuye a quien habla."),
        ex("¿Un contraste incluye solo diferencias?", "No, también parecidos", "Contrastar mira lo que une y lo que separa."),
    ],
    task=T("Compara estos dos textos inventados con una tabla de cuatro criterios y escribe una conclusión: Texto de Mauro Lillo: «Cuento monedas, cuento sílabas». Texto de Nadia Torres: «Mi barrio también habla fuerte». Aclara que son solo fragmentos. Alternativa: compara los dos poemas de la clase.", "Parecido: ambos usan acciones cotidianas; diferencia: Lillo presenta una voz que cuenta monedas y sílabas, y Torres, un barrio que habla fuerte.", ["Cuatro criterios literarios.", "Apoyo en palabras del texto.", "Conclusión sin ranking de identidad."], "Tabla y conclusión.", "Declarar ganador por temas.", "Preguntar si la conclusión seguiría valiendo al cambiar el orden de los textos."),
    reinforce="Di con una palabra el tono de cada poema y señala el verso que lo muestra.",
    extend="Escribe cuatro versos inventados sobre tu barrio con un tono distinto a los dos leídos.",
)

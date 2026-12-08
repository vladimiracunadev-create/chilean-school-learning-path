"""Lenguaje y Comunicación EPJA Nivel 3, módulo 4: OAD-14, textos dramáticos (personajes, conflicto, contexto). Obras y autores de ejemplo son inventados."""
from __future__ import annotations

from epja_leco_nb2_common import build

O = "EPJA-LECO-NB3-OAD-14"

F1 = "Escena de ejemplo «El turno». (Casino de una fábrica, de noche.) MARTA: Jefe, mañana no puedo doblar turno. Mi madre tiene hora al médico. SERGIO: (sin mirarla) Todos tienen algo, Marta. El pedido sale el viernes. MARTA: Llevo tres sábados seguidos. SERGIO: (cerrando la carpeta) Tú verás qué te importa más."
F2 = "Escena de ejemplo «La herencia». (Cocina antigua. Sobre la mesa, una caja.) PABLO: Hay que vender la casa. Las cuentas no esperan. INÉS: (abrazando la caja) Aquí están las cartas de mamá. Esta casa no se vende. PABLO: Con recuerdos no se paga la contribución. INÉS: Y con plata no se compra lo que fuimos."
F3 = "Escena de ejemplo «La micro». (Paradero, amanecer.) DON EVARISTO: (mirando su reloj) Cuarenta años saliendo a la misma hora. LUZ: ¿Y si hoy no sube? DON EVARISTO: Me jubilaron. No sé qué hacer en la casa. LUZ: Mi taller necesita a alguien que sepa de motores. DON EVARISTO: (guarda el reloj, despacio) ¿De motores, dijo?"
F4 = "Contexto de ejemplo: la obra «El pozo», del autor inventado R. Salvatierra, se escribió durante una larga sequía en un valle rural. Fragmento: (Patio reseco.) ROSA: El camión del agua no vino. TEO: Mi vecino tiene pozo y riega sus paltos. ROSA: Pídele. TEO: (apretando el balde vacío) Ya le pedí. Me cobró."
F5 = "Escena de ejemplo «La reunión». (Sede vecinal.) CARMEN: La plaza debe tener juegos para los niños. HUGO: Los adultos mayores no tenemos dónde sentarnos. Quiero bancas y sombra. CARMEN: (levantando un plano) No alcanza para todo. HUGO: Entonces decidamos mirando quién usa la plaza en la mañana y quién en la tarde."
F6 = "Escena de ejemplo «El sobre». (Pensión modesta.) NORA: (con un sobre en la mano) Lo encontré en la escalera. Tiene mucho dinero. BETO: Es tu oportunidad. Debes tres meses. NORA: Tiene un nombre escrito: la señora del segundo piso. BETO: Nadie te vio. NORA: (largo silencio) Me vi yo. (Sube la escalera.)"

build(
    O, 1, F1,
    use="Hoy parto de los conflictos de la vida diaria para entender una escena de teatro.",
    prior=["He presenciado o vivido desacuerdos en el trabajo o la casa.", "Reconozco un diálogo escrito.", "Sé que los paréntesis indican acciones."],
    explain=[
        "Una obra dramática está escrita para representarse. No suele tener narrador: conocemos la historia por lo que dicen y hacen los personajes. Las indicaciones entre paréntesis se llaman acotaciones y muestran gestos, lugar o tono.",
        "El conflicto es el choque entre dos deseos, necesidades o ideas. Sin conflicto casi no hay teatro. Ya conoces conflictos así: cuidar a un familiar y cumplir en el trabajo al mismo tiempo, por ejemplo.",
        "Para encontrarlo, pregunta tres cosas: ¿qué quiere un personaje?, ¿qué quiere el otro?, ¿por qué no pueden tener ambas cosas a la vez? Con esas respuestas ya estás analizando, aunque la escena sea muy corta.",
    ],
    vocab=[("obra dramática", "texto escrito para ser representado"), ("acotación", "indicación sobre gestos, lugar o tono"), ("conflicto", "choque entre deseos, necesidades o ideas"), ("escena", "parte breve de una obra con los mismos personajes")],
    worked=[
        ("Nombrar el conflicto", "Escena: «ANA: Quiero estudiar de noche. LUIS: ¿Y quién cuida al abuelo?»", ["Ana quiere estudiar.", "Luis quiere que alguien cuide al abuelo.", "Las dos cosas ocurren a la misma hora."], "Choca el estudio de Ana con el cuidado del abuelo"),
        ("Leer una acotación", "«PEDRO: (mirando al suelo) Claro, no hay problema.»", ["Las palabras aceptan.", "El gesto muestra incomodidad."], "Pedro dice que sí, pero su gesto muestra que no está cómodo"),
    ],
    mistakes=[("Saltarse las acotaciones.", "Pueden mostrar algo distinto de lo que dicen las palabras.", "Léelas e imagina el gesto."), ("Decir que el conflicto es «que hablan».", "Conversar no es conflicto: hace falta un choque de intereses.", "Busca qué quiere cada uno.")],
    T=[
        ("abc", "{F} ¿Dónde ocurre la escena?", "En el casino de una fábrica", "En la consulta de un médico", "En la casa de Marta", "La primera acotación nombra el lugar y la hora."),
        ("{F} ¿Quién tiene hora al médico?", "La madre de Marta", "Marta explica que su madre tiene hora."),
        ("abc", "{F} ¿Qué quiere Sergio?", "Que Marta doble turno", "Que Marta tome vacaciones", "Acompañar a la madre", "Le recuerda que el pedido sale el viernes."),
        ("abc", "{F} ¿Cuál es el conflicto central?", "Cuidar a la madre frente a la exigencia del trabajo", "Elegir qué comer en el casino", "Decidir quién maneja el camión del pedido", "Dos obligaciones chocan en el mismo momento."),
        ("ab", "{F} ¿Qué muestra «(sin mirarla)»?", "Poco interés por lo que ella explica", "Mucha preocupación por su madre", "No mirar a quien habla sugiere indiferencia."),
        ("abc", "{F} ¿Qué dato de Marta apoya su negativa?", "Que lleva tres sábados seguidos", "Que el pedido sale el viernes", "Que él cierra una carpeta", "Muestra que ya ha cedido tiempo antes."),
        ("abc", "{F} La frase «Tú verás qué te importa más» funciona como…", "una presión para que ella ceda", "una felicitación por su esfuerzo", "una pregunta médica", "Insinúa que, si va al médico, no le importa su trabajo."),
        ("abc", "Escena de ejemplo: «RAÚL: Baje la música, mañana madrugo. KEVIN: Es mi cumpleaños.» ¿Cuál es el conflicto?", "El descanso de uno contra la celebración del otro", "La edad de Kevin", "El precio de la música", "Cada uno quiere algo que impide lo del otro."),
        ("abc", "«JULIA: (sonriendo forzada) Qué lindo regalo.» ¿Qué sugiere la acotación?", "Que el regalo quizá no le gusta", "Que está completamente feliz", "Que no recibió nada", "La sonrisa forzada contradice el elogio."),
        ("ab", "{F} ¿Se puede saber con certeza qué hará Marta mañana?", "No: la escena termina antes de que decida", "Sí: acepta doblar el turno", "No hay ninguna línea donde ella responda a la presión final."),
        ("abc", "{F} ¿Por qué se entiende la historia sin narrador?", "Porque diálogos y acotaciones muestran lo que pasa", "Porque Sergio explica todo al público", "Porque la historia no tiene sentido", "En el teatro la información está en lo que se dice y hace."),
        ("abc", "{F} ¿Qué cambio resolvería el conflicto sin anular a nadie?", "Repartir el turno entre quienes puedan ese día", "Que Marta falte sin avisar", "Que Sergio le prohíba ver a su madre", "Cumple el pedido y deja libre a Marta."),
        ("abc", "{F} Alguien dice que Sergio es «malo» y ya. ¿Qué análisis es más completo?", "Presiona porque debe entregar un pedido, aunque ignora a Marta", "Es malo porque se llama Sergio", "No importa lo que quiere cada personaje", "Considera su motivo y también su actitud."),
    ],
    ctx=("abc", "En un taller de teatro del barrio leen: «DUEÑA: El arriendo vence hoy. ARRENDATARIO: Me pagan el lunes.» ¿Qué conflicto representarán?", "El plazo de la dueña contra la fecha de pago", "El color de la fachada", "Quién escribió la obra", "Los dos tienen necesidades con fechas que no coinciden."),
    sc=[("En una obra dramática: ¿qué es el conflicto?", "Un choque entre deseos, necesidades o ideas", "Mueve la acción de la obra."), ("¿Para qué sirven las acotaciones?", "Muestran gestos, lugar y tono", "Completan lo que dicen las palabras."), ("¿Qué tres preguntas ayudan a hallar el conflicto?", "Qué quiere uno, qué quiere el otro y por qué chocan", "Las respuestas permiten nombrar los intereses enfrentados.")],
    op=("{F} Escribe cómo seguirías la escena con tres intervenciones y una acotación.", "MARTA: (respirando hondo) Mi madre no puede ir sola. SERGIO: ¿Quién puede cubrirte? MARTA: Hoy pregunto y le aviso antes de salir.", ["respeta el formato dramático", "mantiene el conflicto o lo resuelve con sentido", "incluye una acotación"], ["una escena breve en el cuaderno"], ["escribirla como relato", "olvidar el nombre de quien habla"], "Pregunta: «¿Qué quiere ahora cada personaje?»."),
    reinforce="Anota un desacuerdo cotidiano inventado y escribe en dos líneas qué quiere cada parte.",
    extend="Reescribe la escena cambiando solo las acotaciones para que Sergio se vea preocupado.",
)

build(
    O, 2, F2,
    use="Hoy aprendo las palabras para analizar: protagonista, antagonista, motivación y tipo de conflicto.",
    prior=["Reconozco el conflicto de una escena.", "Sé leer acotaciones.", "Sé que cada personaje quiere algo."],
    explain=[
        "El protagonista es el personaje principal, quien persigue algo. El antagonista es quien se opone. Antagonista no significa villano: puede tener buenas razones. Cuál es cuál depende de la historia que se sigue.",
        "La motivación es la razón por la que un personaje actúa. A veces la dice y a veces la muestra con un gesto. Caracterizar es describir cómo es: qué dice, qué hace, qué quiere y cómo lo ven los demás.",
        "Un conflicto es externo cuando enfrenta a un personaje con otra persona o con su entorno. Es interno cuando la lucha ocurre dentro de alguien, entre dos cosas que quiere. Una escena puede tener ambos al mismo tiempo.",
    ],
    vocab=[("protagonista", "personaje principal que busca algo"), ("antagonista", "quien se opone a ese objetivo"), ("motivación", "razón que mueve a actuar"), ("caracterizar", "describir a un personaje con pruebas")],
    worked=[
        ("Caracterizar con pruebas", "«OLGA: (contando monedas) Primero el pan, después veremos.»", ["Gesto: cuenta monedas.", "Palabras: pone el pan primero."], "Olga es cuidadosa con el dinero y ordena sus prioridades"),
        ("Interno o externo", "«JORGE: (solo) Si acepto el puesto en el norte, dejo a mi hijo. Si no, no llego a fin de mes.»", ["Nadie discute con él.", "Quiere dos cosas que se estorban."], "Es un conflicto interno"),
    ],
    mistakes=[("Llamar antagonista solo al «malo».", "Antagonista es quien se opone, aunque actúe de buena fe.", "Pregunta a qué objetivo se opone."), ("Describir al personaje con ideas que el texto no muestra.", "Sin prueba es suposición.", "Une cada rasgo con una frase o gesto.")],
    T=[
        ("abc", "{F} ¿Qué quiere Pablo?", "Vender la casa", "Guardar las cartas", "Arreglar la cocina", "Su primera frase dice que hay que venderla."),
        ("{F} ¿Qué hay dentro de la caja?", "Las cartas de la madre", "Inés lo dice mientras abraza la caja."),
        ("abc", "{F} ¿Cuál es la motivación de Pablo?", "Pagar las cuentas pendientes", "Olvidar a su hermana", "Cambiar de muebles", "Argumenta que las cuentas no esperan."),
        ("abc", "{F} ¿Qué mueve a Inés?", "Conservar la memoria de la familia", "Ganar dinero rápido", "Evitar cocinar", "Defiende la casa por las cartas y por lo que fueron."),
        ("ab", "{F} ¿Qué muestra «(abrazando la caja)»?", "Apego a los recuerdos", "Ganas de botarlos", "El gesto de abrazar protege lo que se quiere."),
        ("abc", "{F} Si la historia sigue el deseo de Inés de conservar la casa, Pablo es…", "el antagonista", "el narrador", "el autor", "Se opone al objetivo del personaje que se sigue."),
        ("abc", "{F} El conflicto entre los dos hermanos es principalmente…", "externo, porque enfrenta a dos personas", "interno, porque ninguno habla", "inexistente, porque son familia", "El choque ocurre entre Pablo e Inés."),
        ("abc", "«SARA: (sola, con una carta de aceptación) Quiero ir. Pero ¿y mi padre enfermo?» ¿Qué tipo de conflicto es?", "Interno", "Externo con un vecino", "Entre dos narradores", "Sara lucha entre dos deseos propios."),
        ("abc", "«NICO: (devolviendo el vuelto de más) Se equivocó, casera.» ¿Qué rasgo se puede afirmar con esta prueba?", "Es honrado en esa situación", "Es muy rico", "Odia ir a la feria", "Devolver dinero que no le corresponde muestra honradez."),
        ("abc", "{F} ¿Qué visión de mundo enfrenta la última réplica de Inés con la de Pablo?", "El valor de la memoria frente a la urgencia del dinero", "La vida del campo frente a la del mar", "El deporte frente al estudio", "«Plata» y «lo que fuimos» oponen dos maneras de valorar."),
        ("ab", "{F} Alguien asegura que Pablo no quería a su madre. ¿El texto lo prueba?", "No: solo muestra su preocupación por las cuentas", "Sí: porque propone vender", "Querer vender por necesidad no demuestra falta de cariño."),
        ("abc", "{F} ¿Qué efecto produce que ambos tengan razones?", "El público duda y puede entender las dos posturas", "El público sabe de inmediato quién miente", "La obra deja de tener conflicto", "Dos razones válidas vuelven más complejo el choque."),
        ("abc", "{F} ¿Qué propuesta responde a las dos motivaciones?", "Arrendar una pieza para pagar y conservar la casa", "Quemar las cartas y vender", "No pagar nada y no conversar", "Atiende las cuentas sin perder el lugar de la memoria."),
    ],
    ctx=("abc", "Tu grupo debe presentar a Inés antes de leer la escena. ¿Qué descripción está mejor apoyada?", "«Defiende la casa porque guarda recuerdos de su madre»", "«Es contadora y vive en otro país»", "«No le importa nadie»", "Cada afirmación se comprueba en el diálogo y la acotación."),
    sc=[("¿Qué es el antagonista?", "El personaje que se opone al objetivo del protagonista", "Se opone al objetivo sin ser necesariamente malvado."), ("¿Qué es un conflicto interno?", "Una lucha dentro del mismo personaje", "Enfrenta dos deseos o deberes propios."), ("En teatro: ¿cómo se caracteriza?", "Con lo que el personaje dice, hace y quiere, y lo que otros dicen de él", "Todas las pruebas deben salir del texto.")],
    op=("{F} Elige a Pablo o a Inés y caracterízalo: qué quiere, por qué y una prueba del texto.", "Pablo quiere vender la casa porque le preocupan las cuentas. Prueba: «Con recuerdos no se paga la contribución».", ["nombra el deseo", "explica la motivación", "cita una prueba exacta"], ["tres líneas en el cuaderno"], ["inventar datos", "juzgar sin describir"], "Pregunta: «¿Qué línea del texto te lo muestra?»."),
    reinforce="Escribe una réplica interior de Pablo, sin que Inés lo oiga, que muestre un conflicto interno.",
    extend="Inventa un tercer hermano con otra motivación y escribe su primera intervención.",
)

build(
    O, 3, F3,
    use="Hoy sigo un procedimiento paso a paso para analizar personaje y conflicto.",
    prior=["Distingo protagonista y antagonista.", "Diferencio conflicto interno y externo.", "Apoyo un rasgo con pruebas."],
    explain=[
        "Un buen procedimiento tiene cuatro etapas. Uno: leo la escena completa y las acotaciones. Dos: marco lo que cada personaje dice y hace. Tres: nombro qué quiere y qué se lo impide. Cuatro: redacto una conclusión.",
        "Un personaje puede cambiar dentro de una escena. Compara cómo empieza y cómo termina: una palabra, un silencio o un gesto pueden señalar que algo se movió en su interior.",
        "Organiza las pruebas en una tabla de tres columnas: personaje, lo que dice o hace, lo que eso muestra. Con la tabla, redactar la conclusión resulta más fácil y no dependes de la memoria.",
    ],
    vocab=[("procedimiento", "serie ordenada de pasos"), ("conclusión", "idea final que se desprende de las pruebas"), ("cambio del personaje", "diferencia entre cómo empieza y cómo termina"), ("gesto", "movimiento que comunica algo")],
    worked=[
        ("Llenar la tabla", "«RITA: (rompiendo el formulario) No sirvo para esto.»", ["Personaje: Rita.", "Hace: rompe el formulario.", "Muestra: frustración."], "Rita está frustrada y duda de su capacidad"),
        ("Comparar inicio y final", "«Al inicio: TITO: No pienso llamarlo. Al final: (toma el teléfono) ¿Cuál era el número?»", ["Empieza negándose.", "Termina buscando el número."], "Tito pasa del rechazo a la disposición"),
    ],
    mistakes=[("Sacar la conclusión antes de leer el final.", "El último gesto puede cambiar la interpretación.", "Lee hasta la última acotación."), ("Llenar la tabla solo con frases copiadas.", "Falta decir qué muestra cada una.", "Completa la tercera columna.")],
    T=[
        ("abc", "{F} ¿Dónde y cuándo ocurre?", "En un paradero, al amanecer", "En un taller, de noche", "En una casa, al mediodía", "La acotación inicial lo indica con claridad."),
        ("{F} ¿Cuántos años lleva saliendo a la misma hora?", "Cuarenta", "Don Evaristo lo dice en su primera intervención."),
        ("abc", "{F} ¿Qué le ocurrió a don Evaristo?", "Lo jubilaron", "Perdió su reloj", "Se le pinchó la micro", "Él mismo lo dice: «Me jubilaron»."),
        ("abc", "{F} ¿Cuál es su conflicto principal?", "No sabe qué hacer con su vida sin el trabajo", "No tiene dinero para el pasaje", "Quiere cerrar el taller de Luz", "Su problema nace de la jubilación y la rutina perdida."),
        ("ab", "{F} Ese conflicto es sobre todo…", "interno", "una pelea con Luz", "La dificultad está en él mismo, no en un enfrentamiento."),
        ("abc", "{F} ¿Qué función cumple Luz?", "Le abre una posibilidad nueva", "Se opone a que trabaje", "Narra toda su biografía", "Le cuenta que su taller necesita a alguien."),
        ("abc", "{F} ¿Qué muestra mirar el reloj al comienzo?", "Que sigue atado a su horario de siempre", "Que quiere vender el reloj", "Que no sabe leer la hora", "La costumbre de cuarenta años permanece en el gesto."),
        ("abc", "{F} ¿Qué indica «(guarda el reloj, despacio)»?", "Que empieza a soltar la antigua rutina y a interesarse", "Que está furioso con Luz", "Que se va corriendo al trabajo antiguo", "Junto con su pregunta, sugiere una apertura."),
        ("abc", "Primer paso del procedimiento:", "leer la escena completa con acotaciones", "escribir la conclusión", "elegir quién es el más simpático", "Sin leer todo no hay pruebas suficientes."),
        ("abc", "{F} ¿Qué conclusión se apoya mejor en la escena?", "Evaristo pasa del desconcierto a una curiosidad por algo nuevo", "Evaristo rechaza toda ayuda", "Luz quiere quitarle su pensión", "Su pregunta final muestra un interés nuevo."),
        ("ab", "{F} ¿Está probado que aceptará trabajar en el taller?", "No: solo muestra interés al preguntar", "Sí: ya firmó un acuerdo", "La escena termina con una pregunta, no con un sí."),
        ("abc", "{F} ¿Qué visión sobre la experiencia de las personas mayores sugiere la escena?", "Que su saber sigue siendo útil", "Que ya no pueden aportar", "Que solo deben esperar en el paradero", "Luz valora lo que él sabe de motores."),
        ("abc", "{F} Si Luz no apareciera, ¿qué pasaría con el conflicto?", "Quedaría sin una salida visible en la escena", "Se resolvería de inmediato", "Dejaría de existir la jubilación", "Ella es quien introduce la alternativa."),
    ],
    ctx=("abc", "En un club de adultos mayores representan la escena. ¿Qué indicación daría quien dirige para la última línea?", "Decirla lento, con curiosidad que va creciendo", "Gritarla con rabia", "Decirla riéndose de Luz", "La acotación pide un gesto pausado y la pregunta muestra interés."),
    sc=[("¿Cuáles son las cuatro etapas?", "Leer, marcar dichos y hechos, nombrar deseo y obstáculo, concluir", "Van de la lectura a la interpretación."), ("¿Cómo se detecta un cambio en un personaje?", "Comparando cómo empieza y cómo termina", "Los gestos y las palabras lo señalan."), ("¿Qué columnas tiene la tabla?", "Personaje, lo que dice o hace y lo que muestra", "La tercera columna recoge tu propia interpretación.")],
    op=("{F} Haz la tabla de tres columnas con dos pruebas de don Evaristo y escribe una conclusión.", "Evaristo | mira el reloj | sigue en su rutina. Evaristo | guarda el reloj y pregunta | se interesa. Conclusión: empieza a abrirse a otra etapa.", ["dos filas completas", "interpretación unida a cada prueba", "conclusión que compara inicio y final"], ["una tabla y una conclusión"], ["copiar sin interpretar", "afirmar algo que no ocurre"], "Pregunta: «¿Qué cambió entre la primera y la última línea?»."),
    reinforce="Escribe una escena de dos líneas donde un gesto muestre que alguien cambió de opinión.",
    extend="Imagina el diálogo en el taller una semana después, con cuatro intervenciones.",
)

build(
    O, 4, F4,
    use="Hoy practico con apoyo cómo el contexto en que se escribe y se lee una obra cambia su sentido.",
    prior=["Sé analizar personaje y conflicto.", "Uso pruebas del texto.", "Conozco las cuatro etapas."],
    explain=[
        "El contexto de producción son las circunstancias en que una obra se escribió: la época, el lugar y los problemas de ese momento. No explica todo, pero ayuda a entender por qué el autor puso atención en ciertos conflictos.",
        "El contexto de recepción son las circunstancias de quien lee o ve la obra. Una persona que ha cargado baldes de agua puede leer esta escena de manera distinta a quien nunca vivió un corte.",
        "Ambas lecturas pueden ser válidas si se apoyan en el texto. Para analizar, une tres cosas: lo que dice el fragmento, el momento en que se escribió y lo que tú o tu comunidad reconocen en él.",
    ],
    vocab=[("contexto de producción", "circunstancias en que se escribió la obra"), ("contexto de recepción", "circunstancias de quien lee o la ve"), ("sequía", "tiempo largo con muy poca lluvia"), ("interpretación", "sentido que se construye con pruebas")],
    worked=[
        ("Separar los contextos", "Una obra de ejemplo escrita durante una huelga se lee hoy en una sede vecinal.", ["Producción: la huelga.", "Recepción: la lectura actual en la sede."], "La huelga es contexto de producción; la sede, de recepción"),
        ("Unir texto y contexto", "Obra sobre falta de vivienda escrita en una época de escasez; frase: «Dormimos por turnos».", ["La frase muestra falta de espacio.", "La escasez explica el interés del autor."], "La obra denuncia una carencia propia de su momento"),
    ],
    mistakes=[("Contar la vida del autor en vez de analizar la obra.", "El contexto sirve solo si ilumina el texto.", "Une cada dato con una línea del fragmento."), ("Creer que hay una sola lectura posible.", "Cada lector aporta su experiencia.", "Acepta otras lecturas que tengan pruebas.")],
    T=[
        ("abc", "{F} ¿Cuándo se escribió «El pozo», según la ficha?", "Durante una larga sequía", "Después de una inundación", "En un invierno muy lluvioso", "La ficha lo señala en la primera oración."),
        ("{F} ¿Qué tiene el vecino de Teo?", "Un pozo", "Teo dice que su vecino tiene pozo."),
        ("abc", "{F} ¿Qué hizo el vecino cuando Teo le pidió?", "Le cobró", "Le regaló agua", "Le prestó un camión", "La última frase lo dice claramente."),
        ("abc", "{F} El dato de la sequía corresponde al contexto de…", "producción", "recepción", "escenografía solamente", "Describe las circunstancias de la escritura."),
        ("abc", "Una agricultora lee la obra tras quedarse sin agua este verano. Su experiencia es parte del contexto de…", "recepción", "producción", "autoría", "Son las circunstancias de quien lee."),
        ("ab", "{F} ¿Cuál es el conflicto?", "La necesidad de agua frente a quien la tiene y la cobra", "Una disputa sobre el sabor de las paltas", "Falta agua en una casa y el vecino la vende."),
        ("abc", "{F} ¿Qué muestra «(apretando el balde vacío)»?", "Rabia o impotencia", "Alegría por la cosecha", "Sueño", "El gesto tenso sobre el balde sin agua expresa frustración."),
        ("abc", "{F} ¿Qué contraste revela el problema social?", "Un patio reseco y un vecino que riega paltos", "Un balde y un camión", "Rosa y Teo conversando", "Muestra desigualdad en el acceso al agua."),
        ("abc", "{F} ¿Qué visión de mundo parece cuestionar la obra?", "Que el agua sea solo de quien puede tenerla o pagarla", "Que los vecinos deban saludarse", "Que los camiones lleguen temprano", "El cobro en plena sequía se presenta como conflicto."),
        ("abc", "Dos lectores discrepan: uno ve egoísmo en el vecino; otro, miedo a quedarse sin agua. ¿Qué es correcto?", "Pueden discutirlo, buscando qué muestra el texto", "Solo vale la opinión del primero", "Ninguno puede opinar sin ser autor", "La interpretación admite matices si se apoya en pruebas."),
        ("ab", "{F} ¿El fragmento permite saber por qué el vecino cobró?", "No: el texto no entrega sus razones", "Sí: porque el pozo se secó ayer", "El vecino no habla; cualquier motivo sería suposición."),
        ("abc", "{F} ¿Qué oración une texto y contexto de producción?", "«Escrita en sequía, convierte el balde vacío en el centro del drama»", "«Me gusta porque es corta»", "«El autor tiene un nombre bonito»", "Relaciona un elemento del texto con su época."),
        ("abc", "La obra se representa en un lugar donde sobra la lluvia. ¿Cómo podría el grupo acercarla al público?", "Conectándola con otro bien escaso que ese público conozca", "Eliminando el conflicto", "Cambiando el balde por un paraguas feliz", "Mantiene el conflicto y considera quién la recibe."),
    ],
    ctx=("abc", "En un cabildo vecinal de ejemplo leen la escena antes de conversar sobre el reparto de agua. ¿Qué pregunta ayuda más?", "«¿Qué de esta escena reconocemos en nuestro sector y qué no?»", "«¿Cuántas letras tiene el título?»", "«¿Quién se sabe la escena de memoria?»", "Activa el contexto de recepción y mantiene la comparación abierta."),
    sc=[("¿Qué es el contexto de producción?", "Las circunstancias en que se escribió la obra", "Época, lugar y problemas del momento."), ("¿Qué es el contexto de recepción?", "Las circunstancias de quien lee o ve la obra", "Influye en lo que cada persona reconoce."), ("¿Pueden existir lecturas distintas?", "Sí, si se apoyan en el texto", "La prueba textual permite discutir cada lectura.")],
    op=("{F} Responde en tres líneas: un dato de producción, cómo lo recibes tú y una prueba del texto.", "Se escribió en sequía. A mí me recuerda un corte de agua en un barrio. Prueba: «apretando el balde vacío» muestra impotencia.", ["distingue producción y recepción", "incluye prueba textual", "no exige contar datos personales"], ["tres líneas en el cuaderno"], ["confundir los contextos", "opinar sin texto"], "Pregunta: «¿Ese dato es de cuando se escribió o de cuando lo lees?»."),
    reinforce="Escribe dos listas cortas: datos de producción y de recepción posibles para una obra sobre el desempleo.",
    extend="Redacta una respuesta del vecino que entregue una motivación y cambie la lectura de la escena.",
)

build(
    O, 5, F5,
    use="Hoy aplico el análisis dramático a un conflicto de la comunidad.",
    prior=["Analizo personajes y conflicto.", "Considero el contexto.", "Busco pruebas en el diálogo."],
    explain=[
        "El teatro puede poner en escena problemas de la comunidad: una plaza, una micro, una feria. Mirarlos desde fuera permite entender posturas distintas sin que sea tu propia pelea.",
        "En un conflicto comunitario casi siempre hay necesidades legítimas de ambos lados. Distingue la postura, que es lo que alguien pide, del interés, que es para qué lo pide. «Quiero bancas» es postura; descansar y encontrarse es interés.",
        "Al aplicar el análisis, responde: quiénes participan, qué pide cada uno, para qué, qué obstáculo hay y cómo se mueve la escena. Después puedes proponer un desenlace coherente con lo que sabes de los personajes.",
    ],
    vocab=[("postura", "lo que alguien pide o defiende"), ("interés", "necesidad que hay detrás de la postura"), ("desenlace", "final del conflicto"), ("coherente", "que calza con lo mostrado antes")],
    worked=[
        ("Postura e interés", "«FERIANTE: Quiero el puesto de la esquina.»", ["Pide la esquina: postura.", "Allí pasa más gente: quiere vender más."], "Postura: la esquina. Interés: vender más"),
        ("Un desenlace coherente", "Dos vecinos quieren usar la sede el sábado: uno de mañana, otra de tarde.", ["Las posturas parecían chocar.", "Los horarios no se cruzan."], "Pueden usarla ambos, cada uno en su horario"),
    ],
    mistakes=[("Elegir un bando antes de entender al otro.", "Se pierde parte del conflicto.", "Anota primero lo que pide y necesita cada uno."), ("Inventar un final mágico.", "Un premio inesperado no resuelve con lo que hay en la escena.", "Usa lo que los personajes ya dijeron.")],
    T=[
        ("abc", "{F} ¿Dónde se realiza la conversación?", "En una sede vecinal", "En la plaza misma", "En una oficina bancaria", "La acotación inicial lo indica con claridad."),
        ("{F} ¿Qué levanta Carmen mientras habla?", "Un plano", "La acotación dice que levanta un plano."),
        ("abc", "{F} ¿Cuál es la postura de Carmen?", "La plaza debe tener juegos", "La plaza debe cerrarse", "Solo debe haber árboles frutales", "Es lo que pide en su primera línea."),
        ("abc", "{F} ¿Qué necesidad hay detrás de las bancas y la sombra?", "Que las personas mayores puedan descansar", "Que se vendan más bancas", "Que no entren niños", "Hugo dice que no tienen dónde sentarse."),
        ("ab", "{F} ¿Cuál es el obstáculo que impide dar todo a ambos?", "El presupuesto no alcanza", "No existe la plaza", "Carmen dice que no alcanza para todo."),
        ("abc", "{F} ¿Cómo hace avanzar Hugo la conversación?", "Propone un criterio: quién usa la plaza y cuándo", "Abandona la reunión", "Rompe el plano", "Su última línea ofrece una forma de decidir."),
        ("abc", "{F} ¿El conflicto es principalmente?", "Externo, entre necesidades de dos grupos", "Interno de Carmen", "Con la naturaleza", "Enfrenta lo que piden dos personas por sus grupos."),
        ("abc", "{F} ¿Qué rasgo de Hugo se prueba con su última intervención?", "Busca decidir con información", "Quiere imponer su idea a gritos", "No le interesa el resultado", "Pide mirar quién usa la plaza en cada horario."),
        ("abc", "Escena de ejemplo: «CHOFER: Si paro fuera del paradero me multan. PASAJERA: Mi rodilla no da para caminar.» ¿Qué interés tiene la pasajera?", "No forzar su rodilla", "Multar al chofer", "Cambiar el recorrido para siempre", "Su frase explica la necesidad que la mueve."),
        ("abc", "{F} ¿Qué desenlace es más coherente?", "Instalar algunos juegos y bancas con sombra en una primera etapa", "Un millonario aparece y paga diez plazas", "Carmen y Hugo olvidan que existía la plaza", "Parte de la escasez y atiende ambas necesidades."),
        ("ab", "Alguien afirma que Carmen es enemiga de las personas mayores. ¿Qué respondes?", "El texto no lo muestra: ella defiende juegos y reconoce el límite", "Es verdad, porque pide juegos", "Pedir algo para un grupo no es atacar a otro."),
        ("abc", "{F} ¿Qué visión de mundo favorece el final de la escena?", "Que lo común se decide escuchando y observando necesidades", "Que decide quien habla más fuerte", "Que nunca se llega a acuerdos", "La propuesta de Hugo invita a un criterio compartido."),
        ("abc", "{F} Se agrega una acotación: «(CARMEN baja el plano y se sienta junto a HUGO)». ¿Qué sugiere?", "Disposición a escuchar y acordar", "Que da por perdida la plaza", "Que va a marcharse", "Acercarse y bajar el plano reduce la tensión."),
    ],
    ctx=("abc", "En una empresa de ejemplo, dos turnos discuten por el único casillero amplio. Quieres convertirlo en escena. ¿Qué necesitas definir primero?", "Qué pide cada turno y para qué lo necesita", "El color del telón", "Los aplausos del final", "Sin posturas e intereses no hay conflicto claro."),
    sc=[("¿Qué diferencia postura de interés?", "La postura es lo que se pide; el interés, para qué", "Mirar los intereses abre más soluciones posibles."), ("En una obra dramática: ¿qué es el desenlace?", "El modo en que termina el conflicto", "El final debe calzar con la historia."), ("¿Qué preguntas guían el análisis comunitario?", "Quiénes, qué piden, para qué, obstáculo y avance", "Esas preguntas ordenan la información de la escena.")],
    op=("{F} Escribe un desenlace de cuatro intervenciones, con una acotación, que atienda ambos intereses.", "CARMEN: Veamos los horarios. HUGO: (sacando un cuaderno) En la mañana somos mayores. CARMEN: Bancas con sombra primero. HUGO: Y juegos junto a ellas.", ["considera ambos intereses", "usa formato dramático", "respeta el límite de presupuesto"], ["un desenlace en el cuaderno"], ["dar todo sin considerar el obstáculo", "que solo hable uno"], "Pregunta: «¿Qué necesidad quedó fuera?»."),
    reinforce="Elige un lugar compartido y anota dos posturas distintas con el interés de cada una.",
    extend="Escribe la misma reunión con un tercer personaje, comerciante de la plaza, y su postura.",
)

build(
    O, 6, F6,
    use="Hoy reviso lo logrado analizando una escena nueva con un dilema.",
    prior=["Caracterizo personajes con pruebas.", "Distingo conflictos.", "Relaciono la obra con su recepción."],
    explain=[
        "Un dilema es un conflicto interno en que cualquier opción tiene un costo. Lo que un personaje decide, especialmente cuando nadie lo mira, revela mucho de cómo es.",
        "Un análisis completo incluye: conflicto y su tipo, caracterización de los personajes con pruebas, el cambio o decisión, y una reflexión sobre la visión de mundo. No hace falta escribir mucho; hace falta unir las piezas.",
        "Para revisar tu avance, marca cada parte en tu respuesta. Si falta la prueba, agrégala. Si solo contaste lo que pasa, añade qué significa. Elige una cosa para repasar.",
    ],
    vocab=[("dilema", "decisión difícil donde toda opción cuesta algo"), ("resumir", "contar lo principal en pocas palabras"), ("analizar", "explicar cómo y por qué, con pruebas"), ("silencio dramático", "pausa que comunica en escena")],
    worked=[
        ("Resumen o análisis", "«Nora halla un sobre y decide devolverlo» frente a «Su decisión muestra que su conciencia pesa más que su deuda».", ["La primera cuenta el hecho.", "La segunda explica su sentido."], "La segunda oración es análisis"),
        ("Un dilema", "«LEO: Si digo la verdad, despiden a mi amigo. Si callo, culpan a otro.»", ["Dos opciones.", "Ambas dañan a alguien."], "Es un dilema: conflicto interno con costo en cada salida"),
    ],
    mistakes=[("Responder solo con el argumento de la escena.", "Contar no explica el sentido.", "Agrega qué revela cada decisión."), ("Juzgar a Beto sin mirar su argumento.", "Su preocupación por la deuda es parte del conflicto.", "Describe su motivación antes de opinar.")],
    T=[
        ("abc", "{F} ¿Dónde encontró Nora el sobre?", "En la escalera", "En la cocina", "En el paradero", "Ella misma lo dice al comienzo."),
        ("{F} ¿Cuántos meses debe Nora?", "Tres", "Beto lo recuerda: «Debes tres meses»."),
        ("abc", "{F} ¿De quién parece ser el dinero?", "De la señora del segundo piso", "De Beto", "Del dueño de un taller", "El nombre escrito en el sobre lo indica."),
        ("abc", "{F} ¿Qué dilema vive Nora?", "Pagar su deuda con dinero ajeno o devolverlo y seguir debiendo", "Subir en ascensor o por la escalera", "Escribir una carta o llamar", "Cada opción tiene un costo para ella."),
        ("ab", "{F} ¿Qué papel cumple Beto en el conflicto?", "Empuja hacia quedarse con el dinero", "Insiste en llamar a la dueña", "Le presenta razones para no devolverlo."),
        ("abc", "{F} ¿Qué indica «(largo silencio)»?", "Que Nora está luchando consigo misma antes de decidir", "Que olvidó su parte", "Que Beto salió de la pieza", "La pausa muestra la tensión interna."),
        ("abc", "{F} ¿Qué significa «Me vi yo»?", "Que su conciencia es testigo aunque nadie más mire", "Que hay un espejo en la escalera", "Que Beto no ve bien", "Responde a «Nadie te vio» con su propio juicio."),
        ("abc", "{F} ¿Cómo sabemos su decisión?", "Por la acotación final: sube la escalera", "Porque un narrador la explica", "Porque Beto la felicita", "El movimiento hacia el segundo piso muestra que va a devolverlo."),
        ("abc", "{F} ¿Qué rasgo de Nora queda mejor probado?", "Honradez a pesar de la necesidad", "Riqueza escondida", "Indiferencia por todo", "Decide devolverlo aunque ella misma debe dinero."),
        ("abc", "{F} ¿Cuál es una oración de análisis y no de resumen?", "«El silencio muestra cuánto le cuesta hacer lo correcto»", "«Nora encuentra un sobre»", "«Beto habla de la deuda»", "Explica el sentido de un recurso de la escena."),
        ("ab", "{F} ¿Es acertado decir que a Nora no le importa su deuda?", "No: el silencio sugiere que le pesa", "Sí: porque sube rápido", "La pausa larga muestra que evaluó el costo."),
        ("abc", "{F} Una lectora que ha pasado apuros económicos entiende mejor a Beto. ¿Qué concepto lo explica?", "El contexto de recepción", "El contexto de producción", "La acotación", "Su experiencia influye en cómo lee."),
        ("abc", "{F} ¿Qué visión de mundo sugiere el final?", "Que obrar bien no depende de que alguien vigile", "Que la necesidad lo justifica todo", "Que no conviene tener vecinos", "La respuesta y el gesto lo muestran."),
    ],
    ctx=("abc", "En un curso de ejemplo piden explicar por qué la escena genera discusión. ¿Qué respuesta es mejor?", "«Porque la deuda de Nora es real y devolver el sobre le cuesta»", "«Porque ocurre en una pensión»", "«Porque tiene dos personajes»", "El costo de la decisión es lo que permite debatir."),
    sc=[("En una obra dramática: ¿qué es un dilema?", "Una decisión en que toda opción tiene un costo", "Es una forma de conflicto interno."), ("¿En qué se distinguen resumir y analizar?", "Resumir cuenta; analizar explica con pruebas", "El análisis además dice qué significa eso."), ("¿Qué partes tiene un análisis completo?", "Conflicto, personajes con pruebas, decisión y reflexión", "Esas partes se unen en pocas líneas.")],
    op=("{F} Escribe un análisis de cinco líneas y termina con algo que quieras repasar.", "Nora vive un dilema interno. Beto la empuja por la deuda. El silencio muestra su duda. Sube la escalera: es honrada. Quiero repasar el contexto.", ["nombra el conflicto", "usa dos pruebas", "reflexiona sobre la decisión"], ["un párrafo en el cuaderno"], ["solo resumir", "no citar acotaciones"], "Pregunta: «¿Qué revela lo que hace cuando nadie la mira?»."),
    reinforce="Marca en tu análisis las pruebas y agrega una si falta en alguna afirmación.",
    extend="Escribe la escena que ocurre en el segundo piso, con acotaciones que muestren lo que siente Nora.",
)

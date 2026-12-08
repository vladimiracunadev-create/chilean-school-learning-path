"""Lenguaje y Comunicación EPJA Nivel 3 (7.º y 8.º), módulo 4: OAD-13, mensajes publicitarios y estereotipos. Marcas, avisos y personas son inventados y se leen en papel."""
from __future__ import annotations

from epja_leco_nb2_common import build

O = "EPJA-LECO-NB3-OAD-13"

F1 = "Aviso de ejemplo en un paradero: «Detergente Brillo Sur. Mamá, que tu familia salga impecable. Tú puedes con todo.» Foto descrita: una mujer sonríe y carga ropa; en el sillón, un hombre y dos hijos miran el televisor."
F2 = "Aviso de ejemplo: «Taladro Roble. Hecho para hombres de verdad. Potencia que ellos entienden.» Foto descrita: un hombre musculoso perfora un muro; una mujer, detrás, lo mira con admiración y sostiene una taza."
F3 = "Aviso radial de ejemplo, transcrito: LOCUTOR: (voz alegre) ¿Cansado de que tu abuelo no entienda su teléfono? Llega FonoFácil, tan simple que hasta un abuelo puede usarlo. VOZ DE ANCIANO: (confundido) ¿Y dónde se aprieta? LOCUTOR: ¡FonoFácil, de la tienda Austral!"
F4 = "Aviso de ejemplo de un banco inventado: «Crédito Cumbre. El hombre de éxito no espera: compra su auto hoy.» Foto descrita: un joven de traje junto a un auto rojo; tres mujeres lo miran. Abajo, en letra muy pequeña: «Sujeto a evaluación. Ver condiciones.»"
F5 = "Aviso de ejemplo de un municipio inventado: «Taller de cocina para todos. Aprende, comparte y ahorra. Martes en la sede vecinal.» Foto descrita: un hombre mayor amasa, una joven pica verduras y una mujer en silla de ruedas prueba y sazona la sopa."
F6 = "Aviso de ejemplo: «Crema Aurora. Que no se te note la edad. Una mujer bella no tiene arrugas.» Foto descrita: una mujer joven, de piel lisa, mira con preocupación un espejo."

build(
    O, 1, F1,
    use="Hoy parto de los avisos que veo a diario y descubro qué quieren lograr y a quién muestran.",
    prior=["Reconozco un aviso en la calle, la radio o el teléfono.", "Sé que un aviso quiere vender o convencer.", "Puedo contar qué muestra una foto."],
    explain=[
        "Un mensaje publicitario intenta que hagas algo: comprar un producto, usar un servicio o asistir a una actividad. Ese es su propósito. La persona a quien se dirige se llama destinatario. Ya ves avisos en micros, ferias y teléfonos; ahora los vamos a mirar con calma.",
        "Un aviso usa recursos lingüísticos, que son las palabras, y recursos no lingüísticos, como fotos, colores, tamaño de letra o música. Los dos trabajan juntos. A veces la foto dice algo que el texto no dice con claridad.",
        "Un estereotipo es una idea simplificada sobre un grupo de personas, repetida como si todas fueran iguales. Para encontrarlo, pregunta: quién hace cada cosa, quién descansa y quién decide. Después compara esa imagen con la vida real que conoces.",
    ],
    vocab=[("publicidad", "mensaje que busca que compres o hagas algo"), ("destinatario", "persona o grupo a quien se dirige el mensaje"), ("estereotipo", "idea simplificada y repetida sobre un grupo"), ("recurso no lingüístico", "foto, color, sonido u otro elemento que no es palabra")],
    worked=[
        ("Encontrar el propósito", "Aviso de ejemplo: «Pan Alborada, recién horneado. Pasa antes de tu turno.»", ["Nombra un producto: pan.", "Pide una acción: «pasa».", "Habla a quien trabaja por turnos."], "Quiere que trabajadores compren pan antes de entrar al turno"),
        ("Mirar quién hace qué", "Foto descrita en un aviso: una mujer lava platos mientras un hombre lee el diario.", ["Ella hace la tarea del hogar.", "Él descansa.", "La imagen repite que la casa es asunto de mujeres."], "Hay un estereotipo de género sobre las tareas del hogar"),
    ],
    mistakes=[("Mirar solo las palabras del aviso.", "La foto también comunica y puede traer el estereotipo.", "Lee el texto y describe después quién aparece y qué hace."), ("Creer que si algo se repite mucho en avisos, es verdad.", "La publicidad simplifica para vender rápido.", "Compara con personas reales que conoces.")],
    T=[
        ("abc", "{F} ¿Qué producto se anuncia?", "Un detergente", "Un televisor", "Un sillón", "El nombre del aviso dice «Detergente Brillo Sur» al comienzo."),
        ("abc", "{F} ¿A quién le habla directamente el texto?", "A la madre de familia", "Al hombre del sillón", "A los dos hijos", "El aviso empieza con la palabra «Mamá» y la trata de tú."),
        ("{F} Según la foto, ¿quién carga la ropa?", "La mujer", "La descripción dice que la mujer sonríe y carga ropa."),
        ("abc", "{F} ¿Cuál es el propósito del aviso?", "Lograr que se compre el detergente", "Informar un horario de buses", "Contar la historia de una familia", "Un aviso con marca de producto busca que la gente lo compre."),
        ("ab", "{F} ¿Qué recurso es no lingüístico?", "La foto de la mujer sonriendo", "La frase «Tú puedes con todo»", "La foto no usa palabras para comunicar su idea."),
        ("abc", "{F} ¿Qué estereotipo aparece?", "Que lavar la ropa es tarea de la madre", "Que los detergentes son siempre caros", "Que nadie debe mirar televisión", "Ella trabaja y los demás descansan: se repite un rol de género."),
        ("abc", "Aviso de ejemplo: «Bebida Faro: para los amigos que saben de fútbol.» La foto muestra solo hombres. ¿Qué idea simplificada transmite?", "Que el fútbol es un interés de hombres", "Que el fútbol se juega de noche", "Que los amigos deben ahorrar", "Solo muestra hombres como quienes saben de fútbol, y eso generaliza."),
        ("ab", "Aviso de ejemplo: «Ferretería Pino: abierto de 9 a 18 h.» Sin fotos. ¿Contiene un estereotipo sobre personas?", "No: solo entrega un dato de horario", "Sí: toda ferretería excluye mujeres", "El texto no describe ni muestra a ningún grupo de personas."),
        ("abc", "Para vender pañales, un aviso muestra solo madres mudando bebés. ¿Qué cambio reduce el estereotipo?", "Mostrar también padres y abuelos mudando", "Usar letras más grandes y brillantes", "Subir el volumen de la música", "Mostrar distintas personas cuidando rompe la idea de que solo cuida la madre."),
        ("abc", "{F} Alguien dice: «El aviso halaga a la mujer, así que no tiene nada discutible». ¿Qué respuesta analiza mejor?", "El halago igual le asigna a ella sola todo el trabajo", "Todo halago es siempre una mentira publicitaria", "No se puede opinar sobre un aviso de paradero", "Decir «tú puedes con todo» presenta la sobrecarga como algo admirable."),
        ("ab", "Una compañera afirma que los estereotipos solo existen en la publicidad. ¿Es correcto?", "No: también circulan en conversaciones, series y chistes", "Sí: fuera de los avisos nadie generaliza", "Cualquier idea simplificada sobre un grupo puede aparecer en muchos lugares."),
        ("abc", "{F} ¿Qué versión conserva el producto y quita el rol fijo?", "«Brillo Sur: la ropa de la casa la cuidamos entre todos»", "«Mamá, ahora lavas todavía más rápido»", "«Señora, su marido merece camisas blancas»", "Reparte la tarea sin asignarla a una sola persona."),
        ("abc", "Dos avisos de ejemplo venden la misma olla. Uno dice «para ella»; el otro, «para quien cocina». ¿Cuál es la diferencia principal?", "El segundo no define quién cocina según su sexo", "El segundo informa un precio menor", "El primero se dirige a más personas", "«Quien cocina» incluye a cualquier persona y no repite un rol."),
    ],
    ctx=("abc", "En la sala de espera de un consultorio hay un afiche de ejemplo: «Papá también lleva a los niños a control». ¿Qué busca?", "Cuestionar que los controles sean solo cosa de la madre", "Vender un medicamento para niños", "Prohibir que las madres acompañen", "La palabra «también» amplía el rol de cuidado a los padres."),
    sc=[("En publicidad: ¿qué es un estereotipo?", "Una idea simplificada y repetida sobre un grupo de personas", "Presenta a todo un grupo como si fuera igual."), ("¿Qué dos tipos de recursos usa un aviso?", "Lingüísticos y no lingüísticos", "Palabras por un lado, imágenes y sonidos por otro."), ("¿Qué pregunta ayuda a detectar un rol fijo?", "Quién trabaja, quién descansa y quién decide", "Repartir las acciones deja ver la idea que se repite.")],
    op=("{F} Escribe tres o cuatro líneas: qué quiere vender, qué estereotipo ves y qué opinas.", "Quiere vender detergente. Muestra que la ropa es tarea de la mamá. No me parece justo, porque en una casa todos usan ropa.", ["nombra el propósito", "identifica el estereotipo con una prueba del aviso", "da una opinión con razón"], ["un comentario breve en el cuaderno"], ["opinar sin citar el aviso", "confundir producto con estereotipo"], "Pregunta: «¿Qué parte del texto o de la foto prueba lo que dices?»."),
    reinforce="Inventa un aviso de pan sin que ninguna tarea quede asignada solo a hombres o solo a mujeres.",
    extend="Escribe dos estereotipos que hayas oído sobre un oficio y, junto a cada uno, un caso que lo contradiga.",
)

build(
    O, 2, F2,
    use="Hoy aprendo a nombrar las partes de un aviso y a distinguir estereotipo de prejuicio.",
    prior=["Sé que un aviso tiene propósito y destinatario.", "Reconozco una idea repetida sobre un grupo.", "Puedo separar texto e imagen."],
    explain=[
        "Un aviso suele tener un eslogan, que es una frase corta y fácil de recordar. También tiene el nombre del producto o marca, una imagen y, a veces, letra pequeña con condiciones. Cada parte cumple una función.",
        "Estereotipo y prejuicio no son lo mismo. El estereotipo es la idea simplificada: «las mujeres no entienden de herramientas». El prejuicio es el juicio que se hace antes de conocer a alguien, por ejemplo desconfiar de una maestra eléctrica sin haber visto su trabajo.",
        "La publicidad usa estereotipos porque se entienden rápido. El problema es que, repetidos, pueden influir en cómo nos vemos y en qué creemos que podemos hacer. Analizar no es dejar de comprar: es darse cuenta de lo que el mensaje supone.",
    ],
    vocab=[("eslogan", "frase breve y pegajosa de un aviso"), ("prejuicio", "juicio que se hace sin conocer a la persona"), ("recurso lingüístico", "las palabras y la forma de usarlas"), ("visión de mundo", "manera de entender cómo son o deberían ser las cosas")],
    worked=[
        ("Separar las partes", "Aviso de ejemplo: «Colchones Nube. Duerme como mereces.» Foto de una cama.", ["Marca y producto: colchones Nube.", "Eslogan: «Duerme como mereces».", "Imagen: una cama."], "Nube es la marca; «Duerme como mereces» es el eslogan"),
        ("Estereotipo o prejuicio", "Frases: «Los jóvenes son flojos» y «No contrato a este joven: seguro llega tarde».", ["La primera generaliza sobre un grupo.", "La segunda juzga a una persona sin conocerla."], "La primera es estereotipo; la segunda muestra prejuicio"),
    ],
    mistakes=[("Llamar eslogan a todo el texto del aviso.", "El eslogan es solo la frase breve que se quiere fijar en la memoria.", "Busca la frase que se podría repetir como lema."), ("Pensar que un estereotipo positivo no encasilla.", "Decir que un grupo siempre es fuerte o cariñoso también le impone un rol.", "Pregunta qué pasa con quien no calza.")],
    T=[
        ("abc", "{F} ¿Cuál es el nombre del producto?", "Taladro Roble", "Muro firme", "Hombres de verdad", "Es la marca inventada que abre el aviso."),
        ("abc", "{F} ¿Qué frase funciona como eslogan?", "Hecho para hombres de verdad", "Un hombre perfora un muro", "Sostiene una taza", "Es la frase breve del texto pensada para recordarse."),
        ("{F} ¿Qué objeto sostiene la mujer en la foto?", "Una taza", "La descripción indica que ella mira y sostiene una taza."),
        ("ab", "{F} ¿Qué papel da la imagen a la mujer?", "Espectadora que admira", "Experta que enseña a perforar", "Ella no usa la herramienta: solo mira al hombre."),
        ("abc", "{F} La expresión «hombres de verdad» supone que…", "hay una sola forma correcta de ser hombre", "los taladros son de madera de roble", "cualquier persona puede perforar", "Si existen hombres «de verdad», otros quedarían como menos hombres."),
        ("abc", "¿Cuál de estas frases es un estereotipo?", "«Las personas mayores no aprenden cosas nuevas»", "«Mi vecina aprendió computación este año»", "«El curso de computación es los lunes»", "Generaliza una incapacidad a todo un grupo de personas."),
        ("abc", "¿Cuál situación muestra un prejuicio?", "Negar ayuda técnica a una mujer sin probar si sabe", "Pedir a todos los postulantes la misma prueba", "Leer el manual antes de usar un taladro", "Se la juzga por ser mujer antes de conocer su trabajo."),
        ("abc", "Aviso de ejemplo: «Mochilas Ruta: aguantan lo que tú aguantas.» ¿Qué recurso lingüístico destaca?", "La repetición del verbo aguantar", "Una rima entre dos nombres propios", "Una lista de precios en columnas", "«Aguantan» y «aguantas» repiten el verbo para unir mochila y persona."),
        ("ab", "En un aviso, la marca aparece enorme y las condiciones muy pequeñas. ¿Para qué sirve esa diferencia?", "Para que se note la oferta y pasen inadvertidas las condiciones", "Para que las condiciones se lean primero", "El tamaño de la letra dirige la mirada hacia lo que conviene al anunciante."),
        ("abc", "{F} ¿Qué efecto podría tener ver muchos avisos así?", "Que algunas mujeres duden de que las herramientas sean para ellas", "Que los muros se vuelvan más difíciles de perforar", "Que nadie vuelva a tomar café en casa", "Los roles repetidos influyen en lo que las personas creen poder hacer."),
        ("abc", "Alguien dice: «Es solo un aviso, no influye en nada». ¿Qué réplica es mejor?", "Repetido muchas veces, puede reforzar lo que creemos normal", "Influye siempre y de igual modo en todo el mundo", "Solo influye si el producto es muy caro", "Matiza: habla de posibilidad y repetición, sin exagerar."),
        ("abc", "{F} ¿Qué eslogan nuevo evita encasillar?", "«Roble: potencia para quien construye»", "«Roble: ni tu señora podrá usarlo»", "«Roble: para varones con carácter»", "Describe una actividad sin indicar el sexo de quien la hace."),
        ("abc", "Aviso de ejemplo: «Las abuelas siempre cocinan con amor. Prefiera Harina Sol.» ¿Qué se puede afirmar?", "Es un estereotipo amable que igual fija un rol", "No es estereotipo porque dice algo bonito", "Es un prejuicio contra la harina", "Aunque suene positivo, supone que toda abuela cocina."),
    ],
    ctx=("abc", "En una empresa de ejemplo reparten un volante: «Curso de soldadura para muchachos fuertes». Una compañera quiere inscribirse. ¿Qué observación ayuda a mejorarlo?", "Cambiarlo por «para quienes quieran aprender a soldar»", "Agregar un dibujo de pesas", "Escribir «muchachos» en rojo", "La nueva frase invita sin excluir por sexo ni apariencia."),
    sc=[("¿Qué es un eslogan?", "Una frase breve para recordar el producto o la idea", "Funciona como lema del mensaje publicitario."), ("¿En qué se distinguen estereotipo y prejuicio?", "El estereotipo es la idea general; el prejuicio juzga sin conocer", "Uno simplifica al grupo y el otro adelanta un juicio."), ("En Lenguaje: ¿qué es la visión de mundo de un aviso?", "La idea de cómo deberían ser las cosas que el mensaje supone", "Se descubre mirando lo que presenta como normal.")],
    op=("{F} Haz una tabla con tres filas: eslogan, imagen y estereotipo. Complétala y agrega una frase con tu opinión.", "Eslogan: «Hecho para hombres de verdad». Imagen: él usa el taladro y ella mira. Estereotipo: las herramientas son de hombres. Opino que excluye a muchas trabajadoras.", ["las tres filas están completas", "el estereotipo se apoya en texto o imagen", "la opinión tiene una razón"], ["una tabla y una frase en el cuaderno"], ["copiar el eslogan como estereotipo", "no mirar la imagen"], "Pregunta: «¿Quién queda fuera de este mensaje?»."),
    reinforce="Escribe un par de frases: un estereotipo sobre los vecinos de un barrio y un prejuicio que podría nacer de él.",
    extend="Crea un eslogan para una herramienta que invite a cualquier persona y describe la foto que lo acompañaría.",
)

build(
    O, 3, F3,
    use="Hoy sigo cuatro pasos para analizar un aviso que se escucha.",
    prior=["Distingo estereotipo y prejuicio.", "Reconozco el eslogan de un aviso.", "Sé que el tono de voz comunica algo."],
    explain=[
        "En un aviso oral no hay fotos, pero hay voces, tono, música y efectos. Si lo lees transcrito, las indicaciones entre paréntesis te dicen cómo suena. Una voz confundida o burlona transmite una idea sobre esa persona.",
        "El análisis puede seguir cuatro pasos. Primero, identifico qué se ofrece y a quién. Segundo, reviso palabras y sonidos. Tercero, nombro el estereotipo con una prueba del aviso. Cuarto, opino sobre sus efectos y digo qué visión de mundo promueve.",
        "Una buena prueba es una cita: las palabras exactas del aviso, entre comillas. Sin prueba, la opinión se queda en impresión. Con prueba, otra persona puede revisar el mensaje y conversar contigo, aunque no piense igual.",
    ],
    vocab=[("tono", "manera de hablar que muestra una actitud"), ("cita", "copia exacta de palabras, entre comillas"), ("efecto", "lo que el mensaje provoca en quien lo recibe"), ("transcripción", "lo que se oye, puesto por escrito")],
    worked=[
        ("Paso 1 y 2", "Aviso oral de ejemplo: VOZ: (susurrando) Señora, su cocina la delata. Use LimpiaMax.", ["Se ofrece un limpiador a una señora.", "El susurro suena como un secreto vergonzoso."], "El tono busca que ella sienta vergüenza si no compra"),
        ("Paso 3 y 4", "El mismo aviso de LimpiaMax.", ["Prueba: «Señora, su cocina la delata».", "Estereotipo: la limpieza define a la mujer.", "Efecto: puede generar culpa."], "Promueve que la cocina limpia es responsabilidad y examen de la mujer"),
    ],
    mistakes=[("Ignorar las indicaciones de voz de la transcripción.", "En un aviso oral el tono es parte del mensaje.", "Lee los paréntesis e imagina cómo suena."), ("Opinar sin ninguna cita.", "Nadie puede comprobar de dónde sale la idea.", "Copia entre comillas las palabras que te hicieron pensarlo.")],
    T=[
        ("abc", "{F} ¿Qué se ofrece?", "Un teléfono llamado FonoFácil", "Un curso para abuelos", "Una tienda de botones", "El locutor anuncia FonoFácil como solución al problema."),
        ("abc", "{F} ¿A quién se dirige el locutor?", "A quien tiene un abuelo", "Al anciano que habla", "Al dueño de la tienda", "Pregunta por «tu abuelo», así que habla con el nieto o la nieta."),
        ("{F} ¿Con qué tono habla la voz de anciano?", "Confundido", "La indicación entre paréntesis dice «confundido»."),
        ("abc", "{F} ¿Qué cita prueba mejor el estereotipo?", "«Hasta un abuelo puede usarlo»", "«De la tienda Austral»", "«Llega FonoFácil»", "La palabra «hasta» supone que un abuelo es el menos capaz."),
        ("ab", "{F} ¿Qué función cumple la voz confundida?", "Reforzar que las personas mayores no entienden la tecnología", "Explicar cómo se enciende el teléfono", "No da instrucciones: representa al mayor como alguien perdido."),
        ("abc", "{F} ¿Cuál es el estereotipo?", "Las personas mayores son torpes con la tecnología", "Los nietos siempre venden teléfonos", "Las tiendas no explican nada", "Se generaliza una dificultad a todo un grupo de edad."),
        ("abc", "Primer paso del análisis de un aviso:", "identificar qué se ofrece y a quién", "dar una opinión definitiva", "inventar un nuevo eslogan", "Antes de juzgar hay que saber qué se anuncia y para quién."),
        ("abc", "Aviso oral de ejemplo: VOZ INFANTIL: Mi papá no sabe peinarme. LOCUTORA: ¡Que lo haga mamá con Gel Dulce! ¿Qué estereotipo contiene?", "Que los padres no saben cuidar a sus hijos", "Que el gel sirve solo de noche", "Que los niños no hablan", "Presenta al padre como incapaz y deriva el cuidado a la madre."),
        ("ab", "En un aviso de ejemplo suena música heroica cuando habla un hombre y música tierna cuando habla una mujer. ¿Qué logra la música?", "Asignar fuerza a uno y delicadeza a la otra", "Informar el precio con claridad", "La música es un recurso no lingüístico que refuerza roles."),
        ("abc", "{F} ¿Qué efecto podría producir en una persona mayor que lo escucha?", "Sentir que se espera de ella que no entienda", "Aprender de inmediato a usar el teléfono", "Saber dónde queda cada botón", "La burla puede desanimar a quien quiere aprender."),
        ("abc", "{F} ¿Cuál es la mejor conclusión del análisis?", "Vende facilidad a costa de mostrar torpes a los mayores", "Es un aviso largo porque tiene dos voces", "No dice nada, ya que no tiene fotos", "Une lo que se ofrece con el estereotipo usado para venderlo."),
        ("abc", "{F} ¿Qué frase vende la facilidad sin burlarse de nadie?", "«FonoFácil: letras grandes y pasos claros para quien lo quiera»", "«FonoFácil: hecho para quienes ya no entienden»", "«FonoFácil: tan simple que no hay que pensar, abuelito»", "Describe cualidades del equipo sin etiquetar a un grupo."),
        ("abc", "Dos personas analizan el aviso. Una dice «me cayó mal». Otra dice «usa “hasta un abuelo”, que lo trata de menos capaz». ¿Por qué es mejor la segunda?", "Entrega una cita y explica lo que supone", "Es más corta que la primera", "Evita dar cualquier opinión", "La cita permite comprobar el razonamiento."),
    ],
    ctx=("abc", "En la radio comunal quieren grabar un aviso de ejemplo para un taller digital de adultos. ¿Qué guion respeta mejor a quienes participan?", "«Trae tus dudas: aquí se aprende a tu ritmo»", "«Si ni sabes prender el celular, ven»", "«Para que tus hijos no se avergüencen más»", "Invita sin burlarse y reconoce que cada persona aprende a su ritmo."),
    sc=[("¿Cuáles son los cuatro pasos?", "Qué y a quién; palabras y sonidos; estereotipo con prueba; efecto y opinión", "Van de lo observable a la valoración."), ("¿Para qué sirve una cita en el análisis?", "Para probar de dónde sale la idea", "Permite que otra persona revise el mensaje."), ("¿Qué recursos propios tiene un aviso oral?", "Voz, tono, música y efectos", "Se escuchan y no necesitan imagen.")],
    op=("{F} Aplica los cuatro pasos en cuatro líneas numeradas.", "1) Ofrece un teléfono a nietos. 2) Voz alegre contra voz confundida. 3) «Hasta un abuelo»: mayores torpes. 4) Puede desanimarlos; promueve que aprender es cosa de jóvenes.", ["sigue los cuatro pasos", "incluye una cita exacta", "explica un efecto posible"], ["cuatro líneas numeradas"], ["saltarse la prueba", "opinar antes de describir"], "Pregunta: «¿Qué oyó quien escucha y qué concluiste tú?»."),
    reinforce="Escribe una transcripción de aviso de dos voces para vender pan, con una indicación de tono en cada una.",
    extend="Reescribe el aviso de FonoFácil para que la persona mayor sea quien enseña a usarlo.",
)

build(
    O, 4, F4,
    use="Hoy practico el análisis completo con apoyo, mirando eslogan, foto y letra pequeña.",
    prior=["Conozco los cuatro pasos del análisis.", "Sé citar palabras del aviso.", "Sé que la foto también comunica."],
    explain=[
        "Practicar con apoyo significa tener una guía a la vista mientras analizas. Usa esta: producto y destinatario, palabras clave, imagen, estereotipo, letra pequeña, opinión. Puedes marcar cada punto cuando lo respondas.",
        "Muchos avisos no venden solo un objeto: venden una idea de éxito, felicidad o belleza. La frase «el hombre de éxito» une tener un auto con valer como persona. Nombrar esa asociación te ayuda a decidir con más calma.",
        "La letra pequeña suele limitar la promesa grande. «Sujeto a evaluación» significa que no todas las personas recibirán el crédito. Aquí solo leemos un ejemplo; para un crédito real, pide la información completa a la institución y revisa la norma vigente.",
    ],
    vocab=[("asociación", "unión de dos ideas, como auto y éxito"), ("letra pequeña", "condiciones escritas en tamaño reducido"), ("sujeto a evaluación", "se otorga solo si se aprueba una revisión"), ("promesa publicitaria", "beneficio que el aviso ofrece o sugiere")],
    worked=[
        ("Descubrir la asociación", "Aviso de ejemplo: «Reloj Lince: llega primero quien lo usa.»", ["Producto: un reloj.", "Idea unida: ganar a los demás.", "El reloj no hace llegar primero a nadie."], "Asocia el reloj con ser un ganador"),
        ("Contrastar promesa y condición", "Aviso de ejemplo: «¡Internet gratis!» y abajo: «solo el primer mes».", ["Promesa grande: gratis.", "Condición: un mes.", "Después habrá cobro."], "No es gratis en forma permanente"),
    ],
    mistakes=[("Creer la frase grande sin leer lo de abajo.", "La condición puede cambiar el sentido de la oferta.", "Lee todo el aviso antes de opinar."), ("Decir que la foto «no significa nada».", "Quién aparece y quién mira construye una idea de éxito.", "Describe las posiciones y las miradas.")],
    T=[
        ("abc", "{F} ¿Qué se ofrece?", "Un crédito", "Un traje", "Una evaluación", "El aviso nombra «Crédito Cumbre» y habla de comprar un auto."),
        ("{F} ¿De qué color es el auto descrito?", "Rojo", "La descripción de la foto habla de un auto rojo."),
        ("abc", "{F} ¿Qué condición aparece en letra pequeña?", "Sujeto a evaluación", "Compra hoy", "Hombre de éxito", "Es la frase reducida que limita la oferta."),
        ("abc", "{F} ¿Qué asocia el eslogan?", "Comprar un auto ya con ser exitoso", "Esperar con tener buena salud", "Usar traje con saber manejar", "La frase dice que el hombre de éxito compra hoy."),
        ("ab", "{F} ¿Qué sugiere la imagen de tres mujeres mirando?", "Que el auto hará más atractivo a quien lo compre", "Que ellas son las vendedoras del banco", "Sus miradas se presentan como premio por tener el auto."),
        ("abc", "{F} ¿Qué estereotipo recae sobre las mujeres?", "Que admiran a los hombres por lo que poseen", "Que no pueden pedir información", "Que siempre trabajan en bancos", "Aparecen solo como público atraído por el auto."),
        ("abc", "{F} ¿Y cuál recae sobre los hombres?", "Que valen según el éxito que muestran", "Que no deben usar transporte público nunca", "Que todos tienen el mismo sueldo", "El aviso mide al hombre por lo que compra."),
        ("ab", "{F} Una persona sin ingresos estables lee «compra su auto hoy». ¿Qué debe tener presente?", "El crédito depende de una evaluación y de sus condiciones", "El auto se entrega a cualquiera que lo pida", "La letra pequeña indica que no hay entrega automática."),
        ("abc", "Antes de decidir sobre un crédito real, ¿qué acción es prudente?", "Pedir las condiciones completas a la institución", "Guiarse por la foto del aviso", "Firmar antes de que se acabe la oferta", "La información completa no cabe en un aviso."),
        ("abc", "{F} La expresión «no espera» busca principalmente que…", "se decida con apuro", "se compare con calma", "se lea la letra pequeña", "Presentar la espera como fracaso empuja a comprar rápido."),
        ("abc", "{F} ¿Qué conclusión une todos los elementos?", "Vende un crédito prometiendo prestigio y admiración", "Informa con detalle el costo total del auto", "Explica cómo mantener un vehículo", "Eslogan e imagen apuntan al prestigio, no a datos."),
        ("abc", "Aviso de ejemplo: «La mujer moderna lo logra todo: trabaja, cocina y luce perfecta.» ¿Qué crítica es más precisa?", "Presenta como éxito una exigencia triple sobre la mujer", "Dice que las mujeres no trabajan", "No tiene estereotipo porque la llama moderna", "La modernidad oculta que se le exige hacer todo."),
        ("abc", "{F} ¿Qué versión informa mejor y estereotipa menos?", "«Crédito Cumbre: revisa costo total y condiciones antes de decidir»", "«El que triunfa firma sin preguntar»", "«Con auto nuevo, todas te miran»", "Pone la información al centro y no juzga por sexo ni posesiones."),
    ],
    ctx=("abc", "Alguien te muestra un aviso de ejemplo: «Zapatillas Cima: los ganadores no usan otra cosa». ¿Qué comentario aporta análisis?", "«Une las zapatillas con ganar, aunque no lo demuestra»", "«Debe ser cierto porque está impreso»", "«Los avisos no usan ideas, solo colores»", "Identifica la asociación y señala que falta prueba."),
    sc=[("¿Qué es una asociación publicitaria?", "Unir un producto con una idea atractiva", "Por ejemplo, un auto con el éxito."), ("¿Por qué leer la letra pequeña?", "Porque puede limitar la promesa grande", "Allí van las condiciones de la oferta."), ("¿Qué puntos tiene la guía de análisis?", "Producto, palabras, imagen, estereotipo, condiciones y opinión", "Ordena la mirada para no saltarse nada.")],
    op=("{F} Completa la guía: producto y destinatario, palabras clave, imagen, estereotipo, letra pequeña y opinión.", "Crédito para hombres jóvenes. Claves: «éxito», «hoy». Imagen: tres mujeres lo miran. Estereotipo: valer es poseer. Letra pequeña: sujeto a evaluación. Opino que apura y no informa.", ["responde los seis puntos", "apoya el estereotipo en el aviso", "la opinión es respetuosa y razonada"], ["la guía completa en el cuaderno"], ["omitir la condición", "dar consejo de compra sin analizar"], "Pregunta: «¿Qué te promete y qué te informa de verdad?»."),
    reinforce="Escribe un aviso de ejemplo con una oferta grande y una condición pequeña; marca cómo cambia el sentido.",
    extend="Redacta cuatro preguntas que harías a una institución antes de aceptar cualquier oferta publicitada.",
)

build(
    O, 5, F5,
    use="Hoy aplico el análisis para revisar y crear un aviso útil para la comunidad.",
    prior=["Reconozco estereotipos en texto e imagen.", "Sé identificar el destinatario.", "Sé proponer una frase más inclusiva."],
    explain=[
        "No toda publicidad vende cosas. Un municipio, una junta de vecinos o un centro de salud también difunden avisos para invitar o informar. Su propósito puede ser que la gente participe.",
        "Un aviso inclusivo muestra distintas personas haciendo acciones variadas, sin burlarse ni encasillar. Fíjate en quién actúa, no solo en quién aparece: una persona puesta de adorno no está participando de verdad.",
        "Para crear un aviso, decide primero el destinatario y el propósito. Luego escribe un eslogan breve, entrega los datos necesarios (qué, cuándo, dónde) y describe la imagen. Al final revisa si alguien podría sentirse excluido y corrige.",
    ],
    vocab=[("inclusivo", "que considera a personas distintas sin encasillarlas"), ("difundir", "hacer llegar un mensaje a muchas personas"), ("datos esenciales", "qué, cuándo y dónde"), ("revisar", "volver a leer para mejorar")],
    worked=[
        ("Revisar los datos", "Aviso de ejemplo: «Ven a la feria de oficios. ¡No faltes!»", ["Dice qué: feria de oficios.", "No dice cuándo.", "No dice dónde."], "Faltan el día y el lugar"),
        ("Corregir la exclusión", "Frase de ejemplo: «Campaña: señoras, traigan el almuerzo a la minga».", ["Solo se pide a las señoras cocinar.", "Se puede pedir a todo el grupo."], "«Vecinas y vecinos: organicemos juntos el almuerzo de la minga»"),
    ],
    mistakes=[("Poner mucho adorno y olvidar el lugar o el día.", "Sin datos, la persona no puede asistir.", "Revisa qué, cuándo y dónde antes de decorar."), ("Creer que basta con poner una foto de personas diversas.", "Si el texto encasilla, la foto no lo arregla.", "Revisa juntos texto e imagen.")],
    T=[
        ("abc", "{F} ¿Quién difunde el aviso?", "Un municipio inventado", "Una marca de ollas", "Una empresa de transporte", "El comienzo indica que es un aviso de un municipio."),
        ("{F} ¿Qué día es el taller?", "Los martes", "El aviso dice «Martes en la sede vecinal»."),
        ("abc", "{F} ¿Cuál es su propósito?", "Invitar a participar en un taller", "Vender sopa preparada", "Anunciar el cierre de la sede", "Los verbos «aprende» y «comparte» invitan a asistir."),
        ("abc", "{F} ¿Quién amasa en la foto?", "Un hombre mayor", "Una joven", "Una mujer en silla de ruedas", "La descripción asigna el amasado al hombre mayor."),
        ("ab", "{F} ¿La imagen refuerza que cocinar es solo de mujeres?", "No: cocinan personas de distinta edad y sexo", "Sí: porque aparece una mujer", "Un hombre y dos mujeres realizan tareas de cocina."),
        ("abc", "{F} ¿Qué recurso lingüístico resume los beneficios?", "Tres verbos: aprende, comparte y ahorra", "Una pregunta con respuesta negativa", "Una rima sobre la sopa", "La serie de verbos dice lo que se puede hacer."),
        ("abc", "{F} ¿Qué dato conviene agregar?", "La hora del taller", "La edad del amasador", "El color de la sopa", "Hay día y lugar, pero falta a qué hora empieza."),
        ("abc", "Para un operativo de reciclaje dirigido a todo el barrio, ¿qué eslogan sirve mejor?", "«El barrio recicla: cada casa suma»", "«Dueña de casa, separe su basura»", "«Reciclar es tarea de los jóvenes»", "Incluye a todos los hogares sin asignar la tarea a un grupo."),
        ("abc", "Para un aviso de un curso de primeros auxilios, ¿qué conjunto de datos es indispensable?", "Qué curso, día, hora y lugar", "Colores, tipo de letra y marco", "Nombre de la banda y letra de la canción", "Sin esos datos no se puede asistir."),
        ("abc", "{F} Alguien propone cambiar «para todos» por «para señoras». ¿Qué pasaría?", "Dejaría fuera a quienes no son señoras y fijaría un rol", "Sería más claro y llegaría a más personas", "No cambiaría nada del sentido", "La nueva frase restringe al destinatario según sexo."),
        ("ab", "Un aviso muestra a una persona con discapacidad solo sentada mirando cómo los demás trabajan. ¿Es inclusión plena?", "No: aparece, pero no participa", "Sí: basta con que salga en la foto", "Participar implica tener un papel activo."),
        ("abc", "Quieres convocar a cuidadoras y cuidadores de personas mayores. ¿Qué aviso cumple mejor?", "«Grupo de apoyo para quienes cuidan. Jueves, 19 h, consultorio»", "«Hijas buenas, no abandonen a sus padres»", "«Reunión importante. Pronto más datos»", "Nombra a quien cuida, entrega datos y no culpa."),
        ("abc", "Tu borrador dice: «Taller de huerta. Hombres: traer palas. Mujeres: traer colación.» ¿Cómo corregirlo?", "«Quienes puedan, traigan pala o colación»", "«Mujeres: palas pequeñas y colación»", "«Hombres: palas; mujeres: sonrisas»", "Deja que cada persona elija sin repartir por sexo."),
    ],
    ctx=("abc", "La junta de vecinos te pide revisar un volante de ejemplo: «Curso de computación gratis para jóvenes de espíritu». Quieren que asistan personas mayores. ¿Qué sugieres?", "«Curso de computación para personas adultas de cualquier edad»", "«Curso para abuelitos que no entienden nada»", "«Solo para quienes se sientan jóvenes»", "Dice claramente que la edad no es barrera y no ridiculiza."),
    sc=[("¿Qué hace inclusivo a un aviso?", "Mostrar y nombrar personas distintas sin encasillarlas", "Aparecer no basta: también deben tener papeles activos."), ("¿Qué datos no pueden faltar al convocar?", "Qué, cuándo y dónde", "Son los datos mínimos que permiten asistir."), ("¿Qué se decide antes de escribir el aviso?", "El destinatario y el propósito", "Ambos orientan qué palabras e imagen usar.")],
    op=("Crea un aviso de ejemplo para una actividad de tu comunidad (inventada): eslogan, qué, cuándo, dónde y descripción de la imagen.", "«Plaza limpia, barrio feliz.» Jornada de limpieza, sábado 10 h, plaza Los Aromos (ficticia). Imagen: un joven barre, una señora organiza bolsas y un señor mayor pinta una banca.", ["tiene eslogan y los datos", "la imagen reparte las acciones sin estereotipos", "el destinatario es claro"], ["el aviso escrito en el cuaderno"], ["olvidar el lugar", "dar siempre la misma tarea a un grupo"], "Pregunta: «¿Quién podría sentir que no está invitado?»."),
    reinforce="Revisa el aviso que creaste y cambia una palabra o una imagen para que incluya a alguien más.",
    extend="Escribe una versión oral de tu aviso, de tres líneas, con indicaciones de tono respetuoso.",
)

build(
    O, 6, F6,
    use="Hoy compruebo lo aprendido analizando un aviso nuevo y decido qué repasar.",
    prior=["Identifico propósito y destinatario.", "Reconozco estereotipos y los apoyo con citas.", "Puedo proponer una versión mejor."],
    explain=[
        "Un análisis logrado tiene tres niveles. Primero, reconoce el estereotipo. Segundo, lo relaciona con el mensaje: para qué lo usa el aviso. Tercero, opina críticamente sobre la visión de mundo que se quiere difundir.",
        "En los textos literarios también hay personajes estereotipados. La narrativa puede presentar a «la vecina chismosa» y una obra dramática, a «el jefe gruñón». Reconocerlos en avisos prepara el análisis de teatro que viene después.",
        "Revisar lo logrado es mirar tu propio trabajo con una pauta: ¿cité el aviso?, ¿expliqué el efecto?, ¿opiné con razones? Marca lo que ya haces bien y elige una sola cosa para mejorar.",
    ],
    vocab=[("opinión crítica", "juicio razonado y apoyado en pruebas"), ("pauta", "lista de criterios para revisar"), ("encasillar", "reducir a alguien a un solo papel"), ("narrativa", "texto en que un narrador cuenta hechos")],
    worked=[
        ("Los tres niveles", "Aviso de ejemplo: «Autos Vega: ni tu señora lo podrá estacionar mal.»", ["Reconozco: las mujeres estacionan mal.", "Relaciono: usa la burla para destacar que el auto es fácil.", "Opino: ridiculiza a las mujeres para vender."], "Estereotipo de género usado como chiste para vender"),
        ("Estereotipo en un relato", "Relato de ejemplo: «El gerente, como todo gerente, no saludaba a nadie.»", ["«Como todo gerente» generaliza.", "El narrador encasilla al personaje."], "El relato presenta un estereotipo sobre los jefes"),
    ],
    mistakes=[("Quedarse en «tiene un estereotipo» sin explicar para qué.", "Falta relacionarlo con lo que el aviso busca.", "Agrega: «lo usa para…»."), ("Opinar con insultos al anunciante.", "El insulto no explica ni convence.", "Da razones basadas en el mensaje.")],
    T=[
        ("abc", "{F} ¿Qué producto se ofrece?", "Una crema", "Un espejo", "Un reloj", "El aviso comienza con «Crema Aurora»."),
        ("abc", "{F} ¿Cuál es el propósito?", "Vender la crema usando el temor a envejecer", "Enseñar a limpiar un espejo", "Informar sobre un control de salud", "La preocupación frente al espejo empuja a comprar."),
        ("{F} ¿Qué expresión muestra la mujer al mirar el espejo?", "Preocupación", "La descripción dice que mira con preocupación."),
        ("abc", "{F} ¿Qué cita revela con más fuerza el estereotipo?", "«Una mujer bella no tiene arrugas»", "«Crema Aurora»", "«Mira un espejo»", "Define la belleza femenina como ausencia de arrugas."),
        ("ab", "{F} ¿Qué visión de mundo difunde?", "Que envejecer es un defecto que se debe esconder", "Que la edad aporta experiencia valiosa", "«Que no se te note» trata la edad como algo vergonzoso."),
        ("abc", "{F} ¿Qué efecto posible tiene en quien lo mira?", "Sentir que su cara no es suficiente", "Aprender a calcular su edad", "Saber cuánto cuesta la crema", "Fija una norma de belleza que muchas personas no cumplen."),
        ("abc", "Un análisis que solo dice «hay un estereotipo de belleza» está en el nivel de…", "reconocer", "opinar críticamente", "crear una versión nueva", "Nombra el estereotipo, pero no lo relaciona ni opina."),
        ("abc", "¿Qué personaje de relato está estereotipado?", "«La suegra, entrometida como todas»", "«Rosa llegó a las ocho a la feria»", "«El bus partió con diez pasajeros»", "«Como todas» generaliza un rasgo a un grupo."),
        ("abc", "En un poema de ejemplo se lee: «hombre que no llora, / piedra que camina». ¿Qué idea muestra o discute?", "Que a los hombres se les pide no mostrar emoción", "Que las piedras del camino son blandas", "Que llorar mejora la vista", "La imagen de la piedra representa al hombre que no puede sentir."),
        ("abc", "{F} ¿Cuál opinión crítica está mejor construida?", "«Rechazo que ligue belleza con no envejecer: toda cara cambia»", "«Es horrible, quien lo hizo no sabe nada»", "«Me gusta porque la foto es clara»", "Toma posición y da una razón sobre el mensaje."),
        ("abc", "{F} ¿Qué relación hay entre estereotipo y venta?", "Primero crea una falta y luego ofrece la crema como arreglo", "El estereotipo baja el precio del producto", "La venta no tiene relación con la frase", "La inseguridad es lo que hace atractivo el producto."),
        ("abc", "{F} ¿Qué eslogan vende sin atacar la edad?", "«Aurora: hidratación para tu piel, a cualquier edad»", "«Aurora: borra los años que dan vergüenza»", "«Aurora: porque la juventud es obligatoria»", "Ofrece un cuidado sin presentar la edad como falta."),
        ("abc", "Revisas tu respuesta: nombraste el estereotipo y opinaste, pero no citaste. ¿Qué paso sigue?", "Agregar las palabras exactas del aviso como prueba", "Borrar la opinión", "Hacer la letra más grande", "La cita sostiene lo que afirmas."),
    ],
    ctx=("abc", "Una amiga te pregunta por un aviso de ejemplo que dice «Los hombres no cocinan: pide a domicilio». ¿Qué respuesta muestra mejor análisis?", "«Usa la idea de que ellos no cocinan para vender el reparto»", "«Es un aviso de comida y nada más»", "«Está bien, porque muchos piden comida»", "Relaciona el estereotipo con el objetivo comercial."),
    sc=[("¿Cuáles son los tres niveles del análisis?", "Reconocer, relacionar con el mensaje y opinar críticamente", "Cada nivel agrega profundidad al anterior."), ("¿Dónde más aparecen personajes estereotipados?", "En relatos, poemas y obras dramáticas", "La literatura puede usarlos o criticarlos."), ("¿Cómo se revisa un análisis propio?", "Con una pauta: cita, efecto y razones", "Así sabes con claridad qué debes mejorar.")],
    op=("{F} Escribe un análisis de cinco líneas que llegue a los tres niveles y termina diciendo qué quieres repasar.", "El aviso dice que la mujer bella no tiene arrugas. Usa ese estereotipo para vender crema. Provoca inseguridad. Opino que envejecer es normal. Quiero repasar cómo citar.", ["reconoce y cita el estereotipo", "lo relaciona con la venta", "opina con razones y nombra algo por repasar"], ["un párrafo en el cuaderno"], ["quedarse en el primer nivel", "opinar sin razón"], "Pregunta: «¿Para qué le sirve al anunciante esa idea?»."),
    reinforce="Vuelve al aviso de la clase 1 y súbele el nivel: agrega una opinión crítica con su razón.",
    extend="Escribe un microrrelato de cuatro oraciones donde un personaje rompa un estereotipo visto en un aviso.",
)

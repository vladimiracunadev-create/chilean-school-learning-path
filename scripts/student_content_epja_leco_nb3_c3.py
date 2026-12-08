"""Lenguaje y Comunicación EPJA Nivel 3 básico, módulo 3: OAD-11, recursos de cohesión en textos informativos.
Textos e instituciones inventados."""
from __future__ import annotations

from hc_common import make_build

MATERIALS = (
    "Lápiz, goma y cuaderno. Los textos informativos están escritos en cada ejercicio y son inventados: no necesitas internet. "
    "Puedes marcar con flechas las palabras que se relacionan. No escribas datos personales reales."
)

build = make_build(MATERIALS)
O = "EPJA-LECO-NB3-OAD-11"

F1 = ("Texto de ejemplo (inventado): «La feria libre del barrio cambia de lugar. Desde marzo, ella funcionará en la calle Los Pinos. "
      "Los comerciantes ya fueron informados. Además, se instalarán allí dos baños. Por eso, los vecinos podrán comprar con más comodidad».")
F2 = ("Texto de ejemplo (inventado): «En el huerto comunitario crecen muchas hortalizas. Las lechugas se cosechan primero; las zanahorias tardan más. "
      "Estas verduras se reparten entre las familias. El huerto, ese pequeño pulmón del barrio, también ofrece talleres».")
F3 = ("Texto de ejemplo (inventado): «El consultorio abrirá una sala de vacunación. El nuevo espacio atenderá de lunes a viernes. Primero se entregará un número; "
      "luego, una funcionaria revisará el carné de control. Finalmente, la persona pasará a la sala. Sin embargo, quienes tengan fiebre deberán consultar antes».")
F4 = ("Texto de ejemplo (inventado): «La municipalidad entregó contenedores de reciclaje. Los recipientes son de tres colores. En el azul se deposita papel; "
      "en el amarillo, envases plásticos; en el verde, vidrio. Aunque son resistentes, los depósitos pueden dañarse si se golpean. Por lo tanto, conviene cuidarlos».")
F5 = ("Texto de ejemplo (inventado): «Un incendio forestal se propaga como un río desbordado cuando hay viento. Por esa razón, las brigadas limpian a tiempo "
      "los pastos secos. A pesar de ello, el riesgo no desaparece. En consecuencia, la comunidad debe estar atenta y avisar a Bomberos ante cualquier humo».")
F6 = ("Texto de ejemplo (inventado): «La biblioteca municipal renovó su sala. La biblioteca ahora tiene computadores. La biblioteca también presta libros. "
      "La gente puede usar los computadores gratis. Pero la gente debe inscribirse. Pero la inscripción es rápida».")

# 1
build(
    O, 1, F1,
    use="Hoy descubro las palabras que unen las ideas de un texto, como las que ya usas al contar algo.",
    prior=["Leo noticias y avisos.", "Puedo decir de qué trata un texto breve.", "Uso palabras como «además» o «por eso» al hablar."],
    explain=[
        "Un texto informativo entrega datos sobre un tema. Para que se entienda como un todo, sus oraciones deben estar unidas. Esa unión se llama cohesión.",
        "Los recursos de cohesión son las herramientas que enlazan. Una palabra puede reemplazar a otra ya nombrada, como «ella» por «la feria». Otras indican lugar, como «allí».",
        "También están los conectores, que muestran la relación entre ideas: «además» suma, «por eso» indica consecuencia. Cuando cuentas algo en casa ya usas estas palabras; ahora vas a reconocerlas y nombrar para qué sirven. Si faltan, el texto parece una lista de frases sueltas.",
    ],
    vocab=[("texto informativo", "texto que entrega datos sobre un tema"), ("cohesión", "unión entre las partes de un texto"), ("conector", "palabra que enlaza ideas y muestra su relación"), ("referente", "aquello a lo que remite una palabra")],
    worked=[
        ("Buscar el referente", "Ejemplo: «El bus llegó tarde. Él venía lleno.»", ["Veo la palabra «Él».", "Pregunto: ¿quién venía lleno?", "Lo nombrado antes es el bus."], "«Él» remite al bus"),
        ("Nombrar la relación", "Ejemplo: «Llovió mucho. Por eso, se suspendió la feria.»", ["La primera idea es la lluvia.", "La segunda es lo que provocó."], "«Por eso» indica consecuencia"),
    ],
    mistakes=[("Pensar que «ella» siempre es una persona.", "También puede reemplazar a una cosa femenina.", "Busca el último nombre que concuerde."),
              ("Creer que los conectores son adorno.", "Cambian la relación entre las ideas.", "Quítalo y mira qué se pierde.")],
    T=[
        ("ab", "{F} ¿A qué remite «ella»?", "A la feria libre", "A la calle Los Pinos", "La que funcionará en otro lugar es la feria nombrada antes."),
        ("{F} ¿Qué palabra indica el lugar sin repetir la calle? Escríbela.", "allí", "La palabra allí remite a la calle Los Pinos."),
        ("abc", "¿Qué es la cohesión?", "La unión entre las partes de un texto", "El tamaño de la letra", "El número de párrafos", "La cohesión enlaza oraciones para que formen un todo."),
        ("abc", "{F} ¿Qué relación marca «Además»?", "Agrega información", "Contradice lo anterior", "Da un ejemplo", "Suma los baños a los otros datos ya entregados."),
        ("ab", "{F} «Por eso» indica:", "una consecuencia", "un momento del día", "La comodidad es resultado de los cambios que se describen."),
        ("{F} ¿Desde qué mes cambia el lugar? Escríbelo.", "marzo", "El texto dice que cambia desde el mes de marzo."),
        ("abc", "{F} ¿Cuál es la idea principal?", "La feria cambia de lugar", "Los vecinos construyen baños en sus casas", "Los comerciantes cierran para siempre", "La primera oración anuncia el cambio que las demás explican."),
        ("ab", "«Compré pan y lo guardé». ¿A qué remite «lo»?", "Al pan", "A la persona que compró", "El pronombre lo reemplaza a lo que se guardó, el pan."),
        ("abc", "Elige el conector: «No había agua; ___, cerraron la cocina».", "por eso", "además de", "o sea que no", "El cierre es consecuencia de la falta de agua."),
        ("abc", "Si cambiamos «Por eso» por «Sin embargo» en el texto, ¿qué ocurre?", "La última idea parece oponerse, y no tiene sentido", "No cambia nada", "El texto pasa a hablar de otro barrio", "Sin embargo anuncia oposición, pero la comodidad no se opone a las mejoras."),
        ("ab", "¿Cuál texto tiene mejor cohesión?", "La sede abrió. Además, ella ofrece talleres.", "La sede abrió. Sede talleres.", "El primero enlaza con un conector y un pronombre."),
        ("abc", "{F} ¿Para qué usa el texto «ella» y «allí»?", "Para no repetir nombres y mantener la unión", "Para agregar datos nuevos sobre otra feria", "Para dar una opinión", "Reemplazan palabras ya dichas y enlazan las oraciones."),
        ("ab", "Una persona dice que «allí» podría referirse a cualquier lugar. ¿Es correcto en este texto?", "No: remite a la calle nombrada antes", "Sí: no tiene referente", "El texto da el referente en la oración anterior."),
    ],
    ctx=("abc", "Lees un aviso de ejemplo: «El pago se hace en caja. Allí también entregan el comprobante». ¿Dónde entregan el comprobante?", "En la caja", "En la puerta de salida", "Por correo postal", "La palabra allí remite a la caja nombrada antes."),
    sc=[("En un texto informativo, ¿qué hace un conector?", "Enlaza ideas y muestra su relación", "Ayuda a entender cómo se conectan las oraciones."),
        ("¿Qué es el referente de «ella»?", "La palabra nombrada antes a la que remite", "Buscarlo permite entender de qué se habla."),
        ("¿Qué indica «además»?", "Que se suma información", "Agrega un dato a lo ya dicho antes.")],
    op=("{F}\nCopia el texto en tu cuaderno y marca con flechas «ella», «allí», «además» y «por eso». Explica cada uno.",
        "Ella: la feria. Allí: calle Los Pinos. Además: suma los baños. Por eso: consecuencia de los cambios.",
        ["identifica referentes", "nombra la relación de cada conector", "explica con sus palabras"],
        ["texto marcado"],
        ["unir ella con la calle", "nombrar el conector sin su función"],
        "Reemplaza cada palabra por su referente y comprueba que la frase tenga sentido."),
    reinforce="Escribe dos oraciones sobre tu barrio de ejemplo unidas con «además».",
    extend="Reescribe el texto sin conectores ni pronombres y comenta qué se vuelve más difícil.",
)

# 2
build(
    O, 2, F2,
    use="Hoy aprendo a reconocer sinónimos, hiperónimos e hipónimos, que evitan repetir palabras.",
    prior=["Reconozco referentes.", "Uso palabras parecidas al hablar.", "Distingo la idea de un texto."],
    explain=[
        "Un texto repite menos cuando sustituye palabras. Los sinónimos tienen significado parecido: «casa» y «vivienda».",
        "Un hiperónimo es una palabra general que incluye a otras: «verdura». Un hipónimo es una palabra más específica dentro de ese grupo: «lechuga» o «zanahoria».",
        "Una locución es un grupo de palabras que funciona como una sola, por ejemplo «sin embargo» o «a veces». Una comparación relaciona dos cosas con «como» para explicar mejor. Elegir bien estas palabras da precisión y mantiene la cohesión: el lector sabe que se sigue hablando de lo mismo. Compruébalo releyendo.",
    ],
    vocab=[("sinónimo", "palabra de significado parecido"), ("hiperónimo", "palabra general que incluye a otras"), ("hipónimo", "palabra específica de un grupo"), ("locución", "grupo de palabras que funciona como una sola")],
    worked=[
        ("General y específico", "Palabras de ejemplo: herramienta, martillo, serrucho.", ["Martillo y serrucho son casos concretos.", "Herramienta los incluye a los dos."], "Herramienta es hiperónimo; martillo y serrucho son hipónimos"),
        ("Sustituir con sinónimo", "Ejemplo: «El médico llegó. El médico revisó la ficha.»", ["Se repite «el médico».", "Uso una palabra equivalente: «el doctor»."], "El médico llegó. El doctor revisó la ficha."),
    ],
    mistakes=[("Confundir hiperónimo con hipónimo.", "Uno es el grupo y otro es el miembro.", "Pregunta: «¿una lechuga es un tipo de verdura?»."),
              ("Usar un sinónimo que cambia el sentido.", "No todas las palabras parecidas sirven.", "Reemplaza y relee la oración completa.")],
    T=[
        ("ab", "{F} «Verduras» respecto de «lechugas» es:", "un hiperónimo", "un hipónimo", "Verduras es el grupo que incluye a las lechugas."),
        ("{F} Escribe un hipónimo de hortaliza que aparezca primero.", "lechugas", "Las lechugas son un tipo concreto de hortaliza."),
        ("abc", "{F} ¿A qué se refiere «Estas verduras»?", "A las lechugas y las zanahorias", "A las familias", "A los talleres", "Resume las dos verduras nombradas en la oración anterior."),
        ("abc", "{F} «Ese pequeño pulmón del barrio» se refiere a:", "el huerto", "una lechuga", "un consultorio", "Es otra manera de nombrar al huerto comunitario."),
        ("ab", "¿Cuál es sinónimo de «ofrece» en el texto?", "brinda", "esconde", "Brindar y ofrecer significan poner algo a disposición."),
        ("{F} Escribe la palabra del texto que indica que algo se agrega.", "también", "La palabra también suma los talleres a lo anterior."),
        ("abc", "¿Cuál es hiperónimo de «bus, camión, moto»?", "vehículo", "rueda", "bus escolar", "Vehículo incluye a los tres, rueda es una parte."),
        ("ab", "¿Cuál es hipónimo de «fruta»?", "manzana", "alimento", "Manzana es un tipo de fruta; alimento es más general."),
        ("abc", "¿Cuál es una locución?", "sin embargo", "mesa", "rápidamente", "Son dos palabras que funcionan como un solo conector."),
        ("abc", "Completa sin repetir: «Compré un taladro. ___ me sirvió para colgar repisas».", "La herramienta", "El taladro taladro", "La cocina", "Herramienta es el hiperónimo de taladro y evita repetirlo."),
        ("ab", "¿Qué comparación explica mejor un taller concurrido?", "Estaba lleno como un bus a las siete de la tarde.", "Estaba lleno de lleno.", "Compara con una situación conocida usando la palabra como."),
        ("abc", "«Tengo un perro. El animal duerme». ¿Qué relación hay?", "«Animal» es hiperónimo de «perro»", "«Animal» es hipónimo de «perro»", "Son antónimos", "Un perro pertenece al grupo de los animales."),
        ("ab", "¿Por qué puede confundir reemplazar «lechugas» por «verduras» si antes se nombraron varias?", "Porque el lector no sabría a cuál se refiere", "Porque verdura no existe", "El hiperónimo es amplio y puede abarcar varias cosas ya mencionadas."),
    ],
    ctx=("abc", "En una lista de ejemplo del aseo hay escoba, trapero y balde. ¿Qué palabra general usarías en el rótulo del estante?", "Útiles de aseo", "Escoba larga", "Mercadería", "Es una expresión general que incluye los tres objetos."),
    sc=[("En Lenguaje: ¿qué es un hiperónimo?", "Una palabra general que incluye a otras", "Por ejemplo, vehículo incluye a bus y moto."),
        ("Para no repetir, ¿a qué llamamos sinónimo?", "Una palabra de significado parecido", "Permite no repetir sin cambiar el sentido."),
        ("¿Qué palabra suele usar una comparación?", "como", "Relaciona dos cosas para explicar mejor una de ellas.")],
    op=("Escribe cuatro oraciones sobre un taller de ejemplo usando un sinónimo, un hiperónimo, una locución y una comparación. Subraya cada uno.",
        "El taller abre temprano. Ese local arregla bicicletas y motos. Los vehículos salen como nuevos. Sin embargo, hay espera.",
        ["usa los cuatro recursos", "cada reemplazo se entiende", "subraya y nombra"],
        ["cuatro oraciones marcadas"],
        ["usar un sinónimo que cambia el sentido", "confundir general con específico"],
        "Lee cada reemplazo y pregunta si queda claro de qué se habla."),
    reinforce="Arma tres grupos: un hiperónimo y dos hipónimos de tu cocina de ejemplo.",
    extend="Cambia las repeticiones de «huerto» en un párrafo propio por tres expresiones distintas.",
)

# 3
build(
    O, 3, F3,
    use="Hoy sigo, paso a paso, las palabras que ordenan y relacionan las ideas de una información.",
    prior=["Reconozco conectores.", "Sé buscar referentes.", "Distingo general de específico."],
    explain=[
        "Paso 1: busca de qué trata el texto. Paso 2: marca las palabras que se refieren a eso mismo con otros nombres. Paso 3: marca los conectores y di qué relación indican.",
        "Hay conectores de orden (primero, luego, finalmente), de oposición (sin embargo, aunque), de causa (porque, ya que) y de consecuencia (por eso, por lo tanto).",
        "El orden es muy útil en instrucciones y procedimientos. La oposición avisa una excepción o un cambio de dirección. Cuando lees un documento de salud, recuerda que es información de ejemplo: ante dudas reales, consulta en tu centro de salud.",
    ],
    vocab=[("conector de orden", "indica pasos: primero, luego, finalmente"), ("conector de oposición", "anuncia contraste: sin embargo, aunque"), ("conector de causa", "da la razón: porque, ya que"), ("procedimiento", "serie de pasos para lograr algo")],
    worked=[
        ("Ordenar pasos", "Ejemplo: «Primero llene el formulario; luego, entréguelo.»", ["Primero marca el paso inicial.", "Luego marca lo que sigue."], "Se llena y después se entrega"),
        ("Leer una oposición", "Ejemplo: «La sala abre hoy; sin embargo, no atiende de noche.»", ["La primera idea es positiva.", "«Sin embargo» anuncia una limitación."], "Indica que hay una restricción de horario"),
    ],
    mistakes=[("Saltarse el «sin embargo».", "Allí suele estar la excepción importante.", "Detente en cada conector de oposición."),
              ("Confundir causa con consecuencia.", "Una explica por qué y otra qué resulta.", "Pregunta cuál ocurrió primero.")],
    T=[
        ("ab", "{F} «El nuevo espacio» se refiere a:", "la sala de vacunación", "el carné de control", "Es otro modo de nombrar la sala anunciada."),
        ("{F} ¿Qué conector indica el último paso? Escríbelo.", "finalmente", "Finalmente señala el paso que cierra el procedimiento."),
        ("abc", "{F} ¿Qué se hace primero?", "Se entrega un número", "Se revisa el carné", "Se pasa a la sala", "El conector primero lo indica claramente."),
        ("abc", "{F} ¿Qué hace la funcionaria luego?", "Revisa el carné de control", "Entrega el número", "Cierra la sala", "El conector luego introduce esa revisión."),
        ("ab", "{F} «Sin embargo» introduce:", "una excepción para quienes tengan fiebre", "un nuevo horario de atención", "Anuncia que no todas las personas siguen directo los pasos."),
        ("{F} ¿Qué días atiende la sala? Responde en pocas palabras.", "de lunes a viernes", "La segunda oración lo señala con claridad."),
        ("abc", "{F} ¿Qué tipo de conectores son «primero, luego, finalmente»?", "De orden", "De oposición", "De causa", "Señalan la secuencia de los pasos."),
        ("ab", "Elige: «Llegué temprano ___ había poca fila».", "porque", "aunque", "La poca fila se presenta como la razón, y porque expresa causa."),
        ("abc", "Elige: «___ estaba cansado, fue a clases».", "Aunque", "Por lo tanto", "Finalmente", "Hay contraste entre el cansancio y la asistencia."),
        ("abc", "Elige: «Se cortó la luz; ___, no funcionó la caja».", "por lo tanto", "sin embargo", "primero", "La caja detenida es consecuencia del corte."),
        ("ab", "{F} Si alguien tiene fiebre, ¿pasa directo a la sala según este texto de ejemplo?", "No: debe consultar antes", "Sí: igual que las demás personas", "La oración final establece esa condición."),
        ("abc", "{F} ¿Qué pasaría si se quitan los conectores de orden?", "Sería más difícil saber la secuencia", "La sala cambiaría de horario", "Desaparecería el tema", "Esas palabras muestran qué se hace antes y qué después."),
        ("ab", "¿Cuál es causa y no consecuencia en «Cerraron porque hubo una fuga»?", "La fuga", "El cierre", "Lo que sigue a porque explica el motivo."),
    ],
    ctx=("abc", "Un instructivo de ejemplo dice: «Apague la máquina; luego, límpiela». ¿Qué va antes?", "Apagar la máquina", "Limpiar la máquina", "Da lo mismo el orden", "El conector luego indica que limpiar viene después."),
    sc=[("Da un conector de oposición.", "Sin embargo (o aunque)", "Anuncia un contraste con lo anterior."),
        ("¿Qué indica «por lo tanto»?", "Una consecuencia", "Lo que sigue resulta de lo dicho antes."),
        ("¿Cuál es el primer paso para analizar la cohesión?", "Identificar de qué trata el texto", "Así se reconoce qué palabras remiten al tema.")],
    op=("{F}\nHaz un esquema con los pasos del texto y anota al lado cada conector y su función.",
        "1 número (primero: orden) → 2 revisión (luego: orden) → 3 sala (finalmente: orden). Excepción: fiebre (sin embargo: oposición).",
        ["ordena los pasos", "nombra la función de cada conector", "incluye la excepción"],
        ["esquema en el cuaderno"],
        ["omitir la excepción", "invertir pasos"],
        "Cuenta el procedimiento en voz alta usando solo tu esquema."),
    reinforce="Escribe cómo preparar un té con primero, luego y finalmente.",
    extend="Agrega al instructivo del té una excepción con «sin embargo» y una causa con «porque».",
)

# 4
build(
    O, 4, F4,
    use="Hoy practico, con apoyo, siguiendo una cadena de palabras que nombran lo mismo y los vacíos que no repiten.",
    prior=["Reconozco sinónimos y conectores.", "Sé buscar referentes.", "Distingo causa y oposición."],
    explain=[
        "Una cadena de referencia es la serie de palabras que nombran lo mismo a lo largo del texto: «contenedores», «los recipientes», «los depósitos», «cuidarlos».",
        "La elipsis es omitir una palabra porque se entiende: «en el amarillo, envases» omite «se depositan». La coma ayuda a mostrar ese vacío.",
        "Los pronombres también pueden ir pegados al verbo: en «cuidarlos», la terminación «los» remite a los depósitos. Para seguir la cadena, subraya cada palabra y une con una línea. Si en algún punto no sabes a qué se refiere, la cohesión está fallando.",
    ],
    vocab=[("cadena de referencia", "serie de palabras que nombran lo mismo"), ("elipsis", "omisión de una palabra que se entiende"), ("pronombre", "palabra que reemplaza un nombre"), ("sustitución", "cambio de una palabra por otra equivalente")],
    worked=[
        ("Reconocer la elipsis", "Ejemplo: «Ana limpia el patio; Luis, la cocina.»", ["Falta un verbo en la segunda parte.", "Se entiende que es «limpia»."], "Hay elipsis de «limpia»"),
        ("Pronombre pegado al verbo", "Ejemplo: «Hay cajas vacías; conviene doblarlas.»", ["«Doblarlas» tiene «las» al final.", "Femenino plural: las cajas."], "«las» remite a las cajas"),
    ],
    mistakes=[("Buscar solo palabras iguales.", "La cadena usa sinónimos y pronombres.", "Pregunta si nombran lo mismo."),
              ("No ver el verbo omitido.", "La frase parece incompleta.", "Completa con el verbo de la oración anterior.")],
    T=[
        ("ab", "{F} ¿Qué palabra repite la idea de «contenedores» en la segunda oración?", "recipientes", "colores", "Recipientes es un sinónimo que nombra los mismos objetos."),
        ("{F} ¿En qué color se deposita el vidrio? Escríbelo.", "verde", "El texto asigna el vidrio al contenedor verde."),
        ("abc", "{F} ¿Qué verbo se omite en «en el amarillo, envases plásticos»?", "se depositan", "se compran", "se entregan", "Se entiende por la oración anterior, que habla de depositar."),
        ("abc", "{F} «cuidarlos» remite a:", "los depósitos", "los colores", "los vecinos", "El pronombre los reemplaza a los depósitos nombrados."),
        ("ab", "{F} «En el azul» omite la palabra:", "contenedor", "color verde", "Se sabe que azul se refiere a uno de los contenedores."),
        ("{F} ¿Qué conector de consecuencia aparece? Escríbelo.", "por lo tanto", "Presenta el cuidado como resultado del riesgo de daño."),
        ("abc", "{F} ¿Qué función cumple «Aunque»?", "Contrastar la resistencia con la posibilidad de daño", "Indicar el primer paso", "Dar un ejemplo de color", "Opone dos ideas: son resistentes, pero pueden dañarse."),
        ("ab", "{F} ¿Cuántos colores tienen los recipientes?", "tres", "dos", "La segunda oración dice que son de tres colores."),
        ("abc", "¿Cuál forma la cadena completa del texto?", "contenedores, recipientes, depósitos, cuidarlos", "azul, amarillo, verde, vidrio", "papel, envases, vidrio, golpes", "Solo esas palabras nombran siempre los mismos objetos."),
        ("abc", "¿Qué oración usa bien la elipsis?", "Yo trabajo de día; mi vecino, de noche.", "Yo trabajo de día; mi vecino trabaja trabaja.", "Yo; mi vecino.", "El verbo omitido se recupera sin dudas."),
        ("ab", "«Juan llamó a Pedro cuando él salía». ¿Qué problema hay?", "No se sabe quién salía", "Falta un conector de orden", "«Él» puede referirse a cualquiera de los dos."),
        ("abc", "¿Cómo se arregla esa ambigüedad?", "Cuando Pedro salía, Juan lo llamó.", "Juan llamó a él cuando él.", "Llamó cuando salía.", "Nombra quién salía y el pronombre queda claro."),
        ("ab", "¿Una cadena con muchos «eso» sin referente claro mejora el texto?", "No: confunde al lector", "Sí: siempre evita repetir", "Sustituir solo sirve si se entiende a qué se refiere."),
    ],
    ctx=("abc", "En el reglamento de ejemplo de un edificio dice: «Las llaves se piden al conserje; devuélvalas el mismo día». ¿Qué se devuelve?", "Las llaves", "El conserje", "El reglamento", "El pronombre las está pegado al verbo y remite a llaves."),
    sc=[("En Lenguaje: ¿qué es la elipsis?", "Omitir una palabra que se entiende", "Evita repetir sin perder el sentido."),
        ("¿Qué es una cadena de referencia?", "Palabras que nombran lo mismo a lo largo del texto", "Mantiene unido el tema entre oraciones."),
        ("¿A qué remite «los» en «cuidarlos»?", "A los depósitos", "El pronombre concuerda en masculino plural con ellos.")],
    op=("{F}\nSubraya la cadena de referencia y escribe qué palabra se omite en dos lugares.",
        "Cadena: contenedores, recipientes, depósitos, los (cuidarlos). Omisiones: «contenedor» en «en el azul» y «se depositan» en «en el amarillo».",
        ["encuentra al menos tres eslabones", "explica dos omisiones", "justifica con el texto"],
        ["texto marcado"],
        ["incluir los colores en la cadena", "no completar la omisión"],
        "Escribe la palabra omitida en el vacío y relee."),
    reinforce="Completa: «Marta riega las plantas; su hijo, ___». ¿Qué omitiste?",
    extend="Escribe un párrafo con una cadena de cuatro eslabones y una elipsis.",
)

# 5
build(
    O, 5, F5,
    use="Hoy aplico los recursos de cohesión a una información sobre prevención en la comunidad.",
    prior=["Sigo cadenas de referencia.", "Reconozco comparaciones.", "Uso conectores de consecuencia."],
    explain=[
        "Un texto informativo de prevención explica un riesgo y lo que conviene hacer. Su cohesión permite ver qué causa qué.",
        "Una comparación acerca algo desconocido a algo conocido: «como un río desbordado» hace imaginar la rapidez del fuego. No es un dato exacto, es una ayuda para entender.",
        "Las locuciones como «por esa razón», «a pesar de ello» y «en consecuencia» son grupos de palabras que enlazan oraciones completas. «Ello» resume toda una idea anterior, no una sola palabra. Ante una emergencia real, se sigue lo que indiquen los servicios competentes.",
    ],
    vocab=[("comparación", "relación de dos cosas con «como»"), ("a pesar de ello", "locución que marca contraste con lo anterior"), ("en consecuencia", "locución que presenta un resultado"), ("brigada", "grupo organizado para una tarea")],
    worked=[
        ("Interpretar una comparación", "Ejemplo: «La fila avanzaba como una tortuga.»", ["Se compara la fila con un animal lento.", "La idea es la lentitud."], "La fila avanzaba muy despacio"),
        ("Descubrir qué resume «ello»", "Ejemplo: «Subió el pasaje. A pesar de ello, el bus va lleno.»", ["«Ello» apunta a lo anterior.", "Lo anterior es toda la frase del alza."], "«Ello» resume que subió el pasaje"),
    ],
    mistakes=[("Leer la comparación como un hecho literal.", "No hay un río en el incendio.", "Busca la cualidad que se quiere destacar."),
              ("Buscar para «ello» una sola palabra.", "Suele resumir una idea completa.", "Reemplázalo por la oración anterior.")],
    T=[
        ("ab", "{F} «Como un río desbordado» destaca:", "la rapidez y fuerza con que avanza el fuego", "que el incendio es de agua", "La comparación usa algo conocido para mostrar cómo se extiende."),
        ("{F} ¿Qué necesita haber para que se propague así? Escríbelo.", "viento", "El texto dice que ocurre cuando hay viento."),
        ("abc", "{F} «Por esa razón» remite a:", "que el fuego se propaga rápido con viento", "que existe un río cercano", "que Bomberos avisa", "Resume el peligro explicado en la primera oración."),
        ("abc", "{F} ¿Qué hacen las brigadas?", "Limpian a tiempo los pastos secos", "Encienden fogatas", "Cierran los caminos siempre", "Es la acción que sigue a la locución de causa."),
        ("ab", "{F} «A pesar de ello» indica:", "que el riesgo sigue aunque se limpie", "que ya no hay peligro", "Introduce un contraste con la limpieza de pastos."),
        ("{F} ¿A quién hay que avisar ante humo? Escríbelo.", "a Bomberos", "La última oración lo indica expresamente."),
        ("abc", "{F} «En consecuencia» presenta:", "lo que la comunidad debe hacer", "la causa del viento", "una comparación", "Muestra el resultado de que el riesgo continúe."),
        ("ab", "¿Cuál es una comparación?", "El mercado hervía como una olla.", "El mercado abre a las nueve.", "Relaciona dos cosas mediante la palabra como."),
        ("abc", "¿Qué locución reemplaza mejor a «Por esa razón»?", "Por ese motivo", "A pesar de eso", "En primer lugar", "Expresa la misma relación de causa."),
        ("abc", "Elige: «Revisaron la instalación. ___, la luz volvió a fallar».", "A pesar de ello", "En consecuencia", "Por ejemplo", "La falla contradice lo esperado tras la revisión."),
        ("ab", "¿«Ello» en «A pesar de ello» reemplaza una sola palabra?", "No: resume la idea de limpiar los pastos", "Sí: reemplaza «viento»", "Se refiere a la acción completa dicha antes."),
        ("abc", "{F} ¿Cuál es el propósito del texto?", "Informar un riesgo y llamar a estar atentos", "Contar un cuento de ríos", "Vender herramientas", "Explica el peligro y termina indicando qué hacer."),
        ("ab", "Si cambiamos «A pesar de ello» por «Por lo tanto», ¿qué se entiende?", "Que limpiar hace que el riesgo no desaparezca, lo que es absurdo", "Lo mismo que antes", "El conector cambia la relación de contraste a consecuencia."),
    ],
    ctx=("abc", "Redactas un aviso de ejemplo: «Hay una fuga de gas en el pasaje. ___, salga del lugar, no encienda fuego y avise a Bomberos». ¿Qué usarías?", "Por esa razón", "Como un río", "A pesar de ello", "La precaución es consecuencia directa de la fuga."),
    sc=[("¿Para qué sirve una comparación en un texto informativo?", "Para acercar algo a lo conocido y entenderlo", "Destaca una cualidad con una imagen familiar."),
        ("¿Qué marca «a pesar de ello»?", "Un contraste con lo anterior", "Algo ocurre aunque se esperaba otra cosa."),
        ("Da una locución de consecuencia.", "En consecuencia (o por eso, por lo tanto)", "Presenta lo que resulta de lo dicho.")],
    op=("Escribe un texto informativo de cuatro oraciones sobre prevenir caídas en casa (datos de ejemplo) con una comparación y dos locuciones.",
        "El piso mojado es como un jabón. Por esa razón, conviene secarlo. A pesar de ello, puede quedar húmedo. En consecuencia, camine con calma.",
        ["una comparación", "dos locuciones bien usadas", "todo trata del mismo tema"],
        ["texto de cuatro oraciones"],
        ["usar locuciones que contradicen el sentido", "comparación confusa"],
        "Revisa cada locución preguntando si hay causa, contraste o resultado."),
    reinforce="Inventa dos comparaciones sobre tu trayecto de ejemplo y explica qué destacan.",
    extend="Reemplaza las locuciones del texto del incendio por otras equivalentes y relee.",
)

# 6
build(
    O, 6, F6,
    use="Hoy reviso lo aprendido mejorando un texto repetitivo con los recursos de cohesión.",
    prior=["Conozco pronombres, sinónimos y elipsis.", "Uso conectores.", "Reconozco ambigüedades."],
    explain=[
        "Revisar la cohesión es leer buscando repeticiones, saltos y palabras sin referente. Para mejorar hay varias opciones: usar un pronombre, un sinónimo o un hiperónimo, omitir lo que se entiende y elegir conectores que muestren la relación correcta.",
        "No conviene cambiar todo: a veces repetir una palabra evita confusiones. La meta es que el texto sea claro.",
        "Después de reescribir, comprueba que la información sea la misma que antes. Mejorar el estilo no autoriza a inventar datos ni a quitar condiciones importantes, como la de inscribirse. Finalmente, anota qué recurso dominas y cuál quieres repasar.",
    ],
    vocab=[("repetición", "decir la misma palabra muchas veces"), ("reescribir", "volver a escribir para mejorar"), ("ambigüedad", "expresión que se entiende de dos maneras"), ("claridad", "que se entienda sin esfuerzo")],
    worked=[
        ("Quitar una repetición", "Ejemplo: «El taller abre. El taller cierra tarde.»", ["Se repite «el taller».", "Uno las ideas y omito el segundo."], "El taller abre y cierra tarde."),
        ("Unir con oposición", "Ejemplo: «Hay cupos. Pero hay que anotarse. Pero es rápido.»", ["Dos «pero» seguidos cansan.", "Cambio el segundo por una explicación."], "Hay cupos, pero hay que anotarse; el trámite es rápido."),
    ],
    mistakes=[("Reemplazar todo por «eso».", "El lector pierde el referente.", "Usa sinónimos claros."),
              ("Cambiar la información al reescribir.", "Se mejora la forma, no los datos.", "Compara las dos versiones.")],
    T=[
        ("ab", "{F} ¿Cuál es el principal problema?", "Repite «la biblioteca» y «pero»", "No tiene tema", "Las mismas palabras abren varias oraciones y cansan al leer."),
        ("{F} ¿Cuántas veces aparece «La biblioteca» al inicio de oración? Escribe el número.", "tres", "Las tres primeras oraciones comienzan con esas palabras."),
        ("abc", "{F} ¿Qué puede reemplazar a la segunda «La biblioteca»?", "El recinto", "La gente", "El computador", "Recinto nombra el mismo lugar sin repetirlo."),
        ("abc", "{F} ¿Cuál une bien las dos primeras ideas con computadores y libros?", "Ahora tiene computadores y además presta libros", "Ahora computadores pero libros", "Tiene computadores porque presta libros", "Además suma las dos informaciones sin oponerlas."),
        ("ab", "{F} «La gente puede usar los computadores gratis. ___ debe inscribirse».", "Sin embargo,", "Por ejemplo,", "Hay una condición que contrasta con el uso gratuito."),
        ("{F} Escribe el pronombre que reemplaza a «los computadores» en «puede usar___ gratis».", "los", "El pronombre los concuerda con computadores."),
        ("abc", "{F} ¿Cuál mejora las dos oraciones finales?", "Debe inscribirse, aunque el trámite es rápido", "Pero pero se inscribe", "Es rápida la gente", "Aunque reduce la repetición y conserva ambas ideas."),
        ("ab", "¿Qué hiperónimo agrupa libros y computadores en una biblioteca?", "recursos", "teclados", "Recursos incluye todo lo que el lugar ofrece."),
        ("abc", "¿Cuál usa bien la elipsis?", "La sala abre de día y cierra de noche.", "La sala abre de día y la sala la sala cierra.", "Abre. Noche.", "El sujeto se omite en la segunda parte y se entiende."),
        ("abc", "{F} ¿Qué dato NO se debe perder al reescribir?", "Que hay que inscribirse", "Que la palabra biblioteca aparece tres veces", "Que hay dos puntos seguidos", "Es una condición que el lector necesita conocer."),
        ("ab", "¿Cuál reescritura agrega un dato inventado?", "La biblioteca presta libros toda la noche.", "El recinto presta libros.", "El original no dice nada sobre atender de noche."),
        ("abc", "¿Cuándo conviene repetir una palabra?", "Cuando otra opción podría confundir", "Siempre, en cada oración", "Nunca, bajo ninguna razón", "La claridad importa más que evitar toda repetición."),
        ("ab", "«La encargada habló con la usuaria porque ella llegó tarde». ¿Es claro?", "No: «ella» puede ser cualquiera de las dos", "Sí: solo puede ser la encargada", "Los dos nombres femeninos compiten como referente."),
    ],
    ctx=("abc", "Te piden mejorar un aviso de ejemplo: «La reunión es el jueves. La reunión es en la sede». ¿Qué versión eliges?", "La reunión es el jueves en la sede.", "La reunión es. La sede es jueves.", "Es el jueves.", "Une los dos datos sin repetir ni perder información."),
    sc=[("¿Qué se busca al revisar la cohesión?", "Repeticiones, saltos y palabras sin referente", "Son los puntos que suelen romper la unión."),
        ("¿Qué es una ambigüedad?", "Algo que se entiende de dos maneras", "Hay que reescribir nombrando con claridad."),
        ("¿Al reescribir se pueden cambiar los datos?", "No, solo la forma de decirlos", "La información debe ser la misma que antes.")],
    op=("{F}\nReescribe el texto con al menos tres recursos de cohesión, sin cambiar datos. Anota qué recurso usaste y cuál quieres repasar.",
        "La biblioteca municipal renovó su sala. Ahora tiene computadores y, además, presta libros. La gente puede usarlos gratis, aunque debe inscribirse; el trámite es rápido. Usé: elipsis, además, pronombre. Repasar: hiperónimos.",
        ["tres recursos", "mismos datos", "autoevaluación"],
        ["texto reescrito"],
        ["perder la condición de inscripción", "dejar un pronombre sin referente"],
        "Compara dato por dato tu versión con la original."),
    reinforce="Mejora: «Compré pan. El pan está en la mesa. El pan es integral».",
    extend="Escribe una noticia de ejemplo de cinco oraciones con cadena de referencia y tres conectores distintos.",
)

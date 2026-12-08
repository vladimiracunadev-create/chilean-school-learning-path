"""Lenguaje y Comunicación EPJA Nivel 3, módulo 4: OAD-15, personajes tipo en obras dramáticas y su evolución. Escenas inventadas; se menciona una comedia clásica de dominio público resumida con palabras propias."""
from __future__ import annotations

from epja_leco_nb2_common import build

O = "EPJA-LECO-NB3-OAD-15"

F1 = "Escena de ejemplo «Plata guardada». (Pieza a oscuras.) DON FERMÍN: (contando billetes) ¿Prendiste la luz? ¡La luz cuesta! SOBRINA: Tío, necesito para el remedio. DON FERMÍN: ¿Remedio? Duerme, que dormir es gratis. (Esconde la caja bajo la cama.)"
F2 = "Escena de ejemplo «El gran viaje». (Almacén.) CAPITÁN BRAVO: Yo, que crucé siete mares y espanté piratas, no temo a nada. ALMACENERA: Qué bueno, porque hay un ratón en el mostrador. CAPITÁN BRAVO: (saltando sobre una silla) ¡Sáquelo, sáquelo! ¡Es enorme!"
F3 = "Escena de ejemplo «La carta». (Sala de una casa antigua.) DOÑA AMALIA: Julia se casará con el notario. Es un hombre serio. JULIA: Quiero a Martín, el carpintero. PETRONA, empleada de la casa: (en voz baja) Señora, ¿serio el notario? Debe plata en tres almacenes. DOÑA AMALIA: ¿Cómo? PETRONA: (guiñando a Julia) Yo solo barro y escucho."
F4 = "Resumen propio de «El enfermo imaginario», comedia francesa de Molière (siglo XVII): Argan cree estar muy enfermo y quiere casar a su hija Angélica con un médico para tener atención en casa. Ella ama a Cléante. Belina, segunda esposa de Argan, finge cariño y espera su dinero. Toinette, la criada, usa su ingenio para que Argan descubra la verdad."
F5 = "Escena de ejemplo «El grupo del barrio». (Doña Chela graba un audio para el grupo de mensajes del barrio.) DOÑA CHELA: (asomada a la ventana) Vecinos, no quiero meterme, pero al del número 12 le llegó un paquete grandísimo. DON LALO: (respondiendo en el grupo) ¿Y qué tiene? DOÑA CHELA: Nada, nada. Solo que lo recibió de noche. ¡Y yo no pregunto!"
F6 = "Escena de ejemplo «El jefe». (Bodega.) Escena 1. DON RUFINO: (golpeando la mesa) Aquí nadie opina. Se hace lo que digo. Escena 3, una semana después. (Una caja se ha caído; DON RUFINO tiene el brazo vendado.) DON RUFINO: Camila, tú avisaste que la repisa estaba suelta. No te escuché. (Pausa.) ¿Qué más ven ustedes que yo no veo?"

build(
    O, 1, F1,
    use="Hoy reconozco figuras que se repiten en historias, teleseries y chistes.",
    prior=["Conozco personajes de teleseries que se parecen entre sí.", "Sé caracterizar con pruebas.", "Sé qué es un estereotipo."],
    explain=[
        "Un personaje tipo es una figura que reúne rasgos conocidos y repetidos: el avaro, el fanfarrón, la criada astuta, la vecina entrometida. El público los reconoce rápido, porque la tradición los ha usado muchas veces.",
        "Se parecen a los estereotipos de la publicidad porque simplifican. En la comedia, esa exageración sirve para hacer reír y también para criticar una conducta de la sociedad, como la codicia o la mentira.",
        "Para reconocer uno, fíjate en el rasgo que se exagera. Si todo lo que el personaje dice y hace gira en torno a lo mismo, probablemente estás ante un personaje tipo. Después pregunta qué conducta se está criticando.",
    ],
    vocab=[("personaje tipo", "figura con rasgos conocidos que se repiten"), ("avaro", "quien guarda el dinero y no quiere gastarlo"), ("exageración", "presentar un rasgo mucho más grande de lo normal"), ("comedia", "obra dramática que busca hacer reír")],
    worked=[
        ("Reconocer el rasgo", "«GALÁN: Todas las damas suspiran por mí.»", ["Se alaba su atractivo.", "Exagera: «todas»."], "Es el tipo del presumido"),
        ("Qué critica", "«El médico habla con palabras que nadie entiende para parecer sabio.»", ["Rasgo: apariencia de saber.", "Se ríe de quien impresiona sin explicar."], "Critica la falsa sabiduría"),
    ],
    mistakes=[("Creer que cualquier personaje es un personaje tipo.", "Los personajes complejos tienen rasgos variados y cambiantes.", "Busca un rasgo exagerado y reconocible."), ("Aplicar el tipo a personas reales.", "Una persona es mucho más que un rasgo.", "Usa el concepto para personajes, no para etiquetar vecinos.")],
    T=[
        ("abc", "{F} ¿Qué hace don Fermín al comienzo?", "Cuenta billetes", "Barre la pieza", "Toma un remedio", "La primera acotación lo muestra contando billetes."),
        ("{F} ¿Dónde esconde la caja?", "Bajo la cama", "La última acotación de la escena lo indica."),
        ("abc", "{F} ¿Qué pide la sobrina?", "Dinero para un remedio", "Una cama nueva", "Que apague la luz", "Dice que necesita para el remedio."),
        ("abc", "{F} ¿Qué personaje tipo representa don Fermín?", "El avaro", "El fanfarrón", "El galán", "Todo lo que hace gira en torno a no gastar."),
        ("ab", "{F} ¿Qué frase exagera más su rasgo?", "«Duerme, que dormir es gratis»", "«¿Remedio?»", "Propone dormir en vez de gastar en salud."),
        ("abc", "{F} ¿Qué conducta critica la escena?", "Poner el dinero por encima de las personas", "Dormir temprano", "Tener familiares", "Niega ayuda a su sobrina para no gastar."),
        ("abc", "¿Cuál es un rasgo típico del fanfarrón?", "Contar hazañas que no puede probar", "Guardar silencio siempre", "Prestar dinero sin pensar", "El fanfarrón se alaba con exageración."),
        ("abc", "«NANA: (aparte) Estos patrones no ven lo que pasa en su propia cocina. Yo sí.» ¿Qué tipo sugiere?", "La sirvienta astuta", "El avaro", "El fanfarrón", "Observa más que sus patrones y sabe usarlo."),
        ("abc", "¿Cuál descripción corresponde a un personaje complejo y no a un tipo?", "A ratos es generosa, a ratos mezquina, y duda de sí misma", "Solo piensa en ahorrar", "Cada frase es una hazaña inventada", "Tiene rasgos variados y también varias contradicciones."),
        ("ab", "{F} ¿Por qué el público ríe y a la vez se incomoda?", "La exageración es cómica, pero hay alguien que necesita ayuda", "Porque la luz está apagada", "La risa convive con la necesidad de la sobrina."),
        ("abc", "{F} Si don Fermín entregara el dinero feliz en la primera línea, ¿qué pasaría?", "Dejaría de funcionar como avaro", "Sería todavía más avaro", "Se volvería sobrina", "El tipo depende de que el rasgo se mantenga."),
        ("abc", "Alguien dice «mi vecino es un don Fermín». ¿Cuál es el cuidado necesario?", "No reducir a una persona real a un solo rasgo", "Comprobar si tiene cama", "Representarlo sin su permiso", "El tipo simplifica; las personas son más complejas."),
        ("abc", "{F} ¿Cómo se relacionan personaje tipo y estereotipo?", "Ambos simplifican rasgos; la comedia puede usarlos para criticar", "No tienen nada en común", "El estereotipo solo existe en el teatro", "Comparten la simplificación, con usos distintos."),
    ],
    ctx=("abc", "Tu grupo quiere una escena cómica sobre quien nunca pone su cuota para el té del trabajo. ¿Qué personaje tipo conviene, sin nombrar a nadie real?", "Un avaro inventado con excusas exageradas", "Un galán enamorado", "Un capitán valiente", "El rasgo que se quiere mostrar es no gastar, y se usa ficción."),
    sc=[("En una comedia: ¿qué es un personaje tipo?", "Una figura con rasgos conocidos y repetidos", "Por eso el público lo reconoce muy rápido."), ("¿Para qué exagera la comedia?", "Para hacer reír y criticar conductas", "La exageración hace visible el defecto."), ("¿Cómo reconozco un tipo?", "Todo gira en torno a un mismo rasgo", "Sus palabras y actos lo repiten.")],
    op=("Anota un personaje tipo que reconozcas de historias o teleseries (sin personas reales): rasgo, ejemplo de frase y qué critica.", "La suegra metiche: opina de todo. Frase: «Así no se hace el arroz». Critica la falta de respeto por las decisiones ajenas.", ["nombra el rasgo", "inventa una frase coherente", "dice qué conducta critica"], ["tres líneas en el cuaderno"], ["usar a una persona real", "no explicar la crítica"], "Pregunta: «¿Qué rasgo se repite siempre?»."),
    reinforce="Escribe dos réplicas más de don Fermín que mantengan su rasgo.",
    extend="Reescribe la escena con un tío complejo, que quiere ahorrar pero también cuida a su sobrina.",
)

build(
    O, 2, F2,
    use="Hoy aprendo los nombres y rasgos de algunos personajes tipo.",
    prior=["Sé qué es un personaje tipo.", "Reconozco la exageración.", "Leo acotaciones."],
    explain=[
        "Algunos tipos muy usados son: el avaro, que no gasta; el fanfarrón, que presume de valor; el enamorado, que solo piensa en su amor; el viejo mandón, que decide por otros; y el criado astuto, que resuelve con ingenio.",
        "La caracterización de un tipo reúne rasgos físicos, psicológicos y morales. Los psicológicos son maneras de sentir y pensar. Los morales se refieren a lo que el personaje considera bueno o malo y cómo actúa.",
        "El humor suele nacer del contraste entre lo que el personaje dice de sí mismo y lo que hace. Cuando alguien proclama que nada lo asusta y luego huye, el público descubre la verdad antes que él.",
    ],
    vocab=[("fanfarrón", "quien presume de valor o méritos que no demuestra"), ("rasgo psicológico", "manera de sentir o pensar"), ("rasgo moral", "relacionado con lo bueno y lo malo en la conducta"), ("contraste", "diferencia marcada entre dos cosas")],
    worked=[
        ("Clasificar rasgos", "Personaje: anciano encorvado, desconfiado, que engaña con los precios.", ["Encorvado: físico.", "Desconfiado: psicológico.", "Engaña: moral."], "Tiene un rasgo físico, uno psicológico y uno moral"),
        ("Ver el contraste", "«Soy el más ordenado.» (No encuentra sus llaves entre montones de papeles.)", ["Dice: ordenado.", "Se ve: desorden."], "El contraste produce risa"),
    ],
    mistakes=[("Creer lo que el personaje dice de sí mismo.", "Sus actos pueden desmentirlo.", "Compara palabras con acciones."), ("Llamar rasgo moral a la estatura.", "La estatura es física.", "Moral es lo que tiene que ver con obrar bien o mal.")],
    T=[
        ("abc", "{F} ¿De qué presume el capitán?", "De haber cruzado mares y espantado piratas", "De vender queso", "De criar ratones", "Lo declara en su primera intervención."),
        ("{F} ¿Qué animal hay en el mostrador?", "Un ratón", "La almacenera lo avisa en su respuesta."),
        ("abc", "{F} ¿Qué hace el capitán al saberlo?", "Salta sobre una silla", "Atrapa al ratón", "Sale a navegar", "La acotación muestra cuál fue su reacción."),
        ("abc", "{F} ¿Qué personaje tipo es?", "El fanfarrón", "El avaro", "El criado astuto", "Presume de valentía que no demuestra."),
        ("ab", "{F} ¿De dónde nace el humor?", "Del contraste entre sus palabras y su susto", "Del precio de los productos", "Dice no temer a nada y salta por un ratón."),
        ("abc", "{F} La «valentía» del capitán es…", "algo que dice, pero no demuestra", "un rasgo físico", "la causa de que venza al ratón", "Sus propios actos desmienten lo que dice."),
        ("abc", "¿Cuál es un rasgo psicológico?", "Desconfiado", "Bajo de estatura", "De barba blanca", "Es una forma de pensar y sentir."),
        ("abc", "¿Cuál es un rasgo moral?", "Miente para sacar ventaja", "Usa sombrero", "Camina cojeando", "Se refiere a obrar mal con otros."),
        ("abc", "«PADRE: En esta casa se estudia lo que yo digo y te casas con quien yo elija.» ¿Qué tipo es?", "El viejo mandón", "El enamorado", "El fanfarrón", "Decide por otras personas sin escuchar a nadie."),
        ("abc", "«JOVEN: No como, no duermo; solo pienso en sus ojos.» ¿Qué tipo es y cuál es su exageración?", "El enamorado, que reduce su vida al amor", "El avaro, que ahorra comida", "El mandón, que da órdenes", "Todo gira en torno a su sentimiento."),
        ("ab", "{F} ¿La almacenera es un personaje que ayuda a descubrir la verdad?", "Sí: al avisar del ratón deja ver al capitán", "No: ella inventa las hazañas", "Su aviso provoca la reacción que lo delata."),
        ("abc", "{F} ¿Qué conducta social se critica?", "Alardear de méritos para impresionar", "Tener un almacén limpio", "Viajar por trabajo", "La risa recae sobre quien presume sin sustento."),
        ("abc", "{F} ¿Qué cambio convertiría al capitán en un personaje más complejo?", "Que admita su miedo y cuente por qué necesita parecer valiente", "Que salte a una silla más alta", "Que hable de más piratas", "Reconocer una contradicción y su motivo agrega profundidad."),
    ],
    ctx=("abc", "En un video de ejemplo, alguien dice ser «experto en arreglos» y deja la llave de agua peor. Un compañero quiere actuarlo. ¿Qué rasgo debe exagerar?", "La confianza en sí mismo que sus actos desmienten", "La generosidad con el dinero", "El silencio permanente", "Es el contraste propio del fanfarrón."),
    sc=[("¿Qué caracteriza al fanfarrón?", "Presume de valor o méritos que no demuestra", "Sus propios actos contradicen lo que dice."), ("¿Qué tres clases de rasgos hay?", "Físicos, psicológicos y morales", "Las tres juntas arman la caracterización completa."), ("¿Qué contraste produce humor?", "Entre lo que se dice y lo que se hace", "El público lo nota antes que el personaje.")],
    op=("Crea un personaje tipo nuevo del mundo actual: nombre, un rasgo físico, uno psicológico, uno moral y una frase.", "Don Pantalla: ojos cansados (físico), ansioso (psicológico), ignora a quien le habla (moral). Frase: «Espera, que me están dando me gusta».", ["tres rasgos bien clasificados", "una frase coherente", "no representa a una persona real"], ["una ficha de personaje"], ["confundir tipos de rasgos", "frase sin relación"], "Pregunta: «¿Qué quieres que el público critique al reír?»."),
    reinforce="Escribe dos frases de un personaje: una que presume y otra acotación que lo desmiente.",
    extend="Compara en cuatro líneas al capitán con don Fermín: qué rasgo exagera cada uno y qué critica.",
)

build(
    O, 3, F3,
    use="Hoy sigo cuatro etapas para analizar un personaje tipo comparándolo con su modelo.",
    prior=["Conozco varios personajes tipo.", "Clasifico rasgos.", "Busco pruebas en diálogos y acotaciones."],
    explain=[
        "Para analizar un personaje tipo sigue cuatro etapas. Uno: reúno lo que dice y hace. Dos: reúno lo que otros dicen de él y lo que indican las acotaciones. Tres: comparo con las características del tipo. Cuatro: redacto una conclusión.",
        "El modelo del criado astuto tiene estos rasgos: ocupa un puesto humilde, observa y escucha, sabe más de lo que sus patrones creen, y usa el ingenio para ayudar o salirse con la suya.",
        "La comparación puede mostrar coincidencias y diferencias. Un personaje puede cumplir casi todo el modelo y tener una motivación propia. Decirlo hace tu análisis más preciso que poner solo una etiqueta.",
    ],
    vocab=[("modelo", "conjunto de rasgos que define un tipo"), ("ingenio", "habilidad para resolver con astucia"), ("organizador", "esquema para ordenar información"), ("coincidencia", "rasgo que se repite en personaje y modelo")],
    worked=[
        ("Etapas 1 y 2", "«TOÑO (junior): Yo reparto café. (El gerente habla sin fijarse en él.)»", ["Dice: reparte café.", "Acotación: no lo toman en cuenta, así que oye todo."], "Toño ocupa un puesto humilde desde el que escucha"),
        ("Etapas 3 y 4", "Toño usa lo que oyó para avisar a una compañera de un error en su contrato de ejemplo.", ["Modelo: escucha y usa el ingenio.", "Coincide y además ayuda."], "Toño es un criado astuto en versión de oficina, movido por lealtad"),
    ],
    mistakes=[("Poner la etiqueta sin comparar rasgos.", "No se demuestra que calce con el modelo.", "Une cada rasgo del modelo con una prueba."), ("Olvidar lo que dicen los demás personajes.", "En el teatro también así conocemos a alguien.", "Anota diálogos ajenos y acotaciones.")],
    T=[
        ("abc", "{F} ¿Con quién quiere doña Amalia casar a Julia?", "Con el notario", "Con el carpintero", "Con un almacenero", "Lo anuncia en su primera línea."),
        ("{F} ¿Cómo se llama el carpintero?", "Martín", "Julia dice que quiere a Martín."),
        ("abc", "{F} ¿Qué revela Petrona?", "Que el notario debe plata en tres almacenes", "Que Martín es notario", "Que Julia ya se casó", "Es la información que cambia la reacción de la señora."),
        ("abc", "{F} ¿Qué personaje tipo representa Petrona?", "La criada astuta", "La madre mandona", "La joven enamorada", "Escucha, sabe más de lo que creen y ayuda con ingenio."),
        ("abc", "{F} ¿Y doña Amalia?", "La autoridad que decide el matrimonio de otra persona", "La fanfarrona que presume viajes", "La avara que cuenta billetes", "Dispone con quién debe casarse Julia."),
        ("ab", "{F} ¿Qué muestra el guiño a Julia?", "Que Petrona está de su lado y actúa con intención", "Que tiene sueño", "El gesto del ojo revela una complicidad."),
        ("abc", "{F} ¿Qué prueba que Petrona usa el ingenio?", "Pregunta «¿serio el notario?» y deja caer el dato justo", "Barre sin hablar", "Obedece sin comentar", "Desarma el argumento de la señora con una información precisa."),
        ("abc", "{F} «Yo solo barro y escucho» tiene un efecto de…", "falsa modestia que disimula su intervención", "queja por el trabajo", "confesión de sordera", "Se presenta como poco importante justo después de influir."),
        ("abc", "¿Cuál es la segunda etapa del análisis?", "Reunir lo que otros dicen y lo que indican las acotaciones", "Redactar la conclusión", "Inventar rasgos nuevos", "Completa la información que da el propio personaje."),
        ("abc", "{F} ¿Qué conclusión está mejor construida?", "Petrona calza con la criada astuta: humilde, escucha y usa un dato para ayudar a Julia", "Petrona es criada porque barre", "Petrona es simpática", "Une rasgos del modelo con pruebas."),
        ("ab", "{F} ¿Está probado que doña Amalia aceptará a Martín?", "No: solo muestra sorpresa por la deuda", "Sí: ya fijó la boda", "Su «¿Cómo?» no anuncia ninguna decisión."),
        ("abc", "{F} ¿Qué critica la escena sobre la elección de la madre?", "Juzgar a alguien por su apariencia de seriedad e imponer un matrimonio", "Que existan carpinteros", "Barrer la sala", "La seriedad era solo apariencia y la hija no era consultada."),
        ("abc", "Un personaje es criado, no escucha nada y solo se duerme. Comparado con el criado astuto…", "coincide en el puesto, pero no en el ingenio", "calza por completo", "es un fanfarrón", "El puesto solo no basta para el modelo."),
    ],
    ctx=("abc", "Una compañera dice que en una teleserie de ejemplo la secretaria «lo sabe todo y arregla los enredos». ¿Qué comparación es correcta?", "Se parece a la criada astuta en versión actual", "Es igual al avaro", "No se puede comparar con ningún tipo", "Comparte observación e ingenio desde un puesto de apoyo."),
    sc=[("¿Cuáles son las cuatro etapas?", "Lo que dice y hace; lo que otros y las acotaciones muestran; comparar; concluir", "Las etapas ordenan las pruebas antes de concluir."), ("¿Qué rasgos tiene el criado astuto?", "Puesto humilde, observa, sabe más y usa el ingenio", "Es el modelo que sirve para comparar."), ("¿Por qué anotar diferencias?", "Porque precisan el análisis más que una etiqueta", "Las diferencias muestran lo propio del personaje.")],
    op=("{F} Aplica las cuatro etapas a Petrona en cuatro líneas.", "1) Dice que el notario debe plata. 2) Acotaciones: voz baja y guiño. 3) Coincide: humilde, escucha, ingeniosa. 4) Es la criada astuta que ayuda a Julia.", ["sigue las cuatro etapas", "usa diálogo y acotación", "compara con el modelo"], ["cuatro líneas numeradas"], ["etiquetar sin pruebas", "saltar la comparación"], "Pregunta: «¿Qué rasgo del modelo prueba cada línea?»."),
    reinforce="Haz un organizador de dos columnas para doña Amalia: lo que dice y lo que eso muestra.",
    extend="Escribe cómo Petrona ayuda a averiguar si Martín es digno de confianza, con una escena breve.",
)

build(
    O, 4, F4,
    use="Hoy practico con apoyo usando una comedia clásica para ver cómo los tipos critican a la sociedad.",
    prior=["Aplico las cuatro etapas.", "Conozco la criada astuta.", "Sé que la comedia critica riendo."],
    explain=[
        "Molière fue un autor francés del siglo XVII que escribió comedias. En ellas usó personajes tipo para burlarse de defectos de su sociedad. «El enfermo imaginario» es una de las más conocidas.",
        "Aquí no leemos el texto original, sino un resumen escrito para este cuaderno. Alcanza para reconocer los tipos y lo que cada uno quiere. Si puedes leer o ver la obra completa, encontrarás muchos detalles más.",
        "Usa este apoyo para cada personaje: qué quiere, qué rasgo se exagera, a qué tipo se parece y qué conducta critica. Un tipo puede repetirse en otra época con ropa distinta.",
    ],
    vocab=[("hipocondríaco", "quien se cree enfermo sin motivo suficiente"), ("interesado", "quien actúa buscando su propio beneficio"), ("criada", "empleada de la casa"), ("clásico", "obra antigua que se sigue leyendo y representando")],
    worked=[
        ("Analizar a Argan", "Argan quiere un yerno médico.", ["Quiere atención en casa.", "Rasgo exagerado: preocupación por su salud.", "No piensa en lo que desea su hija."], "Es el enfermo imaginario, que pone su temor por sobre los demás"),
        ("Analizar a Belina", "Belina finge cariño.", ["Quiere el dinero.", "Aparenta afecto.", "Calza con la esposa interesada."], "Critica la falsedad por conveniencia"),
    ],
    mistakes=[("Creer que Argan está gravemente enfermo.", "El título y el resumen indican que su enfermedad es imaginada.", "Atiende a la palabra «cree»."), ("Confundir lo que un personaje finge con lo que siente.", "Belina aparenta cariño.", "Busca qué quiere en realidad.")],
    T=[
        ("abc", "{F} ¿Quién cree estar muy enfermo?", "Argan", "Cléante", "Toinette", "El resumen lo señala al comienzo."),
        ("{F} ¿A quién ama Angélica?", "A Cléante", "El resumen dice que ella ama a Cléante."),
        ("abc", "{F} ¿Para qué quiere Argan un yerno médico?", "Para tener atención en casa", "Para ayudar a Cléante", "Para que Belina estudie", "Su interés es su propia salud."),
        ("abc", "{F} ¿Qué espera Belina?", "El dinero de Argan", "Casarse con Cléante", "Ser médica", "Finge cariño mientras espera la plata."),
        ("abc", "{F} ¿Qué tipo representa Toinette?", "La criada astuta", "La joven enamorada", "El avaro", "Usa su ingenio para revelar la verdad."),
        ("ab", "{F} ¿Qué personaje aparenta algo que no siente?", "Belina", "Angélica", "El resumen dice que Belina finge cariño."),
        ("abc", "{F} ¿Cuál es el conflicto de Angélica?", "Su amor frente al matrimonio que su padre quiere", "Su enfermedad frente a los médicos", "Su trabajo frente al estudio", "Argan quiere casarla con alguien distinto del que ama."),
        ("abc", "{F} ¿Qué rasgo de Argan se exagera?", "El temor por su salud", "La valentía", "La generosidad", "De ese temor nace su decisión sobre la hija."),
        ("abc", "{F} ¿Qué conducta critica el personaje de Argan?", "Poner el propio miedo por sobre la felicidad de la familia", "Cuidar la salud cuando hay una enfermedad", "Querer a una hija", "Decide el futuro de ella para calmar su temor."),
        ("abc", "¿Cuál versión actual se parece más a Argan?", "Quien busca síntomas en internet a cada hora y exige que todos lo atiendan", "Quien va a su control cuando le corresponde", "Quien cuida a un familiar enfermo", "Exagera la preocupación y la impone a otros."),
        ("ab", "{F} ¿La comedia se burla de toda persona que consulta a un médico?", "No: se burla de una preocupación exagerada y de quienes se aprovechan", "Sí: dice que nadie debe consultar", "Ante dudas de salud corresponde consultar; el blanco es la exageración."),
        ("abc", "{F} ¿Qué función cumple Toinette en la trama?", "Hacer que Argan vea lo que no veía", "Apoyar el engaño de Belina", "Elegir ella al novio", "El resumen dice que logra que descubra la verdad."),
        ("abc", "{F} ¿Por qué se puede seguir representando una obra tan antigua?", "Porque el miedo exagerado y el interés disfrazado aún se reconocen", "Porque ocurre en el futuro", "Porque no tiene personajes", "El contexto de recepción cambia, pero las conductas se reconocen."),
    ],
    ctx=("abc", "Un grupo quiere trasladar la comedia a una población actual. ¿Qué debe conservar para que se reconozcan los tipos?", "Lo que cada personaje quiere y su rasgo exagerado", "La ropa francesa del siglo XVII", "Los nombres en francés", "El tipo depende de rasgos y deseos, no del vestuario."),
    sc=[("¿Qué es un hipocondríaco?", "Quien se cree enfermo sin motivo suficiente", "Es el rasgo central de Argan."), ("¿Quién es Toinette?", "La criada ingeniosa de la casa de Argan", "En la obra representa a la criada astuta."), ("¿Qué cuatro puntos guían cada personaje?", "Qué quiere, rasgo exagerado, tipo y crítica", "Esos puntos sirven para comparar los personajes.")],
    op=("{F} Elige un personaje y completa: qué quiere, rasgo, tipo y crítica.", "Belina: quiere el dinero; finge cariño; esposa interesada; critica la falsedad por conveniencia.", ["completa los cuatro puntos", "se apoya en el resumen", "no agrega hechos inventados como si fueran de la obra"], ["cuatro líneas en el cuaderno"], ["confundir personajes", "no decir qué se critica"], "Pregunta: «¿Esto lo dice el resumen o lo imaginaste?»."),
    reinforce="Escribe en tus palabras el conflicto de Angélica en dos oraciones.",
    extend="Inventa una escena actual, claramente tuya, donde una Toinette de hoy abra los ojos a un Argan.",
)

build(
    O, 5, F5,
    use="Hoy aplico el análisis a un personaje tipo de la vida de barrio y reflexiono sobre su efecto.",
    prior=["Reconozco tipos.", "Comparo con un modelo.", "Distingo personaje y persona real."],
    explain=[
        "Los personajes tipo cambian con la época. La vecina que miraba tras la cortina hoy puede ser quien comenta todo en el grupo de mensajes. El rasgo sigue; el escenario es otro.",
        "El entrometido tiene este modelo: observa la vida ajena, asegura que no quiere meterse, difunde suposiciones y siembra sospechas. La risa nace de negar lo que está haciendo.",
        "Reflexionar sobre el tipo es preguntar qué efectos tiene esa conducta en la comunidad y a quién puede perjudicar. También conviene revisar el estereotipo: el chisme no es cosa de un solo sexo ni de una edad.",
    ],
    vocab=[("entrometido", "quien se mete en asuntos ajenos"), ("suposición", "idea que se da por cierta sin prueba"), ("sospecha", "desconfianza sin certeza"), ("actualizar", "llevar algo a la época presente")],
    worked=[
        ("Actualizar un tipo", "El fanfarrón antiguo presumía de batallas.", ["Rasgo: presumir.", "Hoy: presume en redes de viajes que no hizo."], "Es el mismo tipo en un escenario actual"),
        ("Medir el efecto", "Un rumor de ejemplo dice que un puesto de la feria engaña con el peso.", ["No hay prueba.", "Los clientes dejan de comprar."], "La suposición daña a quien trabaja"),
    ],
    mistakes=[("Decir que las chismosas son siempre mujeres.", "Es un estereotipo; el rasgo puede tenerlo cualquiera.", "Describe la conducta sin atribuirla a un grupo."), ("Aceptar la frase «yo no quiero meterme».", "Lo que viene después puede desmentirla.", "Compara la frase con los actos.")],
    T=[
        ("abc", "{F} ¿Desde dónde observa doña Chela?", "Desde la ventana", "Desde la bodega", "Desde un bus", "La acotación dice que está asomada."),
        ("{F} ¿En qué número vive el vecino que recibió el paquete?", "12", "Doña Chela habla del número 12."),
        ("abc", "{F} ¿Qué asegura doña Chela que no quiere hacer?", "Meterse", "Dormir", "Recibir paquetes", "Empieza diciendo que no quiere meterse."),
        ("abc", "{F} ¿Qué personaje tipo representa?", "La vecina entrometida", "La criada astuta", "La enamorada", "Observa y comenta la vida ajena."),
        ("ab", "{F} ¿Qué contraste produce humor?", "Dice que no pregunta mientras difunde lo que vio", "Vive en un barrio y usa un chat", "Lo que hace contradice claramente sus propias palabras."),
        ("abc", "{F} ¿Qué sugiere al destacar que lo recibió de noche?", "Una sospecha sin ninguna prueba", "Un horario de reparto confirmado", "Una invitación a una fiesta", "Insinúa que hay algo raro sin afirmarlo."),
        ("abc", "{F} ¿A quién puede perjudicar su comentario?", "Al vecino del número 12", "A quien vende ventanas", "A nadie en ningún caso", "Queda bajo sospecha sin poder explicarse."),
        ("abc", "¿Cuál es la versión actual del fanfarrón?", "Quien publica logros que nunca tuvo", "Quien guarda cada boleta", "Quien escucha antes de opinar", "Mantiene el rasgo de presumir sin sustento."),
        ("abc", "{F} Don Lalo pregunta «¿Y qué tiene?». ¿Qué efecto tiene?", "Deja ver que no hay motivo claro de alarma", "Confirma que el paquete es peligroso", "Termina la amistad del barrio", "La pregunta pide la razón que ella no tiene."),
        ("abc", "{F} ¿Qué intervención de un vecino frenaría el rumor?", "«Si no sabemos nada, mejor no suponer»", "«Cuenta más, seguro es algo malo»", "«Reenviemos el dato a todos»", "Evita convertir una observación en acusación."),
        ("ab", "{F} Un compañero dice que el chisme es propio de señoras mayores. ¿Qué respondes?", "Es un estereotipo: cualquiera puede ser entrometido", "Es correcto porque doña Chela lo es", "Un personaje no representa a todo un grupo."),
        ("abc", "{F} Si al final doña Chela descubre que era una silla de ruedas y se disculpa, ¿qué ocurre con el personaje?", "Cambia: empieza a reconocer el daño de suponer", "Sigue exactamente igual", "Se convierte en avara", "Pedir disculpas muestra una evolución del personaje."),
        ("abc", "{F} ¿Qué visión de mundo critica la escena?", "Que la vida privada de otros es asunto de todos", "Que existan repartos", "Que los vecinos se saluden", "Sembrar sospechas invade la privacidad del vecino."),
    ],
    ctx=("abc", "En un grupo de mensajes de ejemplo alguien escribe: «No es por hablar, pero la nueva del turno llega en auto caro». ¿Qué respuesta aplica lo aprendido?", "«No sabemos nada de eso y no es asunto nuestro»", "«Averigüemos cuánto gana»", "«Seguro hay algo turbio»", "Frena la suposición y respeta su privacidad."),
    sc=[("¿Qué rasgos tiene el entrometido?", "Observa lo ajeno, niega meterse y siembra sospechas", "Esos rasgos forman el modelo del tipo."), ("¿Qué significa actualizar un tipo?", "Mantener el rasgo en un escenario presente", "Cambia la época, no la conducta central."), ("¿Por qué revisar el estereotipo?", "Para no atribuir una conducta a todo un grupo", "Ese rasgo puede tenerlo una persona cualquiera.")],
    op=("{F} Escribe en cuatro líneas: rasgo, prueba, efecto en la comunidad y tu reflexión.", "Es entrometida. Prueba: «yo no pregunto», pero avisa del paquete. Efecto: sospechas sobre el vecino. Pienso que antes de comentar hay que respetar.", ["nombra el tipo", "cita una prueba", "reflexiona sobre el daño posible"], ["cuatro líneas en el cuaderno"], ["etiquetar a vecinos reales", "olvidar el efecto"], "Pregunta: «¿Cómo se sentiría la persona comentada?»."),
    reinforce="Convierte a doña Chela en don Chelo y comprueba que el rasgo funciona igual.",
    extend="Escribe una escena donde el vecino del número 12 responde con calma y el grupo reflexiona.",
)

build(
    O, 6, F6,
    use="Hoy reviso lo aprendido analizando cómo evoluciona un personaje tipo.",
    prior=["Reconozco personajes tipo.", "Comparo con el modelo.", "Noto cambios dentro de una obra."],
    explain=[
        "La evolución de un personaje es el cambio que vive a lo largo de la obra. Muchos tipos no cambian: el avaro sigue avaro hasta el final, y de eso nace la risa.",
        "Otras veces un personaje comienza como tipo y luego se vuelve más complejo. Un hecho lo obliga a mirar de otra forma, y aparecen dudas, disculpas o decisiones nuevas.",
        "Para analizar la evolución compara tres momentos: cómo era, qué ocurrió y cómo quedó. Apoya cada momento con una prueba y pregúntate si el cambio es completo o apenas comienza.",
    ],
    vocab=[("evolución", "cambio del personaje a lo largo de la obra"), ("autoritario", "quien impone y no escucha"), ("detonante", "hecho que provoca el cambio"), ("estático", "personaje que no cambia")],
    worked=[
        ("Tres momentos", "Una avara regala su manta tras pasar frío en un corte de luz.", ["Antes: no compartía nada.", "Hecho: sufre frío.", "Después: comparte."], "El personaje evoluciona desde la avaricia hacia la solidaridad"),
        ("Un tipo que no cambia", "El capitán fanfarrón huye del ratón y, al salir, cuenta que venció a una bestia.", ["Antes: presume.", "Hecho: se asusta.", "Después: sigue presumiendo."], "Es un personaje estático"),
    ],
    mistakes=[("Decir que cambió sin mostrar cómo era antes.", "Sin comparación no se ve el cambio.", "Describe antes, hecho y después."), ("Asegurar que ya cambió para siempre.", "Una escena puede mostrar solo el comienzo.", "Di lo que el texto permite afirmar.")],
    T=[
        ("abc", "{F} ¿Dónde ocurre la obra?", "En una bodega", "En una oficina bancaria", "En una cocina", "La acotación inicial lo indica con claridad."),
        ("{F} ¿Quién había avisado que la repisa estaba suelta?", "Camila", "Rufino lo reconoce en la escena 3."),
        ("abc", "{F} ¿Cómo es don Rufino en la escena 1?", "Autoritario", "Tímido", "Enamorado", "Golpea la mesa y prohíbe opinar."),
        ("abc", "{F} ¿Qué hecho provoca su cambio?", "La caída de una caja que lo lesiona", "Un premio de la empresa", "La renuncia de Camila", "El brazo vendado muestra las consecuencias."),
        ("ab", "{F} ¿Qué hace en la escena 3?", "Reconoce su error y pregunta a otros", "Repite que nadie opina", "Admite que no escuchó y pide ver lo que él no ve."),
        ("abc", "{F} ¿Qué muestra «(golpeando la mesa)»?", "Imposición", "Duda", "Gratitud", "Es un gesto que refuerza el mando."),
        ("abc", "{F} ¿Qué sugiere la «(Pausa.)»?", "Que le cuesta lo que está por preguntar", "Que se durmió", "Que terminó la obra", "El silencio marca un paso difícil."),
        ("abc", "{F} ¿Con qué tipo se asocia al comienzo?", "El mandón que decide solo", "El fanfarrón asustadizo", "El criado astuto", "Impone su voluntad sin escuchar a nadie."),
        ("abc", "{F} ¿Cuál es la mejor descripción de su evolución?", "Pasa de imponer a empezar a escuchar", "Pasa de escuchar a gritar", "No cambia en absoluto", "Compara la escena 1 con la 3."),
        ("abc", "{F} ¿Qué afirmación es la más prudente?", "Su cambio comienza; habría que ver si lo sostiene", "Ya nunca más dará una orden", "Cambió antes del accidente", "La obra muestra solo una primera pregunta."),
        ("ab", "Un avaro termina la obra contando monedas igual que al inicio. ¿Es estático?", "Sí: mantiene su rasgo", "No: contar es cambiar", "No hay diferencia entre el inicio y el final."),
        ("abc", "{F} ¿Qué reflexión sobre la sociedad permite?", "Escuchar a quienes hacen el trabajo previene problemas", "Las órdenes evitan todo accidente", "Opinar siempre trae daño", "La advertencia ignorada de Camila era acertada."),
        ("abc", "{F} ¿Qué efecto tendría eliminar la escena 1?", "No se notaría cuánto cambia", "El cambio sería más claro", "Camila no tendría nombre", "Sin el punto de partida no hay comparación."),
    ],
    ctx=("abc", "En un taller de ejemplo piden proponer una escena 4 que muestre que el cambio se sostiene. ¿Cuál sirve?", "Rufino revisa la bodega con el equipo y anota sus avisos", "Rufino golpea la mesa y los manda callar", "Rufino olvida la bodega y se va de viaje", "Muestra una conducta nueva repetida en el trabajo."),
    sc=[("¿Qué es la evolución de un personaje?", "El cambio que vive durante la obra", "El cambio se ve comparando distintos momentos."), ("¿Qué es un personaje estático?", "El que mantiene sus rasgos hasta el final", "Muchos personajes tipo de comedia son estáticos."), ("¿Qué tres momentos se comparan?", "Cómo era, qué ocurrió y cómo quedó", "Cada momento necesita una prueba del texto.")],
    op=("{F} Analiza la evolución en tres momentos y di qué quieres repasar de los personajes tipo.", "Antes: prohíbe opinar. Hecho: cae la caja. Después: pregunta qué ven. Empieza a cambiar. Quiero repasar el criado astuto.", ["tres momentos con pruebas", "valora si el cambio es completo", "nombra algo por repasar"], ["un breve análisis"], ["omitir el detonante", "exagerar el cambio"], "Pregunta: «¿Qué hace al final que no hacía al comienzo?»."),
    reinforce="Escribe los tres momentos para un personaje fanfarrón que aprende a pedir ayuda.",
    extend="Escribe la escena 2 que falta: el momento del accidente, con acotaciones y dos réplicas.",
)

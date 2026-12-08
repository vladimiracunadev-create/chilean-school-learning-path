"""Diccionario de francés de 5.º básico (francés ↔ español) para hablantes de español.

Formato de PALABRAS (una por línea, separado por «|»):
    français|clase|AFI|pronunciación figurada|español|significado en español|ejemplo en francés|ejemplo en español|tema
Formato de VERBOS:
    infinitivo|AFI|passé composé (il)|pasado en español (él)|infinitivo en español|presente él/ella en español|significado|ejemplo en francés|ejemplo en español
La pronunciación figurada marca la sílaba fuerte en MAYÚSCULAS y es solo una aproximación para quien habla español.
Textos propios del proyecto: no copian ningún diccionario publicado.
"""

NIVEL = "5-basico"
IDIOMA = "fr"

PALABRAS = """
bonjour|expresión|/bɔ̃.ʒuʁ/|bõ-ZHUR|buenos días|Saludo que se usa durante el día, también con personas adultas.|Bonjour, Madame !|¡Buenos días, señora!|saludos
salut|expresión|/sa.ly/|sa-LÜ|hola, chao|Saludo informal entre amigos, al llegar o al irse.|Salut, Hugo !|¡Hola, Hugo!|saludos
bonsoir|expresión|/bɔ̃.swaʁ/|bõ-SUAR|buenas tardes, buenas noches|Saludo que se usa al final del día.|Bonsoir, Monsieur.|Buenas noches, señor.|saludos
bonne nuit|expresión|/bɔn nɥi/|bon NÜI|que duermas bien|Se dice justo antes de irse a dormir.|Bonne nuit, maman !|¡Que duermas bien, mamá!|saludos
au revoir|expresión|/o ʁə.vwaʁ/|o re-VUAR|adiós|Despedida que sirve para cualquier persona.|Au revoir, les amis !|¡Adiós, amigos!|saludos
à demain|expresión|/a də.mɛ̃/|a de-MẼ|hasta mañana|Despedida cuando se van a ver al día siguiente.|À demain, Léa !|¡Hasta mañana, Léa!|saludos
à bientôt|expresión|/a bjɛ̃.to/|a biẽ-TO|hasta pronto|Despedida cuando se espera volver a verse.|À bientôt, mamie !|¡Hasta pronto, abuelita!|saludos
madame|sustantivo femenino|/ma.dam/|ma-DAM|señora|Forma respetuosa de dirigirse a una mujer.|Madame Martin est gentille.|La señora Martin es amable.|saludos
monsieur|sustantivo masculino|/mə.sjø/|me-SIÖ|señor|Forma respetuosa de dirigirse a un hombre.|Monsieur Petit arrive.|El señor Petit llega.|saludos
mademoiselle|sustantivo femenino|/mad.mwa.zɛl/|mad-mua-ZEL|señorita|Forma antigua de cortesía para una joven.|Le livre parle de mademoiselle Rose.|El libro habla de la señorita Rose.|saludos
merci|expresión|/mɛʁ.si/|mer-SI|gracias|Se dice para agradecer.|Merci pour le cadeau !|¡Gracias por el regalo!|cortesía
s’il te plaît|expresión|/sil tə plɛ/|sil te PLE|por favor (a un amigo)|Se usa para pedir algo a alguien de confianza.|Une gomme, s’il te plaît.|Una goma, por favor.|cortesía
s’il vous plaît|expresión|/sil vu plɛ/|sil vu PLE|por favor (a usted)|Se usa para pedir algo con respeto o a varias personas.|L’addition, s’il vous plaît.|La cuenta, por favor.|cortesía
pardon|expresión|/paʁ.dɔ̃/|par-DÕ|perdón|Se dice para disculparse o llamar la atención.|Pardon, je passe.|Perdón, voy a pasar.|cortesía
de rien|expresión|/də ʁjɛ̃/|de RIẼ|de nada|Respuesta a quien da las gracias.|Merci ! De rien.|¡Gracias! De nada.|cortesía
d’accord|expresión|/da.kɔʁ/|da-COR|de acuerdo|Sirve para aceptar lo que otro propone.|D’accord, je viens.|De acuerdo, voy.|cortesía
oui|adverbio|/wi/|UI|sí|Respuesta afirmativa.|Oui, c’est mon sac.|Sí, es mi bolso.|cortesía
non|adverbio|/nɔ̃/|NÕ|no|Respuesta negativa.|Non, merci.|No, gracias.|cortesía
enchanté|adjetivo|/ɑ̃.ʃɑ̃.te/|ã-shã-TE|encantado|Se dice al conocer a alguien; en femenino es enchantée.|Enchanté, je m’appelle Louis.|Encantado, me llamo Louis.|presentación
comment tu t’appelles ?|expresión|/kɔ.mɑ̃ ty ta.pɛl/|co-mã tü ta-PEL|¿cómo te llamas?|Pregunta informal para saber el nombre.|Salut ! Comment tu t’appelles ?|¡Hola! ¿Cómo te llamas?|presentación
je m’appelle|expresión|/ʒə ma.pɛl/|zhe ma-PEL|me llamo|Fórmula para decir el propio nombre.|Je m’appelle Amina.|Me llamo Amina.|presentación
et toi ?|expresión|/e twa/|e TUA|¿y tú?|Devuelve la pregunta a la otra persona.|Moi, ça va. Et toi ?|Yo estoy bien. ¿Y tú?|presentación
c’est|expresión|/sɛ/|SE|es|Presenta a una persona o una cosa.|C’est mon ami Yanis.|Es mi amigo Yanis.|presentación
comment ça va ?|expresión|/kɔ.mɑ̃ sa va/|co-mã sa VA|¿cómo estás?|Pregunta para saber cómo se siente alguien.|Salut, comment ça va ?|Hola, ¿cómo estás?|saludos
ça va bien|expresión|/sa va bjɛ̃/|sa va BIẼ|estoy bien|Respuesta positiva sobre cómo está uno.|Ça va bien, merci.|Estoy bien, gracias.|saludos
nom|sustantivo masculino|/nɔ̃/|NÕ|apellido, nombre|Palabra con que se identifica a una persona o familia.|Écris ton nom ici.|Escribe tu apellido aquí.|presentación
prénom|sustantivo masculino|/pʁe.nɔ̃/|pre-NÕ|nombre de pila|Nombre propio que va antes del apellido.|Mon prénom est Chloé.|Mi nombre es Chloé.|presentación
âge|sustantivo masculino|/ɑʒ/|AZH|edad|Número de años que ha vivido alguien.|Il a le même âge que moi.|Él tiene la misma edad que yo.|presentación
an|sustantivo masculino|/ɑ̃/|Ã|año de edad|Se usa junto a un número para decir la edad.|J’ai dix ans.|Tengo diez años.|presentación
quel âge as-tu ?|expresión|/kɛl ɑʒ a ty/|kel azh a TÜ|¿cuántos años tienes?|Pregunta para saber la edad de un amigo.|Quel âge as-tu, Louis ?|¿Cuántos años tienes, Louis?|presentación
bon anniversaire !|expresión|/bɔ.n‿a.ni.vɛʁ.sɛʁ/|bo-na-ni-ver-SER|¡feliz cumpleaños!|Saludo para quien cumple años.|Bon anniversaire, Léa !|¡Feliz cumpleaños, Léa!|fiestas
comment ça s’écrit ?|expresión|/kɔ.mɑ̃ sa se.kʁi/|co-mã sa se-CRI|¿cómo se escribe?|Pregunta para pedir que deletreen una palabra.|Ton nom, comment ça s’écrit ?|Tu apellido, ¿cómo se escribe?|alfabeto
alphabet|sustantivo masculino|/al.fa.bɛ/|al-fa-BE|alfabeto|Conjunto ordenado de las letras.|L’alphabet a vingt-six lettres.|El alfabeto tiene veintiséis letras.|alfabeto
lettre|sustantivo femenino|/lɛtʁ/|LETR|letra, carta|Cada signo del alfabeto; también un mensaje escrito.|La première lettre est un A.|La primera letra es una A.|alfabeto
voyelle|sustantivo femenino|/vwa.jɛl/|vua-YEL|vocal|Letras como a, e, i, o, u, y.|Le mot « ami » commence par une voyelle.|La palabra «ami» empieza con vocal.|alfabeto
consonne|sustantivo femenino|/kɔ̃.sɔn/|cõ-SON|consonante|Letra que no es vocal.|La lettre B est une consonne.|La letra B es una consonante.|alfabeto
accent|sustantivo masculino|/ak.sɑ̃/|ak-SÃ|tilde, acento|Signo que se pone sobre algunas vocales.|Le mot « été » a deux accents.|La palabra «été» tiene dos tildes.|alfabeto
mot|sustantivo masculino|/mo/|MO|palabra|Grupo de letras con significado.|Je copie le mot au tableau.|Copio la palabra de la pizarra.|alfabeto
phrase|sustantivo femenino|/fʁɑz/|FRAZ|oración|Grupo de palabras que dice una idea completa.|Lis la phrase, s’il te plaît.|Lee la oración, por favor.|alfabeto
zéro|número|/ze.ʁo/|ze-RO|cero|El número 0.|Il y a zéro faute !|¡Hay cero errores!|números
un|número|/œ̃/|Ẽ|uno|El número 1.|J’ai un frère.|Tengo un hermano.|números
deux|número|/dø/|DÖ|dos|El número 2.|Il a deux chats.|Él tiene dos gatos.|números
trois|número|/tʁwa/|TRUA|tres|El número 3.|Nous sommes trois.|Somos tres.|números
quatre|número|/katʁ/|CATR|cuatro|El número 4.|La table a quatre pieds.|La mesa tiene cuatro patas.|números
cinq|número|/sɛ̃k/|SẼK|cinco|El número 5.|Compte jusqu’à cinq.|Cuenta hasta cinco.|números
six|número|/sis/|SIS|seis|El número 6.|Page six, les enfants.|Página seis, niños.|números
sept|número|/sɛt/|SET|siete|El número 7.|La semaine a sept jours.|La semana tiene siete días.|números
huit|número|/ɥit/|ÜIT|ocho|El número 8.|Une araignée a huit pattes.|Una araña tiene ocho patas.|números
neuf|número|/nœf/|NÖF|nueve|El número 9.|Le groupe compte neuf élèves.|El grupo tiene nueve estudiantes.|números
dix|número|/dis/|DIS|diez|El número 10.|J’ai dix doigts.|Tengo diez dedos.|números
onze|número|/ɔ̃z/|ÕZ|once|El número 11.|Une équipe de foot a onze joueurs.|Un equipo de fútbol tiene once jugadores.|números
douze|número|/duz/|DUZ|doce|El número 12.|L’année a douze mois.|El año tiene doce meses.|números
treize|número|/tʁɛz/|TREZ|trece|El número 13.|Mon cousin a treize ans.|Mi primo tiene trece años.|números
quatorze|número|/ka.tɔʁz/|ca-TORZ|catorce|El número 14.|Le quatorze juillet est une fête.|El catorce de julio es fiesta.|números
quinze|número|/kɛ̃z/|KẼZ|quince|El número 15.|La récréation dure quinze minutes.|El recreo dura quince minutos.|números
seize|número|/sɛz/|SEZ|dieciséis|El número 16.|Ma sœur a seize ans.|Mi hermana tiene dieciséis años.|números
dix-sept|número|/di.sɛt/|di-SET|diecisiete|El número 17.|Il y a dix-sept chaises.|Hay diecisiete sillas.|números
dix-huit|número|/di.z‿ɥit/|di-ZÜIT|dieciocho|El número 18.|La boîte a dix-huit crayons.|La caja tiene dieciocho lápices.|números
dix-neuf|número|/diz.nœf/|diz-NÖF|diecinueve|El número 19.|J’ai compté dix-neuf billes.|Conté diecinueve bolitas.|números
vingt|número|/vɛ̃/|VẼ|veinte|El número 20.|La classe a vingt tables.|La sala tiene veinte mesas.|números
vingt et un|número|/vɛ̃.t‿e œ̃/|vẽ-te-Ẽ|veintiuno|El número 21.|Il a vingt et un points.|Él tiene veintiún puntos.|números
vingt-deux|número|/vɛ̃t.dø/|vẽt-DÖ|veintidós|El número 22.|Nous sommes vingt-deux en classe.|Somos veintidós en el curso.|números
trente|número|/tʁɑ̃t/|TRÃT|treinta|El número 30.|Avril a trente jours.|Abril tiene treinta días.|números
trente et un|número|/tʁɑ̃.t‿e œ̃/|trã-te-Ẽ|treinta y uno|El número 31.|Mars a trente et un jours.|Marzo tiene treinta y un días.|números
premier|adjetivo|/pʁə.mje/|pre-MIE|primero|Que va antes de todos; en femenino es première.|C’est mon premier jour.|Es mi primer día.|números
combien|adverbio|/kɔ̃.bjɛ̃/|cõ-BIẼ|cuánto, cuántos|Pregunta por una cantidad.|Tu as combien de stylos ?|¿Cuántos lápices de pasta tienes?|preguntas
où|adverbio|/u/|U|dónde|Pregunta por un lugar.|Tu habites où ?|¿Dónde vives?|preguntas
quand|adverbio|/kɑ̃/|CÃ|cuándo|Pregunta por un momento.|C’est quand, la fête ?|¿Cuándo es la fiesta?|preguntas
qui|pronombre|/ki/|KI|quién|Pregunta por una persona.|Qui est-ce ?|¿Quién es?|preguntas
qu’est-ce que c’est ?|expresión|/kɛs kə sɛ/|kes ke SE|¿qué es esto?|Pregunta para saber qué es un objeto.|Qu’est-ce que c’est, dans le sac ?|¿Qué es eso que hay en el bolso?|preguntas
pourquoi|adverbio|/puʁ.kwa/|pur-CUA|por qué|Pregunta por la razón de algo.|Pourquoi tu ris ?|¿Por qué te ríes?|preguntas
je|pronombre|/ʒə/|ZHE|yo|Persona que habla.|Je suis chilien.|Soy chileno.|gramática
tu|pronombre|/ty/|TÜ|tú|Persona de confianza a quien se habla.|Tu es prêt ?|¿Estás listo?|gramática
il|pronombre|/il/|IL|él|Reemplaza a un nombre masculino.|Il joue dans la cour.|Él juega en el patio.|gramática
elle|pronombre|/ɛl/|EL|ella|Reemplaza a un nombre femenino.|Elle dessine un arbre.|Ella dibuja un árbol.|gramática
nous|pronombre|/nu/|NU|nosotros|Quien habla junto con otras personas.|Nous chantons ensemble.|Cantamos juntos.|gramática
vous|pronombre|/vu/|VU|usted, ustedes|Se usa con respeto o para varias personas.|Vous allez tout droit.|Usted va derecho.|gramática
ils|pronombre|/il/|IL|ellos|Reemplaza a varios nombres masculinos o mixtos.|Ils sautent très haut.|Ellos saltan muy alto.|gramática
elles|pronombre|/ɛl/|EL|ellas|Reemplaza a varios nombres femeninos.|Elles sont dans le salon.|Ellas están en la sala.|gramática
moi|pronombre|/mwa/|MUA|yo, mí|Forma de yo que va sola o tras una preposición.|Viens avec moi.|Ven conmigo.|gramática
et|conjunción|/e/|E|y|Une palabras o ideas.|Un chat et un chien.|Un gato y un perro.|gramática
mais|conjunción|/mɛ/|ME|pero|Opone una idea a otra.|C’est petit, mais joli.|Es pequeño, pero bonito.|gramática
avec|preposición|/a.vɛk/|a-VEK|con|Indica compañía o instrumento.|Je joue avec mon frère.|Juego con mi hermano.|gramática
pour|preposición|/puʁ/|PUR|para|Indica destino o finalidad.|C’est un dessin pour papa.|Es un dibujo para papá.|gramática
chez|preposición|/ʃe/|SHE|en casa de|Indica el hogar de alguien.|Je vais chez Hugo.|Voy a casa de Hugo.|casa
très|adverbio|/tʁɛ/|TRE|muy|Refuerza una cualidad.|Le gâteau est très bon.|El pastel está muy rico.|gramática
aussi|adverbio|/o.si/|o-SI|también|Agrega a alguien o algo a lo dicho.|Moi aussi, j’aime nager.|A mí también me gusta nadar.|gramática
beaucoup|adverbio|/bo.ku/|bo-CU|mucho|En gran cantidad.|J’aime beaucoup la musique.|Me gusta mucho la música.|gustos
super !|expresión|/sy.pɛʁ/|sü-PER|¡genial!|Muestra alegría por algo.|Une sortie au parc ? Super !|¿Un paseo al parque? ¡Genial!|gustos
génial !|expresión|/ʒe.njal/|zhe-NIAL|¡excelente!|Exclamación de gran entusiasmo.|On gagne, génial !|Ganamos, ¡excelente!|gustos
préféré|adjetivo|/pʁe.fe.ʁe/|pre-fe-RE|favorito|Lo que más gusta; en femenino es préférée.|Le bleu est mon préféré.|El azul es mi favorito.|gustos
pain|sustantivo masculino|/pɛ̃/|PẼ|pan|Alimento de harina cocido al horno.|Tu aimes le pain ?|¿Te gusta el pan?|comida
baguette|sustantivo femenino|/ba.ɡɛt/|ba-GUET|pan francés largo|Pan delgado y crujiente típico de Francia.|Papa achète une baguette.|Papá compra una baguette.|comida
tartine|sustantivo femenino|/taʁ.tin/|tar-TIN|rebanada de pan untado|Trozo de pan con mantequilla o mermelada.|Je prépare une tartine.|Preparo una rebanada de pan untado.|comida
chocolat|sustantivo masculino|/ʃɔ.kɔ.la/|sho-co-LA|chocolate|Dulce o bebida hecha con cacao.|Oui, j’aime le chocolat.|Sí, me gusta el chocolate.|comida
tomate|sustantivo femenino|/tɔ.mat/|to-MAT|tomate|Fruto rojo que se come en ensaladas.|Je n’aime pas les tomates.|No me gustan los tomates.|comida
pomme|sustantivo femenino|/pɔm/|POM|manzana|Fruta redonda de piel roja, verde o amarilla.|Léa mange une pomme.|Léa come una manzana.|comida
banane|sustantivo femenino|/ba.nan/|ba-NAN|plátano|Fruta alargada de cáscara amarilla.|La banane est mûre.|El plátano está maduro.|comida
orange|sustantivo femenino|/ɔ.ʁɑ̃ʒ/|o-RÃZH|naranja|Fruta jugosa y redonda.|Je presse une orange.|Exprimo una naranja.|comida
fraise|sustantivo femenino|/fʁɛz/|FREZ|frutilla|Fruta pequeña y roja.|La glace à la fraise est rose.|El helado de frutilla es rosado.|comida
poire|sustantivo femenino|/pwaʁ/|PUAR|pera|Fruta dulce con forma de gota.|Il y a une poire dans mon sac.|Hay una pera en mi bolso.|comida
carotte|sustantivo femenino|/ka.ʁɔt/|ca-ROT|zanahoria|Raíz anaranjada que se come.|Le lapin adore la carotte.|Al conejo le encanta la zanahoria.|comida
salade|sustantivo femenino|/sa.lad/|sa-LAD|ensalada, lechuga|Plato frío de verduras.|On mange une salade verte.|Comemos una ensalada verde.|comida
soupe|sustantivo femenino|/sup/|SUP|sopa|Comida líquida y caliente.|La soupe est trop chaude.|La sopa está demasiado caliente.|comida
riz|sustantivo masculino|/ʁi/|RI|arroz|Grano blanco que se cuece en agua.|Je voudrais du riz.|Quisiera arroz.|comida
poulet|sustantivo masculino|/pu.lɛ/|pu-LE|pollo|Carne de ave muy común.|Le poulet sent bon.|El pollo huele rico.|comida
poisson|sustantivo masculino|/pwa.sɔ̃/|pua-SÕ|pescado, pez|Animal que vive en el agua y también se come.|Le vendredi, il y a du poisson.|Los viernes hay pescado.|comida
fromage|sustantivo masculino|/fʁɔ.maʒ/|fro-MAZH|queso|Alimento hecho con leche cuajada.|La France a beaucoup de fromages.|Francia tiene muchos quesos.|comida
eau|sustantivo femenino|/o/|O|agua|Líquido que se bebe para vivir.|Un verre d’eau, s’il vous plaît.|Un vaso de agua, por favor.|comida
jus|sustantivo masculino|/ʒy/|ZHÜ|jugo|Bebida sacada de frutas.|Je bois un jus de pomme.|Tomo un jugo de manzana.|comida
glace|sustantivo femenino|/ɡlas/|GLAS|helado, hielo|Postre muy frío.|En été, je mange une glace.|En verano como un helado.|comida
gâteau|sustantivo masculino|/ɡɑ.to/|ga-TO|pastel, torta|Preparación dulce al horno.|Mamie fait un gâteau.|La abuelita hace una torta.|comida
confiture|sustantivo femenino|/kɔ̃.fi.tyʁ/|cõ-fi-TÜR|mermelada|Fruta cocida con azúcar.|La confiture est sur la tartine.|La mermelada está sobre el pan.|comida
petit déjeuner|sustantivo masculino|/pə.ti de.ʒœ.ne/|pe-ti de-zhö-NE|desayuno|Primera comida del día.|Le petit déjeuner est prêt.|El desayuno está listo.|comida
déjeuner|sustantivo masculino|/de.ʒœ.ne/|de-zhö-NE|almuerzo|Comida del mediodía.|Le déjeuner est à midi.|El almuerzo es a mediodía.|comida
goûter|sustantivo masculino|/ɡu.te/|gu-TE|once, colación|Comida ligera de la tarde.|Pour le goûter, il y a des biscuits.|Para la colación hay galletas.|comida
dîner|sustantivo masculino|/di.ne/|di-NE|cena|Comida de la noche.|Le dîner est à huit heures.|La cena es a las ocho.|comida
cantine|sustantivo femenino|/kɑ̃.tin/|cã-TIN|casino escolar|Lugar donde se almuerza en la escuela.|Je mange à la cantine.|Como en el casino.|comida
farine|sustantivo femenino|/fa.ʁin/|fa-RIN|harina|Polvo que se saca del trigo.|Verse la farine dans le bol.|Echa la harina en el bol.|receta
œuf|sustantivo masculino|/œf/|ÖF|huevo|Alimento que ponen las gallinas.|Casse un œuf avec maman.|Rompe un huevo con mamá.|receta
lait|sustantivo masculino|/lɛ/|LE|leche|Bebida blanca que dan las vacas.|Ajoute le lait doucement.|Agrega la leche despacio.|receta
sucre|sustantivo masculino|/sykʁ/|SÜCR|azúcar|Producto que endulza.|Une cuillère de sucre suffit.|Basta una cucharada de azúcar.|receta
sel|sustantivo masculino|/sɛl/|SEL|sal|Polvo blanco que da sabor salado.|Il faut une pincée de sel.|Se necesita una pizca de sal.|receta
beurre|sustantivo masculino|/bœʁ/|BÖR|mantequilla|Grasa amarilla hecha de la crema.|Le beurre fond dans la poêle.|La mantequilla se derrite en la sartén.|receta
crêpe|sustantivo femenino|/kʁɛp/|CREP|panqueque|Masa muy delgada cocida en sartén.|Une crêpe au sucre, miam !|Un panqueque con azúcar, ¡ñam!|receta
recette|sustantivo femenino|/ʁə.sɛt/|re-SET|receta|Instrucciones para preparar un plato.|La recette est facile.|La receta es fácil.|receta
bol|sustantivo masculino|/bɔl/|BOL|bol, tazón|Recipiente redondo y hondo.|Mon bol est bleu.|Mi tazón es azul.|receta
cuillère|sustantivo femenino|/kɥi.jɛʁ/|cüi-YER|cuchara|Utensilio para tomar líquidos o mezclar.|Prends une grande cuillère.|Toma una cuchara grande.|receta
poêle|sustantivo femenino|/pwal/|PUAL|sartén|Recipiente plano para freír.|La poêle est très chaude.|La sartén está muy caliente.|receta
assiette|sustantivo femenino|/a.sjɛt/|a-SIET|plato|Recipiente donde se sirve la comida.|Pose la crêpe dans l’assiette.|Pon el panqueque en el plato.|receta
verre|sustantivo masculino|/vɛʁ/|VER|vaso|Recipiente para beber.|Le verre est vide.|El vaso está vacío.|receta
fourchette|sustantivo femenino|/fuʁ.ʃɛt/|fur-SHET|tenedor|Utensilio con puntas para comer.|La fourchette est à gauche.|El tenedor está a la izquierda.|receta
couteau|sustantivo masculino|/ku.to/|cu-TO|cuchillo|Utensilio para cortar.|Seul un adulte utilise ce couteau.|Solo un adulto usa este cuchillo.|receta
école|sustantivo femenino|/e.kɔl/|e-COL|escuela|Lugar donde se estudia.|Mon école est près d’ici.|Mi escuela está cerca de aquí.|escuela
classe|sustantivo femenino|/klas/|CLAS|curso, sala de clases|Grupo de estudiantes o el lugar donde aprenden.|Toute la classe écoute.|Todo el curso escucha.|escuela
élève|sustantivo masculino|/e.lɛv/|e-LEV|estudiante|Persona que aprende en la escuela; para una niña se dice une élève.|Cet élève est nouveau.|Este estudiante es nuevo.|escuela
maître|sustantivo masculino|/mɛtʁ/|METR|maestro|Profesor de la enseñanza básica.|Le maître explique le jeu.|El maestro explica el juego.|escuela
maîtresse|sustantivo femenino|/mɛ.tʁɛs/|me-TRES|maestra|Profesora de la enseñanza básica.|C’est la maîtresse.|Es la maestra.|escuela
livre|sustantivo masculino|/livʁ/|LIVR|libro|Conjunto de hojas escritas para leer.|C’est un livre d’images.|Es un libro con dibujos.|escuela
cahier|sustantivo masculino|/ka.je/|ca-YE|cuaderno|Hojas unidas donde se escribe.|Ouvre ton cahier.|Abre tu cuaderno.|escuela
crayon|sustantivo masculino|/kʁɛ.jɔ̃/|cre-YÕ|lápiz|Útil para escribir o dibujar.|Prends un crayon.|Toma un lápiz.|escuela
stylo|sustantivo masculino|/sti.lo/|sti-LO|lápiz de pasta|Útil que escribe con tinta.|Mon stylo écrit en noir.|Mi lápiz de pasta escribe en negro.|escuela
gomme|sustantivo femenino|/ɡɔm/|GOM|goma de borrar|Útil que borra el lápiz.|Voilà une gomme.|Aquí hay una goma.|escuela
règle|sustantivo femenino|/ʁɛɡl/|REGL|regla|Útil para medir y trazar líneas.|Je trace un trait avec la règle.|Trazo una línea con la regla.|escuela
colle|sustantivo femenino|/kɔl/|COL|pegamento|Sustancia para pegar.|La colle est sur la table.|El pegamento está en la mesa.|escuela
ciseaux|sustantivo masculino|/si.zo/|si-ZO|tijeras|Instrumento para cortar papel; siempre en plural.|Les ciseaux sont dans la trousse.|Las tijeras están en el estuche.|escuela
trousse|sustantivo femenino|/tʁus/|TRUS|estuche|Bolsa pequeña para los útiles.|Ma trousse est pleine.|Mi estuche está lleno.|escuela
cartable|sustantivo masculino|/kaʁ.tabl/|car-TABL|mochila escolar|Bolso para llevar libros a la escuela.|Le cartable est lourd.|La mochila está pesada.|escuela
tableau|sustantivo masculino|/ta.blo/|ta-BLO|pizarra, cuadro|Superficie donde se escribe en clase.|Regarde le tableau.|Mira la pizarra.|escuela
feuille|sustantivo femenino|/fœj/|FÖY|hoja|Papel suelto o parte de una planta.|Il me faut une feuille.|Necesito una hoja.|escuela
dessin|sustantivo masculino|/de.sɛ̃/|de-SẼ|dibujo|Figura hecha con líneas.|Ton dessin est magnifique.|Tu dibujo es magnífico.|escuela
image|sustantivo femenino|/i.maʒ/|i-MAZH|imagen|Representación visual de algo.|Colle l’image dans le cahier.|Pega la imagen en el cuaderno.|escuela
récréation|sustantivo femenino|/ʁe.kʁe.a.sjɔ̃/|re-cre-a-SIÕ|recreo|Descanso entre clases.|C’est la récréation !|¡Es el recreo!|escuela
cour|sustantivo femenino|/kuʁ/|CUR|patio|Espacio abierto de la escuela.|On court dans la cour.|Corremos en el patio.|escuela
bibliothèque|sustantivo femenino|/bi.bli.jɔ.tɛk/|bi-bli-yo-TEK|biblioteca|Lugar con libros para leer o pedir prestados.|La bibliothèque est calme.|La biblioteca está tranquila.|escuela
leçon|sustantivo femenino|/lə.sɔ̃/|le-SÕ|lección|Parte de un estudio que se aprende.|La leçon commence.|La lección empieza.|escuela
devoir|sustantivo masculino|/də.vwaʁ/|de-VUAR|tarea|Trabajo que hace el estudiante.|J’ai un devoir de calcul.|Tengo una tarea de cálculo.|escuela
rond|sustantivo masculino|/ʁɔ̃/|RÕ|círculo|Figura redonda.|Colle le rond.|Pega el círculo.|formas
carré|sustantivo masculino|/ka.ʁe/|ca-RE|cuadrado|Figura de cuatro lados iguales.|Découpe le carré.|Recorta el cuadrado.|formas
triangle|sustantivo masculino|/tʁi.jɑ̃ɡl/|tri-YÃGL|triángulo|Figura de tres lados.|Le toit est un triangle.|El techo es un triángulo.|formas
écoute|expresión|/e.kut/|e-CUT|escucha|Orden para pedir atención.|Écoute la consigne.|Escucha la instrucción.|instrucciones
viens jouer avec moi|expresión|/vjɛ̃ ʒwe a.vɛk mwa/|viẽ zhue a-vek MUA|ven a jugar conmigo|Invitación a participar en un juego.|Salut Yanis, viens jouer avec moi !|Hola Yanis, ¡ven a jugar conmigo!|instrucciones
consigne|sustantivo femenino|/kɔ̃.siɲ/|cõ-SIÑ|instrucción|Indicación de lo que hay que hacer.|La consigne est claire.|La instrucción es clara.|instrucciones
jeu|sustantivo masculino|/ʒø/|ZHÖ|juego|Actividad para divertirse con reglas.|C’est un jeu amusant.|Es un juego divertido.|juegos
jouet|sustantivo masculino|/ʒwɛ/|ZHUE|juguete|Objeto para jugar.|Range ton jouet.|Guarda tu juguete.|juegos
marelle|sustantivo femenino|/ma.ʁɛl/|ma-REL|luche|Juego de saltar sobre casillas dibujadas.|Les filles jouent à la marelle.|Las niñas juegan al luche.|juegos
corde à sauter|sustantivo femenino|/kɔʁd a so.te/|cord a so-TE|cuerda de saltar|Cuerda para brincar.|J’apporte ma corde à sauter.|Traigo mi cuerda de saltar.|juegos
cache-cache|sustantivo masculino|/kaʃ.kaʃ/|cash-CASH|escondida|Juego en que unos se esconden y otro busca.|On joue à cache-cache ?|¿Jugamos a las escondidas?|juegos
ballon|sustantivo masculino|/ba.lɔ̃/|ba-LÕ|pelota, globo|Bola inflada para jugar.|Lance le ballon !|¡Lanza la pelota!|juegos
poupée|sustantivo femenino|/pu.pe/|pu-PE|muñeca|Juguete con forma de persona.|La poupée porte une robe.|La muñeca lleva un vestido.|juegos
bille|sustantivo femenino|/bij/|BIY|bolita|Esfera pequeña de vidrio para jugar.|J’ai gagné une bille.|Gané una bolita.|juegos
carte|sustantivo femenino|/kaʁt/|CART|carta, tarjeta, mapa|Papel firme que se usa para jugar, saludar u orientarse.|Je fais une carte pour mamie.|Hago una tarjeta para la abuelita.|juegos
sport|sustantivo masculino|/spɔʁ/|SPOR|deporte|Actividad física con reglas.|Quel sport tu aimes ?|¿Qué deporte te gusta?|deporte
football|sustantivo masculino|/fut.bol/|fut-BOL|fútbol|Deporte en que se patea un balón hacia un arco.|Il joue au football.|Él juega al fútbol.|deporte
basket|sustantivo masculino|/bas.kɛt/|bas-KET|básquetbol|Deporte en que se encesta un balón.|Le basket se joue avec les mains.|El básquetbol se juega con las manos.|deporte
natation|sustantivo femenino|/na.ta.sjɔ̃/|na-ta-SIÕ|natación|Deporte de nadar.|La natation, c’est le mardi.|La natación es los martes.|deporte
danse|sustantivo femenino|/dɑ̃s/|DÃS|baile|Movimiento del cuerpo al ritmo de la música.|Elle fait de la danse.|Ella practica danza.|deporte
équipe|sustantivo femenino|/e.kip/|e-KIP|equipo|Grupo que juega junto.|Notre équipe est forte.|Nuestro equipo es fuerte.|deporte
corps|sustantivo masculino|/kɔʁ/|COR|cuerpo|Conjunto de las partes de una persona.|Le sport est bon pour le corps.|El deporte es bueno para el cuerpo.|cuerpo
tête|sustantivo femenino|/tɛt/|TET|cabeza|Parte superior del cuerpo.|Touche ta tête.|Tócate la cabeza.|cuerpo
cheveux|sustantivo masculino|/ʃə.vø/|she-VÖ|pelo|Conjunto de hebras de la cabeza; se usa en plural.|Elle a les cheveux noirs.|Ella tiene el pelo negro.|cuerpo
œil|sustantivo masculino|/œj/|ÖY|ojo|Órgano para ver; en plural es yeux.|Ferme un œil.|Cierra un ojo.|cuerpo
nez|sustantivo masculino|/ne/|NE|nariz|Parte de la cara con que se huele.|Le clown a un nez rouge.|El payaso tiene la nariz roja.|cuerpo
bouche|sustantivo femenino|/buʃ/|BUSH|boca|Parte con que se habla y se come.|Ouvre la bouche.|Abre la boca.|cuerpo
oreille|sustantivo femenino|/ɔ.ʁɛj/|o-REY|oreja|Parte del cuerpo con que se oye.|Le lapin a de grandes oreilles.|El conejo tiene orejas grandes.|cuerpo
main|sustantivo femenino|/mɛ̃/|MẼ|mano|Parte final del brazo.|Lève la main.|Levanta la mano.|cuerpo
doigt|sustantivo masculino|/dwa/|DUA|dedo|Cada una de las cinco partes en que termina la mano.|Je compte sur mes doigts.|Cuento con los dedos.|cuerpo
bras|sustantivo masculino|/bʁa/|BRA|brazo|Parte del cuerpo entre el hombro y la mano.|Croise les bras.|Cruza los brazos.|cuerpo
jambe|sustantivo femenino|/ʒɑ̃b/|ZHÃB|pierna|Parte del cuerpo que sirve para caminar.|J’ai mal à la jambe.|Me duele la pierna.|cuerpo
pied|sustantivo masculino|/pje/|PIE|pie|Parte final de la pierna.|Saute sur un pied.|Salta en un pie.|cuerpo
dent|sustantivo femenino|/dɑ̃/|DÃ|diente|Pieza dura de la boca para masticar.|J’ai perdu une dent.|Se me cayó un diente.|cuerpo
quelle heure est-il ?|expresión|/kɛ.l‿œʁ ɛ.t‿il/|ke-lör e-TIL|¿qué hora es?|Pregunta para saber la hora.|Pardon, quelle heure est-il ?|Perdón, ¿qué hora es?|hora
heure|sustantivo femenino|/œʁ/|ÖR|hora|Parte del día de sesenta minutos.|Il est huit heures.|Son las ocho.|hora
minute|sustantivo femenino|/mi.nyt/|mi-NÜT|minuto|Parte de una hora.|Attends une minute.|Espera un minuto.|hora
midi|sustantivo masculino|/mi.di/|mi-DI|mediodía|Las doce del día.|Il est midi.|Es mediodía.|hora
minuit|sustantivo masculino|/mi.nɥi/|mi-NÜI|medianoche|Las doce de la noche.|Il est minuit, tout le monde dort.|Es medianoche, todos duermen.|hora
matin|sustantivo masculino|/ma.tɛ̃/|ma-TẼ|mañana|Primera parte del día.|Le matin, je bois du lait.|En la mañana tomo leche.|hora
après-midi|sustantivo masculino|/a.pʁɛ.mi.di/|a-pre-mi-DI|tarde|Parte del día después de mediodía.|Cet après-midi, on peint.|Esta tarde pintamos.|hora
soir|sustantivo masculino|/swaʁ/|SUAR|tarde, noche|Final del día.|Le soir, je lis.|En la noche leo.|hora
nuit|sustantivo femenino|/nɥi/|NÜI|noche|Tiempo en que está oscuro.|La nuit est froide.|La noche está fría.|hora
hier|adverbio|/jɛʁ/|IER|ayer|El día antes de hoy.|Hier, j’ai joué au parc.|Ayer jugué en el parque.|tiempo
aujourd’hui|adverbio|/o.ʒuʁ.dɥi/|o-zhur-DÜI|hoy|El día en que estamos.|Aujourd’hui, il pleut.|Hoy llueve.|tiempo
demain|adverbio|/də.mɛ̃/|de-MẼ|mañana|El día después de hoy.|Demain, nous allons au musée.|Mañana vamos al museo.|tiempo
maintenant|adverbio|/mɛ̃t.nɑ̃/|mẽt-NÃ|ahora|En este momento.|Maintenant, rangez vos affaires.|Ahora, guarden sus cosas.|tiempo
jour|sustantivo masculino|/ʒuʁ/|ZHUR|día|Período de veinticuatro horas.|C’est quel jour ?|¿Qué día es?|días
semaine|sustantivo femenino|/sə.mɛn/|se-MEN|semana|Siete días seguidos.|La semaine commence lundi.|La semana empieza el lunes.|días
lundi|sustantivo masculino|/lœ̃.di/|lẽ-DI|lunes|Primer día de la semana escolar.|Lundi, j’ai sport.|El lunes tengo deporte.|días
mardi|sustantivo masculino|/maʁ.di/|mar-DI|martes|Día que sigue al lunes.|Mardi, on chante.|El martes cantamos.|días
mercredi|sustantivo masculino|/mɛʁ.kʁə.di/|mer-cre-DI|miércoles|Día de la mitad de la semana.|Mercredi, je vais chez mamie.|El miércoles voy donde mi abuelita.|días
jeudi|sustantivo masculino|/ʒø.di/|zhö-DI|jueves|Día que sigue al miércoles.|Jeudi, nous avons dessin.|El jueves tenemos dibujo.|días
vendredi|sustantivo masculino|/vɑ̃.dʁə.di/|vã-dre-DI|viernes|Último día de la semana escolar.|Vendredi, c’est la fête.|El viernes es la fiesta.|días
samedi|sustantivo masculino|/sam.di/|sam-DI|sábado|Primer día del fin de semana.|Samedi, je fais du vélo.|El sábado ando en bicicleta.|días
dimanche|sustantivo masculino|/di.mɑ̃ʃ/|di-MÃSH|domingo|Último día de la semana.|Dimanche, on se repose.|El domingo descansamos.|días
week-end|sustantivo masculino|/wi.kɛnd/|ui-KEND|fin de semana|Sábado y domingo.|Bon week-end !|¡Buen fin de semana!|días
mois|sustantivo masculino|/mwa/|MUA|mes|Cada una de las doce partes del año.|Mon mois préféré est mai.|Mi mes favorito es mayo.|meses
année|sustantivo femenino|/a.ne/|a-NE|año|Período de doce meses.|Bonne année à tous !|¡Feliz año a todos!|meses
date|sustantivo femenino|/dat/|DAT|fecha|Día, mes y año.|Écris la date en haut.|Escribe la fecha arriba.|meses
janvier|sustantivo masculino|/ʒɑ̃.vje/|zhã-VIE|enero|Primer mes del año.|En janvier, au Chili, il fait chaud.|En enero hace calor en Chile.|meses
février|sustantivo masculino|/fe.vʁi.je/|fe-vri-YE|febrero|Segundo mes del año.|La Chandeleur est en février.|La Candelaria es en febrero.|meses
mars|sustantivo masculino|/maʁs/|MARS|marzo|Tercer mes del año.|L’école reprend en mars.|La escuela vuelve en marzo.|meses
avril|sustantivo masculino|/a.vʁil/|a-VRIL|abril|Cuarto mes del año.|Nous sommes le trois avril.|Hoy es tres de abril.|meses
mai|sustantivo masculino|/mɛ/|ME|mayo|Quinto mes del año.|Le premier mai, on ne travaille pas.|El primero de mayo no se trabaja.|meses
juin|sustantivo masculino|/ʒɥɛ̃/|ZHÜẼ|junio|Sexto mes del año.|Mon anniversaire est en juin.|Mi cumpleaños es en junio.|meses
juillet|sustantivo masculino|/ʒɥi.jɛ/|zhüi-YE|julio|Séptimo mes del año.|En juillet, les Français sont en vacances.|En julio los franceses están de vacaciones.|meses
août|sustantivo masculino|/ut/|UT|agosto|Octavo mes del año.|En août, il fait froid à Santiago.|En agosto hace frío en Santiago.|meses
septembre|sustantivo masculino|/sɛp.tɑ̃bʁ/|sep-TÃBR|septiembre|Noveno mes del año.|En septembre, on danse la cueca.|En septiembre se baila cueca.|meses
octobre|sustantivo masculino|/ɔk.tɔbʁ/|ok-TOBR|octubre|Décimo mes del año.|En octobre, les arbres fleurissent ici.|En octubre florecen los árboles aquí.|meses
novembre|sustantivo masculino|/nɔ.vɑ̃bʁ/|no-VÃBR|noviembre|Undécimo mes del año.|Novembre vient avant décembre.|Noviembre viene antes de diciembre.|meses
décembre|sustantivo masculino|/de.sɑ̃bʁ/|de-SÃBR|diciembre|Último mes del año.|Noël est en décembre.|La Navidad es en diciembre.|meses
printemps|sustantivo masculino|/pʁɛ̃.tɑ̃/|prẽ-TÃ|primavera|Estación de las flores.|Au printemps, les oiseaux chantent.|En primavera cantan los pájaros.|estaciones
été|sustantivo masculino|/e.te/|e-TE|verano|Estación más calurosa.|L’été, je vais à la plage.|En verano voy a la playa.|estaciones
automne|sustantivo masculino|/o.tɔn/|o-TON|otoño|Estación en que caen las hojas.|En automne, les feuilles tombent.|En otoño caen las hojas.|estaciones
hiver|sustantivo masculino|/i.vɛʁ/|i-VER|invierno|Estación más fría.|En hiver, je porte un bonnet.|En invierno uso gorro.|estaciones
fête|sustantivo femenino|/fɛt/|FET|fiesta|Reunión para celebrar.|La fête commence à cinq heures.|La fiesta empieza a las cinco.|fiestas
anniversaire|sustantivo masculino|/a.ni.vɛʁ.sɛʁ/|a-ni-ver-SER|cumpleaños|Día en que se cumple un año más.|Mon anniversaire est samedi.|Mi cumpleaños es el sábado.|fiestas
Noël|sustantivo masculino|/nɔ.ɛl/|no-EL|Navidad|Fiesta del 25 de diciembre.|À Noël, la famille se réunit.|En Navidad la familia se reúne.|fiestas
joyeux Noël|expresión|/ʒwa.jø nɔ.ɛl/|zhua-yö no-EL|feliz Navidad|Saludo navideño.|Joyeux Noël, tonton !|¡Feliz Navidad, tío!|fiestas
carnaval|sustantivo masculino|/kaʁ.na.val/|car-na-VAL|carnaval|Fiesta con disfraces y desfiles.|Au carnaval, je mets un masque.|En el carnaval me pongo una máscara.|fiestas
cadeau|sustantivo masculino|/ka.do/|ca-DO|regalo|Cosa que se da con cariño.|Ouvre ton cadeau !|¡Abre tu regalo!|fiestas
bougie|sustantivo femenino|/bu.ʒi/|bu-ZHI|vela|Cilindro de cera que da luz.|Il souffle les bougies.|Él sopla las velas.|fiestas
invitation|sustantivo femenino|/ɛ̃.vi.ta.sjɔ̃/|ẽ-vi-ta-SIÕ|invitación|Mensaje para pedir que alguien asista.|J’ai reçu ton invitation.|Recibí tu invitación.|fiestas
maison|sustantivo femenino|/mɛ.zɔ̃/|me-ZÕ|casa|Construcción donde se vive.|C’est une maison blanche.|Es una casa blanca.|casa
appartement|sustantivo masculino|/a.paʁ.tə.mɑ̃/|a-par-te-MÃ|departamento|Vivienda dentro de un edificio.|Ils ont un petit appartement.|Tienen un departamento pequeño.|casa
cuisine|sustantivo femenino|/kɥi.zin/|cüi-ZIN|cocina|Lugar donde se prepara la comida.|Papa est dans la cuisine.|Papá está en la cocina.|casa
chambre|sustantivo femenino|/ʃɑ̃bʁ/|SHÃBR|dormitorio|Pieza donde se duerme.|Ma chambre est rangée.|Mi dormitorio está ordenado.|casa
salon|sustantivo masculino|/sa.lɔ̃/|sa-LÕ|sala de estar|Lugar de la casa para reunirse.|On regarde un film dans le salon.|Vemos una película en la sala.|casa
salle de bains|sustantivo femenino|/sal də bɛ̃/|sal de BẼ|baño|Pieza donde uno se lava.|La salle de bains est occupée.|El baño está ocupado.|casa
salle à manger|sustantivo femenino|/sa.l‿a mɑ̃.ʒe/|sa-la mã-ZHE|comedor|Pieza donde se come.|La salle à manger est grande.|El comedor es grande.|casa
jardin|sustantivo masculino|/ʒaʁ.dɛ̃/|zhar-DẼ|jardín|Terreno con plantas.|Le chien court dans le jardin.|El perro corre en el jardín.|casa
garage|sustantivo masculino|/ɡa.ʁaʒ/|ga-RAZH|garaje|Lugar para guardar el auto.|Mon vélo est au garage.|Mi bicicleta está en el garaje.|casa
porte|sustantivo femenino|/pɔʁt/|PORT|puerta|Abertura para entrar o salir.|Ferme la porte.|Cierra la puerta.|casa
fenêtre|sustantivo femenino|/fə.nɛtʁ/|fe-NETR|ventana|Abertura que deja entrar luz y aire.|La fenêtre est ouverte.|La ventana está abierta.|casa
escalier|sustantivo masculino|/ɛs.ka.lje/|es-ca-LIE|escalera|Serie de peldaños para subir.|Monte l’escalier doucement.|Sube la escalera despacio.|casa
table|sustantivo femenino|/tabl/|TABL|mesa|Mueble plano sobre patas.|Il est sous la table.|Está debajo de la mesa.|muebles
chaise|sustantivo femenino|/ʃɛz/|SHEZ|silla|Asiento con respaldo.|Où sont les chaises ?|¿Dónde están las sillas?|muebles
lit|sustantivo masculino|/li/|LI|cama|Mueble para dormir.|Le chat dort sur le lit.|El gato duerme en la cama.|muebles
armoire|sustantivo femenino|/aʁ.mwaʁ/|ar-MUAR|ropero, armario|Mueble con puertas para guardar.|Mes pulls sont dans l’armoire.|Mis chalecos están en el ropero.|muebles
canapé|sustantivo masculino|/ka.na.pe/|ca-na-PE|sofá|Asiento largo y blando.|Mamie tricote sur le canapé.|La abuelita teje en el sofá.|muebles
bureau|sustantivo masculino|/by.ʁo/|bü-RO|escritorio|Mesa para estudiar o trabajar.|Je fais mes devoirs à mon bureau.|Hago mis tareas en mi escritorio.|muebles
lampe|sustantivo femenino|/lɑ̃p/|LÃP|lámpara|Aparato que da luz.|Allume la lampe.|Enciende la lámpara.|muebles
étagère|sustantivo femenino|/e.ta.ʒɛʁ/|e-ta-ZHER|repisa|Tabla para poner cosas.|Les livres sont sur l’étagère.|Los libros están en la repisa.|muebles
tapis|sustantivo masculino|/ta.pi/|ta-PI|alfombra|Tela gruesa que cubre el piso.|Le bébé joue sur le tapis.|El bebé juega en la alfombra.|muebles
miroir|sustantivo masculino|/mi.ʁwaʁ/|mi-RUAR|espejo|Superficie que refleja la imagen.|Je me regarde dans le miroir.|Me miro en el espejo.|muebles
sur|preposición|/syʁ/|SÜR|sobre|Indica que algo está encima.|La tasse est sur la table.|La taza está sobre la mesa.|ubicación
sous|preposición|/su/|SU|debajo de|Indica que algo está abajo.|Mes chaussures sont sous le lit.|Mis zapatos están debajo de la cama.|ubicación
dans|preposición|/dɑ̃/|DÃ|dentro de, en|Indica el interior de un lugar.|La gomme est dans la trousse.|La goma está en el estuche.|ubicación
à côté de|preposición|/a ko.te də/|a co-te DE|al lado de|Indica cercanía lateral.|La lampe est à côté de l’armoire.|La lámpara está al lado del ropero.|ubicación
devant|preposición|/də.vɑ̃/|de-VÃ|delante de|Indica la parte de adelante.|Il attend devant l’école.|Él espera delante de la escuela.|ubicación
derrière|preposición|/dɛ.ʁjɛʁ/|de-RIER|detrás de|Indica la parte de atrás.|Le garage est derrière la maison.|El garaje está detrás de la casa.|ubicación
entre|preposición|/ɑ̃tʁ/|ÃTR|entre|En medio de dos cosas.|Je suis entre papa et maman.|Estoy entre papá y mamá.|ubicación
à droite de|preposición|/a dʁwat də/|a druat DE|a la derecha de|Indica el lado derecho de algo.|La banque est à droite de la poste.|El banco está a la derecha del correo.|ubicación
à gauche|adverbio|/a ɡoʃ/|a GOSH|a la izquierda|Hacia el lado izquierdo.|Vous tournez à gauche.|Usted dobla a la izquierda.|camino
à droite|adverbio|/a dʁwat/|a DRUAT|a la derecha|Hacia el lado derecho.|Vous tournez à droite.|Usted dobla a la derecha.|camino
tout droit|adverbio|/tu dʁwa/|tu DRUA|derecho, de frente|Sin doblar.|Allez tout droit jusqu’au pont.|Siga derecho hasta el puente.|camino
près|adverbio|/pʁɛ/|PRE|cerca|A poca distancia.|Le parc est tout près.|El parque está muy cerca.|camino
loin|adverbio|/lwɛ̃/|LUẼ|lejos|A mucha distancia.|La plage est loin.|La playa está lejos.|camino
couleur|sustantivo femenino|/ku.lœʁ/|cu-LÖR|color|Aspecto de las cosas según la luz.|Quelle est la couleur du sac ?|¿De qué color es el bolso?|colores
rouge|adjetivo|/ʁuʒ/|RUZH|rojo|Color de la frutilla; igual en femenino.|J’ai un pull rouge.|Tengo un chaleco rojo.|colores
bleu|adjetivo|/blø/|BLÖ|azul|Color del cielo; en femenino es bleue.|Le ciel est bleu.|El cielo está azul.|colores
vert|adjetivo|/vɛʁ/|VER|verde|Color del pasto; en femenino es verte.|La porte est verte.|La puerta es verde.|colores
blanc|adjetivo|/blɑ̃/|BLÃ|blanco|Color de la leche; en femenino es blanche.|La neige est blanche.|La nieve es blanca.|colores
noir|adjetivo|/nwaʁ/|NUAR|negro|Color de la noche; en femenino es noire.|Mon chien est noir.|Mi perro es negro.|colores
jaune|adjetivo|/ʒon/|ZHON|amarillo|Color del limón; igual en femenino.|Le soleil est jaune.|El sol es amarillo.|colores
rose|adjetivo|/ʁoz/|ROZ|rosado|Mezcla de rojo y blanco; igual en femenino.|Elle porte un chapeau rose.|Ella lleva un sombrero rosado.|colores
gris|adjetivo|/ɡʁi/|GRI|gris|Mezcla de blanco y negro; en femenino es grise.|La souris est grise.|El ratón es gris.|colores
marron|adjetivo|/ma.ʁɔ̃/|ma-RÕ|café, marrón|Color de la madera; no cambia en femenino.|Il a les yeux marron.|Él tiene los ojos café.|colores
violet|adjetivo|/vjɔ.lɛ/|vio-LE|morado|Color de la uva oscura; en femenino es violette.|Ma trousse est violette.|Mi estuche es morado.|colores
grand|adjetivo|/ɡʁɑ̃/|GRÃ|grande, alto|De gran tamaño; en femenino es grande.|Mon père est grand.|Mi papá es alto.|descripción
petit|adjetivo|/pə.ti/|pe-TI|pequeño|De poco tamaño; en femenino es petite.|J’ai un petit chat.|Tengo un gato pequeño.|descripción
joli|adjetivo|/ʒɔ.li/|zho-LI|bonito|Agradable de ver; en femenino es jolie.|Quelle jolie fleur !|¡Qué flor tan bonita!|descripción
quartier|sustantivo masculino|/kaʁ.tje/|car-TIE|barrio|Parte de una ciudad donde se vive.|J’aime mon quartier.|Me gusta mi barrio.|barrio
ville|sustantivo femenino|/vil/|VIL|ciudad|Población grande.|Valparaíso est une ville colorée.|Valparaíso es una ciudad colorida.|barrio
rue|sustantivo femenino|/ʁy/|RÜ|calle|Camino entre las casas.|La rue est calme.|La calle está tranquila.|barrio
place|sustantivo femenino|/plas/|PLAS|plaza|Espacio abierto de una ciudad.|Rendez-vous sur la place.|Nos juntamos en la plaza.|barrio
parc|sustantivo masculino|/paʁk/|PARK|parque|Área verde para pasear.|On se promène au parc.|Paseamos por el parque.|barrio
boulangerie|sustantivo femenino|/bu.lɑ̃ʒ.ʁi/|bu-lãzh-RI|panadería|Tienda donde se hace y vende pan.|La boulangerie ouvre tôt.|La panadería abre temprano.|barrio
magasin|sustantivo masculino|/ma.ɡa.zɛ̃/|ma-ga-ZẼ|tienda|Local donde se vende.|Ce magasin vend des jouets.|Esta tienda vende juguetes.|barrio
marché|sustantivo masculino|/maʁ.ʃe/|mar-SHE|feria, mercado|Lugar con puestos de venta.|Au marché, on achète des fruits.|En la feria compramos fruta.|barrio
hôpital|sustantivo masculino|/o.pi.tal/|o-pi-TAL|hospital|Lugar donde se atiende a los enfermos.|L’hôpital est près de la gare.|El hospital está cerca de la estación.|barrio
pharmacie|sustantivo femenino|/faʁ.ma.si/|far-ma-SI|farmacia|Tienda de remedios.|La pharmacie a une croix verte.|La farmacia tiene una cruz verde.|barrio
musée|sustantivo masculino|/my.ze/|mü-ZE|museo|Lugar donde se exhiben obras u objetos.|Le musée est fermé le mardi.|El museo cierra los martes.|barrio
pont|sustantivo masculino|/pɔ̃/|PÕ|puente|Construcción para cruzar un río.|Le pont traverse la Seine.|El puente cruza el Sena.|barrio
gare|sustantivo femenino|/ɡaʁ/|GAR|estación de trenes|Lugar de donde salen los trenes.|La gare est à droite.|La estación está a la derecha.|barrio
métro|sustantivo masculino|/me.tʁo/|me-TRO|metro|Tren urbano, a menudo bajo tierra.|Nous prenons le métro.|Tomamos el metro.|transportes
bus|sustantivo masculino|/bys/|BÜS|bus|Vehículo grande para muchos pasajeros.|Le bus arrive.|El bus llega.|transportes
voiture|sustantivo femenino|/vwa.tyʁ/|vua-TÜR|auto|Vehículo de cuatro ruedas.|La voiture de papa est grise.|El auto de papá es gris.|transportes
vélo|sustantivo masculino|/ve.lo/|ve-LO|bicicleta|Vehículo de dos ruedas con pedales.|Mon vélo est neuf.|Mi bicicleta es nueva.|transportes
train|sustantivo masculino|/tʁɛ̃/|TRẼ|tren|Vehículo que va sobre rieles.|Le train est rapide.|El tren es rápido.|transportes
avion|sustantivo masculino|/a.vjɔ̃/|a-VIÕ|avión|Vehículo que vuela.|L’avion va en France.|El avión va a Francia.|transportes
bateau|sustantivo masculino|/ba.to/|ba-TO|barco|Vehículo que navega.|Un bateau passe sur la mer.|Un barco pasa por el mar.|transportes
à pied|expresión|/a pje/|a PIE|a pie|Caminando.|Je vais à l’école à pied.|Voy a la escuela a pie.|transportes
famille|sustantivo femenino|/fa.mij/|fa-MIY|familia|Personas unidas por parentesco o cariño.|Ma famille est nombreuse.|Mi familia es numerosa.|familia
maman|sustantivo femenino|/ma.mɑ̃/|ma-MÃ|mamá|Forma cariñosa de decir madre.|Maman chante bien.|Mamá canta bien.|familia
papa|sustantivo masculino|/pa.pa/|pa-PA|papá|Forma cariñosa de decir padre.|Papa lit le journal.|Papá lee el diario.|familia
frère|sustantivo masculino|/fʁɛʁ/|FRER|hermano|Hijo de los mismos padres.|Mon frère a sept ans.|Mi hermano tiene siete años.|familia
sœur|sustantivo femenino|/sœʁ/|SÖR|hermana|Hija de los mismos padres.|Ma sœur fait du judo.|Mi hermana hace judo.|familia
ami|sustantivo masculino|/a.mi/|a-MI|amigo|Persona con quien hay cariño y confianza.|Hugo est mon ami.|Hugo es mi amigo.|familia
amie|sustantivo femenino|/a.mi/|a-MI|amiga|Mujer o niña con quien hay amistad.|Mon amie s’appelle Chloé.|Mi amiga se llama Chloé.|familia
chat|sustantivo masculino|/ʃa/|SHA|gato|Animal doméstico que maúlla.|Où est le chat ?|¿Dónde está el gato?|animales
chien|sustantivo masculino|/ʃjɛ̃/|SHIẼ|perro|Animal doméstico que ladra.|Le chien est gentil.|El perro es amistoso.|animales
tu as onze ans ?|expresión|/ty a ɔ̃.z‿ɑ̃/|tü a õ-ZÃ|¿tienes once años?|Pregunta para confirmar la edad de un amigo.|Dis, Yanis, tu as onze ans ?|Oye, Yanis, ¿tienes once años?|presentación
qu’est-ce que tu fais ?|expresión|/kɛs kə ty fɛ/|kes ke tü FE|¿qué haces?|Pregunta por la actividad de un amigo.|Léa, qu’est-ce que tu fais ?|Léa, ¿qué haces?|preguntas
voilà|expresión|/vwa.la/|vua-LA|aquí está|Sirve para mostrar o entregar algo.|Voilà ton cahier.|Aquí está tu cuaderno.|escuela
il est une heure|expresión|/i.l‿ɛ.t‿yn œʁ/|i-le-tü-NÖR|es la una|Forma de decir la hora 1, en singular.|Chut, il est une heure.|Silencio, es la una.|hora
quelle est la couleur de… ?|expresión|/kɛ.l‿ɛ la ku.lœʁ də/|ke-le la cu-lör DE|¿de qué color es…?|Pregunta para saber el color de algo.|Quelle est la couleur de ton vélo ?|¿De qué color es tu bicicleta?|colores
pour aller à… ?|expresión|/puʁ a.le a/|pur a-le A|¿cómo se va a…?|Pregunta cortés para pedir el camino.|Pardon, Madame, pour aller à l’école ?|Perdón, señora, ¿cómo se va a la escuela?|camino
à vélo|expresión|/a ve.lo/|a ve-LO|en bicicleta|Usando una bicicleta para moverse.|Hugo va au parc à vélo.|Hugo va al parque en bicicleta.|transportes
quel jour sommes-nous ?|expresión|/kɛl ʒuʁ sɔm nu/|kel zhur som NU|¿qué día es hoy?|Pregunta para saber la fecha o el día.|Madame, quel jour sommes-nous ?|Señora, ¿qué día es hoy?|días
nous sommes le…|expresión|/nu sɔm lə/|nu som LE|hoy es…|Comienzo de la frase para decir la fecha.|Nous sommes le deux février.|Hoy es dos de febrero.|días
j’ai mangé|expresión|/ʒe mɑ̃.ʒe/|zhe mã-ZHE|comí|Frase en pasado para contar lo que uno comió.|Hier, j’ai mangé à la maison.|Ayer comí en la casa.|tiempo
"""

VERBOS = """
être|/ɛtʁ/|il a été|fue, estuvo|ser, estar|es, está|Dice cómo es alguien o dónde está.|Elle est à la maison.|Ella está en la casa.
avoir|/a.vwaʁ/|il a eu|tuvo|tener|tiene|Poseer algo; también sirve para decir la edad.|Il a onze ans.|Él tiene once años.
aller|/a.le/|il est allé|fue|ir|va|Moverse hacia un lugar.|Je vais à la bibliothèque.|Voy a la biblioteca.
faire|/fɛʁ/|il a fait|hizo|hacer|hace|Realizar una actividad.|Qu’est-ce que tu fais ?|¿Qué haces?
s’appeler|/sa.p(ə).le/|il s’est appelé|se llamó|llamarse|se llama|Tener un nombre.|Elle s’appelle Amina.|Ella se llama Amina.
aimer|/e.me/|il a aimé|le gustó|gustar, querer|le gusta|Sentir gusto o cariño por algo.|Tu aimes la glace ?|¿Te gusta el helado?
habiter|/a.bi.te/|il a habité|vivió|vivir (residir)|vive|Tener casa en un lugar.|J’habite à Valparaíso.|Vivo en Valparaíso.
saluer|/sa.lɥe/|il a salué|saludó|saludar|saluda|Decir hola o adiós a alguien.|Il salue la maîtresse.|Él saluda a la maestra.
écouter|/e.ku.te/|il a écouté|escuchó|escuchar|escucha|Poner atención a lo que suena.|Nous écoutons une chanson.|Escuchamos una canción.
parler|/paʁ.le/|il a parlé|habló|hablar|habla|Decir palabras.|Elle parle français.|Ella habla francés.
répéter|/ʁe.pe.te/|il a répété|repitió|repetir|repite|Volver a decir o hacer.|Répète après moi.|Repite después de mí.
lire|/liʁ/|il a lu|leyó|leer|lee|Comprender lo escrito.|Je lis une bande dessinée.|Leo una historieta.
écrire|/e.kʁiʁ/|il a écrit|escribió|escribir|escribe|Poner palabras sobre el papel.|Tu écris ton prénom.|Escribes tu nombre.
épeler|/e.p(ə).le/|il a épelé|deletreó|deletrear|deletrea|Decir una palabra letra por letra.|Peux-tu épeler ce mot ?|¿Puedes deletrear esta palabra?
compter|/kɔ̃.te/|il a compté|contó|contar (números)|cuenta|Decir los números en orden o sumar cosas.|Il compte jusqu’à trente.|Él cuenta hasta treinta.
regarder|/ʁə.ɡaʁ.de/|il a regardé|miró|mirar|mira|Dirigir la vista a algo.|Je regarde un livre.|Miro un libro.
dessiner|/de.si.ne/|il a dessiné|dibujó|dibujar|dibuja|Hacer figuras con un lápiz.|Elle dessine un bateau.|Ella dibuja un barco.
chanter|/ʃɑ̃.te/|il a chanté|cantó|cantar|canta|Producir música con la voz.|Les enfants chantent en chœur.|Los niños cantan en coro.
jouer|/ʒwe/|il a joué|jugó|jugar|juega|Entretenerse con un juego.|Il joue avec son chien.|Él juega con su perro.
sauter|/so.te/|il a sauté|saltó|saltar|salta|Levantarse del suelo con un impulso.|Ils sautent à la corde.|Ellos saltan la cuerda.
courir|/ku.ʁiʁ/|il a couru|corrió|correr|corre|Avanzar muy rápido con las piernas.|Tu cours très vite.|Corres muy rápido.
marcher|/maʁ.ʃe/|il a marché|caminó|caminar|camina|Avanzar paso a paso.|Nous marchons dans le quartier.|Caminamos por el barrio.
nager|/na.ʒe/|il a nagé|nadó|nadar|nada|Avanzar en el agua.|Je nage à la piscine.|Nado en la piscina.
danser|/dɑ̃.se/|il a dansé|bailó|bailar|baila|Moverse al ritmo de la música.|Mamie danse avec moi.|La abuelita baila conmigo.
prendre|/pʁɑ̃dʁ/|il a pris|tomó|tomar|toma|Agarrar algo o usar un transporte.|Il prend le bus le matin.|Él toma el bus en la mañana.
coller|/kɔ.le/|il a collé|pegó|pegar|pega|Unir con pegamento.|Colle la photo ici.|Pega la foto aquí.
découper|/de.ku.pe/|il a découpé|recortó|recortar|recorta|Cortar siguiendo una forma.|Je découpe une étoile.|Recorto una estrella.
colorier|/kɔ.lɔ.ʁje/|il a colorié|coloreó|colorear|colorea|Rellenar un dibujo con color.|Colorie le toit en rouge.|Colorea el techo de rojo.
ouvrir|/u.vʁiʁ/|il a ouvert|abrió|abrir|abre|Dejar descubierto lo cerrado.|Ouvre la fenêtre, s’il te plaît.|Abre la ventana, por favor.
fermer|/fɛʁ.me/|il a fermé|cerró|cerrar|cierra|Tapar o juntar lo abierto.|Il ferme son livre.|Él cierra su libro.
venir|/və.niʁ/|il est venu|vino|venir|viene|Acercarse al lugar de quien habla.|Tu viens à ma fête ?|¿Vienes a mi fiesta?
arriver|/a.ʁi.ve/|il est arrivé|llegó|llegar|llega|Alcanzar un lugar.|Le train arrive à midi.|El tren llega a mediodía.
tourner|/tuʁ.ne/|il a tourné|dobló, giró|doblar, girar|dobla|Cambiar de dirección o dar vueltas.|Tourne après la boulangerie.|Dobla después de la panadería.
traverser|/tʁa.vɛʁ.se/|il a traversé|cruzó|cruzar|cruza|Pasar de un lado al otro.|Nous traversons la rue.|Cruzamos la calle.
chercher|/ʃɛʁ.ʃe/|il a cherché|buscó|buscar|busca|Tratar de encontrar.|Je cherche ma gomme.|Busco mi goma.
trouver|/tʁu.ve/|il a trouvé|encontró|encontrar|encuentra|Hallar lo que se busca.|Elle trouve le trésor.|Ella encuentra el tesoro.
demander|/də.mɑ̃.de/|il a demandé|preguntó, pidió|preguntar, pedir|pregunta, pide|Hacer una pregunta o una petición.|Je demande le chemin.|Pregunto por el camino.
répondre|/ʁe.pɔ̃dʁ/|il a répondu|respondió|responder|responde|Contestar a una pregunta.|Il répond avec un sourire.|Él responde con una sonrisa.
donner|/dɔ.ne/|il a donné|dio|dar|da|Entregar algo a alguien.|Donne-moi la colle.|Dame el pegamento.
manger|/mɑ̃.ʒe/|il a mangé|comió|comer|come|Tomar alimentos.|Aujourd’hui, je mange du riz.|Hoy como arroz.
boire|/bwaʁ/|il a bu|bebió|beber|bebe|Tomar un líquido.|Tu bois de l’eau.|Bebes agua.
préparer|/pʁe.pa.ʁe/|il a préparé|preparó|preparar|prepara|Dejar algo listo.|Nous préparons le goûter.|Preparamos la colación.
mélanger|/me.lɑ̃.ʒe/|il a mélangé|mezcló|mezclar|mezcla|Juntar y revolver ingredientes.|Mélange la farine et les œufs.|Mezcla la harina y los huevos.
ajouter|/a.ʒu.te/|il a ajouté|agregó|agregar|agrega|Poner algo más.|Ajoute un peu de sucre.|Agrega un poco de azúcar.
verser|/vɛʁ.se/|il a versé|vertió|verter|vierte|Hacer caer un líquido o polvo en un recipiente.|Il verse le lait dans le bol.|Él vierte la leche en el bol.
cuire|/kɥiʁ/|il a cuit|coció|cocer|cuece|Preparar comida con calor.|Un adulte cuit les crêpes.|Un adulto cuece los panqueques.
se lever|/sə lə.ve/|il s’est levé|se levantó|levantarse|se levanta|Salir de la cama o ponerse de pie.|Je me lève à sept heures.|Me levanto a las siete.
se laver|/sə la.ve/|il s’est lavé|se lavó|lavarse|se lava|Limpiar el propio cuerpo con agua.|Il se lave les mains.|Él se lava las manos.
dormir|/dɔʁ.miʁ/|il a dormi|durmió|dormir|duerme|Descansar con los ojos cerrados.|Le bébé dort bien.|El bebé duerme bien.
ranger|/ʁɑ̃.ʒe/|il a rangé|ordenó|ordenar|ordena|Poner las cosas en su lugar.|Elle range sa chambre.|Ella ordena su dormitorio.
fêter|/fe.te/|il a fêté|celebró|celebrar|celebra|Hacer una fiesta por algo.|Nous fêtons son anniversaire.|Celebramos su cumpleaños.
"""

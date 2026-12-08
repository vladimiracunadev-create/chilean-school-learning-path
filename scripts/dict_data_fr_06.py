"""Diccionario de francés de 6.º básico (francés ↔ español) para hablantes de español.

Formato de PALABRAS (una por línea, separado por «|»):
    français|clase|AFI|pronunciación figurada|español|significado en español|ejemplo en francés|ejemplo en español|tema
Formato de VERBOS:
    infinitivo|AFI|passé composé (il)|pasado en español (él)|infinitivo en español|presente él/ella en español|significado|ejemplo en francés|ejemplo en español
La pronunciación figurada marca la sílaba fuerte en MAYÚSCULAS y es solo una aproximación para quien habla español.
No repite entradas de 5.º básico. Textos propios del proyecto: no copian ningún diccionario publicado.
"""

NIVEL = "6-basico"
IDIOMA = "fr"

PALABRAS = """
comment allez-vous ?|expresión|/kɔ.mɑ̃.t‿a.le vu/|co-mã-ta-le VU|¿cómo está usted?|Pregunta respetuosa para saber cómo está alguien.|Bonjour, Monsieur, comment allez-vous ?|Buenos días, señor, ¿cómo está usted?|saludos
je vais bien|expresión|/ʒə vɛ bjɛ̃/|zhe ve BIẼ|me encuentro bien|Respuesta sobre el propio estado.|Je vais bien, merci.|Me encuentro bien, gracias.|saludos
comment vous appelez-vous ?|expresión|/kɔ.mɑ̃ vu.z‿a.p(ə).le vu/|co-mã vu-zap-le VU|¿cómo se llama usted?|Pregunta formal para saber el nombre.|Madame, comment vous appelez-vous ?|Señora, ¿cómo se llama usted?|presentación
et vous ?|expresión|/e vu/|e VU|¿y usted?|Devuelve la pregunta con respeto.|Je vais bien. Et vous ?|Estoy bien. ¿Y usted?|saludos
voici|expresión|/vwa.si/|vua-SI|te presento a, aquí está|Sirve para presentar a alguien o algo cercano.|Voici mon ami Karim.|Te presento a mi amigo Karim.|presentación
nationalité|sustantivo femenino|/na.sjɔ.na.li.te/|na-sio-na-li-TE|nacionalidad|País al que pertenece una persona.|Quelle est ta nationalité ?|¿Cuál es tu nacionalidad?|nacionalidades
chilien|adjetivo|/ʃi.ljɛ̃/|shi-LIẼ|chileno|De Chile; en femenino es chilienne.|Mon voisin est chilien.|Mi vecino es chileno.|nacionalidades
français|adjetivo|/fʁɑ̃.sɛ/|frã-SE|francés|De Francia; en femenino es française.|Lucas est français.|Lucas es francés.|nacionalidades
belge|adjetivo|/bɛlʒ/|BELZH|belga|De Bélgica; igual en femenino.|Mon correspondant est belge.|Mi amigo por carta es belga.|nacionalidades
suisse|adjetivo|/sɥis/|SÜIS|suizo|De Suiza; igual en femenino.|Ce chocolat est suisse.|Este chocolate es suizo.|nacionalidades
canadien|adjetivo|/ka.na.djɛ̃/|ca-na-DIẼ|canadiense|De Canadá; en femenino es canadienne.|Paul est canadien.|Paul es canadiense.|nacionalidades
sénégalais|adjetivo|/se.ne.ɡa.lɛ/|se-ne-ga-LE|senegalés|De Senegal; en femenino es sénégalaise.|Moussa est sénégalais.|Moussa es senegalés.|nacionalidades
haïtien|adjetivo|/a.i.sjɛ̃/|a-i-SIẼ|haitiano|De Haití; en femenino es haïtienne.|Mon camarade est haïtien.|Mi compañero es haitiano.|nacionalidades
péruvien|adjetivo|/pe.ʁy.vjɛ̃/|pe-rü-VIẼ|peruano|De Perú; en femenino es péruvienne.|Ce plat est péruvien.|Este plato es peruano.|nacionalidades
argentin|adjetivo|/aʁ.ʒɑ̃.tɛ̃/|ar-zhã-TẼ|argentino|De Argentina; en femenino es argentine.|Diego est argentin.|Diego es argentino.|nacionalidades
bolivien|adjetivo|/bɔ.li.vjɛ̃/|bo-li-VIẼ|boliviano|De Bolivia; en femenino es bolivienne.|Son père est bolivien.|Su papá es boliviano.|nacionalidades
espagnol|adjetivo|/ɛs.pa.ɲɔl/|es-pa-ÑOL|español|De España; en femenino es espagnole.|Pablo est espagnol.|Pablo es español.|nacionalidades
anglais|adjetivo|/ɑ̃.ɡlɛ/|ã-GLE|inglés|De Inglaterra; en femenino es anglaise.|Tom est anglais.|Tom es inglés.|nacionalidades
pays|sustantivo masculino|/pe.i/|pe-I|país|Territorio con su propio gobierno.|Le Chili est un long pays.|Chile es un país largo.|países
Chili|sustantivo masculino|/ʃi.li/|shi-LI|Chile|País del suroeste de América del Sur.|Le Chili a de grandes montagnes.|Chile tiene grandes montañas.|países
France|sustantivo femenino|/fʁɑ̃s/|FRÃS|Francia|País de Europa donde se habla francés.|La France est en Europe.|Francia está en Europa.|países
Belgique|sustantivo femenino|/bɛl.ʒik/|bel-ZHIK|Bélgica|País vecino de Francia, al norte.|En Belgique, on aime la bande dessinée.|En Bélgica gustan mucho las historietas.|países
Canada|sustantivo masculino|/ka.na.da/|ca-na-DA|Canadá|Gran país del norte de América.|Au Canada, il neige beaucoup.|En Canadá nieva mucho.|países
Pérou|sustantivo masculino|/pe.ʁu/|pe-RU|Perú|País vecino de Chile, al norte.|Je suis allé au Pérou.|Fui a Perú.|países
Argentine|sustantivo femenino|/aʁ.ʒɑ̃.tin/|ar-zhã-TIN|Argentina|País vecino de Chile, al este.|Nous allons en Argentine.|Vamos a Argentina.|países
Antilles|sustantivo femenino|/ɑ̃.tij/|ã-TIY|Antillas|Islas del mar Caribe; se usa en plural.|Aux Antilles, il fait chaud.|En las Antillas hace calor.|países
monde|sustantivo masculino|/mɔ̃d/|MÕD|mundo|La Tierra y quienes la habitan.|On parle français dans le monde entier.|Se habla francés en todo el mundo.|países
langue|sustantivo femenino|/lɑ̃ɡ/|LÃG|idioma, lengua|Sistema de palabras de un pueblo; también parte de la boca.|Le français est une belle langue.|El francés es un idioma bonito.|países
drapeau|sustantivo masculino|/dʁa.po/|dra-PO|bandera|Tela con colores que representa a un país.|Le drapeau chilien a une étoile.|La bandera chilena tiene una estrella.|países
frontière|sustantivo femenino|/fʁɔ̃.tjɛʁ/|frõ-TIER|frontera|Límite entre dos países.|Nous passons la frontière en bus.|Cruzamos la frontera en bus.|países
père|sustantivo masculino|/pɛʁ/|PER|padre|Hombre que tiene un hijo o una hija.|Mon père est cuisinier.|Mi padre es cocinero.|familia
mère|sustantivo femenino|/mɛʁ/|MER|madre|Mujer que tiene un hijo o una hija.|Ma mère travaille à l’hôpital.|Mi madre trabaja en el hospital.|familia
parents|sustantivo masculino|/pa.ʁɑ̃/|pa-RÃ|padres|El papá y la mamá, o quienes crían; en plural.|Mes parents sont à la maison.|Mis padres están en casa.|familia
fils|sustantivo masculino|/fis/|FIS|hijo|Niño o varón respecto de sus padres.|Madame Roux a un fils.|La señora Roux tiene un hijo.|familia
fille|sustantivo femenino|/fij/|FIY|hija, niña|Mujer respecto de sus padres; también una niña.|Leur fille s’appelle Inès.|Su hija se llama Inès.|familia
garçon|sustantivo masculino|/ɡaʁ.sɔ̃/|gar-SÕ|niño, chico|Persona de sexo masculino de poca edad.|Ce garçon est très drôle.|Este niño es muy divertido.|familia
grand-père|sustantivo masculino|/ɡʁɑ̃.pɛʁ/|grã-PER|abuelo|Padre del padre o de la madre.|Mon grand-père raconte des histoires.|Mi abuelo cuenta historias.|familia
grand-mère|sustantivo femenino|/ɡʁɑ̃.mɛʁ/|grã-MER|abuela|Madre del padre o de la madre.|Ma grand-mère habite à Temuco.|Mi abuela vive en Temuco.|familia
oncle|sustantivo masculino|/ɔ̃kl/|ÕCL|tío|Hermano del padre o de la madre.|Mon oncle a un bateau.|Mi tío tiene un barco.|familia
tante|sustantivo femenino|/tɑ̃t/|TÃT|tía|Hermana del padre o de la madre.|Ma tante fait des gâteaux.|Mi tía hace tortas.|familia
cousin|sustantivo masculino|/ku.zɛ̃/|cu-ZẼ|primo|Hijo de un tío o una tía.|Mon cousin joue au basket.|Mi primo juega básquetbol.|familia
cousine|sustantivo femenino|/ku.zin/|cu-ZIN|prima|Hija de un tío o una tía.|Ma cousine aime nager.|A mi prima le gusta nadar.|familia
bébé|sustantivo masculino|/be.be/|be-BE|bebé, guagua|Niño o niña de muy poca edad.|Le bébé sourit.|La guagua sonríe.|familia
voisin|sustantivo masculino|/vwa.zɛ̃/|vua-ZẼ|vecino|Persona que vive cerca.|Notre voisin a un jardin.|Nuestro vecino tiene un jardín.|familia
copain|sustantivo masculino|/kɔ.pɛ̃/|co-PẼ|amigo, compañero|Forma familiar de decir amigo.|Je joue avec mes copains.|Juego con mis amigos.|familia
copine|sustantivo femenino|/kɔ.pin/|co-PIN|amiga, compañera|Forma familiar de decir amiga.|Ma copine chante bien.|Mi amiga canta bien.|familia
correspondant|sustantivo masculino|/kɔ.ʁɛs.pɔ̃.dɑ̃/|co-res-põ-DÃ|amigo por carta|Persona con quien se intercambian mensajes.|J’écris à mon correspondant.|Le escribo a mi amigo por carta.|cartas
j’aime bien|expresión|/ʒɛm bjɛ̃/|zhem BIẼ|me gusta|Expresa un gusto moderado.|J’aime bien la confiture.|Me gusta la mermelada.|gustos
je déteste|expresión|/ʒə de.tɛst/|zhe de-TEST|detesto|Expresa un rechazo muy fuerte.|Je déteste les oignons.|Detesto las cebollas.|gustos
je préfère|expresión|/ʒə pʁe.fɛʁ/|zhe pre-FER|prefiero|Indica lo que se elige antes que otra cosa.|Je préfère le jus de raisin.|Prefiero el jugo de uva.|gustos
j’aime mieux|expresión|/ʒɛm mjø/|zhem MIÖ|me gusta más|Compara dos cosas y elige una.|J’aime mieux la soupe chaude.|Me gusta más la sopa caliente.|gustos
je voudrais|expresión|/ʒə vu.dʁɛ/|zhe vu-DRE|quisiera|Forma cortés de pedir algo.|Je voudrais une crêpe, s’il vous plaît.|Quisiera un panqueque, por favor.|gustos
repas|sustantivo masculino|/ʁə.pa/|re-PA|comida (del día)|Alimentos que se toman a una hora.|Le repas est prêt.|La comida está servida.|comida
fruit|sustantivo masculino|/fʁɥi/|FRÜI|fruta|Producto de una planta que contiene semillas.|Mange un fruit par jour.|Come una fruta al día.|comida
légume|sustantivo masculino|/le.ɡym/|le-GÜM|verdura|Planta o parte de ella que se come.|Les légumes sont frais.|Las verduras están frescas.|comida
raisin|sustantivo masculino|/ʁɛ.zɛ̃/|re-ZẼ|uva|Fruta pequeña que crece en racimos.|Le raisin est très sucré.|La uva está muy dulce.|comida
pêche|sustantivo femenino|/pɛʃ/|PESH|durazno|Fruta jugosa de piel suave como terciopelo.|En été, je mange une pêche.|En verano como un durazno.|comida
cerise|sustantivo femenino|/sə.ʁiz/|se-RIZ|cereza, guinda|Fruta pequeña, roja y con cuesco.|Les cerises arrivent en décembre ici.|Aquí las cerezas llegan en diciembre.|comida
melon|sustantivo masculino|/mə.lɔ̃/|me-LÕ|melón|Fruta grande y redonda, muy jugosa.|Le melon est bien frais.|El melón está bien fresco.|comida
ananas|sustantivo masculino|/a.na.na/|a-na-NA|piña|Fruta tropical de cáscara dura.|L’ananas vient des pays chauds.|La piña viene de países cálidos.|comida
citron|sustantivo masculino|/si.tʁɔ̃/|si-TRÕ|limón|Fruta amarilla y muy ácida.|Je mets du citron sur le poisson.|Le pongo limón al pescado.|comida
avocat|sustantivo masculino|/a.vɔ.ka/|a-vo-CA|palta|Fruta verde de pulpa cremosa.|L’avocat est bon sur le pain.|La palta es rica sobre el pan.|comida
pomme de terre|sustantivo femenino|/pɔm də tɛʁ/|pom de TER|papa|Tubérculo que se cocina de muchas formas.|La pomme de terre cuit dans l’eau.|La papa se cuece en agua.|comida
oignon|sustantivo masculino|/ɔ.ɲɔ̃/|o-ÑÕ|cebolla|Bulbo de olor fuerte que da sabor.|L’oignon me fait pleurer.|La cebolla me hace llorar.|comida
haricot|sustantivo masculino|/a.ʁi.ko/|a-ri-CO|poroto|Semilla o vaina que se come cocida.|Il y a des haricots à midi.|Hay porotos al mediodía.|comida
petit pois|sustantivo masculino|/pə.ti pwa/|pe-ti PUA|arveja|Semilla verde y redonda.|Les petits pois sont verts.|Las arvejas son verdes.|comida
concombre|sustantivo masculino|/kɔ̃.kɔ̃bʁ/|cõ-CÕBR|pepino|Verdura alargada y fresca.|Je coupe le concombre.|Corto el pepino.|comida
maïs|sustantivo masculino|/ma.is/|ma-IS|choclo, maíz|Planta de granos amarillos.|Le gâteau au maïs est délicieux.|El pastel de choclo está delicioso.|comida
viande|sustantivo femenino|/vjɑ̃d/|VIÃD|carne|Alimento que viene de animales.|Ma sœur ne mange pas de viande.|Mi hermana no come carne.|comida
jambon|sustantivo masculino|/ʒɑ̃.bɔ̃/|zhã-BÕ|jamón|Carne de cerdo salada o cocida.|Un sandwich au jambon, merci.|Un sándwich de jamón, gracias.|comida
saucisse|sustantivo femenino|/so.sis/|so-SIS|salchicha, longaniza|Embutido alargado de carne.|La saucisse grille au barbecue.|La longaniza se asa a la parrilla.|comida
pâtes|sustantivo femenino|/pɑt/|PAT|fideos, pastas|Alimento de harina en varias formas; en plural.|Les pâtes sont à la sauce tomate.|Los fideos van con salsa de tomate.|comida
frites|sustantivo femenino|/fʁit/|FRIT|papas fritas|Trozos de papa fritos; en plural.|Les frites sont trop salées.|Las papas fritas están muy saladas.|comida
sandwich|sustantivo masculino|/sɑ̃.dwitʃ/|sãd-UICH|sándwich|Pan relleno con otros alimentos.|Je prépare un sandwich au fromage.|Preparo un sándwich de queso.|comida
yaourt|sustantivo masculino|/ja.uʁt/|ya-URT|yogur|Alimento de leche fermentada.|Je prends un yaourt au dessert.|Como un yogur de postre.|comida
biscuit|sustantivo masculino|/bis.kɥi/|bis-CÜI|galleta|Masa dulce, pequeña y crujiente.|Veux-tu un biscuit ?|¿Quieres una galleta?|comida
bonbon|sustantivo masculino|/bɔ̃.bɔ̃/|bõ-BÕ|dulce, caramelo|Golosina pequeña.|Un bonbon à la menthe.|Un caramelo de menta.|comida
dessert|sustantivo masculino|/de.sɛʁ/|de-SER|postre|Plato dulce al final de la comida.|Comme dessert, il y a des fraises.|De postre hay frutillas.|comida
miel|sustantivo masculino|/mjɛl/|MIEL|miel|Líquido dulce que hacen las abejas.|Le miel est dans le pot.|La miel está en el frasco.|comida
huile|sustantivo femenino|/ɥil/|ÜIL|aceite|Líquido graso para cocinar o aliñar.|Ajoute un peu d’huile.|Agrega un poco de aceite.|comida
boisson|sustantivo femenino|/bwa.sɔ̃/|bua-SÕ|bebida|Líquido que se toma.|Quelle boisson veux-tu ?|¿Qué bebida quieres?|comida
limonade|sustantivo femenino|/li.mɔ.nad/|li-mo-NAD|gaseosa de limón|Bebida dulce con burbujas.|La limonade pique la langue.|La gaseosa pica en la lengua.|comida
délicieux|adjetivo|/de.li.sjø/|de-li-SIÖ|delicioso|De sabor muy agradable; en femenino es délicieuse.|Ce gâteau est délicieux.|Esta torta está deliciosa.|comida
sucré|adjetivo|/sy.kʁe/|sü-CRE|dulce|Con sabor a azúcar; en femenino es sucrée.|Le jus est trop sucré.|El jugo está demasiado dulce.|comida
salé|adjetivo|/sa.le/|sa-LE|salado|Con sabor a sal; en femenino es salée.|Une crêpe peut être salée.|Un panqueque puede ser salado.|comida
rentrée|sustantivo femenino|/ʁɑ̃.tʁe/|rã-TRE|vuelta a clases|Comienzo del año escolar.|La rentrée est au mois de mars.|La vuelta a clases es en marzo.|escuela
vacances|sustantivo femenino|/va.kɑ̃s/|va-CÃS|vacaciones|Días de descanso sin clases; en plural.|Les vacances sont finies.|Se terminaron las vacaciones.|vacaciones
emploi du temps|sustantivo masculino|/ɑ̃.plwa dy tɑ̃/|ã-plua dü TÃ|horario|Cuadro con las clases de cada día.|Je colle mon emploi du temps.|Pego mi horario.|escuela
matière|sustantivo femenino|/ma.tjɛʁ/|ma-TIER|asignatura|Cada área que se estudia.|Quelle est ta matière préférée ?|¿Cuál es tu asignatura favorita?|asignaturas
maths|sustantivo femenino|/mat/|MAT|matemática|Estudio de números y formas; en plural.|Les maths sont amusantes.|La matemática es entretenida.|asignaturas
français|sustantivo masculino|/fʁɑ̃.sɛ/|frã-SE|francés (idioma)|Lengua de Francia y de otros países.|Nous avons français le lundi.|Tenemos francés los lunes.|asignaturas
histoire|sustantivo femenino|/is.twaʁ/|is-TUAR|historia, cuento|Estudio del pasado; también un relato.|J’aime l’histoire du Chili.|Me gusta la historia de Chile.|asignaturas
géographie|sustantivo femenino|/ʒe.ɔ.ɡʁa.fi/|zhe-o-gra-FI|geografía|Estudio de la Tierra y sus lugares.|En géographie, on regarde des cartes.|En geografía miramos mapas.|asignaturas
sciences|sustantivo femenino|/sjɑ̃s/|SIÃS|ciencias|Estudio de la naturaleza; en plural.|En sciences, on observe des plantes.|En ciencias observamos plantas.|asignaturas
musique|sustantivo femenino|/my.zik/|mü-ZIK|música|Arte de combinar sonidos.|Le cours de musique est joyeux.|La clase de música es alegre.|asignaturas
arts plastiques|sustantivo masculino|/aʁ plas.tik/|ar plas-TIK|artes visuales|Asignatura de dibujo, pintura y volumen; en plural.|En arts plastiques, je peins un volcan.|En artes visuales pinto un volcán.|asignaturas
informatique|sustantivo femenino|/ɛ̃.fɔʁ.ma.tik/|ẽ-for-ma-TIK|computación|Estudio y uso de los computadores.|L’informatique est le jeudi.|Computación es los jueves.|asignaturas
cours|sustantivo masculino|/kuʁ/|CUR|clase, lección|Tiempo en que se enseña una asignatura.|Le cours commence à neuf heures.|La clase empieza a las nueve.|escuela
professeur|sustantivo masculino|/pʁɔ.fɛ.sœʁ/|pro-fe-SÖR|profesor|Persona que enseña una asignatura.|Le professeur de sport est sympa.|El profesor de deporte es simpático.|escuela
camarade|sustantivo masculino|/ka.ma.ʁad/|ca-ma-RAD|compañero de curso|Persona que estudia con uno; para una niña se dice une camarade.|Mon camarade me prête sa règle.|Mi compañero me presta su regla.|escuela
note|sustantivo femenino|/nɔt/|NOT|nota|Calificación; también un sonido musical.|J’ai une bonne note.|Tengo una buena nota.|escuela
ordinateur|sustantivo masculino|/ɔʁ.di.na.tœʁ/|or-di-na-TÖR|computador|Máquina para trabajar con información.|L’ordinateur est allumé.|El computador está encendido.|escuela
casier|sustantivo masculino|/ka.zje/|ca-ZIE|casillero|Compartimento para guardar las cosas.|Mon livre est dans le casier.|Mi libro está en el casillero.|escuela
fort|adjetivo|/fɔʁ/|FOR|bueno (en algo), fuerte|Que sabe mucho o tiene fuerza; en femenino es forte.|Je suis fort en maths.|Soy bueno en matemática.|escuela
facile|adjetivo|/fa.sil/|fa-SIL|fácil|Que se hace sin esfuerzo.|Cet exercice est facile.|Este ejercicio es fácil.|escuela
difficile|adjetivo|/di.fi.sil/|di-fi-SIL|difícil|Que cuesta hacer.|Ce mot est difficile.|Esta palabra es difícil.|escuela
mer|sustantivo femenino|/mɛʁ/|MER|mar|Gran extensión de agua salada.|Je suis allé à la mer.|Fui al mar.|vacaciones
plage|sustantivo femenino|/plaʒ/|PLAZH|playa|Orilla de arena junto al agua.|La plage est pleine de monde.|La playa está llena de gente.|vacaciones
montagne|sustantivo femenino|/mɔ̃.taɲ/|mõ-TAÑ|montaña|Elevación muy alta del terreno.|La montagne est couverte de neige.|La montaña está cubierta de nieve.|vacaciones
campagne|sustantivo femenino|/kɑ̃.paɲ/|cã-PAÑ|campo|Zona fuera de la ciudad.|Mes grands-parents vivent à la campagne.|Mis abuelos viven en el campo.|vacaciones
forêt|sustantivo femenino|/fɔ.ʁɛ/|fo-RE|bosque|Terreno con muchos árboles.|Nous marchons dans la forêt.|Caminamos por el bosque.|naturaleza
lac|sustantivo masculino|/lak/|LAC|lago|Extensión de agua rodeada de tierra.|Le lac est très calme.|El lago está muy tranquilo.|naturaleza
rivière|sustantivo femenino|/ʁi.vjɛʁ/|ri-VIER|río|Corriente de agua.|Les enfants pêchent dans la rivière.|Los niños pescan en el río.|naturaleza
île|sustantivo femenino|/il/|IL|isla|Tierra rodeada de agua.|Chiloé est une grande île.|Chiloé es una isla grande.|naturaleza
désert|sustantivo masculino|/de.zɛʁ/|de-ZER|desierto|Lugar muy seco con poca vegetación.|Le désert d’Atacama est célèbre.|El desierto de Atacama es famoso.|naturaleza
arbre|sustantivo masculino|/aʁbʁ/|ARBR|árbol|Planta grande con tronco.|Le chat grimpe à l’arbre.|El gato trepa al árbol.|naturaleza
fleur|sustantivo femenino|/flœʁ/|FLÖR|flor|Parte colorida de una planta.|Cette fleur sent bon.|Esta flor huele bien.|naturaleza
sable|sustantivo masculino|/sɑbl/|SABL|arena|Granos muy finos de roca.|Le sable est chaud.|La arena está caliente.|vacaciones
valise|sustantivo femenino|/va.liz/|va-LIZ|maleta|Caja con asa para llevar ropa en un viaje.|Ma valise est prête.|Mi maleta está lista.|vacaciones
sac à dos|sustantivo masculino|/sak a do/|sac a DO|mochila|Bolso que se lleva en la espalda.|Mets la gourde dans le sac à dos.|Pon la cantimplora en la mochila.|vacaciones
tente|sustantivo femenino|/tɑ̃t/|TÃT|carpa|Refugio de tela para acampar.|Nous montons la tente.|Armamos la carpa.|vacaciones
camping|sustantivo masculino|/kɑ̃.piŋ/|cã-PING|camping|Lugar o actividad de acampar.|Nous faisons du camping près du lac.|Acampamos cerca del lago.|vacaciones
voyage|sustantivo masculino|/vwa.jaʒ/|vua-YAZH|viaje|Ida de un lugar a otro lejano.|Bon voyage, tata !|¡Buen viaje, tía!|vacaciones
billet|sustantivo masculino|/bi.jɛ/|bi-YE|pasaje, boleto, billete|Papel que permite viajar o entrar; también dinero.|J’ai mon billet de train.|Tengo mi boleto de tren.|vacaciones
hôtel|sustantivo masculino|/o.tɛl/|o-TEL|hotel|Casa grande donde se alojan los viajeros.|L’hôtel est devant la plage.|El hotel está frente a la playa.|vacaciones
carte postale|sustantivo femenino|/kaʁt pɔs.tal/|cart pos-TAL|tarjeta postal|Tarjeta con una foto que se envía de viaje.|J’envoie une carte postale à Hugo.|Le mando una postal a Hugo.|cartas
timbre|sustantivo masculino|/tɛ̃bʁ/|TẼBR|estampilla|Papelito que paga el envío de una carta.|Colle le timbre sur l’enveloppe.|Pega la estampilla en el sobre.|cartas
enveloppe|sustantivo femenino|/ɑ̃.vlɔp/|ã-VLOP|sobre|Funda de papel para una carta.|L’enveloppe est fermée.|El sobre está cerrado.|cartas
photo|sustantivo femenino|/fɔ.to/|fo-TO|foto|Imagen tomada con una cámara.|Regarde cette photo de ma classe.|Mira esta foto de mi curso.|cartas
message|sustantivo masculino|/mɛ.saʒ/|me-SAZH|mensaje|Aviso que se envía a alguien.|J’ai un message de Léa.|Tengo un mensaje de Léa.|cartas
adresse|sustantivo femenino|/a.dʁɛs/|a-DRES|dirección|Datos del lugar donde se vive.|Écris l’adresse sur l’enveloppe.|Escribe la dirección en el sobre.|cartas
lunettes|sustantivo femenino|/ly.nɛt/|lü-NET|anteojos|Lentes para ver mejor; en plural.|Il porte des lunettes rondes.|Él usa anteojos redondos.|descripción
brun|adjetivo|/bʁœ̃/|BRẼ|castaño, moreno|De color café oscuro; en femenino es brune.|Elle a les cheveux bruns.|Ella tiene el pelo castaño.|descripción
blond|adjetivo|/blɔ̃/|BLÕ|rubio|De color amarillo claro, para el pelo; en femenino es blonde.|Mon cousin est blond.|Mi primo es rubio.|descripción
roux|adjetivo|/ʁu/|RU|pelirrojo|De pelo rojizo; en femenino es rousse.|Ce garçon est roux.|Este niño es pelirrojo.|descripción
long|adjetivo|/lɔ̃/|LÕ|largo|De mucho largo; en femenino es longue.|Il a le cou très long.|Tiene el cuello muy largo.|descripción
court|adjetivo|/kuʁ/|CUR|corto|De poco largo; en femenino es courte.|J’ai les cheveux courts.|Tengo el pelo corto.|descripción
frisé|adjetivo|/fʁi.ze/|fri-ZE|crespo|Con rizos; en femenino es frisée.|Le chien a le poil frisé.|El perro tiene el pelo crespo.|descripción
mince|adjetivo|/mɛ̃s/|MẼS|delgado|De poco grosor; igual en femenino.|Le chat gris est mince.|El gato gris es delgado.|descripción
gros|adjetivo|/ɡʁo/|GRO|grueso, gordo|De mucho volumen; en femenino es grosse.|Un gros ballon rouge.|Una gran pelota roja.|descripción
jeune|adjetivo|/ʒœn/|ZHÖN|joven|De poca edad; igual en femenino.|Mon oncle est jeune.|Mi tío es joven.|descripción
vieux|adjetivo|/vjø/|VIÖ|viejo, antiguo|De mucha edad; en femenino es vieille.|C’est un vieux château.|Es un castillo antiguo.|descripción
beau|adjetivo|/bo/|BO|lindo, hermoso|Agradable de mirar; en femenino es belle.|Quel beau paysage !|¡Qué lindo paisaje!|descripción
gentil|adjetivo|/ʒɑ̃.ti/|zhã-TI|amable|Que trata bien a los demás; en femenino es gentille.|Mon voisin est très gentil.|Mi vecino es muy amable.|descripción
sympathique|adjetivo|/sɛ̃.pa.tik/|sẽ-pa-TIK|simpático|Que cae bien; igual en femenino.|Ta cousine est sympathique.|Tu prima es simpática.|descripción
drôle|adjetivo|/dʁol/|DROL|divertido, chistoso|Que hace reír; igual en femenino.|Cette histoire est drôle.|Esta historia es divertida.|descripción
timide|adjetivo|/ti.mid/|ti-MID|tímido|Que le cuesta hablar con otros; igual en femenino.|Au début, je suis timide.|Al principio soy tímido.|descripción
sportif|adjetivo|/spɔʁ.tif/|spor-TIF|deportista|Que practica deporte; en femenino es sportive.|Mon frère est très sportif.|Mi hermano es muy deportista.|descripción
curieux|adjetivo|/ky.ʁjø/|cü-RIÖ|curioso|Que quiere saberlo todo; en femenino es curieuse.|Le petit chat est curieux.|El gatito es curioso.|descripción
bavard|adjetivo|/ba.vaʁ/|ba-VAR|conversador|Que habla mucho; en femenino es bavarde.|Mon perroquet est bavard.|Mi loro es conversador.|descripción
visage|sustantivo masculino|/vi.zaʒ/|vi-ZAZH|cara|Parte delantera de la cabeza.|Elle a un visage rond.|Ella tiene la cara redonda.|cuerpo
ventre|sustantivo masculino|/vɑ̃tʁ/|VÃTR|estómago, barriga|Parte del cuerpo bajo el pecho.|J’ai mal au ventre.|Me duele el estómago.|cuerpo
dos|sustantivo masculino|/do/|DO|espalda|Parte de atrás del tronco.|Mon dos est fatigué.|Tengo la espalda cansada.|cuerpo
gorge|sustantivo femenino|/ɡɔʁʒ/|GORZH|garganta|Parte interior del cuello.|J’ai mal à la gorge.|Me duele la garganta.|cuerpo
cou|sustantivo masculino|/ku/|CU|cuello|Parte que une la cabeza con el tronco.|La girafe a un long cou.|La jirafa tiene un cuello largo.|cuerpo
épaule|sustantivo femenino|/e.pol/|e-POL|hombro|Parte donde empieza el brazo.|Le perroquet est sur son épaule.|El loro está en su hombro.|cuerpo
genou|sustantivo masculino|/ʒə.nu/|zhe-NU|rodilla|Articulación del medio de la pierna.|J’ai mal au genou.|Me duele la rodilla.|cuerpo
cœur|sustantivo masculino|/kœʁ/|CÖR|corazón|Órgano que mueve la sangre.|Mon cœur bat vite.|Mi corazón late rápido.|cuerpo
santé|sustantivo femenino|/sɑ̃.te/|sã-TE|salud|Buen estado del cuerpo y de la mente.|Le sport est bon pour la santé.|El deporte es bueno para la salud.|cuerpo
docteur|sustantivo masculino|/dɔk.tœʁ/|doc-TÖR|doctor|Persona que atiende a los enfermos.|Le docteur écoute mon cœur.|El doctor escucha mi corazón.|cuerpo
fièvre|sustantivo femenino|/fjɛvʁ/|FIEVR|fiebre|Subida de la temperatura del cuerpo.|Le bébé a de la fièvre.|La guagua tiene fiebre.|cuerpo
rhume|sustantivo masculino|/ʁym/|RÜM|resfrío|Enfermedad leve con tos y mocos.|J’ai un rhume depuis hier.|Tengo resfrío desde ayer.|cuerpo
malade|adjetivo|/ma.lad/|ma-LAD|enfermo|Que no tiene salud; igual en femenino.|Aujourd’hui, Hugo est malade.|Hoy Hugo está enfermo.|ánimo
fatigué|adjetivo|/fa.ti.ɡe/|fa-ti-GUE|cansado|Con pocas fuerzas; en femenino es fatiguée.|Je suis fatigué ce soir.|Estoy cansado esta noche.|ánimo
triste|adjetivo|/tʁist/|TRIST|triste|Con pena; igual en femenino.|Léa est triste sans son chat.|Léa está triste sin su gato.|ánimo
content|adjetivo|/kɔ̃.tɑ̃/|cõ-TÃ|contento|Con alegría; en femenino es contente.|Je suis content de te voir.|Estoy contento de verte.|ánimo
heureux|adjetivo|/ø.ʁø/|ö-RÖ|feliz|Con gran alegría; en femenino es heureuse.|Il est heureux avec son vélo.|Él está feliz con su bicicleta.|ánimo
fâché|adjetivo|/fɑ.ʃe/|fa-SHE|enojado|Con rabia; en femenino es fâchée.|Mon frère est fâché.|Mi hermano está enojado.|ánimo
inquiet|adjetivo|/ɛ̃.kjɛ/|ẽ-KIE|preocupado|Con temor por algo; en femenino es inquiète.|Maman est inquiète.|Mamá está preocupada.|ánimo
surpris|adjetivo|/syʁ.pʁi/|sür-PRI|sorprendido|Que no esperaba algo; en femenino es surprise.|Il est surpris par le cadeau.|Él está sorprendido por el regalo.|ánimo
calme|adjetivo|/kalm/|CALM|tranquilo|Sin agitación; igual en femenino.|Le matin, la maison est calme.|En la mañana la casa está tranquila.|ánimo
peur|sustantivo femenino|/pœʁ/|PÖR|miedo|Sensación ante un peligro.|J’ai peur de l’orage.|Le tengo miedo a la tormenta.|ánimo
joie|sustantivo femenino|/ʒwa/|ZHUA|alegría|Sensación de gran contento.|Les enfants crient de joie.|Los niños gritan de alegría.|ánimo
faim|sustantivo femenino|/fɛ̃/|FẼ|hambre|Ganas de comer.|J’ai très faim.|Tengo mucha hambre.|ánimo
soif|sustantivo femenino|/swaf/|SUAF|sed|Ganas de beber.|Après le match, j’ai soif.|Después del partido tengo sed.|ánimo
sommeil|sustantivo masculino|/sɔ.mɛj/|so-MEY|sueño|Ganas de dormir.|Le petit a sommeil.|El pequeño tiene sueño.|ánimo
aïe !|expresión|/aj/|AY|¡ay!|Grito de dolor, muy visto en historietas.|Aïe ! Mon pied !|¡Ay! ¡Mi pie!|ánimo
qu’est-ce que tu as ?|expresión|/kɛs kə ty a/|kes ke tü A|¿qué te pasa?|Pregunta al ver que alguien está mal.|Tu pleures ? Qu’est-ce que tu as ?|¿Lloras? ¿Qué te pasa?|ánimo
j’ai mal à…|expresión|/ʒe mal a/|zhe mal A|me duele…|Comienzo de la frase para decir qué duele.|J’ai mal à la main.|Me duele la mano.|cuerpo
tennis|sustantivo masculino|/te.nis/|te-NIS|tenis|Deporte de raqueta y pelota.|Ma tante joue au tennis.|Mi tía juega tenis.|deporte
volley|sustantivo masculino|/vɔ.lɛ/|vo-LE|vóleibol|Deporte de pasar el balón sobre una red.|On fait un match de volley.|Jugamos un partido de vóleibol.|deporte
rugby|sustantivo masculino|/ʁyɡ.bi/|rüg-BI|rugby|Deporte de balón ovalado.|Le rugby est populaire en France.|El rugby es popular en Francia.|deporte
ski|sustantivo masculino|/ski/|SKI|esquí|Deporte de deslizarse sobre la nieve.|Nous faisons du ski dans les Andes.|Esquiamos en los Andes.|deporte
cyclisme|sustantivo masculino|/si.klism/|si-CLISM|ciclismo|Deporte de andar en bicicleta.|Le cyclisme passionne les Français.|El ciclismo apasiona a los franceses.|deporte
pétanque|sustantivo femenino|/pe.tɑ̃k/|pe-TÃK|petanca|Juego de lanzar bolas cerca de una bolita.|Papi joue à la pétanque.|El abuelito juega a la petanca.|deporte
judo|sustantivo masculino|/ʒy.do/|zhü-DO|judo|Arte marcial de origen japonés.|Je fais du judo le samedi.|Hago judo los sábados.|deporte
gymnastique|sustantivo femenino|/ʒim.nas.tik/|zhim-nas-TIK|gimnasia|Ejercicios para el cuerpo.|La gymnastique me rend souple.|La gimnasia me pone flexible.|deporte
match|sustantivo masculino|/matʃ/|MACH|partido|Competencia entre dos equipos o jugadores.|Le match commence à trois heures.|El partido empieza a las tres.|deporte
piscine|sustantivo femenino|/pi.sin/|pi-SIN|piscina|Estanque para nadar.|La piscine est ouverte.|La piscina está abierta.|deporte
stade|sustantivo masculino|/stad/|STAD|estadio|Recinto para deportes.|Le stade est près de chez moi.|El estadio está cerca de mi casa.|deporte
gymnase|sustantivo masculino|/ʒim.naz/|zhim-NAZ|gimnasio|Sala grande para hacer deporte.|On joue au basket au gymnase.|Jugamos básquetbol en el gimnasio.|deporte
joueur|sustantivo masculino|/ʒwœʁ/|ZHUÖR|jugador|Persona que juega.|Chaque joueur a un maillot.|Cada jugador tiene una camiseta.|deporte
maillot|sustantivo masculino|/ma.jo/|ma-YO|camiseta deportiva|Prenda de un equipo o para nadar.|Mon maillot est rouge.|Mi camiseta es roja.|deporte
but|sustantivo masculino|/byt/|BÜT|gol, arco|Tanto o lugar donde se marca; también meta.|Quel beau but !|¡Qué lindo gol!|deporte
loisir|sustantivo masculino|/lwa.ziʁ/|lua-ZIR|pasatiempo|Actividad del tiempo libre.|La lecture est mon loisir préféré.|La lectura es mi pasatiempo favorito.|tiempo libre
guitare|sustantivo femenino|/ɡi.taʁ/|gui-TAR|guitarra|Instrumento de seis cuerdas.|Mon cousin joue de la guitare.|Mi primo toca guitarra.|tiempo libre
piano|sustantivo masculino|/pja.no/|pia-NO|piano|Instrumento de teclas.|Elle joue du piano.|Ella toca piano.|tiempo libre
flûte|sustantivo femenino|/flyt/|FLÜT|flauta|Instrumento de viento.|J’apprends la flûte à l’école.|Aprendo flauta en la escuela.|tiempo libre
tambour|sustantivo masculino|/tɑ̃.buʁ/|tã-BUR|tambor|Instrumento que se golpea.|Le tambour fait beaucoup de bruit.|El tambor hace mucho ruido.|tiempo libre
chanson|sustantivo femenino|/ʃɑ̃.sɔ̃/|shã-SÕ|canción|Letra con música para cantar.|Je connais cette chanson.|Conozco esta canción.|tiempo libre
bande dessinée|sustantivo femenino|/bɑ̃d de.si.ne/|bãd de-si-NE|historieta, cómic|Historia contada con viñetas.|Cette bande dessinée est belge.|Esta historieta es belga.|tiempo libre
film|sustantivo masculino|/film/|FILM|película|Historia que se ve en una pantalla.|Le film dure une heure.|La película dura una hora.|tiempo libre
envie|sustantivo femenino|/ɑ̃.vi/|ã-VI|ganas|Deseo de hacer o tener algo.|J’ai envie de nager.|Tengo ganas de nadar.|invitaciones
idée|sustantivo femenino|/i.de/|i-DE|idea|Cosa que se le ocurre a uno.|C’est une bonne idée !|¡Es una buena idea!|invitaciones
désolé|adjetivo|/de.zɔ.le/|de-zo-LE|apenado, lo siento|Sirve para disculparse; en femenino es désolée.|Désolé, je ne peux pas.|Lo siento, no puedo.|invitaciones
intéressant|adjetivo|/ɛ̃.te.ʁɛ.sɑ̃/|ẽ-te-re-SÃ|interesante|Que llama la atención; en femenino es intéressante.|Ce musée est intéressant.|Este museo es interesante.|invitaciones
amusant|adjetivo|/a.my.zɑ̃/|a-mü-ZÃ|entretenido|Que divierte; en femenino es amusante.|Le jeu est très amusant.|El juego es muy entretenido.|invitaciones
avec plaisir|expresión|/a.vɛk plɛ.ziʁ/|a-vek ple-ZIR|con gusto|Forma de aceptar con alegría.|Tu viens ? Avec plaisir !|¿Vienes? ¡Con gusto!|invitaciones
j’aimerais bien|expresión|/ʒɛm.ʁɛ bjɛ̃/|zhem-re BIẼ|me encantaría|Forma cortés de decir que se desea algo.|Oui, j’aimerais bien venir.|Sí, me encantaría ir.|invitaciones
je ne peux pas|expresión|/ʒə nə pø pa/|zhe ne pö PA|no puedo|Sirve para rechazar una invitación.|Je ne peux pas, j’ai un devoir.|No puedo, tengo una tarea.|invitaciones
ça ne m’intéresse pas|expresión|/sa nə mɛ̃.te.ʁɛs pa/|sa ne mẽ-te-res PA|no me interesa|Forma de decir que algo no atrae.|Le golf ? Ça ne m’intéresse pas.|¿El golf? No me interesa.|invitaciones
il faut|expresión|/il fo/|il FO|hay que|Indica una obligación o necesidad.|Il faut apporter un cadeau.|Hay que llevar un regalo.|invitaciones
spectacle|sustantivo masculino|/spɛk.takl/|spec-TACL|espectáculo|Función que se presenta al público.|Le spectacle est à six heures.|El espectáculo es a las seis.|fiestas
concert|sustantivo masculino|/kɔ̃.sɛʁ/|cõ-SER|concierto|Función de música.|Il y a un concert sur la place.|Hay un concierto en la plaza.|fiestas
ballon de baudruche|sustantivo masculino|/ba.lɔ̃ də bo.dʁyʃ/|ba-lõ de bo-DRÜSH|globo|Bolsa de goma que se infla para adornar.|Je gonfle un ballon de baudruche.|Inflo un globo.|fiestas
déguisement|sustantivo masculino|/de.ɡiz.mɑ̃/|de-guiz-MÃ|disfraz|Ropa para parecer otro personaje.|Mon déguisement de pirate est prêt.|Mi disfraz de pirata está listo.|fiestas
masque|sustantivo masculino|/mask/|MASC|máscara, mascarilla|Objeto que cubre la cara.|Le masque cache son visage.|La máscara esconde su cara.|fiestas
feu d’artifice|sustantivo masculino|/fø daʁ.ti.fis/|fö dar-ti-FIS|fuegos artificiales|Explosiones de luces de colores.|Le feu d’artifice illumine le ciel.|Los fuegos artificiales iluminan el cielo.|fiestas
galette|sustantivo femenino|/ɡa.lɛt/|ga-LET|torta de hojaldre de enero|Torta plana que se comparte en enero en Francia.|La galette cache une petite fève.|La torta esconde una figurita.|fiestas
couronne|sustantivo femenino|/ku.ʁɔn/|cu-RON|corona|Adorno que se pone en la cabeza.|Le roi de la fête porte la couronne.|El rey de la fiesta lleva la corona.|fiestas
sapin|sustantivo masculino|/sa.pɛ̃/|sa-PẼ|pino de Navidad, abeto|Árbol que se adorna en Navidad.|Nous décorons le sapin.|Adornamos el árbol de Navidad.|fiestas
vœu|sustantivo masculino|/vø/|VÖ|deseo|Algo bueno que se desea.|Ferme les yeux et fais un vœu.|Cierra los ojos y pide un deseo.|fiestas
surprise|sustantivo femenino|/syʁ.pʁiz/|sür-PRIZ|sorpresa|Algo que no se espera.|C’est une surprise pour mamie.|Es una sorpresa para la abuelita.|fiestas
invité|sustantivo masculino|/ɛ̃.vi.te/|ẽ-vi-TE|invitado|Persona a quien se le pide asistir.|Les invités arrivent à cinq heures.|Los invitados llegan a las cinco.|fiestas
bonne année|expresión|/bɔ.n‿a.ne/|bo-na-NE|feliz año nuevo|Saludo para el comienzo del año.|Bonne année, grand-père !|¡Feliz año nuevo, abuelo!|fiestas
bonne fête|expresión|/bɔn fɛt/|bon FET|feliz día, feliz fiesta|Saludo para una celebración.|Bonne fête, maman !|¡Feliz día, mamá!|fiestas
félicitations|expresión|/fe.li.si.ta.sjɔ̃/|fe-li-si-ta-SIÕ|felicitaciones|Se dice para celebrar un logro.|Tu as gagné ? Félicitations !|¿Ganaste? ¡Felicitaciones!|fiestas
c’est pour toi|expresión|/sɛ puʁ twa/|se pur TUA|es para ti|Se dice al entregar un regalo.|Tiens, c’est pour toi.|Toma, es para ti.|fiestas
quart|sustantivo masculino|/kaʁ/|CAR|cuarto (de hora)|Quince minutos.|Il est deux heures et quart.|Son las dos y cuarto.|hora
et demie|expresión|/e d(ə).mi/|e de-MI|y media|Indica treinta minutos después de la hora.|Il est huit heures et demie.|Son las ocho y media.|hora
moins le quart|expresión|/mwɛ̃ lə kaʁ/|muẽ le CAR|menos cuarto|Indica que faltan quince minutos.|Il est neuf heures moins le quart.|Son las nueve menos cuarto.|hora
à quelle heure ?|expresión|/a kɛ.l‿œʁ/|a ke-LÖR|¿a qué hora?|Pregunta por el momento de algo.|À quelle heure est le film ?|¿A qué hora es la película?|hora
montre|sustantivo femenino|/mɔ̃tʁ/|MÕTR|reloj de pulsera|Reloj que se usa en la muñeca.|Ma montre avance un peu.|Mi reloj se adelanta un poco.|hora
tôt|adverbio|/to/|TO|temprano|Antes de la hora habitual.|Le boulanger se lève tôt.|El panadero se levanta temprano.|hora
tard|adverbio|/taʁ/|TAR|tarde|Después de la hora habitual.|Le samedi, je me couche tard.|Los sábados me acuesto tarde.|hora
quarante|número|/ka.ʁɑ̃t/|ca-RÃT|cuarenta|El número 40.|Mon oncle a quarante ans.|Mi tío tiene cuarenta años.|números
cinquante|número|/sɛ̃.kɑ̃t/|sẽ-CÃT|cincuenta|El número 50.|Le billet coûte cinquante euros.|El pasaje cuesta cincuenta euros.|números
soixante|número|/swa.sɑ̃t/|sua-SÃT|sesenta|El número 60.|Une heure a soixante minutes.|Una hora tiene sesenta minutos.|números
soixante-dix|número|/swa.sɑ̃t.dis/|sua-sãt-DIS|setenta|El número 70.|Ma grand-mère a soixante-dix ans.|Mi abuela tiene setenta años.|números
quatre-vingts|número|/ka.tʁə.vɛ̃/|ca-tre-VẼ|ochenta|El número 80.|Le livre a quatre-vingts pages.|El libro tiene ochenta páginas.|números
quatre-vingt-dix|número|/ka.tʁə.vɛ̃.dis/|ca-tre-vẽ-DIS|noventa|El número 90.|Le match dure quatre-vingt-dix minutes.|El partido dura noventa minutos.|números
cent|número|/sɑ̃/|SÃ|cien|El número 100.|Il y a cent élèves dans la cour.|Hay cien estudiantes en el patio.|números
deuxième|adjetivo|/dø.zjɛm/|dö-ZIEM|segundo|Que va después del primero; igual en femenino.|Prends la deuxième rue.|Toma la segunda calle.|números
troisième|adjetivo|/tʁwa.zjɛm/|trua-ZIEM|tercero|Que va después del segundo; igual en femenino.|J’habite au troisième étage.|Vivo en el tercer piso.|números
dernier|adjetivo|/dɛʁ.nje/|der-NIE|último|Que va al final; en femenino es dernière.|C’est le dernier bus.|Es el último bus.|números
argent|sustantivo masculino|/aʁ.ʒɑ̃/|ar-ZHÃ|dinero, plata|Monedas y billetes para comprar.|Je garde mon argent de poche.|Guardo mi mesada.|compras
euro|sustantivo masculino|/ø.ʁo/|ö-RO|euro|Moneda de Francia y de otros países de Europa.|La glace coûte un euro.|El helado cuesta un euro.|compras
prix|sustantivo masculino|/pʁi/|PRI|precio, premio|Lo que cuesta algo; también una recompensa.|Quel est le prix du livre ?|¿Cuál es el precio del libro?|compras
pièce|sustantivo femenino|/pjɛs/|PIES|moneda, pieza|Dinero de metal; también parte de una casa.|J’ai une pièce de deux euros.|Tengo una moneda de dos euros.|compras
cher|adjetivo|/ʃɛʁ/|SHER|caro, querido|De precio alto o muy apreciado; en femenino es chère.|Ce jouet est trop cher.|Este juguete es demasiado caro.|compras
vendeur|sustantivo masculino|/vɑ̃.dœʁ/|vã-DÖR|vendedor|Persona que atiende y vende.|Le vendeur est aimable.|El vendedor es amable.|compras
combien ça coûte ?|expresión|/kɔ̃.bjɛ̃ sa kut/|cõ-biẽ sa CUT|¿cuánto cuesta?|Pregunta por el precio.|Ce cahier, combien ça coûte ?|Este cuaderno, ¿cuánto cuesta?|compras
cinéma|sustantivo masculino|/si.ne.ma/|si-ne-MA|cine|Lugar donde se ven películas.|On va au cinéma dimanche.|Vamos al cine el domingo.|ciudad
supermarché|sustantivo masculino|/sy.pɛʁ.maʁ.ʃe/|sü-per-mar-SHE|supermercado|Tienda grande de muchos productos.|Papa va au supermarché.|Papá va al supermercado.|ciudad
poste|sustantivo femenino|/pɔst/|POST|oficina de correos|Lugar desde donde se envían cartas.|La poste ferme à midi.|El correo cierra a mediodía.|ciudad
banque|sustantivo femenino|/bɑ̃k/|BÃK|banco (de dinero)|Lugar que guarda dinero.|La banque est en face du parc.|El banco está frente al parque.|ciudad
mairie|sustantivo femenino|/mɛ.ʁi/|me-RI|municipalidad|Oficina del alcalde.|La mairie a un drapeau.|La municipalidad tiene una bandera.|ciudad
église|sustantivo femenino|/e.ɡliz/|e-GLIZ|iglesia|Edificio para el culto cristiano.|L’église est très ancienne.|La iglesia es muy antigua.|ciudad
restaurant|sustantivo masculino|/ʁɛs.tɔ.ʁɑ̃/|res-to-RÃ|restaurante|Lugar donde se sirve comida.|Ce restaurant sert du poisson.|Este restaurante sirve pescado.|ciudad
café|sustantivo masculino|/ka.fe/|ca-FE|café, cafetería|Bebida oscura y local donde se toma.|Maman attend au café.|Mamá espera en la cafetería.|ciudad
librairie|sustantivo femenino|/li.bʁɛ.ʁi/|li-bre-RI|librería|Tienda donde se venden libros.|La librairie vend des cartes postales.|La librería vende postales.|ciudad
avenue|sustantivo femenino|/av.ny/|av-NÜ|avenida|Calle ancha.|L’avenue est pleine de voitures.|La avenida está llena de autos.|ciudad
arrêt|sustantivo masculino|/a.ʁɛ/|a-RE|paradero|Lugar donde se detiene el bus.|J’attends à l’arrêt de bus.|Espero en el paradero.|ciudad
trottoir|sustantivo masculino|/tʁɔ.twaʁ/|tro-TUAR|vereda|Borde de la calle para caminar.|Marche sur le trottoir.|Camina por la vereda.|ciudad
coin|sustantivo masculino|/kwɛ̃/|CUẼ|esquina, rincón|Punto donde se juntan dos calles o paredes.|La pharmacie est au coin de la rue.|La farmacia está en la esquina.|ciudad
carrefour|sustantivo masculino|/kaʁ.fuʁ/|car-FUR|cruce de calles|Lugar donde se cortan varias calles.|Au carrefour, tourne à gauche.|En el cruce, dobla a la izquierda.|camino
feu rouge|sustantivo masculino|/fø ʁuʒ/|fö RUZH|semáforo en rojo|Luz que ordena detenerse.|Au feu rouge, on attend.|Con luz roja esperamos.|camino
plan|sustantivo masculino|/plɑ̃/|PLÃ|plano|Dibujo de las calles de un lugar.|Regarde le plan du quartier.|Mira el plano del barrio.|camino
chemin|sustantivo masculino|/ʃə.mɛ̃/|she-MẼ|camino|Vía o recorrido para llegar.|Je connais le chemin.|Conozco el camino.|camino
en face de|preposición|/ɑ̃ fas də/|ã fas DE|frente a|Al otro lado, mirando hacia algo.|Le café est en face de la gare.|La cafetería está frente a la estación.|camino
jusqu’à|preposición|/ʒys.ka/|zhüs-CA|hasta|Indica el límite de un recorrido.|Continue jusqu’à la place.|Sigue hasta la plaza.|camino
après|preposición|/a.pʁɛ/|a-PRE|después de|Indica lo que viene luego.|Après le cinéma, on rentre.|Después del cine volvemos a casa.|camino
avant|preposición|/a.vɑ̃/|a-VÃ|antes de|Indica lo que ocurre primero.|Lave-toi les mains avant le repas.|Lávate las manos antes de comer.|tiempo
pendant|preposición|/pɑ̃.dɑ̃/|pã-DÃ|durante|Indica el tiempo en que ocurre algo.|Je lis pendant les vacances.|Leo durante las vacaciones.|tiempo
ensuite|adverbio|/ɑ̃.sɥit/|ã-SÜIT|luego|Indica lo que sigue.|Je mange, ensuite je joue.|Como y luego juego.|tiempo
d’abord|adverbio|/da.bɔʁ/|da-BOR|primero|Indica lo que se hace al comienzo.|D’abord, ouvre ton cahier.|Primero, abre tu cuaderno.|tiempo
toujours|adverbio|/tu.ʒuʁ/|tu-ZHUR|siempre|En todo momento.|Il arrive toujours à l’heure.|Él siempre llega a la hora.|tiempo
souvent|adverbio|/su.vɑ̃/|su-VÃ|a menudo|Muchas veces.|Je vais souvent à la bibliothèque.|Voy a menudo a la biblioteca.|tiempo
parfois|adverbio|/paʁ.fwa/|par-FUA|a veces|En algunas ocasiones.|Parfois, nous mangeons dehors.|A veces comemos afuera.|tiempo
jamais|adverbio|/ʒa.mɛ/|zha-ME|nunca|En ningún momento; va con ne.|Je ne bois jamais de café.|Nunca tomo café.|tiempo
bientôt|adverbio|/bjɛ̃.to/|biẽ-TO|pronto|Dentro de poco tiempo.|C’est bientôt l’été.|Pronto llega el verano.|tiempo
temps|sustantivo masculino|/tɑ̃/|TÃ|tiempo, clima|Estado del cielo; también la duración.|Quel temps fait-il à Santiago ?|¿Qué tiempo hace en Santiago?|clima
météo|sustantivo femenino|/me.te.o/|me-te-O|pronóstico del tiempo|Información sobre el clima.|La météo annonce de la pluie.|El pronóstico anuncia lluvia.|clima
soleil|sustantivo masculino|/sɔ.lɛj/|so-LEY|sol|Estrella que nos da luz y calor.|Il y a du soleil ce matin.|Hay sol esta mañana.|clima
pluie|sustantivo femenino|/plɥi/|PLÜI|lluvia|Agua que cae de las nubes.|J’aime le bruit de la pluie.|Me gusta el ruido de la lluvia.|clima
neige|sustantivo femenino|/nɛʒ/|NEZH|nieve|Agua helada que cae en copos.|Les enfants jouent dans la neige.|Los niños juegan en la nieve.|clima
vent|sustantivo masculino|/vɑ̃/|VÃ|viento|Aire en movimiento.|Le vent emporte mon chapeau.|El viento se lleva mi sombrero.|clima
nuage|sustantivo masculino|/nɥaʒ/|NÜAZH|nube|Masa de gotitas en el cielo.|Ce nuage ressemble à un chien.|Esa nube parece un perro.|clima
orage|sustantivo masculino|/ɔ.ʁaʒ/|o-RAZH|tormenta|Lluvia fuerte con truenos.|Un orage arrive.|Se acerca una tormenta.|clima
brouillard|sustantivo masculino|/bʁu.jaʁ/|bru-YAR|neblina|Nube baja que no deja ver bien.|Le matin, il y a du brouillard.|En la mañana hay neblina.|clima
arc-en-ciel|sustantivo masculino|/aʁ.k‿ɑ̃.sjɛl/|ar-cã-SIEL|arcoíris|Arco de colores que aparece con sol y lluvia.|Regarde l’arc-en-ciel !|¡Mira el arcoíris!|clima
ciel|sustantivo masculino|/sjɛl/|SIEL|cielo|Espacio que se ve sobre la Tierra.|Le ciel est gris.|El cielo está gris.|clima
il fait beau|expresión|/il fɛ bo/|il fe BO|hace buen tiempo|Describe un día agradable.|Il fait beau, allons au parc.|Hace buen tiempo, vamos al parque.|clima
il fait chaud|expresión|/il fɛ ʃo/|il fe SHO|hace calor|Describe una temperatura alta.|En janvier, il fait chaud ici.|En enero hace calor aquí.|clima
il fait froid|expresión|/il fɛ fʁwa/|il fe FRUA|hace frío|Describe una temperatura baja.|Mets un pull, il fait froid.|Ponte un chaleco, hace frío.|clima
il pleut|expresión|/il plø/|il PLÖ|llueve|Dice que cae agua del cielo.|Prends ton parapluie, il pleut.|Toma tu paraguas, llueve.|clima
il neige|expresión|/il nɛʒ/|il NEZH|nieva|Dice que cae nieve.|À la montagne, il neige.|En la montaña nieva.|clima
chaud|adjetivo|/ʃo/|SHO|caliente, cálido|De temperatura alta; en femenino es chaude.|Un chocolat chaud, merci.|Un chocolate caliente, gracias.|clima
froid|adjetivo|/fʁwa/|FRUA|frío|De temperatura baja; en femenino es froide.|L’eau du lac est froide.|El agua del lago está fría.|clima
parapluie|sustantivo masculino|/pa.ʁa.plɥi/|pa-ra-PLÜI|paraguas|Objeto que protege de la lluvia.|Mon parapluie est jaune.|Mi paraguas es amarillo.|ropa
manteau|sustantivo masculino|/mɑ̃.to/|mã-TO|abrigo|Prenda larga contra el frío.|Ferme ton manteau.|Abróchate el abrigo.|ropa
pull|sustantivo masculino|/pyl/|PÜL|chaleco, suéter|Prenda de lana que cubre el tronco.|Ce pull est doux.|Este chaleco es suave.|ropa
bonnet|sustantivo masculino|/bɔ.nɛ/|bo-NE|gorro|Prenda que abriga la cabeza.|Mon bonnet couvre mes oreilles.|Mi gorro me tapa las orejas.|ropa
chaussures|sustantivo femenino|/ʃo.syʁ/|sho-SÜR|zapatos|Calzado para los pies; en plural.|Mes chaussures sont sales.|Mis zapatos están sucios.|ropa
bottes|sustantivo femenino|/bɔt/|BOT|botas|Calzado alto; en plural.|Je mets mes bottes sous la pluie.|Me pongo las botas cuando llueve.|ropa
chapeau|sustantivo masculino|/ʃa.po/|sha-PO|sombrero|Prenda con ala para la cabeza.|Le chapeau protège du soleil.|El sombrero protege del sol.|ropa
maillot de bain|sustantivo masculino|/ma.jo də bɛ̃/|ma-yo de BẼ|traje de baño|Ropa para nadar.|N’oublie pas ton maillot de bain.|No olvides tu traje de baño.|ropa
il s’appelle|expresión|/il sa.pɛl/|il sa-PEL|él se llama|Sirve para decir el nombre de un niño u hombre.|Il s’appelle Mateo.|Él se llama Mateo.|presentación
elle s’appelle|expresión|/ɛl sa.pɛl/|el sa-PEL|ella se llama|Sirve para decir el nombre de una niña o mujer.|Elle s’appelle Sofia.|Ella se llama Sofia.|presentación
personne|sustantivo femenino|/pɛʁ.sɔn/|per-SON|persona|Ser humano.|Il y a une personne à la porte.|Hay una persona en la puerta.|presentación
gens|sustantivo masculino|/ʒɑ̃/|ZHÃ|gente|Conjunto de personas; en plural.|Les gens sont aimables ici.|La gente es amable aquí.|presentación
homme|sustantivo masculino|/ɔm/|OM|hombre|Persona adulta de sexo masculino.|Cet homme est mon professeur.|Este hombre es mi profesor.|familia
femme|sustantivo femenino|/fam/|FAM|mujer, esposa|Persona adulta de sexo femenino.|Cette femme est pilote.|Esta mujer es piloto.|familia
enfant|sustantivo masculino|/ɑ̃.fɑ̃/|ã-FÃ|niño, hijo|Persona de poca edad; para una niña se dice une enfant.|Cet enfant a sept ans.|Este niño tiene siete años.|familia
métier|sustantivo masculino|/me.tje/|me-TIE|oficio, profesión|Trabajo que alguien sabe hacer.|Quel est le métier de ton père ?|¿Cuál es el oficio de tu papá?|familia
cuisinier|sustantivo masculino|/kɥi.zi.nje/|cüi-zi-NIE|cocinero|Persona que prepara comidas como oficio.|Le cuisinier porte un grand chapeau.|El cocinero lleva un sombrero grande.|familia
infirmière|sustantivo femenino|/ɛ̃.fiʁ.mjɛʁ/|ẽ-fir-MIER|enfermera|Mujer que cuida a los enfermos.|L’infirmière soigne mon genou.|La enfermera cura mi rodilla.|cuerpo
médicament|sustantivo masculino|/me.di.ka.mɑ̃/|me-di-ca-MÃ|remedio|Sustancia para curar o aliviar.|Maman me donne le médicament.|Mamá me da el remedio.|cuerpo
toux|sustantivo femenino|/tu/|TU|tos|Expulsión ruidosa de aire.|Il a une petite toux.|Él tiene un poco de tos.|cuerpo
langue maternelle|sustantivo femenino|/lɑ̃ɡ ma.tɛʁ.nɛl/|lãg ma-ter-NEL|lengua materna|Primer idioma que se aprende.|Ma langue maternelle est l’espagnol.|Mi lengua materna es el español.|países
capitale|sustantivo femenino|/ka.pi.tal/|ca-pi-TAL|capital|Ciudad principal de un país.|Paris est la capitale de la France.|París es la capital de Francia.|países
Europe|sustantivo femenino|/ø.ʁɔp/|ö-ROP|Europa|Continente donde está Francia.|Mon correspondant vit en Europe.|Mi amigo por carta vive en Europa.|países
Amérique|sustantivo femenino|/a.me.ʁik/|a-me-RIK|América|Continente donde está Chile.|Le Chili est en Amérique du Sud.|Chile está en América del Sur.|países
Afrique|sustantivo femenino|/a.fʁik/|a-FRIK|África|Continente donde está Senegal.|Le Sénégal est en Afrique.|Senegal está en África.|países
Suisse|sustantivo femenino|/sɥis/|SÜIS|Suiza|País de Europa con muchas montañas.|La Suisse a quatre langues nationales.|Suiza tiene cuatro idiomas nacionales.|países
pause|sustantivo femenino|/poz/|POZ|pausa|Descanso corto.|On fait une pause de cinq minutes.|Hacemos una pausa de cinco minutos.|escuela
exercice|sustantivo masculino|/ɛɡ.zɛʁ.sis/|eg-zer-SIS|ejercicio|Actividad para practicar.|Fais l’exercice numéro deux.|Haz el ejercicio número dos.|escuela
contrôle|sustantivo masculino|/kɔ̃.tʁol/|cõ-TROL|prueba|Evaluación escrita en la escuela.|Nous avons un contrôle de sciences.|Tenemos una prueba de ciencias.|escuela
projet|sustantivo masculino|/pʁɔ.ʒɛ/|pro-ZHE|proyecto|Trabajo que se planea y se realiza.|Notre projet parle des volcans.|Nuestro proyecto trata de los volcanes.|escuela
directrice|sustantivo femenino|/di.ʁɛk.tʁis/|di-rec-TRIS|directora|Mujer que dirige una escuela.|La directrice salue les élèves.|La directora saluda a los estudiantes.|escuela
anorak|sustantivo masculino|/a.nɔ.ʁak/|a-no-RAC|parka|Chaqueta abrigada con capucha.|Mon anorak est imperméable.|Mi parka es impermeable.|ropa
pantalon|sustantivo masculino|/pɑ̃.ta.lɔ̃/|pã-ta-LÕ|pantalón|Prenda que cubre las piernas.|Ce pantalon est trop long.|Este pantalón es demasiado largo.|ropa
robe|sustantivo femenino|/ʁɔb/|ROB|vestido|Prenda de una sola pieza con falda.|Elle porte une robe bleue.|Ella lleva un vestido azul.|ropa
jupe|sustantivo femenino|/ʒyp/|ZHÜP|falda|Prenda que cae desde la cintura.|La jupe est à carreaux.|La falda es a cuadros.|ropa
chemise|sustantivo femenino|/ʃə.miz/|she-MIZ|camisa|Prenda con botones y cuello.|Papa met une chemise blanche.|Papá se pone una camisa blanca.|ropa
chaussettes|sustantivo femenino|/ʃo.sɛt/|sho-SET|calcetines|Prendas para los pies; en plural.|Mes chaussettes sont rayées.|Mis calcetines son rayados.|ropa
écharpe|sustantivo femenino|/e.ʃaʁp/|e-SHARP|bufanda|Tira de tela que abriga el cuello.|Mamie tricote une écharpe.|La abuelita teje una bufanda.|ropa
gants|sustantivo masculino|/ɡɑ̃/|GÃ|guantes|Prendas para las manos; en plural.|Mets tes gants, il gèle.|Ponte los guantes, está helando.|ropa
casquette|sustantivo femenino|/kas.kɛt/|cas-KET|jockey, gorra|Gorro con visera.|Ma casquette me protège du soleil.|Mi jockey me protege del sol.|ropa
degré|sustantivo masculino|/də.ɡʁe/|de-GRE|grado|Unidad para medir la temperatura.|Il fait trente degrés.|Hay treinta grados.|clima
saison|sustantivo femenino|/sɛ.zɔ̃/|se-ZÕ|estación del año|Cada una de las cuatro partes del año.|Quelle est ta saison préférée ?|¿Cuál es tu estación favorita?|clima
glaçon|sustantivo masculino|/ɡla.sɔ̃/|gla-SÕ|cubo de hielo|Trozo pequeño de hielo.|Un glaçon dans mon jus, merci.|Un cubo de hielo en mi jugo, gracias.|comida
il y a du vent|expresión|/il.ja dy vɑ̃/|il-ya dü VÃ|hay viento|Dice que sopla aire con fuerza.|Il y a du vent au bord de la mer.|Hay viento a la orilla del mar.|clima
quel temps fait-il ?|expresión|/kɛl tɑ̃ fɛ.t‿il/|kel tã fe-TIL|¿qué tiempo hace?|Pregunta por el clima.|Allô, mamie, quel temps fait-il ?|Aló, abuelita, ¿qué tiempo hace?|clima
quelle bonne idée !|expresión|/kɛl bɔ.n‿i.de/|kel bo-ni-DE|¡qué buena idea!|Muestra que gusta una propuesta.|Un pique-nique ? Quelle bonne idée !|¿Un picnic? ¡Qué buena idea!|invitaciones
tu veux venir ?|expresión|/ty vø v(ə).niʁ/|tü vö ve-NIR|¿quieres venir?|Invitación informal.|C’est ma fête, tu veux venir ?|Es mi fiesta, ¿quieres venir?|invitaciones
pique-nique|sustantivo masculino|/pik.nik/|pik-NIK|picnic|Comida al aire libre.|Dimanche, on fait un pique-nique.|El domingo hacemos un picnic.|tiempo libre
promenade|sustantivo femenino|/pʁɔm.nad/|prom-NAD|paseo|Salida a caminar por gusto.|La promenade au port est jolie.|El paseo por el puerto es bonito.|tiempo libre
randonnée|sustantivo femenino|/ʁɑ̃.dɔ.ne/|rã-do-NE|excursión a pie|Caminata larga por la naturaleza.|La randonnée dure deux heures.|La excursión dura dos horas.|vacaciones
colonie de vacances|sustantivo femenino|/kɔ.lɔ.ni də va.kɑ̃s/|co-lo-ni de va-CÃS|colonia de vacaciones|Estadía de niños con monitores.|Mon cousin part en colonie de vacances.|Mi primo se va a una colonia de vacaciones.|vacaciones
coquillage|sustantivo masculino|/kɔ.ki.jaʒ/|co-ki-YAZH|concha|Cubierta dura de un animal marino.|Je ramasse un coquillage.|Recojo una concha.|vacaciones
vague|sustantivo femenino|/vaɡ/|VAG|ola|Movimiento del agua del mar.|Une grosse vague arrive.|Viene una ola grande.|vacaciones
appareil photo|sustantivo masculino|/a.pa.ʁɛj fɔ.to/|a-pa-rey fo-TO|cámara fotográfica|Aparato para sacar fotos.|Je prends mon appareil photo.|Llevo mi cámara.|vacaciones
gourde|sustantivo femenino|/ɡuʁd/|GURD|cantimplora|Botella para llevar agua.|Remplis ta gourde.|Llena tu cantimplora.|vacaciones
crème solaire|sustantivo femenino|/kʁɛm sɔ.lɛʁ/|crem so-LER|bloqueador solar|Crema que protege la piel del sol.|Mets de la crème solaire.|Ponte bloqueador.|vacaciones
port|sustantivo masculino|/pɔʁ/|POR|puerto|Lugar donde llegan los barcos.|Le port de Valparaíso est animé.|El puerto de Valparaíso es animado.|ciudad
aéroport|sustantivo masculino|/a.e.ʁɔ.pɔʁ/|a-e-ro-POR|aeropuerto|Lugar de donde salen los aviones.|Nous attendons à l’aéroport.|Esperamos en el aeropuerto.|ciudad
bâtiment|sustantivo masculino|/bɑ.ti.mɑ̃/|ba-ti-MÃ|edificio|Construcción grande.|Ce bâtiment est très haut.|Este edificio es muy alto.|ciudad
fontaine|sustantivo femenino|/fɔ̃.tɛn/|fõ-TEN|pileta, fuente|Construcción de donde sale agua.|Les pigeons boivent à la fontaine.|Las palomas beben en la pileta.|ciudad
statue|sustantivo femenino|/sta.ty/|sta-TÜ|estatua|Figura esculpida de una persona o animal.|La statue est au milieu de la place.|La estatua está en medio de la plaza.|ciudad
affiche|sustantivo femenino|/a.fiʃ/|a-FISH|afiche, cartel|Papel grande que anuncia algo.|L’affiche annonce un concert.|El afiche anuncia un concierto.|ciudad
horaire|sustantivo masculino|/ɔ.ʁɛʁ/|o-RER|horario de atención o salidas|Horas en que algo abre o parte.|Regarde l’horaire des bus.|Mira el horario de los buses.|hora
quart d’heure|sustantivo masculino|/kaʁ dœʁ/|car DÖR|cuarto de hora|Período de quince minutos.|Attends un quart d’heure.|Espera un cuarto de hora.|hora
demi-heure|sustantivo femenino|/də.mi.œʁ/|de-mi-ÖR|media hora|Período de treinta minutos.|La pause dure une demi-heure.|La pausa dura media hora.|hora
porte-monnaie|sustantivo masculino|/pɔʁt.mɔ.nɛ/|port-mo-NE|monedero|Bolsita para las monedas.|Mon porte-monnaie est vide.|Mi monedero está vacío.|compras
caisse|sustantivo femenino|/kɛs/|KES|caja (de pago)|Lugar donde se paga en una tienda.|Il faut payer à la caisse.|Hay que pagar en la caja.|compras
liste|sustantivo femenino|/list/|LIST|lista|Cosas escritas una tras otra.|J’écris la liste des courses.|Escribo la lista de compras.|compras
roman|sustantivo masculino|/ʁɔ.mɑ̃/|ro-MÃ|novela|Libro que cuenta una historia larga.|Ma sœur lit un roman.|Mi hermana lee una novela.|tiempo libre
dessin animé|sustantivo masculino|/de.sɛ̃ a.ni.me/|de-sẽ a-ni-ME|dibujo animado|Película hecha con dibujos que se mueven.|Mon petit frère regarde un dessin animé.|Mi hermanito mira un dibujo animado.|tiempo libre
course|sustantivo femenino|/kuʁs/|CURS|carrera|Competencia de velocidad.|Qui gagne la course ?|¿Quién gana la carrera?|deporte
raquette|sustantivo femenino|/ʁa.kɛt/|ra-KET|raqueta|Pala para golpear la pelota.|Ma raquette est neuve.|Mi raqueta es nueva.|deporte
"""

VERBOS = """
présenter|/pʁe.zɑ̃.te/|il a présenté|presentó|presentar|presenta|Dar a conocer a una persona o cosa.|Je présente mon ami à maman.|Le presento mi amigo a mamá.
détester|/de.tɛs.te/|il a détesté|detestó|detestar|detesta|Sentir un rechazo muy fuerte.|Mon chat déteste l’eau.|Mi gato detesta el agua.
préférer|/pʁe.fe.ʁe/|il a préféré|prefirió|preferir|prefiere|Elegir una cosa antes que otra.|Il préfère les fruits.|Él prefiere la fruta.
vouloir|/vu.lwaʁ/|il a voulu|quiso|querer|quiere|Desear algo.|Tu veux venir avec nous ?|¿Quieres venir con nosotros?
pouvoir|/pu.vwaʁ/|il a pu|pudo|poder|puede|Tener la posibilidad de hacer algo.|Je peux t’aider.|Puedo ayudarte.
devoir|/də.vwaʁ/|il a dû|debió|deber|debe|Tener una obligación.|Tu dois arriver à trois heures.|Debes llegar a las tres.
acheter|/aʃ.te/|il a acheté|compró|comprar|compra|Obtener algo pagando.|Nous achetons du pain.|Compramos pan.
vendre|/vɑ̃dʁ/|il a vendu|vendió|vender|vende|Entregar algo a cambio de dinero.|Elle vend des fleurs au marché.|Ella vende flores en la feria.
payer|/pe.je/|il a payé|pagó|pagar|paga|Dar dinero por algo.|Papa paie à la caisse.|Papá paga en la caja.
coûter|/ku.te/|il a coûté|costó|costar|cuesta|Tener un precio.|Ce livre coûte trois euros.|Este libro cuesta tres euros.
goûter|/ɡu.te/|il a goûté|probó|probar (un sabor)|prueba|Comer un poco para conocer el sabor.|Goûte cette soupe.|Prueba esta sopa.
couper|/ku.pe/|il a coupé|cortó|cortar|corta|Dividir con un cuchillo o tijeras.|Maman coupe le melon.|Mamá corta el melón.
apprendre|/a.pʁɑ̃dʁ/|il a appris|aprendió|aprender|aprende|Llegar a saber algo nuevo.|J’apprends le français.|Aprendo francés.
comprendre|/kɔ̃.pʁɑ̃dʁ/|il a compris|entendió|entender|entiende|Captar el significado.|Tu comprends la consigne ?|¿Entiendes la instrucción?
étudier|/e.ty.dje/|il a étudié|estudió|estudiar|estudia|Dedicarse a aprender.|Elle étudie la géographie.|Ella estudia geografía.
travailler|/tʁa.va.je/|il a travaillé|trabajó|trabajar|trabaja|Hacer una labor.|Nous travaillons en groupe.|Trabajamos en grupo.
expliquer|/ɛks.pli.ke/|il a expliqué|explicó|explicar|explica|Hacer entender algo.|Le professeur explique la règle.|El profesor explica la regla.
oublier|/u.bli.je/|il a oublié|olvidó|olvidar|olvida|No recordar algo.|J’oublie souvent mon cahier.|A menudo olvido mi cuaderno.
partir|/paʁ.tiʁ/|il est parti|partió, se fue|partir, irse|se va|Dejar un lugar.|Je pars en juillet.|Me voy en julio.
voyager|/vwa.ja.ʒe/|il a voyagé|viajó|viajar|viaja|Ir a lugares lejanos.|Mes parents voyagent en train.|Mis padres viajan en tren.
visiter|/vi.zi.te/|il a visité|visitó|visitar (un lugar)|visita|Ir a conocer un lugar.|Nous visitons le musée.|Visitamos el museo.
camper|/kɑ̃.pe/|il a campé|acampó|acampar|acampa|Alojar en carpa al aire libre.|On campe près de la rivière.|Acampamos cerca del río.
rester|/ʁɛs.te/|il est resté|se quedó|quedarse|se queda|No irse de un lugar.|Je reste à la maison.|Me quedo en casa.
rentrer|/ʁɑ̃.tʁe/|il est rentré|volvió|volver a casa|vuelve|Regresar al hogar.|Il rentre à six heures.|Él vuelve a las seis.
envoyer|/ɑ̃.vwa.je/|il a envoyé|envió|enviar|envía|Hacer llegar algo a alguien.|J’envoie une photo à mamie.|Le envío una foto a la abuelita.
recevoir|/ʁə.sə.vwaʁ/|il a reçu|recibió|recibir|recibe|Tomar lo que otro manda o da.|Il reçoit une lettre.|Él recibe una carta.
porter|/pɔʁ.te/|il a porté|llevó|llevar (puesto)|lleva|Tener puesta una prenda o cargar algo.|Elle porte des lunettes.|Ella usa anteojos.
apporter|/a.pɔʁ.te/|il a apporté|trajo|traer, llevar algo|trae|Llevar una cosa a un lugar.|J’apporte un gâteau à la fête.|Llevo una torta a la fiesta.
inviter|/ɛ̃.vi.te/|il a invité|invitó|invitar|invita|Pedir a alguien que participe.|J’invite toute la classe.|Invito a todo el curso.
accepter|/ak.sɛp.te/|il a accepté|aceptó|aceptar|acepta|Decir que sí a una propuesta.|Hugo accepte avec plaisir.|Hugo acepta con gusto.
refuser|/ʁə.fy.ze/|il a refusé|rechazó|rechazar|rechaza|Decir que no a una propuesta.|Léa refuse poliment.|Léa dice que no con cortesía.
souhaiter|/swe.te/|il a souhaité|deseó|desear (a alguien)|desea|Expresar un buen deseo.|Je te souhaite une belle journée.|Te deseo un lindo día.
offrir|/ɔ.fʁiʁ/|il a offert|regaló|regalar, ofrecer|regala|Dar algo como obsequio.|Nous offrons un livre à Karim.|Le regalamos un libro a Karim.
souffler|/su.fle/|il a soufflé|sopló|soplar|sopla|Echar aire con la boca.|Elle souffle sur la soupe.|Ella sopla la sopa.
décorer|/de.kɔ.ʁe/|il a décoré|adornó|adornar|adorna|Poner cosas bonitas en un lugar.|On décore la salle.|Adornamos la sala.
gagner|/ɡa.ɲe/|il a gagné|ganó|ganar|gana|Salir vencedor.|Notre équipe gagne le match.|Nuestro equipo gana el partido.
perdre|/pɛʁdʁ/|il a perdu|perdió|perder|pierde|Dejar de tener algo o ser vencido.|Je perds souvent mes gants.|A menudo pierdo mis guantes.
lancer|/lɑ̃.se/|il a lancé|lanzó|lanzar|lanza|Arrojar con fuerza.|Il lance la boule.|Él lanza la bola.
attraper|/a.tʁa.pe/|il a attrapé|atrapó|atrapar|atrapa|Agarrar algo en movimiento.|Le chien attrape la balle.|El perro atrapa la pelota.
grimper|/ɡʁɛ̃.pe/|il a grimpé|trepó|trepar|trepa|Subir usando manos y pies.|Elle grimpe sur le rocher.|Ella trepa a la roca.
pêcher|/pe.ʃe/|il a pêché|pescó|pescar|pesca|Sacar peces del agua.|Papi pêche dans le lac.|El abuelito pesca en el lago.
se reposer|/sə ʁə.po.ze/|il s’est reposé|descansó|descansar|descansa|Dejar de hacer esfuerzo.|Je me repose après le sport.|Descanso después del deporte.
s’amuser|/sa.my.ze/|il s’est amusé|se divirtió|divertirse|se divierte|Pasarlo bien.|Les enfants s’amusent à la plage.|Los niños se divierten en la playa.
se coucher|/sə ku.ʃe/|il s’est couché|se acostó|acostarse|se acuesta|Irse a la cama.|Je me couche à neuf heures.|Me acuesto a las nueve.
s’habiller|/sa.bi.je/|il s’est habillé|se vistió|vestirse|se viste|Ponerse la ropa.|Il s’habille vite.|Él se viste rápido.
se sentir|/sə sɑ̃.tiʁ/|il s’est senti|se sintió|sentirse|se siente|Notar cómo está uno.|Je me sens bien aujourd’hui.|Hoy me siento bien.
pleurer|/plœ.ʁe/|il a pleuré|lloró|llorar|llora|Soltar lágrimas.|Le bébé pleure.|La guagua llora.
rire|/ʁiʁ/|il a ri|rio|reír|ríe|Mostrar alegría con sonidos.|Nous rions beaucoup.|Nos reímos mucho.
continuer|/kɔ̃.ti.nɥe/|il a continué|siguió|seguir, continuar|sigue|No detenerse.|Continuez jusqu’au pont.|Siga hasta el puente.
monter|/mɔ̃.te/|il est monté|subió|subir|sube|Ir hacia arriba o entrar en un vehículo.|Elle monte dans le train.|Ella sube al tren.
descendre|/de.sɑ̃dʁ/|il est descendu|bajó|bajar|baja|Ir hacia abajo o salir de un vehículo.|Nous descendons au prochain arrêt.|Bajamos en el próximo paradero.
attendre|/a.tɑ̃dʁ/|il a attendu|esperó|esperar|espera|Permanecer hasta que algo ocurra.|J’attends le bus.|Espero el bus.
entrer|/ɑ̃.tʁe/|il est entré|entró|entrar|entra|Pasar adentro.|Le chat entre par la fenêtre.|El gato entra por la ventana.
sortir|/sɔʁ.tiʁ/|il est sorti|salió|salir|sale|Pasar afuera.|On sort dans le jardin.|Salimos al jardín.
voir|/vwaʁ/|il a vu|vio|ver|ve|Percibir con los ojos.|Je vois la mer.|Veo el mar.
savoir|/sa.vwaʁ/|il a su|supo|saber|sabe|Tener un conocimiento o habilidad.|Je sais nager.|Sé nadar.
dire|/diʁ/|il a dit|dijo|decir|dice|Expresar con palabras.|Il dit bonjour.|Él dice buenos días.
mettre|/mɛtʁ/|il a mis|puso|poner|pone|Colocar o ponerse algo.|Mets ton bonnet.|Ponte el gorro.
pleuvoir|/plœ.vwaʁ/|il a plu|llovió|llover|llueve|Caer agua de las nubes.|Il va pleuvoir demain.|Mañana va a llover.
neiger|/ne.ʒe/|il a neigé|nevó|nevar|nieva|Caer nieve.|Il va neiger à la montagne.|Va a nevar en la montaña.
"""

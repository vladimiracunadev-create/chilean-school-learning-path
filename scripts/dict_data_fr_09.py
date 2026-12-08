"""Diccionario de francés de 1.º medio (francés ↔ español) para hablantes de español.

Formato de PALABRAS (una por línea, separado por «|»):
    français|clase|AFI|pronunciación figurada|español|significado en español|ejemplo en francés|ejemplo en español|tema
Formato de VERBOS:
    infinitivo|AFI|passé composé (il)|pasado en español (él)|infinitivo en español|presente él/ella en español|significado|ejemplo en francés|ejemplo en español
La pronunciación figurada marca la sílaba fuerte en MAYÚSCULAS y es solo una aproximación para quien habla español.
Textos propios del proyecto: no copian ningún diccionario publicado.
"""

NIVEL = "1-medio"
IDIOMA = "fr"

PALABRAS = """
téléviseur|sustantivo masculino|/te.le.vi.zœʁ/|te-le-vi-ZÖR|televisor|Aparato para ver televisión.|Le téléviseur du salon est éteint.|El televisor del salón está apagado.|televisión e información
feuilleton|sustantivo masculino|/fœj.tɔ̃/|föy-TÕ|teleserie, folletín|Historia contada en muchos capítulos.|Ma grand-mère suit ce feuilleton.|Mi abuela sigue esa teleserie.|televisión e información
téléfilm|sustantivo masculino|/te.le.film/|te-le-FILM|telefilme|Película hecha para la televisión.|Ce téléfilm raconte une histoire vraie.|Este telefilme cuenta una historia real.|televisión e información
documentaire|sustantivo masculino|/dɔ.ky.mɑ̃.tɛʁ/|do-kü-mã-TER|documental|Programa que muestra hechos reales.|Nous regardons un documentaire sur les océans.|Vemos un documental sobre los océanos.|televisión e información
animateur|sustantivo masculino|/a.ni.ma.tœʁ/|a-ni-ma-TÖR|animador, conductor|Persona que conduce un programa.|L’animateur présente les candidats.|El animador presenta a los participantes.|televisión e información
chaîne d’information|sustantivo femenino|/ʃɛn dɛ̃.fɔʁ.ma.sjɔ̃/|shen dẽ-for-ma-SIÕ|canal de noticias|Canal que da noticias todo el día.|Cette chaîne d’information parle en continu.|Este canal de noticias transmite sin parar.|televisión e información
audience|sustantivo femenino|/o.djɑ̃s/|o-DIÃS|audiencia|Cantidad de personas que siguen un programa.|L’audience de l’émission augmente.|La audiencia del programa sube.|televisión e información
envoyé spécial|sustantivo masculino|/ɑ̃.vwa.je spe.sjal/|ã-vua-ye spe-SIAL|enviado especial|Periodista que informa desde el lugar.|Notre envoyé spécial est sur place.|Nuestro enviado especial está en el lugar.|televisión e información
rumeur|sustantivo femenino|/ʁy.mœʁ/|rü-MÖR|rumor|Noticia que circula sin confirmar.|Ce n’est qu’une rumeur.|Es solo un rumor.|televisión e información
censure|sustantivo femenino|/sɑ̃.syʁ/|sã-SÜR|censura|Prohibición de difundir algo.|La censure limite la liberté de la presse.|La censura limita la libertad de prensa.|televisión e información
presse|sustantivo femenino|/pʁɛs/|PRES|prensa|Conjunto de diarios y medios.|La presse parle de ce sujet.|La prensa habla de ese tema.|televisión e información
gros titre|sustantivo masculino|/ɡʁo titʁ/|gro TITR|titular destacado|Frase grande que anuncia la noticia principal.|Le gros titre attire l’attention.|El titular llama la atención.|televisión e información
fait divers|sustantivo masculino|/fɛ di.vɛʁ/|fe di-VER|suceso policial o curioso|Noticia sobre un hecho de la vida diaria.|J’ai lu un fait divers étrange.|Leí un suceso extraño.|televisión e información
télé-réalité|sustantivo femenino|/te.le ʁe.a.li.te/|te-le re-a-li-TE|programa de telerrealidad|Programa que muestra la vida de participantes.|La télé-réalité ne m’attire pas.|La telerrealidad no me atrae.|televisión e información
informatif|adjetivo|/ɛ̃.fɔʁ.ma.tif/|ẽ-for-ma-TIF|informativo|Que entrega datos; en femenino es informative.|Ce dépliant est très informatif.|Este folleto es muy informativo.|televisión e información
en direct de|expresión|/ɑ̃ di.ʁɛkt də/|ã di-REKT de|en directo desde|Presenta un lugar desde donde se transmite.|Nous sommes en direct de Santiago.|Estamos en directo desde Santiago.|televisión e información
pauvre|adjetivo|/povʁ/|POVR|pobre|Que tiene muy poco dinero.|Cette famille est pauvre mais unie.|Esta familia es pobre pero unida.|pobreza y riqueza
riche|adjetivo|/ʁiʃ/|RISH|rico|Que tiene muchos bienes.|C’est un pays riche en minéraux.|Es un país rico en minerales.|pobreza y riqueza
misère|sustantivo femenino|/mi.zɛʁ/|mi-ZER|miseria|Pobreza extrema.|Il veut sortir de la misère.|Quiere salir de la miseria.|pobreza y riqueza
fortune|sustantivo femenino|/fɔʁ.tyn/|for-TÜN|fortuna|Gran cantidad de dinero o bienes.|Il a donné une partie de sa fortune.|Donó parte de su fortuna.|pobreza y riqueza
sans-abri|sustantivo masculino|/sɑ̃.z‿a.bʁi/|sã-za-BRI|persona sin hogar|Persona que no tiene casa.|L’association aide un sans-abri.|La asociación ayuda a una persona sin hogar.|pobreza y riqueza
mendiant|sustantivo masculino|/mɑ̃.djɑ̃/|mã-DIÃ|mendigo|Persona que pide limosna.|Un mendiant attend près de l’église.|Un mendigo espera cerca de la iglesia.|pobreza y riqueza
malnutrition|sustantivo femenino|/mal.ny.tʁi.sjɔ̃/|mal-nü-tri-SIÕ|malnutrición|Mala alimentación que daña la salud.|La malnutrition touche surtout les enfants.|La malnutrición afecta sobre todo a los niños.|pobreza y riqueza
don|sustantivo masculino|/dɔ̃/|DÕ|donación|Algo que se entrega sin cobrar.|Nous faisons un don de vêtements.|Hacemos una donación de ropa.|pobreza y riqueza
collecte|sustantivo femenino|/kɔ.lɛkt/|co-LEKT|colecta|Reunión de dinero o cosas para ayudar.|La collecte commence lundi.|La colecta empieza el lunes.|pobreza y riqueza
dette|sustantivo femenino|/dɛt/|DET|deuda|Dinero que se debe.|La famille rembourse sa dette.|La familia paga su deuda.|pobreza y riqueza
revenu|sustantivo masculino|/ʁəv.ny/|rev-NÜ|ingreso|Dinero que se recibe regularmente.|Ce revenu ne suffit pas.|Ese ingreso no alcanza.|pobreza y riqueza
luxe|sustantivo masculino|/lyks/|LÜKS|lujo|Cosas caras que no son necesarias.|Pour lui, voyager est un luxe.|Para él, viajar es un lujo.|pobreza y riqueza
aisé|adjetivo|/ɛ.ze/|e-ZE|acomodado|Que vive sin problemas de dinero.|Il vient d’un milieu aisé.|Viene de un ambiente acomodado.|pobreza y riqueza
démuni|adjetivo|/de.my.ni/|de-mü-NI|desposeído, necesitado|Que carece de lo necesario.|Le centre accueille les gens démunis.|El centro acoge a la gente necesitada.|pobreza y riqueza
développement|sustantivo masculino|/dev.lɔp.mɑ̃/|dev-lop-MÃ|desarrollo|Avance de un país o de una persona.|L’école favorise le développement.|La escuela favorece el desarrollo.|desarrollo
croissance|sustantivo femenino|/kʁwa.sɑ̃s/|crua-SÃS|crecimiento|Aumento de tamaño o de producción.|La croissance de la ville est rapide.|El crecimiento de la ciudad es rápido.|desarrollo
économie|sustantivo femenino|/e.kɔ.nɔ.mi/|e-co-no-MI|economía|Producción y uso de bienes de un país.|L’économie de la région change.|La economía de la región cambia.|desarrollo
industrie|sustantivo femenino|/ɛ̃.dys.tʁi/|ẽ-düs-TRI|industria|Actividad que fabrica productos.|L’industrie minière est importante au Chili.|La industria minera es importante en Chile.|desarrollo
agriculture|sustantivo femenino|/a.ɡʁi.kyl.tyʁ/|a-gri-cül-TÜR|agricultura|Cultivo de la tierra.|L’agriculture a besoin d’eau.|La agricultura necesita agua.|desarrollo
technologie|sustantivo femenino|/tɛk.nɔ.lɔ.ʒi/|tek-no-lo-ZHI|tecnología|Conocimientos aplicados para crear herramientas.|La technologie facilite la communication.|La tecnología facilita la comunicación.|desarrollo
recherche|sustantivo femenino|/ʁə.ʃɛʁʃ/|re-SHERSH|investigación, búsqueda|Estudio para descubrir algo.|La recherche médicale avance.|La investigación médica avanza.|desarrollo
alphabétisation|sustantivo femenino|/al.fa.be.ti.za.sjɔ̃/|al-fa-be-ti-za-SIÕ|alfabetización|Enseñanza de la lectura y la escritura.|L’alphabétisation change des vies.|La alfabetización cambia vidas.|desarrollo
niveau de vie|sustantivo masculino|/ni.vo də vi/|ni-vo de VI|nivel de vida|Calidad material en que se vive.|Le niveau de vie s’améliore.|El nivel de vida mejora.|desarrollo
mondial|adjetivo|/mɔ̃.djal/|mõ-DIAL|mundial|De todo el mundo.|C’est un problème mondial.|Es un problema mundial.|desarrollo
cheval|sustantivo masculino|/ʃə.val/|she-VAL|caballo|Animal grande que se puede montar.|Le cheval galope dans le pré.|El caballo galopa en el prado.|animales
vache|sustantivo femenino|/vaʃ/|VASH|vaca|Animal de granja que da leche.|La vache mange de l’herbe.|La vaca come pasto.|animales
mouton|sustantivo masculino|/mu.tɔ̃/|mu-TÕ|oveja, cordero|Animal que da lana.|Le mouton a une laine épaisse.|La oveja tiene una lana gruesa.|animales
cochon|sustantivo masculino|/kɔ.ʃɔ̃/|co-SHÕ|cerdo|Animal de granja de hocico redondo.|Le cochon se roule dans la boue.|El cerdo se revuelca en el barro.|animales
poule|sustantivo femenino|/pul/|PUL|gallina|Ave de granja que pone huevos.|La poule a pondu un œuf.|La gallina puso un huevo.|animales
lion|sustantivo masculino|/ljɔ̃/|LIÕ|león|Gran felino de África.|Le lion dort à l’ombre.|El león duerme a la sombra.|animales
ours|sustantivo masculino|/uʁs/|URS|oso|Animal grande y de pelaje espeso.|L’ours cherche du miel.|El oso busca miel.|animales
loup|sustantivo masculino|/lu/|LU|lobo|Animal salvaje parecido al perro.|Le loup vit en meute.|El lobo vive en manada.|animales
renard|sustantivo masculino|/ʁə.naʁ/|re-NAR|zorro|Animal salvaje de cola tupida.|Le renard traverse le sentier.|El zorro cruza el sendero.|animales
singe|sustantivo masculino|/sɛ̃ʒ/|SẼZH|mono|Animal ágil que trepa.|Le singe grimpe à l’arbre.|El mono trepa al árbol.|animales
éléphant|sustantivo masculino|/e.le.fɑ̃/|e-le-FÃ|elefante|Animal enorme con trompa.|L’éléphant boit avec sa trompe.|El elefante bebe con la trompa.|animales
baleine|sustantivo femenino|/ba.lɛn/|ba-LEN|ballena|Mamífero marino gigante.|Une baleine passe près de la côte.|Una ballena pasa cerca de la costa.|animales
dauphin|sustantivo masculino|/do.fɛ̃/|do-FẼ|delfín|Mamífero marino muy inteligente.|Le dauphin saute hors de l’eau.|El delfín salta fuera del agua.|animales
requin|sustantivo masculino|/ʁə.kɛ̃/|re-KẼ|tiburón|Pez grande de dientes afilados.|Le requin nage en profondeur.|El tiburón nada en las profundidades.|animales
serpent|sustantivo masculino|/sɛʁ.pɑ̃/|ser-PÃ|serpiente|Reptil sin patas.|Le serpent se cache sous une pierre.|La serpiente se esconde bajo una piedra.|animales
araignée|sustantivo femenino|/a.ʁɛ.ɲe/|a-re-ÑE|araña|Animal de ocho patas que teje telas.|Une araignée tisse sa toile.|Una araña teje su tela.|animales
abeille|sustantivo femenino|/a.bɛj/|a-BEY|abeja|Insecto que produce miel.|L’abeille visite les fleurs.|La abeja visita las flores.|animales
aigle|sustantivo masculino|/ɛɡl/|EGL|águila|Ave rapaz de gran tamaño.|L’aigle plane au-dessus de la vallée.|El águila planea sobre el valle.|animales
manchot|sustantivo masculino|/mɑ̃.ʃo/|mã-SHO|pingüino|Ave marina del hemisferio sur que no vuela.|Le manchot marche sur la plage.|El pingüino camina por la playa.|animales
grenouille|sustantivo femenino|/ɡʁə.nuj/|gre-NUY|rana|Anfibio que salta.|La grenouille chante la nuit.|La rana canta de noche.|animales
aile|sustantivo femenino|/ɛl/|EL|ala|Parte del cuerpo que sirve para volar.|L’oiseau a une aile blessée.|El pájaro tiene un ala herida.|animales
nid|sustantivo masculino|/ni/|NI|nido|Casa que construyen las aves.|Il y a un nid dans l’arbre.|Hay un nido en el árbol.|animales
ouragan|sustantivo masculino|/u.ʁa.ɡɑ̃/|u-ra-GÃ|huracán|Tormenta con vientos muy fuertes.|L’ouragan approche de l’île.|El huracán se acerca a la isla.|catástrofes
cyclone|sustantivo masculino|/si.klon/|si-CLON|ciclón|Gran tormenta que gira.|Le cyclone a touché la côte.|El ciclón afectó la costa.|catástrofes
éruption|sustantivo femenino|/e.ʁyp.sjɔ̃/|e-rüp-SIÕ|erupción|Salida de lava y ceniza de un volcán.|L’éruption a duré une semaine.|La erupción duró una semana.|catástrofes
avalanche|sustantivo femenino|/a.va.lɑ̃ʃ/|a-va-LÃSH|avalancha|Masa de nieve que cae por la montaña.|Une avalanche a coupé la route.|Una avalancha cortó el camino.|catástrofes
glissement de terrain|sustantivo masculino|/ɡlis.mɑ̃ də tɛ.ʁɛ̃/|glis-mã de te-RẼ|deslizamiento de tierra|Tierra que se desprende de una ladera.|La pluie provoque un glissement de terrain.|La lluvia provoca un deslizamiento de tierra.|catástrofes
famine|sustantivo femenino|/fa.min/|fa-MIN|hambruna|Falta grave y general de comida.|La sécheresse peut causer une famine.|La sequía puede causar una hambruna.|catástrofes
épidémie|sustantivo femenino|/e.pi.de.mi/|e-pi-de-MI|epidemia|Enfermedad que afecta a muchas personas a la vez.|L’épidémie recule enfin.|La epidemia por fin retrocede.|catástrofes
lave|sustantivo femenino|/lav/|LAV|lava|Roca fundida que sale de un volcán.|La lave descend lentement.|La lava baja lentamente.|catástrofes
cendre|sustantivo femenino|/sɑ̃dʁ/|SÃDR|ceniza|Polvo gris que queda tras el fuego.|La cendre recouvre les toits.|La ceniza cubre los techos.|catástrofes
ruines|sustantivo femenino plural|/ʁɥin/|RÜIN|ruinas|Restos de construcciones destruidas.|Le village est en ruines.|El pueblo está en ruinas.|catástrofes
sinistré|sustantivo masculino|/si.nis.tʁe/|si-nis-TRE|damnificado|Persona afectada por una catástrofe.|Chaque sinistré reçoit une couverture.|Cada damnificado recibe una frazada.|catástrofes
aide humanitaire|sustantivo femenino|/ɛd y.ma.ni.tɛʁ/|ed ü-ma-ni-TER|ayuda humanitaria|Socorro para personas en crisis.|L’aide humanitaire arrive par avion.|La ayuda humanitaria llega en avión.|catástrofes
dévastateur|adjetivo|/de.vas.ta.tœʁ/|de-vas-ta-TÖR|devastador|Que destruye mucho.|Le séisme a été dévastateur.|El sismo fue devastador.|catástrofes
fiançailles|sustantivo femenino plural|/fjɑ̃.saj/|fiã-SAY|compromiso matrimonial|Promesa formal de casarse.|Ils fêtent leurs fiançailles.|Celebran su compromiso.|eventos sociales
noces|sustantivo femenino plural|/nɔs/|NOS|bodas|Fiesta de matrimonio o aniversario.|Mes grands-parents fêtent leurs noces d’or.|Mis abuelos celebran sus bodas de oro.|eventos sociales
baptême|sustantivo masculino|/ba.tɛm/|ba-TEM|bautizo|Ceremonia de bautismo.|Le baptême aura lieu dimanche.|El bautizo será el domingo.|eventos sociales
enterrement|sustantivo masculino|/ɑ̃.tɛʁ.mɑ̃/|ã-ter-MÃ|entierro, funeral|Ceremonia para despedir a un difunto.|Tout le village était à l’enterrement.|Todo el pueblo estuvo en el funeral.|eventos sociales
réception|sustantivo femenino|/ʁe.sɛp.sjɔ̃/|re-sep-SIÕ|recepción|Reunión formal para recibir invitados.|La réception commence à vingt heures.|La recepción empieza a las veinte horas.|eventos sociales
banquet|sustantivo masculino|/bɑ̃.kɛ/|bã-KE|banquete|Comida abundante para celebrar.|Le banquet réunit cent convives.|El banquete reúne a cien comensales.|eventos sociales
toast|sustantivo masculino|/tost/|TOST|brindis|Palabras antes de beber en honor de alguien.|Mon père porte un toast.|Mi padre hace un brindis.|eventos sociales
condoléances|sustantivo femenino plural|/kɔ̃.dɔ.le.ɑ̃s/|cõ-do-le-ÃS|condolencias, pésame|Palabras de apoyo ante una muerte.|Je vous présente mes condoléances.|Les doy mi pésame.|eventos sociales
hôte|sustantivo masculino|/ot/|OT|anfitrión, huésped|Persona que recibe o es recibida en casa.|Notre hôte nous accueille avec joie.|Nuestro anfitrión nos recibe con alegría.|eventos sociales
tenue de soirée|sustantivo femenino|/tə.ny də swa.ʁe/|te-nü de sua-RE|traje de gala|Ropa elegante para una fiesta.|La tenue de soirée est demandée.|Se pide traje de gala.|eventos sociales
menteur|sustantivo masculino|/mɑ̃.tœʁ/|mã-TÖR|mentiroso|Persona que dice mentiras.|Personne ne croit un menteur.|Nadie le cree a un mentiroso.|verdad y mentira
honnêteté|sustantivo femenino|/ɔ.nɛt.te/|o-net-TE|honestidad|Cualidad de quien dice la verdad.|J’admire son honnêteté.|Admiro su honestidad.|verdad y mentira
franchise|sustantivo femenino|/fʁɑ̃.ʃiz/|frã-SHIZ|franqueza|Forma directa y sincera de hablar.|Elle répond avec franchise.|Ella responde con franqueza.|verdad y mentira
tromperie|sustantivo femenino|/tʁɔ̃.pʁi/|trõ-PRI|engaño|Acción para hacer creer algo falso.|Cette offre est une tromperie.|Esta oferta es un engaño.|verdad y mentira
trahison|sustantivo femenino|/tʁa.i.zɔ̃/|tra-i-ZÕ|traición|Falta grave a la lealtad.|Il parle d’une trahison.|Habla de una traición.|verdad y mentira
hypocrisie|sustantivo femenino|/i.pɔ.kʁi.zi/|i-po-cri-ZI|hipocresía|Fingir lo que no se siente.|Je déteste l’hypocrisie.|Detesto la hipocresía.|verdad y mentira
canular|sustantivo masculino|/ka.ny.laʁ/|ca-nü-LAR|broma engañosa, bulo|Falsa noticia hecha para engañar.|L’alerte était un canular.|La alerta era un engaño.|verdad y mentira
fausse nouvelle|sustantivo femenino|/fos nu.vɛl/|fos nu-VEL|noticia falsa|Información inventada.|Ne partage pas une fausse nouvelle.|No compartas una noticia falsa.|verdad y mentira
véridique|adjetivo|/ve.ʁi.dik/|ve-ri-DIK|verídico|Conforme a la verdad.|Son récit est véridique.|Su relato es verídico.|verdad y mentira
hypocrite|adjetivo|/i.pɔ.kʁit/|i-po-CRIT|hipócrita|Que finge sentimientos.|Son sourire semble hypocrite.|Su sonrisa parece hipócrita.|verdad y mentira
en réalité|expresión|/ɑ̃ ʁe.a.li.te/|ã re-a-li-TE|en realidad|Introduce lo que es cierto.|En réalité, il était absent.|En realidad, él no estaba.|verdad y mentira
réminiscence|sustantivo femenino|/ʁe.mi.ni.sɑ̃s/|re-mi-ni-SÃS|reminiscencia|Recuerdo vago que vuelve sin buscarlo.|Cette odeur réveille une réminiscence.|Ese olor despierta una reminiscencia.|recuerdo y olvido
trou de mémoire|sustantivo masculino|/tʁu də me.mwaʁ/|tru de me-MUAR|laguna mental|Olvido repentino.|J’ai eu un trou de mémoire.|Tuve una laguna mental.|recuerdo y olvido
mémorial|sustantivo masculino|/me.mɔ.ʁjal/|me-mo-RIAL|memorial|Monumento que recuerda hechos o personas.|Le mémorial rend hommage aux victimes.|El memorial rinde homenaje a las víctimas.|recuerdo y olvido
hommage|sustantivo masculino|/ɔ.maʒ/|o-MAZH|homenaje|Muestra de respeto y admiración.|La ville rend hommage à la poétesse.|La ciudad rinde homenaje a la poetisa.|recuerdo y olvido
commémoration|sustantivo femenino|/kɔ.me.mɔ.ʁa.sjɔ̃/|co-me-mo-ra-SIÕ|conmemoración|Acto para recordar un hecho.|La commémoration a lieu en septembre.|La conmemoración es en septiembre.|recuerdo y olvido
trace|sustantivo femenino|/tʁas/|TRAS|huella|Marca que queda de algo.|Le temps efface chaque trace.|El tiempo borra cada huella.|recuerdo y olvido
mémorable|adjetivo|/me.mɔ.ʁabl/|me-mo-RABL|memorable|Digno de recordarse.|Ce fut une soirée mémorable.|Fue una velada memorable.|recuerdo y olvido
inoubliable|adjetivo|/i.nu.bli.jabl/|i-nu-bli-YABL|inolvidable|Que no se puede olvidar.|Ce voyage reste inoubliable.|Ese viaje sigue siendo inolvidable.|recuerdo y olvido
jadis|adverbio|/ʒa.dis/|zha-DIS|antaño|En un tiempo muy lejano.|Jadis, ce quartier était un champ.|Antaño, este barrio era un campo.|recuerdo y olvido
à l’époque|expresión|/a le.pɔk/|a le-POK|en aquella época|Sitúa algo en el pasado.|À l’époque, il n’y avait pas d’internet.|En esa época no había internet.|recuerdo y olvido
téléphone fixe|sustantivo masculino|/te.le.fɔn fiks/|te-le-fon FIKS|teléfono fijo|Teléfono conectado en la casa.|Le téléphone fixe sonne rarement.|El teléfono fijo suena poco.|teléfono
répondeur|sustantivo masculino|/ʁe.pɔ̃.dœʁ/|re-põ-DÖR|contestadora|Aparato que graba mensajes.|Laisse un message sur le répondeur.|Deja un mensaje en la contestadora.|teléfono
combiné|sustantivo masculino|/kɔ̃.bi.ne/|cõ-bi-NE|auricular del teléfono|Parte que se acerca al oído y la boca.|Il repose le combiné.|Él cuelga el auricular.|teléfono
tonalité|sustantivo femenino|/tɔ.na.li.te/|to-na-li-TE|tono de marcado|Sonido que indica que la línea funciona.|Je n’entends pas la tonalité.|No oigo el tono.|teléfono
coup de fil|sustantivo masculino|/ku də fil/|cu de FIL|llamada, telefonazo|Llamada telefónica, en lenguaje familiar.|Passe-moi un coup de fil ce soir.|Llámame esta noche.|teléfono
forfait|sustantivo masculino|/fɔʁ.fɛ/|for-FE|plan telefónico|Pago fijo que incluye llamadas y datos.|Mon forfait finit demain.|Mi plan termina mañana.|teléfono
messagerie vocale|sustantivo femenino|/me.saʒ.ʁi vɔ.kal/|me-sazh-ri vo-CAL|buzón de voz|Servicio que guarda mensajes hablados.|J’écoute ma messagerie vocale.|Escucho mi buzón de voz.|teléfono
standardiste|sustantivo femenino|/stɑ̃.daʁ.dist/|stã-dar-DIST|telefonista|Mujer que atiende y transfiere llamadas.|La standardiste me demande mon nom.|La telefonista me pregunta mi nombre.|teléfono
injoignable|adjetivo|/ɛ̃.ʒwa.ɲabl/|ẽ-zhua-ÑABL|imposible de contactar|Que no se logra ubicar.|Il est injoignable depuis ce matin.|Está ilocalizable desde la mañana.|teléfono
ne quittez pas|expresión|/nə ki.te pa/|ne ki-te PA|no corte, espere|Se dice para pedir que esperen en la línea.|Ne quittez pas, je vous la passe.|No corte, se la comunico.|teléfono
qui est à l’appareil ?|expresión|/ki ɛ.t‿a la.pa.ʁɛj/|ki e-ta la-pa-REY|¿quién habla?|Pregunta quién llama.|Allô, qui est à l’appareil ?|Aló, ¿quién habla?|teléfono
de la part de qui ?|expresión|/də la paʁ də ki/|de la par de KI|¿de parte de quién?|Se pregunta al recibir una llamada para otro.|De la part de qui, s’il vous plaît ?|¿De parte de quién, por favor?|teléfono
frayeur|sustantivo femenino|/fʁɛ.jœʁ/|fre-YÖR|susto|Miedo repentino y fuerte.|Tu m’as fait une belle frayeur !|¡Me diste un buen susto!|miedo
panique|sustantivo femenino|/pa.nik/|pa-NIK|pánico|Miedo que impide pensar.|La panique n’aide personne.|El pánico no ayuda a nadie.|miedo
phobie|sustantivo femenino|/fɔ.bi/|fo-BI|fobia|Miedo intenso a algo concreto.|Elle a la phobie des araignées.|Ella tiene fobia a las arañas.|miedo
terreur|sustantivo femenino|/tɛ.ʁœʁ/|te-RÖR|terror|Miedo extremo.|Le cri a semé la terreur.|El grito sembró el terror.|miedo
monstre|sustantivo masculino|/mɔ̃stʁ/|MÕSTR|monstruo|Ser imaginario que asusta.|Le petit croit voir un monstre.|El pequeño cree ver un monstruo.|miedo
fantôme|sustantivo masculino|/fɑ̃.tom/|fã-TOM|fantasma|Aparición de un muerto en los cuentos.|On raconte qu’un fantôme habite ici.|Cuentan que un fantasma vive aquí.|miedo
ombre|sustantivo femenino|/ɔ̃bʁ/|ÕBR|sombra|Zona oscura o silueta sin luz.|Une ombre passe derrière la porte.|Una sombra pasa tras la puerta.|miedo
obscurité|sustantivo femenino|/ɔp.sky.ʁi.te/|ops-cü-ri-TE|oscuridad|Falta de luz.|Il a peur de l’obscurité.|Le teme a la oscuridad.|miedo
effrayant|adjetivo|/e.fʁɛ.jɑ̃/|e-fre-YÃ|espantoso|Que da mucho miedo.|Ce masque est effrayant.|Esa máscara da miedo.|miedo
terrifié|adjetivo|/tɛ.ʁi.fje/|te-ri-FIE|aterrorizado|Que siente un miedo enorme.|Le chiot est terrifié par l’orage.|El cachorro está aterrado por la tormenta.|miedo
peureux|adjetivo|/pœ.ʁø/|pö-RÖ|miedoso|Que se asusta fácilmente.|Mon chat est très peureux.|Mi gato es muy miedoso.|miedo
au secours !|expresión|/o sə.kuʁ/|o se-CUR|¡socorro!|Grito para pedir ayuda.|Au secours ! Je suis coincé !|¡Socorro! ¡Estoy atrapado!|miedo
architecte|sustantivo masculino|/aʁ.ʃi.tɛkt/|ar-shi-TEKT|arquitecto|Persona que diseña edificios.|L’architecte dessine la maison.|El arquitecto dibuja la casa.|arquitectura
gratte-ciel|sustantivo masculino|/ɡʁat.sjɛl/|grat-SIEL|rascacielos|Edificio altísimo.|Ce gratte-ciel domine la ville.|Este rascacielos domina la ciudad.|arquitectura
façade|sustantivo femenino|/fa.sad/|fa-SAD|fachada|Cara exterior principal de un edificio.|La façade est peinte en blanc.|La fachada está pintada de blanco.|arquitectura
colonne|sustantivo femenino|/kɔ.lɔn/|co-LON|columna|Soporte vertical y redondo.|Quatre colonnes soutiennent l’entrée.|Cuatro columnas sostienen la entrada.|arquitectura
voûte|sustantivo femenino|/vut/|VUT|bóveda|Techo curvo de piedra o ladrillo.|La voûte de l’église est haute.|La bóveda de la iglesia es alta.|arquitectura
coupole|sustantivo femenino|/ku.pɔl/|cu-POL|cúpula|Techo en forma de media esfera.|La coupole brille au soleil.|La cúpula brilla al sol.|arquitectura
arche|sustantivo femenino|/aʁʃ/|ARSH|arco|Estructura curva que une dos apoyos.|Le pont a trois arches.|El puente tiene tres arcos.|arquitectura
brique|sustantivo femenino|/bʁik/|BRIK|ladrillo|Bloque de arcilla para construir.|Le mur est en brique rouge.|El muro es de ladrillo rojo.|arquitectura
béton|sustantivo masculino|/be.tɔ̃/|be-TÕ|hormigón, concreto|Mezcla dura para construir.|Le béton résiste au poids.|El hormigón resiste el peso.|arquitectura
acier|sustantivo masculino|/a.sje/|a-SIE|acero|Metal muy resistente.|La structure est en acier.|La estructura es de acero.|arquitectura
balcon|sustantivo masculino|/bal.kɔ̃/|bal-CÕ|balcón|Plataforma exterior con baranda.|Elle arrose les fleurs du balcon.|Ella riega las flores del balcón.|arquitectura
cathédrale|sustantivo femenino|/ka.te.dʁal/|ca-te-DRAL|catedral|Iglesia principal de una ciudad.|La cathédrale est ouverte aux visites.|La catedral está abierta a las visitas.|arquitectura
bâtisseur|sustantivo masculino|/ba.ti.sœʁ/|ba-ti-SÖR|constructor|Persona que levanta grandes obras.|Les bâtisseurs travaillaient la pierre.|Los constructores trabajaban la piedra.|arquitectura
antisismique|adjetivo|/ɑ̃.ti.sis.mik/|ã-ti-sis-MIK|antisísmico|Preparado para resistir terremotos.|Au Chili, la norme antisismique est stricte.|En Chile, la norma antisísmica es estricta.|arquitectura
championnat|sustantivo masculino|/ʃɑ̃.pjɔ.na/|shã-pio-NA|campeonato|Competencia para elegir al mejor.|Le championnat commence en mars.|El campeonato empieza en marzo.|deporte
champion|sustantivo masculino|/ʃɑ̃.pjɔ̃/|shã-PIÕ|campeón|Ganador de una competencia.|Le champion salue le public.|El campeón saluda al público.|deporte
arbitre|sustantivo masculino|/aʁ.bitʁ/|ar-BITR|árbitro|Persona que hace cumplir las reglas.|L’arbitre siffle une faute.|El árbitro cobra una falta.|deporte
adversaire|sustantivo masculino|/ad.vɛʁ.sɛʁ/|ad-ver-SER|adversario|Rival en un juego o debate.|Il serre la main de son adversaire.|Le da la mano a su adversario.|deporte
défaite|sustantivo femenino|/de.fɛt/|de-FET|derrota|Resultado de quien pierde.|L’équipe accepte la défaite.|El equipo acepta la derrota.|deporte
médaille|sustantivo femenino|/me.daj/|me-DAY|medalla|Premio de metal.|Elle a gagné une médaille d’argent.|Ganó una medalla de plata.|deporte
coupe|sustantivo femenino|/kup/|CUP|copa|Trofeo en forma de vaso grande.|Le capitaine lève la coupe.|El capitán levanta la copa.|deporte
filet|sustantivo masculino|/fi.lɛ/|fi-LE|red|Malla usada en deportes o pesca.|La balle touche le filet.|La pelota toca la red.|deporte
terrain de sport|sustantivo masculino|/tɛ.ʁɛ̃ də spɔʁ/|te-rẽ de SPOR|cancha|Espacio para hacer deporte.|Le terrain de sport est mouillé.|La cancha está mojada.|deporte
escrime|sustantivo femenino|/ɛs.kʁim/|es-CRIM|esgrima|Deporte de combate con espada.|Il fait de l’escrime le samedi.|Hace esgrima los sábados.|deporte
plongée|sustantivo femenino|/plɔ̃.ʒe/|plõ-ZHE|buceo|Actividad bajo el agua.|La plongée demande une formation.|El buceo requiere formación.|deporte
alpinisme|sustantivo masculino|/al.pi.nism/|al-pi-NISM|montañismo, alpinismo|Ascenso de altas montañas.|L’alpinisme exige de la prudence.|El montañismo exige prudencia.|deporte
endurance|sustantivo femenino|/ɑ̃.dy.ʁɑ̃s/|ã-dü-RÃS|resistencia|Capacidad de aguantar un esfuerzo.|La course développe l’endurance.|Correr desarrolla la resistencia.|deporte
corvée|sustantivo femenino|/kɔʁ.ve/|cor-VE|tarea pesada|Trabajo doméstico que no gusta.|Sortir les poubelles est ma corvée.|Sacar la basura es mi tarea pesada.|tareas cotidianas
lessive|sustantivo femenino|/le.siv/|le-SIV|lavado de ropa, detergente|Acción de lavar la ropa o el producto usado.|Je fais la lessive le dimanche.|Lavo la ropa los domingos.|tareas cotidianas
lave-linge|sustantivo masculino|/lav.lɛ̃ʒ/|lav-LẼZH|lavadora|Máquina que lava ropa.|Le lave-linge fait du bruit.|La lavadora hace ruido.|tareas cotidianas
lave-vaisselle|sustantivo masculino|/lav.vɛ.sɛl/|lav-ve-SEL|lavavajillas|Máquina que lava platos.|Je vide le lave-vaisselle.|Vacío el lavavajillas.|tareas cotidianas
aspirateur|sustantivo masculino|/as.pi.ʁa.tœʁ/|as-pi-ra-TÖR|aspiradora|Aparato que absorbe el polvo.|Passe l’aspirateur dans ta chambre.|Pasa la aspiradora en tu pieza.|tareas cotidianas
fer à repasser|sustantivo masculino|/fɛʁ a ʁə.pa.se/|fer a re-pa-SE|plancha|Aparato caliente para alisar ropa.|Le fer à repasser est chaud.|La plancha está caliente.|tareas cotidianas
éponge|sustantivo femenino|/e.pɔ̃ʒ/|e-PÕZH|esponja|Objeto blando que absorbe agua.|Prends l’éponge pour la table.|Toma la esponja para la mesa.|tareas cotidianas
chiffon|sustantivo masculino|/ʃi.fɔ̃/|shi-FÕ|trapo|Trozo de tela para limpiar.|Un chiffon suffit pour la poussière.|Un trapo basta para el polvo.|tareas cotidianas
poussière|sustantivo femenino|/pu.sjɛʁ/|pu-SIER|polvo|Partículas finas que se acumulan.|La poussière couvre l’étagère.|El polvo cubre la repisa.|tareas cotidianas
bricolage|sustantivo masculino|/bʁi.kɔ.laʒ/|bri-co-LAZH|arreglos caseros|Pequeños trabajos manuales.|Mon oncle aime le bricolage.|A mi tío le gustan los arreglos caseros.|tareas cotidianas
jardinage|sustantivo masculino|/ʒaʁ.di.naʒ/|zhar-di-NAZH|jardinería|Cuidado de plantas.|Le jardinage me détend.|La jardinería me relaja.|tareas cotidianas
évier|sustantivo masculino|/e.vje/|e-VIE|lavaplatos (la cubeta)|Recipiente fijo de la cocina donde se lava la loza.|Les assiettes sont dans l’évier.|Los platos están en el lavaplatos.|tareas cotidianas
électeur|sustantivo masculino|/e.lɛk.tœʁ/|e-lek-TÖR|elector|Persona con derecho a votar.|Chaque électeur présente sa carte.|Cada elector presenta su carné.|votación
urne|sustantivo femenino|/yʁn/|ÜRN|urna|Caja donde se depositan los votos.|Elle met son bulletin dans l’urne.|Ella pone su voto en la urna.|votación
bulletin de vote|sustantivo masculino|/byl.tɛ̃ də vɔt/|bül-tẽ de VOT|papeleta de voto|Papel en que se vota.|Le bulletin de vote reste anonyme.|La papeleta de voto es anónima.|votación
isoloir|sustantivo masculino|/i.zɔ.lwaʁ/|i-zo-LUAR|cámara secreta|Cabina para votar en privado.|L’électeur entre dans l’isoloir.|El elector entra a la cámara secreta.|votación
scrutin|sustantivo masculino|/skʁy.tɛ̃/|scrü-TẼ|escrutinio, votación|Proceso de votar y contar.|Le scrutin ferme à dix-huit heures.|La votación cierra a las dieciocho horas.|votación
suffrage|sustantivo masculino|/sy.fʁaʒ/|sü-FRAZH|sufragio|Voto o derecho a votar.|Le suffrage universel concerne tous les adultes.|El sufragio universal incluye a todos los adultos.|votación
démocratie|sustantivo femenino|/de.mɔ.kʁa.si/|de-mo-cra-SI|democracia|Sistema en que el pueblo elige.|La démocratie se construit chaque jour.|La democracia se construye cada día.|votación
parti politique|sustantivo masculino|/paʁ.ti pɔ.li.tik/|par-ti po-li-TIK|partido político|Grupo organizado con ideas de gobierno.|Ce parti politique présente son programme.|Este partido político presenta su programa.|votación
majoritaire|adjetivo|/ma.ʒɔ.ʁi.tɛʁ/|ma-zho-ri-TER|mayoritario|Que reúne más de la mitad.|Cette opinion est majoritaire.|Esta opinión es mayoritaria.|votación
comédien|sustantivo masculino|/kɔ.me.djɛ̃/|co-me-DIẼ|actor de teatro|Persona que actúa en escena.|Le comédien apprend son texte.|El actor aprende su texto.|teatro
metteur en scène|sustantivo masculino|/mɛ.tœʁ ɑ̃ sɛn/|me-tör ã SEN|director teatral|Quien dirige una obra.|Le metteur en scène corrige un geste.|El director corrige un gesto.|teatro
rideau|sustantivo masculino|/ʁi.do/|ri-DO|telón, cortina|Tela que abre o cierra el escenario.|Le rideau se lève.|Se levanta el telón.|teatro
coulisses|sustantivo femenino plural|/ku.lis/|cu-LIS|bambalinas|Espacio oculto detrás del escenario.|Elle attend dans les coulisses.|Ella espera entre bambalinas.|teatro
entracte|sustantivo masculino|/ɑ̃.tʁakt/|ã-TRAKT|intermedio|Pausa entre dos partes del espectáculo.|On boit de l’eau à l’entracte.|Tomamos agua en el intermedio.|teatro
répétition|sustantivo femenino|/ʁe.pe.ti.sjɔ̃/|re-pe-ti-SIÕ|ensayo, repetición|Práctica antes de la función.|La répétition dure deux heures.|El ensayo dura dos horas.|teatro
représentation|sustantivo femenino|/ʁə.pʁe.zɑ̃.ta.sjɔ̃/|re-pre-zã-ta-SIÕ|función|Presentación de una obra ante el público.|La représentation est complète.|La función está agotada.|teatro
costume|sustantivo masculino|/kɔs.tym/|cos-TÜM|vestuario, traje|Ropa de un personaje.|Son costume date d’un autre siècle.|Su traje es de otro siglo.|teatro
applaudissements|sustantivo masculino plural|/a.plo.dis.mɑ̃/|a-plo-dis-MÃ|aplausos|Palmadas para felicitar.|Les applaudissements remplissent la salle.|Los aplausos llenan la sala.|teatro
comédie|sustantivo femenino|/kɔ.me.di/|co-me-DI|comedia|Obra que hace reír.|Cette comédie est légère.|Esta comedia es ligera.|teatro
tragédie|sustantivo femenino|/tʁa.ʒe.di/|tra-zhe-DI|tragedia|Obra o hecho con final doloroso.|La tragédie émeut le public.|La tragedia conmueve al público.|teatro
orchestre|sustantivo masculino|/ɔʁ.kɛstʁ/|or-KESTR|orquesta|Gran grupo de músicos.|L’orchestre accorde ses instruments.|La orquesta afina sus instrumentos.|música
chef d’orchestre|sustantivo masculino|/ʃɛf dɔʁ.kɛstʁ/|shef dor-KESTR|director de orquesta|Persona que dirige a los músicos.|Le chef d’orchestre lève la main.|El director levanta la mano.|música
violon|sustantivo masculino|/vjɔ.lɔ̃/|vio-LÕ|violín|Instrumento de cuerdas con arco.|Elle joue du violon.|Ella toca el violín.|música
trompette|sustantivo femenino|/tʁɔ̃.pɛt/|trõ-PET|trompeta|Instrumento de viento de metal.|La trompette sonne fort.|La trompeta suena fuerte.|música
compositeur|sustantivo masculino|/kɔ̃.po.zi.tœʁ/|cõ-po-zi-TÖR|compositor|Persona que crea música.|Ce compositeur écrit pour le cinéma.|Este compositor escribe para el cine.|música
partition|sustantivo femenino|/paʁ.ti.sjɔ̃/|par-ti-SIÕ|partitura|Hoja con las notas musicales.|Je lis la partition lentement.|Leo la partitura despacio.|música
couplet|sustantivo masculino|/ku.plɛ/|cu-PLE|estrofa|Parte de una canción que cambia entre estribillos.|Le deuxième couplet est très beau.|La segunda estrofa es muy bonita.|música
tube|sustantivo masculino|/tyb/|TÜB|éxito musical, tubo|Canción muy popular, en lenguaje familiar.|Cette chanson est le tube de l’été.|Esta canción es el éxito del verano.|música
pic|sustantivo masculino|/pik/|PIK|pico|Cima puntiaguda de un monte.|Le pic est couvert de neige.|El pico está cubierto de nieve.|montaña y mar
versant|sustantivo masculino|/vɛʁ.sɑ̃/|ver-SÃ|ladera|Cada lado inclinado de una montaña.|Le versant nord reste à l’ombre.|La ladera norte queda a la sombra.|montaña y mar
cordillère|sustantivo femenino|/kɔʁ.di.jɛʁ/|cor-di-YER|cordillera|Cadena de montañas.|La cordillère des Andes traverse le pays.|La cordillera de los Andes recorre el país.|montaña y mar
grotte|sustantivo femenino|/ɡʁɔt/|GROT|cueva|Hueco natural en la roca.|La grotte est fraîche et sombre.|La cueva es fresca y oscura.|montaña y mar
torrent|sustantivo masculino|/tɔ.ʁɑ̃/|to-RÃ|torrente|Río de montaña rápido.|Le torrent grossit au printemps.|El torrente crece en primavera.|montaña y mar
altitude|sustantivo femenino|/al.ti.tyd/|al-ti-TÜD|altitud|Altura sobre el nivel del mar.|À cette altitude, l’air est rare.|A esta altitud el aire escasea.|montaña y mar
récif|sustantivo masculino|/ʁe.sif/|re-SIF|arrecife|Rocas o corales cerca de la superficie.|Le bateau évite le récif.|El barco evita el arrecife.|montaña y mar
phare|sustantivo masculino|/faʁ/|FAR|faro|Torre con luz que guía a los barcos.|Le phare éclaire la nuit.|El faro ilumina la noche.|montaña y mar
marin|sustantivo masculino|/ma.ʁɛ̃/|ma-RẼ|marinero|Persona que trabaja en el mar.|Le marin connaît les vents.|El marinero conoce los vientos.|montaña y mar
navire|sustantivo masculino|/na.viʁ/|na-VIR|navío|Barco grande.|Le navire entre dans la baie.|El navío entra en la bahía.|montaña y mar
baie|sustantivo femenino|/bɛ/|BE|bahía|Entrada del mar en la costa.|La baie est calme ce matin.|La bahía está tranquila esta mañana.|montaña y mar
ancre|sustantivo femenino|/ɑ̃kʁ/|ÃKR|ancla|Peso que sujeta un barco al fondo.|Le marin jette l’ancre.|El marinero echa el ancla.|montaña y mar
loyauté|sustantivo femenino|/lwa.jo.te/|lua-yo-TE|lealtad|Fidelidad a las personas y a la palabra.|Sa loyauté est totale.|Su lealtad es total.|confianza
méfiance|sustantivo femenino|/me.fjɑ̃s/|me-FIÃS|desconfianza|Falta de confianza.|Son silence éveille la méfiance.|Su silencio despierta desconfianza.|confianza
soupçon|sustantivo masculino|/sup.sɔ̃/|sup-SÕ|sospecha|Idea de que alguien ha hecho algo malo.|Un soupçon ne suffit pas pour accuser.|Una sospecha no basta para acusar.|confianza
confidence|sustantivo femenino|/kɔ̃.fi.dɑ̃s/|cõ-fi-DÃS|confidencia|Secreto que se cuenta a alguien.|Elle m’a fait une confidence.|Ella me hizo una confidencia.|confianza
loyal|adjetivo|/lwa.jal/|lua-YAL|leal|Fiel y honrado.|C’est un ami loyal.|Es un amigo leal.|confianza
digne de confiance|expresión|/diɲ də kɔ̃.fjɑ̃s/|diñ de cõ-FIÃS|digno de confianza|Describe a quien merece que le crean.|Mon voisin est digne de confiance.|Mi vecino es digno de confianza.|confianza
société anonyme|sustantivo femenino|/sɔ.sje.te a.nɔ.nim/|so-sie-te a-no-NIM|sociedad anónima|Tipo de empresa dividida en acciones.|Cette société anonyme emploie cent personnes.|Esta sociedad anónima emplea a cien personas.|empresa
employé|sustantivo masculino|/ɑ̃.plwa.je/|ã-plua-YE|empleado|Persona que trabaja para otra.|L’employé arrive à neuf heures.|El empleado llega a las nueve.|empresa
employeur|sustantivo masculino|/ɑ̃.plwa.jœʁ/|ã-plua-YÖR|empleador|Quien contrata trabajadores.|L’employeur signe le contrat.|El empleador firma el contrato.|empresa
contrat|sustantivo masculino|/kɔ̃.tʁa/|cõ-TRA|contrato|Acuerdo escrito con obligaciones.|Lis le contrat avant de signer.|Lee el contrato antes de firmar.|empresa
gestion|sustantivo femenino|/ʒɛs.tjɔ̃/|zhes-TIÕ|gestión|Forma de administrar.|La gestion de l’argent est claire.|La gestión del dinero es clara.|empresa
comptabilité|sustantivo femenino|/kɔ̃.ta.bi.li.te/|cõ-ta-bi-li-TE|contabilidad|Registro de ingresos y gastos.|Elle s’occupe de la comptabilité.|Ella se encarga de la contabilidad.|empresa
bénéfice|sustantivo masculino|/be.ne.fis/|be-ne-FIS|ganancia, beneficio|Dinero que queda tras los gastos.|Le bénéfice est partagé.|La ganancia se reparte.|empresa
grève|sustantivo femenino|/ɡʁɛv/|GREV|huelga|Paro de trabajo para reclamar.|La grève dure depuis lundi.|La huelga dura desde el lunes.|empresa
syndicat|sustantivo masculino|/sɛ̃.di.ka/|sẽ-di-CA|sindicato|Organización que defiende a trabajadores.|Le syndicat négocie les horaires.|El sindicato negocia los horarios.|empresa
concurrence|sustantivo femenino|/kɔ̃.ky.ʁɑ̃s/|cõ-cü-RÃS|competencia comercial|Rivalidad entre quienes venden lo mismo.|La concurrence fait baisser les prix.|La competencia hace bajar los precios.|empresa
fournisseur|sustantivo masculino|/fuʁ.ni.sœʁ/|fur-ni-SÖR|proveedor|Quien entrega productos a una empresa.|Le fournisseur livre le mardi.|El proveedor entrega los martes.|empresa
tempérament|sustantivo masculino|/tɑ̃.pe.ʁa.mɑ̃/|tã-pe-ra-MÃ|temperamento|Manera natural de reaccionar.|Elle a un tempérament calme.|Ella tiene un temperamento tranquilo.|carácter
volonté|sustantivo femenino|/vɔ.lɔ̃.te/|vo-lõ-TE|voluntad|Fuerza para lograr lo que se quiere.|Il a une grande volonté.|Él tiene mucha voluntad.|carácter
ambitieux|adjetivo|/ɑ̃.bi.sjø/|ã-bi-SIÖ|ambicioso|Que quiere lograr mucho.|C’est un projet ambitieux.|Es un proyecto ambicioso.|carácter
vaniteux|adjetivo|/va.ni.tø/|va-ni-TÖ|vanidoso|Que se admira demasiado.|Ce personnage est vaniteux.|Este personaje es vanidoso.|carácter
avare|adjetivo|/a.vaʁ/|a-VAR|avaro|Que no quiere gastar ni compartir.|Le vieil avare compte ses pièces.|El viejo avaro cuenta sus monedas.|carácter
tolérant|adjetivo|/tɔ.le.ʁɑ̃/|to-le-RÃ|tolerante|Que respeta lo diferente.|Mon professeur est tolérant.|Mi profesor es tolerante.|carácter
nerveux|adjetivo|/nɛʁ.vø/|ner-VÖ|nervioso|Que está inquieto y tenso.|Je suis nerveux avant l’examen.|Estoy nervioso antes del examen.|carácter
chaleureux|adjetivo|/ʃa.lœ.ʁø/|sha-lö-RÖ|cálido, afectuoso|Que acoge con cariño.|Leur accueil est chaleureux.|Su acogida es cálida.|carácter
de bonne humeur|expresión|/də bɔn y.mœʁ/|de bo-nü-MÖR|de buen humor|Indica un ánimo alegre.|Ce matin, il est de bonne humeur.|Esta mañana está de buen humor.|carácter
de mauvaise humeur|expresión|/də mɔ.vɛz y.mœʁ/|de mo-ve-zü-MÖR|de mal humor|Indica un ánimo molesto.|Elle est de mauvaise humeur.|Ella está de mal humor.|carácter
décollage|sustantivo masculino|/de.kɔ.laʒ/|de-co-LAZH|despegue|Momento en que un avión deja el suelo.|Le décollage est prévu à midi.|El despegue está previsto al mediodía.|viajes
carte d’embarquement|sustantivo femenino|/kaʁt dɑ̃.baʁ.kə.mɑ̃/|cart dã-bar-ke-MÃ|tarjeta de embarque|Documento para subir al avión.|Montrez votre carte d’embarquement.|Muestre su tarjeta de embarque.|viajes
agence de voyages|sustantivo femenino|/a.ʒɑ̃s də vwa.jaʒ/|a-zhãs de vua-YAZH|agencia de viajes|Negocio que organiza viajes.|L’agence de voyages propose un circuit.|La agencia de viajes ofrece un circuito.|viajes
destination|sustantivo femenino|/dɛs.ti.na.sjɔ̃/|des-ti-na-SIÕ|destino|Lugar al que se va.|Notre destination est Valdivia.|Nuestro destino es Valdivia.|viajes
séjour linguistique|sustantivo masculino|/se.ʒuʁ lɛ̃.ɡɥis.tik/|se-zhur lẽ-güis-TIK|estadía de idiomas|Viaje para aprender una lengua.|Elle rêve d’un séjour linguistique.|Ella sueña con una estadía de idiomas.|viajes
bagage à main|sustantivo masculino|/ba.ɡaʒ a mɛ̃/|ba-gazh a MẼ|equipaje de mano|Bolso que se lleva en la cabina.|Un seul bagage à main est permis.|Se permite un solo equipaje de mano.|viajes
carte routière|sustantivo femenino|/kaʁt ʁu.tjɛʁ/|cart ru-TIER|mapa de carreteras|Mapa para viajar en auto.|Déplie la carte routière.|Despliega el mapa de carreteras.|viajes
dépaysement|sustantivo masculino|/de.pe.iz.mɑ̃/|de-pe-iz-MÃ|cambio de ambiente|Sensación de estar en un lugar muy distinto.|Ce voyage promet le dépaysement.|Este viaje promete un cambio de aires.|viajes
vacancier|sustantivo masculino|/va.kɑ̃.sje/|va-cã-SIE|veraneante|Persona que está de vacaciones.|Chaque vacancier cherche le soleil.|Cada veraneante busca el sol.|viajes
volant|sustantivo masculino|/vɔ.lɑ̃/|vo-LÃ|volante|Rueda para dirigir el auto.|Elle tient le volant à deux mains.|Ella toma el volante con las dos manos.|auto
frein|sustantivo masculino|/fʁɛ̃/|FRẼ|freno|Sistema para detener un vehículo.|Le frein grince un peu.|El freno chirría un poco.|auto
pneu|sustantivo masculino|/pnø/|PNÖ|neumático|Goma que rodea la rueda.|Un pneu est crevé.|Un neumático está pinchado.|auto
roue|sustantivo femenino|/ʁu/|RU|rueda|Pieza redonda que gira.|Il change la roue arrière.|Él cambia la rueda trasera.|auto
moteur|sustantivo masculino|/mɔ.tœʁ/|mo-TÖR|motor|Máquina que mueve el auto.|Le moteur ne démarre pas.|El motor no arranca.|auto
coffre|sustantivo masculino|/kɔfʁ/|COFR|maletero, cofre|Espacio para el equipaje.|Les valises sont dans le coffre.|Las maletas están en el maletero.|auto
phare antibrouillard|sustantivo masculino|/faʁ ɑ̃.ti.bʁu.jaʁ/|far ã-ti-bru-YAR|foco antiniebla|Luz para ver con neblina.|Allume le phare antibrouillard.|Enciende el foco antiniebla.|auto
pare-brise|sustantivo masculino|/paʁ.bʁiz/|par-BRIZ|parabrisas|Vidrio delantero del auto.|La pluie couvre le pare-brise.|La lluvia cubre el parabrisas.|auto
rétroviseur|sustantivo masculino|/ʁe.tʁɔ.vi.zœʁ/|re-tro-vi-ZÖR|espejo retrovisor|Espejo para mirar hacia atrás.|Regarde dans le rétroviseur.|Mira por el retrovisor.|auto
ceinture de sécurité|sustantivo femenino|/sɛ̃.tyʁ də se.ky.ʁi.te/|sẽ-tür de se-cü-ri-TE|cinturón de seguridad|Cinta que protege al pasajero.|Attache ta ceinture de sécurité.|Abróchate el cinturón de seguridad.|auto
permis de conduire|sustantivo masculino|/pɛʁ.mi də kɔ̃.dɥiʁ/|per-mi de cõ-DÜIR|licencia de conducir|Documento que permite manejar.|Mon cousin prépare son permis de conduire.|Mi primo prepara su licencia de conducir.|auto
station-service|sustantivo femenino|/sta.sjɔ̃.sɛʁ.vis/|sta-siõ-ser-VIS|estación de servicio|Lugar para cargar combustible.|La station-service est ouverte la nuit.|La estación de servicio abre de noche.|auto
péage|sustantivo masculino|/pe.aʒ/|pe-AZH|peaje|Pago para usar una carretera.|Nous arrivons au péage.|Llegamos al peaje.|auto
réceptionniste|sustantivo masculino|/ʁe.sɛp.sjɔ.nist/|re-sep-sio-NIST|recepcionista|Persona que recibe a los huéspedes.|Le réceptionniste me donne la clé.|El recepcionista me da la llave.|hotel
chambre double|sustantivo femenino|/ʃɑ̃bʁ dubl/|shãbr DUBL|habitación doble|Pieza para dos personas.|Je réserve une chambre double.|Reservo una habitación doble.|hotel
pension complète|sustantivo femenino|/pɑ̃.sjɔ̃ kɔ̃.plɛt/|pã-siõ cõ-PLET|pensión completa|Alojamiento con todas las comidas.|Le tarif inclut la pension complète.|La tarifa incluye pensión completa.|hotel
complet|adjetivo|/kɔ̃.plɛ/|cõ-PLE|completo, lleno|Sin plazas libres; en femenino es complète.|L’hôtel est complet ce week-end.|El hotel está lleno este fin de semana.|hotel
disponible|adjetivo|/dis.pɔ.nibl/|dis-po-NIBL|disponible|Que se puede usar o reservar.|Une chambre est encore disponible.|Todavía hay una habitación disponible.|hotel
climatisation|sustantivo femenino|/kli.ma.ti.za.sjɔ̃/|cli-ma-ti-za-SIÕ|aire acondicionado|Sistema que regula la temperatura.|La climatisation ne fonctionne pas.|El aire acondicionado no funciona.|hotel
chauffage|sustantivo masculino|/ʃo.faʒ/|sho-FAZH|calefacción|Sistema para calentar un lugar.|Le chauffage est allumé.|La calefacción está encendida.|hotel
réclamation|sustantivo femenino|/ʁe.kla.ma.sjɔ̃/|re-cla-ma-SIÕ|reclamo|Queja formal.|Le client fait une réclamation.|El cliente hace un reclamo.|hotel
nuitée|sustantivo femenino|/nɥi.te/|nüi-TE|noche de alojamiento|Unidad que se paga por dormir una noche.|La nuitée coûte trente euros.|La noche cuesta treinta euros.|hotel
argumentation|sustantivo femenino|/aʁ.ɡy.mɑ̃.ta.sjɔ̃/|ar-gü-mã-ta-SIÕ|argumentación|Conjunto de razones para defender una idea.|Ton argumentation est claire.|Tu argumentación es clara.|opinión y argumentación
hypothèse|sustantivo femenino|/i.pɔ.tɛz/|i-po-TEZ|hipótesis|Idea que falta comprobar.|C’est une hypothèse intéressante.|Es una hipótesis interesante.|opinión y argumentación
antithèse|sustantivo femenino|/ɑ̃.ti.tɛz/|ã-ti-TEZ|antítesis|Idea que se opone a la tesis.|L’antithèse présente l’autre côté.|La antítesis presenta el otro lado.|opinión y argumentación
controverse|sustantivo femenino|/kɔ̃.tʁɔ.vɛʁs/|cõ-tro-VERS|controversia|Discusión larga entre opiniones opuestas.|Ce projet crée une controverse.|Este proyecto genera controversia.|opinión y argumentación
justification|sustantivo femenino|/ʒys.ti.fi.ka.sjɔ̃/|zhüs-ti-fi-ca-SIÕ|justificación|Razón que explica una decisión.|Il donne une justification.|Él da una justificación.|opinión y argumentación
croyance|sustantivo femenino|/kʁwa.jɑ̃s/|crua-YÃS|creencia|Algo que se tiene por cierto.|Chaque culture a ses croyances.|Cada cultura tiene sus creencias.|opinión y argumentación
conviction|sustantivo femenino|/kɔ̃.vik.sjɔ̃/|cõ-vik-SIÕ|convicción|Idea firme.|Elle parle avec conviction.|Ella habla con convicción.|opinión y argumentación
convaincant|adjetivo|/kɔ̃.vɛ̃.kɑ̃/|cõ-vẽ-CÃ|convincente|Que logra persuadir.|Ton exemple est convaincant.|Tu ejemplo es convincente.|opinión y argumentación
indéniable|adjetivo|/ɛ̃.de.njabl/|ẽ-de-NIABL|innegable|Que no se puede negar.|Le progrès est indéniable.|El progreso es innegable.|opinión y argumentación
en somme|expresión|/ɑ̃ sɔm/|ã SOM|en suma|Introduce un resumen final.|En somme, les deux idées se complètent.|En suma, las dos ideas se complementan.|opinión y argumentación
toutefois|adverbio|/tut.fwa/|tut-FUA|no obstante|Marca una oposición.|L’idée est bonne ; toutefois, elle coûte cher.|La idea es buena; no obstante, es cara.|opinión y argumentación
d’une certaine manière|expresión|/dyn sɛʁ.tɛn ma.njɛʁ/|dün ser-ten ma-NIER|en cierto modo|Matiza una afirmación.|D’une certaine manière, tu as gagné.|En cierto modo, ganaste.|opinión y argumentación
en premier lieu|expresión|/ɑ̃ pʁə.mje ljø/|ã pre-mie LIÖ|en primer lugar|Abre una enumeración de razones.|En premier lieu, regardons les faits.|En primer lugar, miremos los hechos.|opinión y argumentación
en dernier lieu|expresión|/ɑ̃ dɛʁ.nje ljø/|ã der-nie LIÖ|por último|Cierra una enumeración.|En dernier lieu, parlons du prix.|Por último, hablemos del precio.|opinión y argumentación
certes|adverbio|/sɛʁt/|SERT|es cierto que|Concede algo antes de objetar.|Certes, c’est long, mais c’est utile.|Es cierto que es largo, pero es útil.|opinión y argumentación
absolument|adverbio|/ap.sɔ.ly.mɑ̃/|ap-so-lü-MÃ|absolutamente|Sin ninguna duda.|Tu dois absolument voir ce film.|Tienes que ver esa película sí o sí.|opinión y argumentación
probablement|adverbio|/pʁɔ.ba.blə.mɑ̃/|pro-ba-ble-MÃ|probablemente|Es lo más posible.|Il viendra probablement demain.|Probablemente venga mañana.|opinión y argumentación
évidemment|adverbio|/e.vi.da.mɑ̃/|e-vi-da-MÃ|evidentemente|Como es claro para todos.|Évidemment, la sécurité compte.|Evidentemente, la seguridad importa.|opinión y argumentación
sincèrement|adverbio|/sɛ̃.sɛʁ.mɑ̃/|sẽ-ser-MÃ|sinceramente|Diciendo lo que se piensa de verdad.|Sincèrement, je ne suis pas sûr.|Sinceramente, no estoy seguro.|opinión y argumentación
magnétoscope|sustantivo masculino|/ma.ɲe.tɔs.kɔp/|ma-ñe-tos-COP|videograbadora|Aparato antiguo para grabar en cinta.|Mes parents avaient un magnétoscope.|Mis papás tenían una videograbadora.|televisión e información
petit écran|sustantivo masculino|/pə.ti.t‿e.kʁɑ̃/|pe-ti-te-CRÃ|la pantalla chica|Manera de nombrar la televisión.|Cet acteur vient du petit écran.|Ese actor viene de la pantalla chica.|televisión e información
scoop|sustantivo masculino|/skup/|SCUP|primicia|Noticia que un medio da antes que los demás.|Ce journal annonce un scoop.|Este diario anuncia una primicia.|televisión e información
météorologue|sustantivo masculino|/me.te.ɔ.ʁɔ.lɔɡ/|me-te-o-ro-LOG|meteorólogo|Especialista en el tiempo.|Le météorologue annonce de la pluie.|El meteorólogo anuncia lluvia.|televisión e información
bidonville|sustantivo masculino|/bi.dɔ̃.vil/|bi-dõ-VIL|campamento, barrio de viviendas precarias|Conjunto de casas muy precarias.|Le bidonville n’a pas d’eau potable.|El campamento no tiene agua potable.|pobreza y riqueza
millionnaire|sustantivo masculino|/mi.ljɔ.nɛʁ/|mi-lio-NER|millonario|Persona con millones.|Le millionnaire finance une école.|El millonario financia una escuela.|pobreza y riqueza
partage|sustantivo masculino|/paʁ.taʒ/|par-TAZH|reparto|División entre varias personas.|Le partage des richesses fait débat.|El reparto de las riquezas genera debate.|pobreza y riqueza
charité|sustantivo femenino|/ʃa.ʁi.te/|sha-ri-TE|caridad|Ayuda a quien lo necesita.|Elle donne par charité.|Ella da por caridad.|pobreza y riqueza
précarité|sustantivo femenino|/pʁe.ka.ʁi.te/|pre-ca-ri-TE|precariedad|Situación inestable y sin seguridad.|La précarité touche beaucoup de jeunes.|La precariedad afecta a muchos jóvenes.|pobreza y riqueza
progression|sustantivo femenino|/pʁɔ.ɡʁɛ.sjɔ̃/|pro-gre-SIÕ|progresión|Avance paso a paso.|Sa progression est régulière.|Su progresión es constante.|desarrollo
éolienne|sustantivo femenino|/e.ɔ.ljɛn/|e-o-LIEN|aerogenerador|Máquina que produce electricidad con el viento.|Une éolienne tourne sur la colline.|Un aerogenerador gira en la colina.|desarrollo
eau potable|sustantivo femenino|/o pɔ.tabl/|o po-TABL|agua potable|Agua que se puede beber.|Tout le monde a droit à l’eau potable.|Todos tienen derecho al agua potable.|desarrollo
pays en développement|sustantivo masculino|/pe.i ɑ̃ dev.lɔp.mɑ̃/|pe-i ã dev-lop-MÃ|país en desarrollo|País cuya economía aún crece.|Ce pays en développement investit dans l’école.|Este país en desarrollo invierte en educación.|desarrollo
innovation|sustantivo femenino|/i.nɔ.va.sjɔ̃/|i-no-va-SIÕ|innovación|Novedad que mejora algo.|Cette innovation économise de l’eau.|Esta innovación ahorra agua.|desarrollo
fourrure|sustantivo femenino|/fu.ʁyʁ/|fu-RÜR|pelaje|Pelo espeso de un animal.|La fourrure de l’ours est épaisse.|El pelaje del oso es grueso.|animales
plume|sustantivo femenino|/plym/|PLÜM|pluma|Cubre el cuerpo de las aves.|Une plume tombe du nid.|Una pluma cae del nido.|animales
nageoire|sustantivo femenino|/na.ʒwaʁ/|na-ZHUAR|aleta|Parte con que nadan los peces.|On voit la nageoire du dauphin.|Se ve la aleta del delfín.|animales
troupeau|sustantivo masculino|/tʁu.po/|tru-PO|rebaño|Grupo de animales de granja.|Le troupeau rentre le soir.|El rebaño vuelve al anochecer.|animales
bête|sustantivo femenino|/bɛt/|BET|bestia, animal|Animal, en lenguaje corriente.|C’est une bête paisible.|Es un animal pacífico.|animales
dégâts matériels|sustantivo masculino plural|/de.ɡa ma.te.ʁjɛl/|de-ga ma-te-RIEL|daños materiales|Destrozos en cosas y edificios.|Il n’y a que des dégâts matériels.|Solo hay daños materiales.|catástrofes
bilan humain|sustantivo masculino|/bi.lɑ̃ y.mɛ̃/|bi-lã ü-MẼ|saldo de víctimas|Cuenta de muertos y heridos.|Le bilan humain est lourd.|El saldo de víctimas es grave.|catástrofes
magnitude|sustantivo femenino|/ma.ɲi.tyd/|ma-ñi-TÜD|magnitud|Medida de la fuerza de un sismo.|Le séisme a une magnitude de six.|El sismo tiene magnitud seis.|catástrofes
épicentre|sustantivo masculino|/e.pi.sɑ̃tʁ/|e-pi-SÃTR|epicentro|Punto de la superficie sobre el origen del sismo.|L’épicentre est près de la côte.|El epicentro está cerca de la costa.|catástrofes
tornade|sustantivo femenino|/tɔʁ.nad/|tor-NAD|tornado|Columna de viento que gira.|La tornade arrache les toits.|El tornado arranca los techos.|catástrofes
mariée|sustantivo femenino|/ma.ʁje/|ma-RIE|novia que se casa|Mujer el día de su boda.|La mariée porte une robe simple.|La novia lleva un vestido sencillo.|eventos sociales
marié|sustantivo masculino|/ma.ʁje/|ma-RIE|novio que se casa|Hombre el día de su boda.|Le marié semble ému.|El novio parece emocionado.|eventos sociales
cortège|sustantivo masculino|/kɔʁ.tɛʒ/|cor-TEZH|cortejo|Grupo que avanza en una ceremonia.|Le cortège traverse la place.|El cortejo cruza la plaza.|eventos sociales
pendaison de crémaillère|sustantivo femenino|/pɑ̃.dɛ.zɔ̃ də kʁe.ma.jɛʁ/|pã-de-zõ de cre-ma-YER|fiesta de inauguración de casa|Reunión para estrenar una casa.|Ils nous invitent à leur pendaison de crémaillère.|Nos invitan a estrenar su casa.|eventos sociales
sincérité|sustantivo femenino|/sɛ̃.se.ʁi.te/|sẽ-se-ri-TE|sinceridad|Cualidad de quien no finge.|Sa sincérité me touche.|Su sinceridad me conmueve.|verdad y mentira
illusion|sustantivo femenino|/i.ly.zjɔ̃/|i-lü-ZIÕ|ilusión engañosa|Apariencia falsa.|Le miroir crée une illusion.|El espejo crea una ilusión.|verdad y mentira
apparence|sustantivo femenino|/a.pa.ʁɑ̃s/|a-pa-RÃS|apariencia|Aspecto exterior.|Les apparences sont parfois trompeuses.|Las apariencias a veces engañan.|verdad y mentira
trompeur|adjetivo|/tʁɔ̃.pœʁ/|trõ-PÖR|engañoso|Que lleva a error.|Ce titre est trompeur.|Este título es engañoso.|verdad y mentira
nostalgique|adjetivo|/nɔs.tal.ʒik/|nos-tal-ZHIK|nostálgico|Que añora el pasado.|Cette musique me rend nostalgique.|Esta música me pone nostálgico.|recuerdo y olvido
distraction|sustantivo femenino|/dis.tʁak.sjɔ̃/|dis-trac-SIÕ|distracción|Falta de atención.|J’ai laissé mon sac par distraction.|Dejé mi bolso por distracción.|recuerdo y olvido
pense-bête|sustantivo masculino|/pɑ̃s.bɛt/|pãs-BET|recordatorio|Nota para no olvidar.|Je colle un pense-bête sur le frigo.|Pego un recordatorio en el refrigerador.|recuerdo y olvido
archives|sustantivo femenino plural|/aʁ.ʃiv/|ar-SHIV|archivos|Documentos guardados del pasado.|Les archives gardent de vieilles lettres.|Los archivos guardan cartas antiguas.|recuerdo y olvido
annuaire|sustantivo masculino|/a.nɥɛʁ/|a-NÜER|guía telefónica|Lista de nombres y números.|Son nom n’est pas dans l’annuaire.|Su nombre no está en la guía.|teléfono
indicatif|sustantivo masculino|/ɛ̃.di.ka.tif/|ẽ-di-ca-TIF|código de área o país|Números previos al teléfono.|L’indicatif du Chili est le cinquante-six.|El código de Chile es el cincuenta y seis.|teléfono
cabine téléphonique|sustantivo femenino|/ka.bin te.le.fɔ.nik/|ca-bin te-le-fo-NIK|cabina telefónica|Casilla con un teléfono público.|La vieille cabine téléphonique est vide.|La vieja cabina está vacía.|teléfono
épouvante|sustantivo femenino|/e.pu.vɑ̃t/|e-pu-VÃT|espanto|Miedo muy grande y repentino.|Il pousse un cri d’épouvante.|Él lanza un grito de espanto.|miedo
vertige|sustantivo masculino|/vɛʁ.tiʒ/|ver-TIZH|vértigo|Mareo o miedo que se siente en las alturas.|En haut de la tour, j’ai le vertige.|En lo alto de la torre, tengo vértigo.|miedo
sorcière|sustantivo femenino|/sɔʁ.sjɛʁ/|sor-SIER|bruja|Mujer con poderes en los cuentos.|La sorcière du conte fait peur.|La bruja del cuento da miedo.|miedo
horreur|sustantivo femenino|/ɔ.ʁœʁ/|o-RÖR|horror|Mezcla de miedo y rechazo.|Je n’aime pas les films d’horreur.|No me gustan las películas de terror.|miedo
angoissant|adjetivo|/ɑ̃.ɡwa.sɑ̃/|ã-gua-SÃ|angustiante|Que provoca angustia.|L’attente est angoissante.|La espera es angustiante.|miedo
maquette|sustantivo femenino|/ma.kɛt/|ma-KET|maqueta|Modelo pequeño de una obra.|Nous construisons une maquette.|Construimos una maqueta.|arquitectura
charpente|sustantivo femenino|/ʃaʁ.pɑ̃t/|shar-PÃT|armazón del techo|Estructura que sostiene la techumbre.|La charpente est en bois.|El armazón es de madera.|arquitectura
fondations|sustantivo femenino plural|/fɔ̃.da.sjɔ̃/|fõ-da-SIÕ|cimientos|Base enterrada de un edificio.|Les fondations sont profondes.|Los cimientos son profundos.|arquitectura
chantier|sustantivo masculino|/ʃɑ̃.tje/|shã-TIE|obra en construcción|Lugar donde se construye.|Le chantier est interdit au public.|La obra está prohibida al público.|arquitectura
gothique|adjetivo|/ɡɔ.tik/|go-TIK|gótico|Estilo medieval de arcos puntiagudos.|C’est une église gothique.|Es una iglesia gótica.|arquitectura
échauffement|sustantivo masculino|/e.ʃof.mɑ̃/|e-shof-MÃ|calentamiento|Ejercicios suaves antes del deporte.|L’échauffement évite les blessures.|El calentamiento evita lesiones.|deporte
mi-temps|sustantivo femenino|/mi.tɑ̃/|mi-TÃ|medio tiempo|Cada mitad o la pausa de un partido.|La mi-temps dure quinze minutes.|El descanso dura quince minutos.|deporte
tournoi|sustantivo masculino|/tuʁ.nwa/|tur-NUA|torneo|Serie de partidos.|Le tournoi réunit huit collèges.|El torneo reúne a ocho colegios.|deporte
record|sustantivo masculino|/ʁə.kɔʁ/|re-COR|récord|Mejor marca lograda.|Elle bat son record.|Ella supera su récord.|deporte
supporter|sustantivo masculino|/sy.pɔʁ.tɛʁ/|sü-por-TER|hincha|Seguidor de un equipo.|Chaque supporter porte une écharpe.|Cada hincha lleva una bufanda.|deporte
vainqueur|sustantivo masculino|/vɛ̃.kœʁ/|vẽ-CÖR|vencedor|Quien gana.|Le vainqueur reçoit la coupe.|El vencedor recibe la copa.|deporte
torchon|sustantivo masculino|/tɔʁ.ʃɔ̃/|tor-SHÕ|paño de cocina|Tela para secar la loza.|Le torchon est mouillé.|El paño está mojado.|tareas cotidianas
serpillière|sustantivo femenino|/sɛʁ.pi.jɛʁ/|ser-pi-YER|trapero|Paño para limpiar el suelo.|Passe la serpillière dans la cuisine.|Pasa el trapero en la cocina.|tareas cotidianas
emplettes|sustantivo femenino plural|/ɑ̃.plɛt/|ã-PLET|compras|Pequeñas compras que se hacen en las tiendas.|Je fais quelques emplettes au marché.|Hago algunas compras en el mercado.|tareas cotidianas
pince à linge|sustantivo femenino|/pɛ̃s a lɛ̃ʒ/|pẽs a LẼZH|perro de la ropa|Pinza para colgar la ropa.|Donne-moi une pince à linge.|Dame un perro de la ropa.|tareas cotidianas
repassage|sustantivo masculino|/ʁə.pa.saʒ/|re-pa-SAZH|planchado|Acción de planchar.|Le repassage prend du temps.|El planchado toma tiempo.|tareas cotidianas
élu|sustantivo masculino|/e.ly/|e-LÜ|autoridad electa|Persona escogida por votos.|Les élus se réunissent à la mairie.|Las autoridades electas se reúnen en la municipalidad.|votación
campagne électorale|sustantivo femenino|/kɑ̃.paɲ e.lɛk.tɔ.ʁal/|cã-pañ e-lek-to-RAL|campaña electoral|Periodo para convencer a los votantes.|La campagne électorale dure un mois.|La campaña electoral dura un mes.|votación
référendum|sustantivo masculino|/ʁe.fe.ʁɛ̃.dɔm/|re-fe-rẽ-DOM|plebiscito|Consulta directa a los ciudadanos.|Le référendum aura lieu en mai.|El plebiscito será en mayo.|votación
abstention|sustantivo femenino|/ap.stɑ̃.sjɔ̃/|aps-tã-SIÕ|abstención|No participar en la votación.|L’abstention a baissé.|La abstención bajó.|votación
député|sustantivo masculino|/de.py.te/|de-pü-TE|diputado|Representante en el parlamento.|Le député répond aux questions.|El diputado responde las preguntas.|votación
sénateur|sustantivo masculino|/se.na.tœʁ/|se-na-TÖR|senador|Miembro del senado.|Le sénateur visite la région.|El senador visita la región.|votación
décorateur|sustantivo masculino|/de.kɔ.ʁa.tœʁ/|de-co-ra-TÖR|escenógrafo, decorador|Quien prepara el decorado.|Le décorateur peint une forêt.|El escenógrafo pinta un bosque.|teatro
projecteur|sustantivo masculino|/pʁɔ.ʒɛk.tœʁ/|pro-zhec-TÖR|foco de escenario|Luz potente dirigida.|Le projecteur suit l’actrice.|El foco sigue a la actriz.|teatro
dramaturge|sustantivo masculino|/dʁa.ma.tyʁʒ/|dra-ma-TÜRZH|dramaturgo|Autor de obras de teatro.|Ce dramaturge écrit des comédies.|Este dramaturgo escribe comedias.|teatro
monologue|sustantivo masculino|/mɔ.nɔ.lɔɡ/|mo-no-LOG|monólogo|Parlamento largo de un solo personaje.|Son monologue est émouvant.|Su monólogo es conmovedor.|teatro
guignol|sustantivo masculino|/ɡi.ɲɔl/|gui-ÑOL|teatro de títeres|Espectáculo con muñecos.|Les petits adorent le guignol.|A los pequeños les encantan los títeres.|teatro
marionnette|sustantivo femenino|/ma.ʁjɔ.nɛt/|ma-rio-NET|marioneta|Muñeco que se mueve para actuar.|La marionnette salue les enfants.|La marioneta saluda a los niños.|teatro
solfège|sustantivo masculino|/sɔl.fɛʒ/|sol-FEZH|solfeo|Aprendizaje de la lectura musical.|Elle étudie le solfège.|Ella estudia solfeo.|música
corde|sustantivo femenino|/kɔʁd/|CORD|cuerda|Hilo que vibra o sirve para atar.|Une corde de la guitare est cassée.|Se cortó una cuerda de la guitarra.|música
clarinette|sustantivo femenino|/kla.ʁi.nɛt/|cla-ri-NET|clarinete|Instrumento de viento de madera.|Il joue de la clarinette.|Él toca el clarinete.|música
accordéon|sustantivo masculino|/a.kɔʁ.de.ɔ̃/|a-cor-de-Õ|acordeón|Instrumento con fuelle y teclas.|L’accordéon anime la fête.|El acordeón anima la fiesta.|música
chœur|sustantivo masculino|/kœʁ/|CÖR|coro|Conjunto que canta.|Le chœur entre sur scène.|El coro sale a escena.|música
harmonie|sustantivo femenino|/aʁ.mɔ.ni/|ar-mo-NI|armonía|Combinación agradable de sonidos o personas.|Les voix sont en harmonie.|Las voces están en armonía.|música
rivage|sustantivo masculino|/ʁi.vaʒ/|ri-VAZH|orilla del mar|Borde de tierra junto al agua.|Nous marchons le long du rivage.|Caminamos por la orilla.|montaña y mar
écume|sustantivo femenino|/e.kym/|e-CÜM|espuma del mar|Burbujas blancas de las olas.|L’écume couvre les rochers.|La espuma cubre las rocas.|montaña y mar
dune|sustantivo femenino|/dyn/|DÜN|duna|Montículo de arena.|La dune change avec le vent.|La duna cambia con el viento.|montaña y mar
péninsule|sustantivo femenino|/pe.nɛ̃.syl/|pe-nẽ-SÜL|península|Tierra rodeada de agua casi por completo.|La péninsule avance dans la mer.|La península se adentra en el mar.|montaña y mar
détroit|sustantivo masculino|/de.tʁwa/|de-TRUA|estrecho|Paso angosto de mar entre dos tierras.|Le détroit de Magellan est célèbre.|El estrecho de Magallanes es famoso.|montaña y mar
ravin|sustantivo masculino|/ʁa.vɛ̃/|ra-VẼ|quebrada|Valle estrecho y profundo.|Le sentier longe un ravin.|El sendero bordea una quebrada.|montaña y mar
fiabilité|sustantivo femenino|/fja.bi.li.te/|fia-bi-li-TE|fiabilidad|Cualidad de aquello en que se puede confiar.|On vérifie la fiabilité du site.|Verificamos la fiabilidad del sitio.|confianza
discrétion|sustantivo femenino|/dis.kʁe.sjɔ̃/|dis-cre-SIÕ|discreción|Capacidad de guardar reserva.|Compte sur ma discrétion.|Cuenta con mi discreción.|confianza
engagement|sustantivo masculino|/ɑ̃.ɡaʒ.mɑ̃/|ã-gazh-MÃ|compromiso|Obligación que se asume.|Il respecte son engagement.|Él cumple su compromiso.|confianza
usager|sustantivo masculino|/y.za.ʒe/|ü-za-ZHE|usuario de un servicio|Persona que usa un servicio.|L’usager attend à l’accueil.|El usuario espera en la recepción.|empresa
chiffre d’affaires|sustantivo masculino|/ʃifʁ da.fɛʁ/|shifr da-FER|volumen de ventas|Total vendido en un periodo.|Le chiffre d’affaires augmente.|Las ventas aumentan.|empresa
facture|sustantivo femenino|/fak.tyʁ/|fac-TÜR|factura, boleta|Documento con lo que se debe pagar.|La facture arrive par courriel.|La factura llega por correo.|empresa
devis|sustantivo masculino|/də.vi/|de-VI|presupuesto, cotización|Cálculo del precio antes de un trabajo.|Le plombier envoie un devis.|El gasfíter envía una cotización.|empresa
stock|sustantivo masculino|/stɔk/|STOK|existencias|Productos guardados para vender.|Le stock est presque vide.|Las existencias están casi agotadas.|empresa
personnel|sustantivo masculino|/pɛʁ.sɔ.nɛl/|per-so-NEL|personal|Conjunto de trabajadores.|Le personnel fait une pause.|El personal hace una pausa.|empresa
gérant|sustantivo masculino|/ʒe.ʁɑ̃/|zhe-RÃ|encargado, gerente|Quien administra un negocio.|Le gérant ouvre le magasin.|El encargado abre la tienda.|empresa
franc|adjetivo|/fʁɑ̃/|FRÃ|franco|Que dice lo que piensa; en femenino es franche.|Il est franc avec nous.|Él es franco con nosotros.|carácter
sournois|adjetivo|/suʁ.nwa/|sur-NUA|solapado|Que actúa a escondidas para dañar.|Ce personnage est sournois.|Este personaje es solapado.|carácter
persévérant|adjetivo|/pɛʁ.se.ve.ʁɑ̃/|per-se-ve-RÃ|perseverante|Que no se rinde.|Elle est persévérante.|Ella es perseverante.|carácter
débrouillard|adjetivo|/de.bʁu.jaʁ/|de-bru-YAR|ingenioso, que se las arregla|Que sabe resolver solo.|Mon frère est débrouillard.|Mi hermano se las arregla solo.|carácter
maniaque|adjetivo|/ma.njak/|ma-NIAK|maniático|Demasiado atento a los detalles.|Il est maniaque avec ses livres.|Es maniático con sus libros.|carácter
insouciant|adjetivo|/ɛ̃.su.sjɑ̃/|ẽ-su-SIÃ|despreocupado|Que no se inquieta.|Il avait l’air insouciant.|Se veía despreocupado.|carácter
jovial|adjetivo|/ʒɔ.vjal/|zho-VIAL|jovial|Alegre y amable.|Notre voisin est jovial.|Nuestro vecino es jovial.|carácter
embarquement|sustantivo masculino|/ɑ̃.baʁ.kə.mɑ̃/|ã-bar-ke-MÃ|embarque|Momento de subir al avión o barco.|L’embarquement commence.|Comienza el embarque.|viajes
atterrissage|sustantivo masculino|/a.te.ʁi.saʒ/|a-te-ri-SAZH|aterrizaje|Llegada de un avión al suelo.|L’atterrissage est doux.|El aterrizaje es suave.|viajes
circuit|sustantivo masculino|/siʁ.kɥi/|sir-CÜI|recorrido turístico|Ruta organizada con varias paradas.|Le circuit passe par trois villes.|El recorrido pasa por tres ciudades.|viajes
croisiériste|sustantivo masculino|/kʁwa.zje.ʁist/|crua-zie-RIST|pasajero de crucero|Turista que viaja en crucero.|Chaque croisiériste descend au port.|Cada pasajero baja en el puerto.|viajes
routard|sustantivo masculino|/ʁu.taʁ/|ru-TAR|mochilero|Viajero con poco dinero y mochila.|Un routard demande son chemin.|Un mochilero pregunta el camino.|viajes
carburant|sustantivo masculino|/kaʁ.by.ʁɑ̃/|car-bü-RÃ|combustible|Sustancia que hace funcionar el motor.|Le carburant coûte cher.|El combustible es caro.|auto
capot|sustantivo masculino|/ka.po/|ca-PO|capó|Tapa del motor.|Il ouvre le capot.|Él abre el capó.|auto
portière|sustantivo femenino|/pɔʁ.tjɛʁ/|por-TIER|puerta del auto|Puerta de un vehículo.|Ferme bien la portière.|Cierra bien la puerta del auto.|auto
pare-chocs|sustantivo masculino|/paʁ.ʃɔk/|par-SHOK|parachoques|Pieza que amortigua golpes.|Le pare-chocs est rayé.|El parachoques está rayado.|auto
embrayage|sustantivo masculino|/ɑ̃.bʁɛ.jaʒ/|ã-bre-YAZH|embrague|Pedal que permite cambiar de marcha.|L’embrayage est dur.|El embrague está duro.|auto
crevaison|sustantivo femenino|/kʁə.vɛ.zɔ̃/|cre-ve-ZÕ|pinchazo|Rotura de un neumático.|Une crevaison nous retarde.|Un pinchazo nos atrasa.|auto
automobiliste|sustantivo masculino|/ɔ.tɔ.mɔ.bi.list/|o-to-mo-bi-LIST|automovilista|Persona que maneja un auto.|L’automobiliste freine à temps.|El automovilista frena a tiempo.|auto
femme de chambre|sustantivo femenino|/fam də ʃɑ̃bʁ/|fam de SHÃBR|camarera de piso|Mujer que ordena las habitaciones.|La femme de chambre change les draps.|La camarera cambia las sábanas.|hotel
hall|sustantivo masculino|/ol/|OL|vestíbulo|Sala de entrada.|Attendez dans le hall.|Espere en el vestíbulo.|hotel
demi-pension|sustantivo femenino|/də.mi.pɑ̃.sjɔ̃/|de-mi-pã-SIÕ|media pensión|Alojamiento con desayuno y una comida.|Nous choisissons la demi-pension.|Elegimos media pensión.|hotel
gîte|sustantivo masculino|/ʒit/|ZHIT|casa rural de alquiler|Alojamiento sencillo en el campo.|Nous louons un gîte.|Arrendamos una casa rural.|hotel
couette|sustantivo femenino|/kwɛt/|CUET|plumón, edredón|Cobertor grueso y relleno para la cama.|La couette de l’hôtel est très chaude.|El plumón del hotel es muy abrigado.|hotel
réfutation|sustantivo femenino|/ʁe.fy.ta.sjɔ̃/|re-fü-ta-SIÕ|refutación|Respuesta que demuestra un error.|Sa réfutation est précise.|Su refutación es precisa.|opinión y argumentación
prise de position|sustantivo femenino|/pʁiz də po.zi.sjɔ̃/|priz de po-zi-SIÕ|toma de posición|Declaración de lo que se defiende.|Sa prise de position surprend.|Su postura sorprende.|opinión y argumentación
subjectif|adjetivo|/syb.ʒɛk.tif/|süb-zhec-TIF|subjetivo|Que depende de quien opina.|Le goût est subjectif.|El gusto es subjetivo.|opinión y argumentación
contestable|adjetivo|/kɔ̃.tɛs.tabl/|cõ-tes-TABL|cuestionable|Que se puede discutir.|Ce chiffre est contestable.|Esa cifra es cuestionable.|opinión y argumentación
vraisemblable|adjetivo|/vʁɛ.sɑ̃.blabl/|vre-sã-BLABL|verosímil|Que parece verdadero.|Son excuse est vraisemblable.|Su excusa es verosímil.|opinión y argumentación
"""

VERBOS = """
diffuser|/di.fy.ze/|il a diffusé|difundió|difundir|difunde|Transmitir o hacer circular.|La chaîne diffuse un documentaire.|El canal transmite un documental.
informer|/ɛ̃.fɔʁ.me/|il a informé|informó|informar|informa|Dar noticias o datos.|Le journal informe les habitants.|El diario informa a los habitantes.
zapper|/za.pe/|il a zappé|hizo zapping|hacer zapping|hace zapping|Cambiar de canal a cada rato.|Mon frère zappe sans arrêt.|Mi hermano cambia de canal sin parar.
filmer|/fil.me/|il a filmé|filmó|filmar|filma|Grabar imágenes en video.|Elle filme le défilé.|Ella filma el desfile.
interviewer|/ɛ̃.tɛʁ.vju.ve/|il a interviewé|entrevistó|entrevistar|entrevista|Hacer preguntas a alguien para un medio.|Le journaliste interviewe la maire.|El periodista entrevista a la alcaldesa.
censurer|/sɑ̃.sy.ʁe/|il a censuré|censuró|censurar|censura|Prohibir que algo se difunda.|Ce régime censure la presse.|Ese régimen censura la prensa.
dénoncer|/de.nɔ̃.se/|il a dénoncé|denunció|denunciar|denuncia|Hacer público algo malo.|L’article dénonce la corruption.|El artículo denuncia la corrupción.
s’informer|/sɛ̃.fɔʁ.me/|il s’est informé|se informó|informarse|se informa|Buscar noticias o datos.|Il s’informe sur internet.|Él se informa en internet.
donner un coup de main|/dɔ.ne œ̃ ku də mɛ̃/|il a donné un coup de main|echó una mano|echar una mano|echa una mano|Ayudar en algo concreto.|Elle donne un coup de main à la cantine.|Ella echa una mano en el casino.
s’enrichir|/sɑ̃.ʁi.ʃiʁ/|il s’est enrichi|se enriqueció|enriquecerse|se enriquece|Volverse más rico en dinero o saber.|On s’enrichit en lisant.|Uno se enriquece leyendo.
s’appauvrir|/sa.po.vʁiʁ/|il s’est appauvri|se empobreció|empobrecerse|se empobrece|Volverse más pobre.|Le sol s’appauvrit sans soin.|El suelo se empobrece sin cuidado.
posséder|/pɔ.se.de/|il a possédé|poseyó|poseer|posee|Tener algo como propio.|Il possède une petite ferme.|Él posee una pequeña granja.
mendier|/mɑ̃.dje/|il a mendié|mendigó|mendigar|mendiga|Pedir limosna.|Personne ne devrait mendier.|Nadie debería mendigar.
distribuer|/dis.tʁi.bɥe/|il a distribué|distribuyó|distribuir|distribuye|Repartir entre varias personas.|Il distribue des repas.|Él reparte comidas.
développer|/dev.lɔ.pe/|il a développé|desarrolló|desarrollar|desarrolla|Hacer crecer o avanzar.|Le sport développe la confiance.|El deporte desarrolla la confianza.
progresser|/pʁɔ.ɡʁe.se/|il a progressé|progresó|progresar|progresa|Avanzar y mejorar.|Elle progresse en français.|Ella progresa en francés.
investir|/ɛ̃.vɛs.tiʁ/|il a investi|invirtió|invertir|invierte|Poner dinero o esfuerzo para obtener un resultado.|La ville investit dans les écoles.|La ciudad invierte en las escuelas.
cultiver|/kyl.ti.ve/|il a cultivé|cultivó|cultivar|cultiva|Trabajar la tierra para producir.|Mon grand-père cultive des tomates.|Mi abuelo cultiva tomates.
élever|/el.ve/|il a élevé|crió|criar|cría|Cuidar animales o niños mientras crecen.|Il élève des poules.|Él cría gallinas.
chasser|/ʃa.se/|il a chassé|cazó|cazar|caza|Perseguir animales para atraparlos.|Le renard chasse la nuit.|El zorro caza de noche.
aboyer|/a.bwa.je/|il a aboyé|ladró|ladrar|ladra|Sonido que hace el perro.|Le chien aboie devant la porte.|El perro ladra frente a la puerta.
mordre|/mɔʁdʁ/|il a mordu|mordió|morder|muerde|Apretar con los dientes.|Ce chiot mord les chaussures.|Este cachorro muerde los zapatos.
ramper|/ʁɑ̃.pe/|il a rampé|reptó|reptar|repta|Avanzar arrastrando el cuerpo.|Le serpent rampe sur le sable.|La serpiente repta por la arena.
apprivoiser|/a.pʁi.vwa.ze/|il a apprivoisé|domesticó|domesticar|domestica|Lograr que un animal no tema a las personas.|Le garçon apprivoise un lapin.|El niño domestica un conejo.
ravager|/ʁa.va.ʒe/|il a ravagé|arrasó|arrasar|arrasa|Destruir por completo.|Le feu ravage la forêt.|El fuego arrasa el bosque.
secourir|/sə.ku.ʁiʁ/|il a secouru|socorrió|socorrer|socorre|Ayudar a quien está en peligro.|Le pompier secourt un enfant.|El bombero socorre a un niño.
survivre|/syʁ.vivʁ/|il a survécu|sobrevivió|sobrevivir|sobrevive|Seguir vivo tras un peligro.|Le chat survit à l’incendie.|El gato sobrevive al incendio.
reconstruire|/ʁə.kɔ̃s.tʁɥiʁ/|il a reconstruit|reconstruyó|reconstruir|reconstruye|Volver a construir.|Le village reconstruit son école.|El pueblo reconstruye su escuela.
déborder|/de.bɔʁ.de/|il a débordé|se desbordó|desbordarse|se desborda|Salirse un líquido de sus límites.|La rivière déborde après la pluie.|El río se desborda tras la lluvia.
exploser|/ɛks.plo.ze/|il a explosé|explotó|explotar|explota|Estallar con fuerza.|Le ballon explose.|El globo explota.
menacer|/mə.na.se/|il a menacé|amenazó|amenazar|amenaza|Anunciar un peligro o daño.|La sécheresse menace les cultures.|La sequía amenaza los cultivos.
célébrer|/se.le.bʁe/|il a célébré|celebró|celebrar|celebra|Festejar un hecho importante.|La famille célèbre un anniversaire.|La familia celebra un aniversario.
se marier|/sə ma.ʁje/|il s’est marié|se casó|casarse|se casa|Unirse en matrimonio.|Mon cousin se marie en avril.|Mi primo se casa en abril.
trinquer|/tʁɛ̃.ke/|il a trinqué|brindó|brindar|brinda|Chocar los vasos para celebrar.|On trinque à ta réussite.|Brindamos por tu éxito.
se réunir|/sə ʁe.y.niʁ/|il s’est réuni|se reunió|reunirse|se reúne|Juntarse en un mismo lugar.|Le club se réunit le jeudi.|El club se reúne los jueves.
tromper|/tʁɔ̃.pe/|il a trompé|engañó|engañar|engaña|Hacer creer algo falso.|Cette publicité trompe le client.|Esta publicidad engaña al cliente.
trahir|/tʁa.iʁ/|il a trahi|traicionó|traicionar|traiciona|Faltar a la confianza.|Il ne trahit jamais ses amis.|Él nunca traiciona a sus amigos.
tricher|/tʁi.ʃe/|il a triché|hizo trampa|hacer trampa|hace trampa|No respetar las reglas para ganar.|Qui triche perd la confiance.|Quien hace trampa pierde la confianza.
dissimuler|/di.si.my.le/|il a dissimulé|disimuló|disimular|disimula|Ocultar algo.|Il dissimule sa déception.|Él disimula su decepción.
révéler|/ʁe.ve.le/|il a révélé|reveló|revelar|revela|Dar a conocer algo oculto.|La lettre révèle la vérité.|La carta revela la verdad.
vérifier|/ve.ʁi.fje/|il a vérifié|verificó|verificar|verifica|Comprobar que algo es cierto.|Elle vérifie la source.|Ella verifica la fuente.
se rappeler|/sə ʁa.ple/|il s’est rappelé|se acordó|acordarse|se acuerda|Traer algo a la memoria.|Je me rappelle son visage.|Me acuerdo de su cara.
évoquer|/e.vɔ.ke/|il a évoqué|evocó|evocar|evoca|Traer a la mente o mencionar.|Cette chanson évoque l’été.|Esta canción evoca el verano.
retenir|/ʁət.niʁ/|il a retenu|retuvo, memorizó|retener|retiene|Guardar en la memoria o detener.|Il retient vite les dates.|Él memoriza rápido las fechas.
commémorer|/kɔ.me.mɔ.ʁe/|il a commémoré|conmemoró|conmemorar|conmemora|Recordar con un acto público.|Le pays commémore ses héros.|El país conmemora a sus héroes.
mémoriser|/me.mɔ.ʁi.ze/|il a mémorisé|memorizó|memorizar|memoriza|Aprender de memoria.|Elle mémorise le poème.|Ella memoriza el poema.
téléphoner|/te.le.fɔ.ne/|il a téléphoné|telefoneó|telefonear|telefonea|Llamar por teléfono.|Je téléphone à ma tante.|Llamo por teléfono a mi tía.
décrocher|/de.kʁɔ.ʃe/|il a décroché|contestó el teléfono|descolgar|descuelga|Levantar el auricular o aceptar la llamada.|Elle décroche à la troisième sonnerie.|Ella contesta al tercer timbrazo.
rappeler|/ʁa.ple/|il a rappelé|volvió a llamar|volver a llamar|vuelve a llamar|Llamar de nuevo.|Je te rappelle dans une heure.|Te vuelvo a llamar en una hora.
composer|/kɔ̃.po.ze/|il a composé|marcó, compuso|marcar, componer|marca|Marcar un número o crear una obra.|Compose le numéro des secours.|Marca el número de emergencia.
joindre|/ʒwɛ̃dʁ/|il a joint|contactó|contactar, adjuntar|contacta|Lograr hablar con alguien.|On peut me joindre le soir.|Pueden contactarme en la noche.
sonner|/sɔ.ne/|il a sonné|sonó|sonar|suena|Producir un timbre.|Le téléphone sonne en classe.|El teléfono suena en clase.
patienter|/pa.sjɑ̃.te/|il a patienté|esperó|esperar con paciencia|espera|Aguardar sin enojarse.|Veuillez patienter un instant.|Espere un momento, por favor.
capter|/kap.te/|il a capté|captó señal|captar|capta|Recibir una señal.|Ici, mon portable capte mal.|Aquí mi celular tiene mala señal.
frissonner|/fʁi.sɔ.ne/|il a frissonné|se estremeció|estremecerse|se estremece|Temblar de frío o miedo.|Elle frissonne dans le noir.|Ella se estremece en la oscuridad.
sursauter|/syʁ.so.te/|il a sursauté|se sobresaltó|sobresaltarse|se sobresalta|Dar un salto por la sorpresa.|Il sursaute au bruit de la porte.|Se sobresalta con el ruido de la puerta.
hurler|/yʁ.le/|il a hurlé|aulló, gritó|aullar, gritar|grita|Gritar muy fuerte.|Le loup hurle à la lune.|El lobo aúlla a la luna.
s’enfuir|/sɑ̃.fɥiʁ/|il s’est enfui|huyó|huir|huye|Escapar rápidamente.|Le voleur s’enfuit.|El ladrón huye.
se cacher|/sə ka.ʃe/|il s’est caché|se escondió|esconderse|se esconde|Ponerse donde no lo vean.|Le chat se cache sous le lit.|El gato se esconde bajo la cama.
redouter|/ʁə.du.te/|il a redouté|temió|temer|teme|Tener miedo de algo que puede pasar.|Il redoute l’examen oral.|Él teme el examen oral.
bâtir|/ba.tiʁ/|il a bâti|edificó|edificar|edifica|Levantar una construcción.|On bâtit une nouvelle bibliothèque.|Están edificando una biblioteca nueva.
restaurer|/ʁɛs.tɔ.ʁe/|il a restauré|restauró|restaurar|restaura|Reparar algo antiguo.|La mairie restaure la façade.|La municipalidad restaura la fachada.
démolir|/de.mɔ.liʁ/|il a démoli|demolió|demoler|demuele|Echar abajo una construcción.|On démolit le vieux hangar.|Demuelen el galpón viejo.
concevoir|/kɔ̃s.vwaʁ/|il a conçu|concibió, diseñó|concebir|concibe|Idear un proyecto.|L’architecte conçoit un musée.|El arquitecto diseña un museo.
aménager|/a.me.na.ʒe/|il a aménagé|acondicionó|acondicionar|acondiciona|Preparar un espacio para usarlo.|Ils aménagent le grenier.|Ellos acondicionan el entretecho.
percer|/pɛʁ.se/|il a percé|perforó|perforar|perfora|Hacer un agujero.|Il perce le mur.|Él perfora el muro.
s’échauffer|/se.ʃo.fe/|il s’est échauffé|calentó los músculos|hacer calentamiento|hace calentamiento|Preparar el cuerpo antes del deporte.|On s’échauffe avant le match.|Calentamos antes del partido.
vaincre|/vɛ̃kʁ/|il a vaincu|venció|vencer|vence|Derrotar a un rival.|Elle vainc sa rivale en finale.|Ella vence a su rival en la final.
marquer|/maʁ.ke/|il a marqué|anotó|marcar, anotar|anota|Hacer un punto o señal.|Il marque un but.|Él marca un gol.
siffler|/si.fle/|il a sifflé|silbó|silbar|silba|Hacer un sonido agudo con la boca o un pito.|L’arbitre siffle la fin.|El árbitro pita el final.
concourir|/kɔ̃.ku.ʁiʁ/|il a concouru|compitió|competir|compite|Participar en una competencia.|Elle concourt pour la médaille.|Ella compite por la medalla.
skier|/skje/|il a skié|esquió|esquiar|esquía|Deslizarse con esquís.|Nous skions dans la cordillère.|Esquiamos en la cordillera.
escalader|/ɛs.ka.la.de/|il a escaladé|escaló|escalar|escala|Subir usando manos y pies.|Il escalade un rocher.|Él escala una roca.
épousseter|/e.pus.te/|il a épousseté|desempolvó|quitar el polvo|quita el polvo|Limpiar el polvo.|Elle époussette les étagères.|Ella quita el polvo de las repisas.
frotter|/fʁɔ.te/|il a frotté|restregó|restregar|restriega|Pasar con fuerza una cosa sobre otra.|Frotte bien la casserole.|Restriega bien la olla.
étendre|/e.tɑ̃dʁ/|il a étendu|tendió|tender|tiende|Colgar o extender algo.|J’étends le linge au soleil.|Tiendo la ropa al sol.
vider|/vi.de/|il a vidé|vació|vaciar|vacía|Sacar todo el contenido.|Il vide la poubelle.|Él vacía el basurero.
coudre|/kudʁ/|il a cousu|cosió|coser|cose|Unir tela con hilo.|Ma mère coud un bouton.|Mi mamá cose un botón.
tondre|/tɔ̃dʁ/|il a tondu|cortó el césped|cortar el césped|corta el césped|Cortar pasto o lana.|Mon père tond la pelouse.|Mi papá corta el césped.
voter|/vɔ.te/|il a voté|votó|votar|vota|Elegir en una elección.|Elle vote pour la première fois.|Ella vota por primera vez.
élire|/e.liʁ/|il a élu|eligió|elegir por votación|elige|Escoger a alguien con votos.|La classe élit son délégué.|El curso elige a su delegado.
se présenter|/sə pʁe.zɑ̃.te/|il s’est présenté|se postuló|presentarse|se presenta|Ofrecerse como candidato o decir quién es.|Il se présente aux élections.|Él se presenta a las elecciones.
gouverner|/ɡu.vɛʁ.ne/|il a gouverné|gobernó|gobernar|gobierna|Dirigir un país o ciudad.|Celui qui gouverne doit écouter.|Quien gobierna debe escuchar.
abolir|/a.bɔ.liʁ/|il a aboli|abolió|abolir|abole|Eliminar una ley o costumbre.|Le pays abolit cette règle.|El país elimina esa norma.
répartir|/ʁe.paʁ.tiʁ/|il a réparti|repartió|repartir|reparte|Dividir y asignar.|Le professeur répartit les rôles.|El profesor reparte los papeles.
mimer|/mi.me/|il a mimé|hizo mímica|hacer mímica|hace mímica|Representar con gestos.|Il mime un animal.|Él imita un animal con gestos.
interpréter|/ɛ̃.tɛʁ.pʁe.te/|il a interprété|interpretó|interpretar|interpreta|Actuar un papel o tocar una obra.|Elle interprète la reine.|Ella interpreta a la reina.
improviser|/ɛ̃.pʁɔ.vi.ze/|il a improvisé|improvisó|improvisar|improvisa|Hacer algo sin prepararlo.|Le comédien improvise une réplique.|El actor improvisa una línea.
applaudir|/a.plo.diʁ/|il a applaudi|aplaudió|aplaudir|aplaude|Dar palmadas para felicitar.|Le public applaudit longtemps.|El público aplaude largo rato.
répéter un rôle|/ʁe.pe.te œ̃ ʁol/|il a répété un rôle|ensayó un papel|ensayar un papel|ensaya un papel|Practicar antes de actuar.|Elle répète un rôle chaque soir.|Ella ensaya un papel cada noche.
accorder|/a.kɔʁ.de/|il a accordé|afinó, concedió|afinar, conceder|afina|Ajustar el tono de un instrumento.|Il accorde sa guitare.|Él afina su guitarra.
fredonner|/fʁə.dɔ.ne/|il a fredonné|tarareó|tararear|tararea|Cantar sin palabras y bajito.|Elle fredonne un air.|Ella tararea una melodía.
naviguer|/na.vi.ɡe/|il a navigué|navegó|navegar|navega|Viajar por agua o por internet.|Le bateau navigue vers le sud.|El barco navega hacia el sur.
couler|/ku.le/|il a coulé|se hundió, fluyó|hundirse, fluir|se hunde|Irse al fondo o correr un líquido.|Le vieux bateau coule.|El barco viejo se hunde.
flotter|/flɔ.te/|il a flotté|flotó|flotar|flota|Mantenerse sobre el agua.|La bouée flotte sur la mer.|La boya flota en el mar.
gravir|/ɡʁa.viʁ/|il a gravi|ascendió|ascender|asciende|Subir con esfuerzo.|Ils gravissent la colline.|Ellos suben la colina.
se fier|/sə fje/|il s’est fié|se fió|fiarse|se fía|Confiar en alguien o algo.|Je me fie à ton avis.|Me fío de tu opinión.
confier|/kɔ̃.fje/|il a confié|confió|confiar algo|confía|Entregar algo al cuidado de otro.|Elle me confie son secret.|Ella me confía su secreto.
soupçonner|/sup.sɔ.ne/|il a soupçonné|sospechó|sospechar|sospecha|Creer sin prueba que alguien hizo algo.|Il soupçonne une erreur.|Él sospecha un error.
embaucher|/ɑ̃.bo.ʃe/|il a embauché|contrató|contratar|contrata|Dar empleo.|L’atelier embauche deux jeunes.|El taller contrata a dos jóvenes.
licencier|/li.sɑ̃.sje/|il a licencié|despidió|despedir del trabajo|despide|Terminar el contrato de alguien.|L’usine licencie des ouvriers.|La fábrica despide obreros.
diriger|/di.ʁi.ʒe/|il a dirigé|dirigió|dirigir|dirige|Estar al mando.|Elle dirige une petite entreprise.|Ella dirige una pequeña empresa.
fournir|/fuʁ.niʁ/|il a fourni|suministró|suministrar|suministra|Entregar lo necesario.|Il fournit le pain à l’école.|Él abastece de pan a la escuela.
gérer|/ʒe.ʁe/|il a géré|administró|administrar|administra|Organizar recursos.|Il gère bien son temps.|Él administra bien su tiempo.
se comporter|/sə kɔ̃.pɔʁ.te/|il s’est comporté|se comportó|comportarse|se comporta|Actuar de cierta manera.|Il se comporte avec respect.|Él se comporta con respeto.
se vanter|/sə vɑ̃.te/|il s’est vanté|se jactó|presumir|presume|Alabarse a sí mismo.|Il se vante de ses notes.|Él presume de sus notas.
bouder|/bu.de/|il a boudé|puso mala cara|enfurruñarse|se enfurruña|Mostrar enojo callando.|Le petit boude dans son coin.|El pequeño se enfurruña en su rincón.
séjourner|/se.ʒuʁ.ne/|il a séjourné|se alojó|hospedarse|se hospeda|Quedarse un tiempo en un lugar.|Nous séjournons à Arica.|Nos quedamos en Arica.
héberger|/e.bɛʁ.ʒe/|il a hébergé|alojó|alojar|aloja|Dar techo a alguien.|Mon oncle nous héberge.|Mi tío nos aloja.
doubler|/du.ble/|il a doublé|adelantó, duplicó|adelantar|adelanta|Pasar a otro vehículo.|Le camion ne peut pas doubler ici.|El camión no puede adelantar aquí.
klaxonner|/klak.sɔ.ne/|il a klaxonné|tocó la bocina|tocar la bocina|toca la bocina|Hacer sonar la bocina.|Le chauffeur klaxonne.|El chofer toca la bocina.
ralentir|/ʁa.lɑ̃.tiʁ/|il a ralenti|redujo la velocidad|reducir la velocidad|reduce la velocidad|Ir más lento.|Ralentis près de l’école.|Reduce la velocidad cerca de la escuela.
accélérer|/ak.se.le.ʁe/|il a accéléré|aceleró|acelerar|acelera|Ir más rápido.|La moto accélère.|La moto acelera.
stationner|/sta.sjɔ.ne/|il a stationné|estacionó|estacionar|estaciona|Dejar un vehículo detenido.|On ne peut pas stationner ici.|No se puede estacionar aquí.
remorquer|/ʁə.mɔʁ.ke/|il a remorqué|remolcó|remolcar|remolca|Arrastrar un vehículo con otro.|Il remorque la voiture en panne.|Él remolca el auto averiado.
argumenter|/aʁ.ɡy.mɑ̃.te/|il a argumenté|argumentó|argumentar|argumenta|Dar razones para defender una idea.|Elle argumente avec calme.|Ella argumenta con calma.
justifier|/ʒys.ti.fje/|il a justifié|justificó|justificar|justifica|Explicar el porqué.|Justifie ta réponse.|Justifica tu respuesta.
réfuter|/ʁe.fy.te/|il a réfuté|refutó|refutar|refuta|Demostrar que una idea es falsa.|Il réfute cet argument.|Él refuta ese argumento.
objecter|/ɔb.ʒɛk.te/|il a objecté|objetó|objetar|objeta|Oponer una razón.|Elle objecte que c’est trop cher.|Ella objeta que es demasiado caro.
conclure|/kɔ̃.klyʁ/|il a conclu|concluyó|concluir|concluye|Terminar con una idea final.|Il conclut son exposé.|Él concluye su exposición.
admettre|/ad.mɛtʁ/|il a admis|admitió|admitir|admite|Reconocer que algo es cierto.|J’admets mon erreur.|Admito mi error.
débattre|/de.batʁ/|il a débattu|debatió|debatir|debate|Discutir ideas con orden.|La classe débat sur la télévision.|El curso debate sobre la televisión.
"""

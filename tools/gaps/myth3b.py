# myth3b.py : Religion, round 3. Same pattern as myth2b.py; SU2 gives a sub-branch to events that existed before
import json
R='https://www.ebsco.com/research-starters/';B=R+'religion-and-philosophy/';H=R+'history/';L=R+'literature-and-writing/';S=R+'social-sciences-and-humanities/'
E=[];SU={'REL-2101':'North America','REL-2350':'North America','REL-2372':'China'};MY=[];AP=" The year is approximate."
def m(i,sub,t,f,y,s,n,c='CE',myth=0):
    k='REL-%04d'%i;E.append(('religion',k,t,f,str(y),c,s,n))
    if sub: SU[k]=sub
    if myth: MY.append(k)
GR='Greece and Rome';NA='North America'
m(1545,'',"Maya bring offerings to a sacred well","",900,"https://whc.unesco.org/en/list/483/; "+R+"architecture/building-chichen-itza","Chichen Itza in Mexico grew up beside deep natural wells. The Maya threw gifts into the largest one, and sometimes people too. A pyramid there honours Kukulcan, the Feathered Serpent."+AP)
m(1553,'',"Pueblo people gather at Chaco Canyon","",1050,"https://whc.unesco.org/en/list/353/","Great stone houses in the desert of New Mexico were a centre for ceremonies and trade. Straight roads led to them from far away. Pueblo peoples of today see the canyon as a place of their ancestors."+AP)
m(2252,'',"Gerald Gardner makes Wicca public","Gerald Gardner",1954,"https://www.open.edu/openlearn/history-the-arts/a-spiritual-revolution-wicca-and-religious-change-the-1960s/content-section-3.1; "+S+"wicca","Three years after Britain ended its law against witchcraft, Gardner published a book on a religion of witches. Wicca honours a goddess, a god and nature. He called it ancient; historians see it as new.")
# mythology
m(1044,'Ancient Egypt',"Horus and Seth fight for the throne","Horus, Seth",1150,"https://thesaurus-linguae-aegyptiae.de/object/PFIR2QNITBAPFHZWS7CH4B2GBA; "+B+"horus-deity","After Osiris is murdered, his son Horus and his brother Seth both want to be king. The gods argue for years while the two compete, and Horus wins. Each living pharaoh was seen as Horus."+AP,'BCE',1)
m(1095,GR,"Perseus cuts off Medusa's head","Perseus, Medusa",700,B+"perseus-and-medusa","Anyone who looks at Medusa, a woman with snakes for hair, turns to stone. Perseus looks only at her reflection in his shield. The story was known by this time, and later writers added much to it."+AP,'BCE',1)
m(1192,'China',"Chang'e flies to the Moon","Chang'e, Yi, Liu An",139,S+"change-deity; "+L+"composition-huainanzi","The archer Yi is given a drink that lets people live for ever. His wife Chang'e takes it and rises to the Moon. An early version is in a book given to the emperor in this year. The Mid-Autumn Festival honours her.",'BCE',1)
m(1205,GR,"Orpheus looks back and loses Eurydice","Orpheus, Eurydice, Virgil",29,"https://dcc.dickinson.edu/node/32390; "+S+"orpheus-mythology","Orpheus sings so well that the rulers of the dead let him take his wife home, if he doesn't look back on the way. He does, and she is lost. Virgil's poem gave the old story the form we know.",'BCE',1)
m(1304,GR,"Theseus kills the Minotaur in the labyrinth","Theseus, Ariadne, Plutarch",100,B+"theseus-and-minotaur; "+H+"theseus-mythology","Young people from Athens are sent into a maze in Crete to be eaten by a monster, half man and half bull. Theseus kills it and finds his way out with Ariadne's thread. Plutarch retold the much older story."+AP,'CE',1)
m(1513,'Shinto',"Susanoo slays the eight-headed serpent","Susanoo, Kushinadahime",712,"https://d-museum.kokugakuin.ac.jp/eos/detail/?id=9729; https://www.nippon.com/en/japan-topics/b11204/susanoo-and-the-eight-headed-serpent-yamata-no-orochi.html","A serpent with eight heads eats a girl every year. The storm god Susanoo makes it drunk on rice wine and kills it. In its tail he finds a sword, later one of the three treasures of Japan's emperors.",'CE',1)
m(1573,'Celtic',"Cú Chulainn defends Ulster alone","Cú Chulainn, Medb",1100,"https://ria.ie/collections/manuscripts/irish-language-manuscripts/lebor-na-huidre-the-book-of-the-dun-cow; https://berkeley.pressbooks.pub/languagesofberkeley/chapter/old-middle-irish/","Queen Medb marches to steal a famous bull. A curse has made Ulster's men too weak to fight, so the young hero Cú Chulainn holds off her army alone. The oldest copy is in the Book of the Dun Cow."+AP,'CE',1)
m(1605,'Norse',"Dwarfs forge Thor's hammer","Loki, Thor, Snorri Sturluson",1220,B+"loki-and-dwarfs","Loki cuts off the golden hair of Thor's wife and must make up for it. He bets with dwarfs and, as a fly, disturbs them at work. So the hammer Mjölnir gets a short handle, but it is still the gods' best weapon."+AP,'CE',1)
m(1758,'Maya',"Hero twins outwit the lords of death","Hunahpu, Xbalanque",1555,L+"maya-hero-twins-hunahpu-and-xbalanque","The lords of the underworld call the twins to a ball game and set them deadly tests. The twins win by tricks and rise as the Sun and the Moon. The K'iche' Maya tell it in their book, the Popol Vuh."+AP,'CE',1)
m(1760,'Aztec',"Quetzalcoatl fetches bones to make people","Quetzalcoatl, Mictlantecuhtli",1558,B+"legend-fifth-sun-mesoamerican-myth; "+B+"aztec-creation-myth","The world has no people left. The Feathered Serpent goes down to the land of the dead to get the bones of those who lived before. The gods grind them, mix them with their blood, and new people come to life.",'CE',1)
m(1988,NA,"Sky Woman lands on the turtle's back","David Cusick",1827,B+"iroquois-creation-story; https://www.gutenberg.org/ebooks/57237","The Haudenosaunee (Iroquois) tell that a woman fell from the sky and a turtle caught her. Earth grew on its back into North America. David Cusick, a Tuscarora, was the first Native writer to print it.",'CE',1)
m(2037,'Slavic',"Archer hunts the shining Firebird","Alexander Afanasyev, Vasilisa",1855,L+"firebird-horse-power-and-princess-vasilissa","A young archer picks up a golden feather, though his wise horse warns him. The tsar then wants the whole bird, and a princess too. The horse helps him, and the archer ends up as ruler."+AP,'CE',1)
m(2095,NA,"Sedna becomes mother of sea animals","Sedna, Franz Boas",1888,B+"sedna-goddess-sea; https://www.encyclopedia.com/environment/encyclopedias-almanacs-transcripts-and-maps/sedna","The Inuit of the Arctic tell of a girl thrown from her father's boat. Her fingers became seals, walruses and whales, and she rules them from the sea floor. If she is angry, hunters find nothing.",'CE',1)
m(2116,NA,"Navajo climb through worlds to this one","First Man, First Woman, Washington Matthews",1897,"https://open.maricopa.edu/worldmythologyvolume1godsandcreation/chapter/the-story-of-the-emergence-from-navajo-legends/; "+B+"navajo-creation-myth","The Navajo, or Diné, tell that their first people lived in worlds below. When there was quarrelling, they had to leave and climb up to the next, until they reached this one. This version was printed in 1897.",'CE',1)
m(2130,NA,"Raven steals light for the world","Raven, John Swanton",1904,"https://publicdomainreview.org/collection/tlingit-myths-and-texts-1909/; https://www.gutenberg.org/ebooks/78871","The Tlingit of Alaska tell that a rich man kept all light for himself. Raven had himself born as the man's grandson, cried until he was given it, and let out stars, moon and daylight. Written down in 1904.",'CE',1)
# history
m(1096,GR,"Secret rites at Eleusis promise hope","",600,B+"celebration-eleusinian-mysteries","At Eleusis near Athens, people were let into the mysteries of Demeter and her daughter. They hoped for a good life after death. They had to keep the rites secret, and we still don't know what they saw."+AP,'BCE')
m(1097,'Mesopotamia',"Priest slaps Babylon's king at New Year","",600,"https://www.asor.org/anetoday/2022/09/babylonian-festival-and-ritual-humiliation; "+B+"marduk","In spring the priests read the story of Marduk before his statue. The high priest took the king's crown, hit him on the cheek and made him swear that he had done no wrong. Then he got the crown back."+AP,'BCE')
m(1349,GR,"Emperor forbids worship of the old gods","Theodosius I",392,B+"theodosiuss-edicts-promote-christian-orthodoxy; "+R+"arts-and-entertainment/vestal-virgins","Theodosius, a Christian, banned all offerings to the Roman gods, even at home. Around this time temples closed and the holy fire that the Vestal Virgins had kept burning in Rome went out.")
m(1395,'Ancient Egypt',"Egypt's last great temple closed","Justinian",537,"https://hemed.univ-lemans.fr/cours2012/en/co/grain2_3.html; https://www.globalegyptianmuseum.org/glossary.aspx?id=295","On the island of Philae people still honoured Isis long after Egypt had become Christian. The emperor Justinian ended this, and the temple became a church. The last known hieroglyphs were carved there in 394."+AP)
m(1500,'Shinto',"Ise shrine rebuilt for the first time","Empress Jitō",690,"https://d-museum.kokugakuin.ac.jp/eos/detail/?id=9063; https://www.mlit.go.jp/tagengo-db/en/H30-00745.html","The shrine of the sun goddess Amaterasu at Ise is built anew next to the old one about every twenty years. So it is always both old and new, and each generation learns the craft.")
m(1558,'Norse',"Uppsala's temple to three gods described","Adam of Bremen",1076,"https://www.taylorfrancis.com/books/9780203023716/chapters/10.4324/9780203023716-7","The Christian writer Adam of Bremen told of a temple in Sweden with statues of Thor, Odin and Frey, and of great sacrifices there. He had not seen it himself, and scholars doubt some of what he wrote.")
m(1985,'Polynesia',"Hawaiians end their old religious laws","Kamehameha II, Kaʻahumanu, Keōpūolani",1819,"https://www.nps.gov/places/kamakahonu.htm; https://www.nps.gov/puhe/learn/historyculture/index.htm","Under the kapu laws men and women could not eat together, and breaking a law could mean death. The young king sat down to eat with the women, and the laws were over. Many temples were destroyed.")
m(2031,'Slavic',"Four-faced stone god pulled from a river","",1848,"https://ma.krakow.pl/en/tour/swiatowid-the-idol-from-zbruch/","In a dry summer a carved pillar over two metres tall came to light in the Zbruch, now in Ukraine. It may show Slavic gods from about the 800s, but nobody is sure. It stands in a museum in Kraków.")
m(2092,NA,"United States bans the Sun Dance","",1883,S+"sun-dance","Plains peoples such as the Lakota and Cheyenne met each summer to dance and pray for the good of all. New government rules made this a crime. People went on in secret until the rules were eased in 1934.")
m(2141,NA,"Native American Church founded","James Mooney",1918,"https://www.okhistory.org/publications/enc/entry?entry=NA015; "+B+"peyote-religion","Several peoples in Oklahoma prayed with peyote, a cactus that causes visions, and many of them were also Christian. When Congress wanted to ban it, they formed a legal church to protect their faith.")
m(2165,'Inca',"Cuzco brings back the festival of the Sun","Humberto Vidal Unda",1944,"https://andina.pe/ingles/noticia-perus-inti-raymi-how-this-festival-shapes-cuscos-identity-and-inspires-pride-1080933.aspx","The Spanish had banned Inti Raymi, the Inca feast of the Sun, in 1572. Almost four hundred years later people in Cuzco staged it again, using Garcilaso's old description. It is held every 24 June.")
m(2171,'Shinto',"Shinto separated from Japan's government","",1945,H+"state-shinto","After Japan lost the war, the American occupiers ordered that the state must no longer pay for shrines or teach Shinto. Weeks later the emperor said that he was not a god. Shrines now live from gifts.")
m(2321,'China',"Red Guards attack China's temples","Mao Zedong",1966,"https://drum.lib.umd.edu/handle/1903/12285; https://www.cia.gov/readingroom/node/1940688","Mao called on the young to destroy the old. They wrecked temples, churches and mosques, and even the grave of Confucius. Places of worship of all faiths were closed.")
m(2340,'Norse',"Iceland recognises a new Norse faith","Sveinbjörn Beinteinsson",1973,"https://religiondispatches.org/after-early-christian-opposition-iceland-gets-first-pagan-temple-in-nearly-1000-years/; https://wrldrels.org/?p=17990","A farmer and poet led a group that honours the old gods and the powers of the land. The bishop objected, but the state accepted it as a religion. Today it has several thousand members.")
m(2351,'Aztec',"Workers find the Aztecs' main temple","Eduardo Matos Moctezuma",1978,"https://whoseculture.hsites.harvard.edu/templo-mayor; https://www.discovermagazine.com/the-great-aztec-temple-2551","Electrical workers digging in Mexico City hit a huge round stone showing the goddess Coyolxauhqui. It lay at the foot of the Templo Mayor, the Great Temple, which archaeologists then dug out.")
m(2375,'West Africa',"UNESCO honours Yoruba Ifa wisdom","",2005,"https://ich.unesco.org/en/RL/ifa-divination-system-00146","A person with a problem goes to an Ifa priest, who casts palm nuts or a chain. The signs point to verses, learned by heart over many years, that give advice. It is also alive among people of African descent in the Americas.")
m(2391,'Aboriginal Australia',"Uluru closed to climbers","",2019,H+"uluru-kata-tjuta-national-park; https://whc.unesco.org/en/list/447/","For the Anangu people the great red rock is sacred, and stories of their ancestors belong to it. They got the land back in 1985 and long asked visitors not to climb. In October 2019 climbing was banned.")
G=lambda x:x if isinstance(x,str) else 'REL-%04d'%x
TE=B+"theodosiuss-edicts-promote-christian-orthodoxy"
LK=[
(1545,1758,"Both the well and the story show how the Maya saw the world below.",""),
("LIT-1590",1758,"The twins' story is part of this book.",L+"maya-hero-twins-hunahpu-and-xbalanque"),
("HIST-1630",1545,"Chichen Itza was one of the great Maya cities.",R+"architecture/building-chichen-itza"),
(990,1044,"",""),
(1044,1302,"The search of Isis and the fight of Horus are parts of one story.",B+"horus-deity"),
(1093,1095,"Hesiod's poem already speaks of Medusa's death.",""),
(1093,1205,"",""),
(1095,"LIT-1210","Ovid tells how Medusa became a monster.",B+"perseus-and-medusa"),
(1205,"LIT-1210","Ovid told the story again a few decades later.",S+"orpheus-mythology"),
(1205,"MUS-1450","Monteverdi's opera tells this story in music.",""),
(1096,1098,"The rites were based on the story of Demeter and Persephone.",B+"celebration-eleusinian-mysteries"),
(1045,1097,"The Marduk story was read aloud at the festival.","https://www.asor.org/anetoday/2022/09/babylonian-festival-and-ritual-humiliation"),
("HIST-1660",1349,"The faith once allowed now became the only one allowed.",TE),
(1092,1349,"",""),
(1349,1395,"The law closed temples elsewhere in Egypt first.",""),
(1500,1512,"The shrine at Ise is the home of the sun goddess in the story.","https://www.mlit.go.jp/tagengo-db/en/H30-00745.html"),
(1510,1513,"The story stands in the Kojiki.","https://d-museum.kokugakuin.ac.jp/eos/detail/?id=9729"),
(1512,1513,"Susanoo gives the sword to his sister, the sun goddess.","https://d-museum.kokugakuin.ac.jp/eos/detail/?id=9729"),
(2090,2171,"The state cult begun in 1882 was now ended.",H+"state-shinto"),
(1541,1558,"The gods honoured at Uppsala were Thor, Odin and Frey.","https://www.taylorfrancis.com/books/9780203023716/chapters/10.4324/9780203023716-7"),
(1541,1605,"The hammer was Thor's weapon.",B+"loki-and-dwarfs"),
(1541,2340,"The new faith honours the old Norse gods.","https://wrldrels.org/?p=17990"),
(1759,1760,"Quetzalcoatl makes people to live under the fifth sun.",B+"legend-fifth-sun-mesoamerican-myth"),
(1642,2351,"The temple stood in the middle of the Aztec capital.","https://www.discovermagazine.com/the-great-aztec-temple-2551"),
(1774,2351,"The stone shows the sister whom the war god defeats in this story.","https://www.discovermagazine.com/the-great-aztec-temple-2551"),
(1655,2165,"The ruler Pachacuti is said to have started the festival.","https://andina.pe/ingles/noticia-perus-inti-raymi-how-this-festival-shapes-cuscos-identity-and-inspires-pride-1080933.aspx"),
(1830,2165,"Garcilaso, who told this story, also described the festival.","https://larepublica.pe/sociedad/2026/06/17/la-fiesta-que-fue-prohibida-durante-siglos-y-volvio-gracias-a-garcilaso-de-la-vega-la-historia-del-inti-raymi-252858"),
("HIST-4870",2321,"Attacks on religion were part of this movement.","https://drum.lib.umd.edu/handle/1903/12285"),
(2092,2350,"The law of 1978 was to protect such ceremonies.",""),
(2141,2350,"",""),
(2092,2101,"Both were dances the government feared.",""),
(2036,2037,"Both tales are in Afanasyev's collection.",L+"firebird-horse-power-and-princess-vasilissa"),
(2142,2375,"",""),
(1200,2252,"",""),
("SPORT-1100",1988,"",""),
]
at={e['id'] for k,v in json.load(open('../state.json')).items() if k!='links' for e in v}|{e[1] for e in E}
K=[(G(a),G(b),w,s) for a,b,w,s in LK if w and s and G(a) in at and G(b) in at]
json.dump({'events':E,'links':K},open('myth3.json','w'),ensure_ascii=False);json.dump([SU,MY],open('myth3_subs.json','w'),ensure_ascii=False)
print(len(E),len(MY),len(K),[(G(a),G(b)) for a,b,w,s in LK if w and s and not(G(a) in at and G(b) in at)])

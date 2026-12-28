# mythb.py : Religion's first mythology events and the events their sub-branches leave from. MY = {id: sub-branch}
import json
R='https://www.ebsco.com/research-starters/';B=R+'religion-and-philosophy/';H=R+'history/';L=R+'literature-and-writing/';S=R+'social-sciences-and-humanities/'
E=[];MY={};AP=" The year is approximate."
def m(i,sub,t,f,y,s,n,c='CE'):
    E.append(('religion','REL-%04d'%i,t,f,str(y),c,s,n))
    if sub: MY['REL-%04d'%i]=sub
# where the new sub-branches leave
m(965,'',"City of Uruk honours goddess Inanna","",3200,B+"inanna-deity","Inanna was the goddess of love and war in Mesopotamia, linked with the planet Venus. The heart of her worship was Uruk, one of the first cities, where her temple was called the Eanna."+AP,'BCE')
m(1092,'',"Greeks ask Apollo for advice at Delphi","",750,"https://whc.unesco.org/en/list/393/; "+S+"oracle-mythology","At Delphi a priestess, the Pythia, was believed to speak for the god Apollo. People from all over Greece came to ask about wars, journeys and new towns, and saw the place as the centre of the world."+AP,'BCE')
m(1200,'',"Druids lead the religion of Gaul","Julius Caesar",52,H+"analysis-description-druids","In Gaul, now mostly France, druids were priests, judges and teachers. They left no writings of their own, so much of what we know comes from Julius Caesar, who was fighting the Gauls."+AP,'BCE')
m(1541,'',"Norse people honour Odin and Thor","",800,S+"thor-deity; "+B+"odin-deity","In Viking Age Scandinavia, Odin was the chief god and Thor the god of thunder. Many people wore small hammers of Thor, some even as Christianity spread around them."+AP)
m(1642,'',"Aztecs found a city on an island","",1325,R+"anthropology/aztecs-build-tenochtitlan; https://whc.unesco.org/en/list/412/","The Aztecs settled on an island in a lake and built Tenochtitlan, now under Mexico City. In its middle stood the Great Temple, the centre of their religion. 1325 is the traditional date.")
# Mesopotamia
m(972,'Mesopotamia',"Gods send a flood to silence people","",1800,L+"atrahasis-epic","In this Babylonian poem, noisy humans keep the god Enlil from sleeping, so he sends a flood. The god Ea warns Atrahasis, who builds a boat and survives. The story is older than the Bible's flood story."+AP,'BCE')
m(975,'Mesopotamia',"Inanna goes down to the underworld","",1750,"https://cdli.earth/artifacts/468903; "+B+"inanna-deity","A Sumerian poem tells how the goddess Inanna leaves heaven and earth to visit the land of the dead, which her sister rules, and loses a sign of her power at each gate. Clay copies survive from about 1900 to 1600 BCE.",'BCE')
m(1045,'Mesopotamia',"Marduk makes the world from sea goddess","",1150,B+"enuma-elish-babylonian-creation-myth; "+B+"marduk","In the Babylonian poem Enuma Elish, the god Marduk defeats Tiamat, the salt sea, and makes heaven and earth from her body. So he becomes king of the gods. Scholars disagree about its age; the date is a rough guess.",'BCE')
# Egypt
m(992,'Ancient Egypt',"Sun god fights a serpent every night","",1500,B+"ra-deity","Egyptians told that the sun god Ra crosses the sky by day and travels through the underworld by night. There the serpent Apophis tries to stop him. Each sunrise meant that order had won again."+AP,'BCE')
m(1302,'Ancient Egypt',"Isis searches for the murdered Osiris","Plutarch",100,B+"isis-and-search-osiris-egyptian-myth; "+H+"cult-isis","Seth kills his brother Osiris. Isis, his wife, finds him and brings him back to rule the dead. Egyptian texts mention the story much earlier, but the fullest version was written by the Greek Plutarch."+AP)
# Hinduism
m(1032,'Hinduism',"Indra frees the waters from a serpent","",1200,B+"indra-deity","The Rigveda praises the god Indra for killing the serpent Vritra, who held back the world's water. With his thunderbolt he set the rivers free, and rain returned to the dry earth."+AP,'BCE')
m(1153,'Hinduism',"Fish saves Manu from the great flood","",400,B+"matsya-and-great-flood","Manu cares for a tiny fish, and it warns him that a flood will end the world. He builds a ship, and the fish, a god in disguise, pulls it to safety. Later tellings see it as Vishnu's first form."+AP,'BCE')
m(1154,'Hinduism',"Goddess Ganga comes down to Earth","Bhagiratha",400,B+"creation-ganges-hindu-myth","King Bhagiratha asks the river goddess Ganga to come from heaven and free the souls of his ancestors. Shiva breaks her fall with his hair. The Ganges is still a holy river for Hindus."+AP,'BCE')
m(1351,'Hinduism',"Puranas gather stories of the gods","",400,L+"puranas; "+L+"vishnu-deity","These long Sanskrit books tell of Brahma, Vishnu and Shiva, of how worlds begin and end, and of Vishnu coming to Earth as Krishna and in other forms. Most took their present shape between about 300 and 600 CE.")
# Judaism
m(1104,'Judaism',"Genesis tells of creation in six days","",550,B+"genesis-creation-narrative","The Hebrew Bible opens with God making light, sky, land and living things in six days and resting on the seventh. Adam and Eve are the first people. Christians share the story. Scholars date the text differently.",'BCE')
m(1778,'Judaism',"Clay golem said to guard Prague's Jews","Judah Loew ben Bezalel",1580,S+"golem-jewish-folklore","Legend says that Rabbi Loew shaped a man of clay and brought him to life with Hebrew words to protect the Jews of Prague. The rabbi was real, but the story was linked with him only later.")
# Zoroastrianism
m(1062,'Zoroastrianism',"Two spirits choose between good and evil","Zarathustra",1000,H+"ahura-mazda-deity; "+H+"avesta","In Zoroastrian belief, Ahura Mazda, the Wise Lord, made the world. A good spirit and an evil one, Angra Mainyu, stand against each other, and every person must choose a side. The date is disputed.",'BCE')
# Greece and Rome
m(1093,'Greece and Rome',"Hesiod tells how the gods were born","Hesiod",700,H+"hesiod; "+B+"cronus-deity","Hesiod's poem Theogony begins with Chaos and Earth and leads through many generations to Zeus, who beats his father Cronus and the Titans and becomes king of the gods."+AP,'BCE')
m(1094,'Greece and Rome',"Prometheus steals fire for humans","Hesiod",700,B+"prometheus-deity; "+B+"pandora-greek-mythology","The Titan Prometheus brings fire to people, and Zeus chains him to a rock. Zeus also sends Pandora, the first woman, with a jar. When she opens it, evils fly out into the world."+AP,'BCE')
m(1098,'Greece and Rome',"Persephone's return brings the spring","",600,B+"persephone-deity","Hades carries Persephone off to the underworld, and her mother Demeter lets the earth go cold. For part of each year she may come back, and plants grow. The poem was written between about 650 and 550 BCE.",'BCE')
m(1099,'Greece and Rome',"Heracles completes twelve impossible tasks","",600,B+"hercules-classical-mythology","To make up for a terrible crime, the strong hero Heracles must do twelve tasks, such as killing the Hydra and fetching the dog Cerberus from the underworld. The Romans called him Hercules."+AP,'BCE')
m(1158,'Greece and Rome',"Wolf feeds the twins of Rome","Romulus, Remus",300,H+"myth-romulus-and-remus","The twins, sons of the god Mars, are left to die as babies, but a wolf feeds them. Grown up, they quarrel, Romulus kills Remus, and Rome gets his name. The story was well known by about 300 BCE.",'BCE')
# Jainism
m(1371,'Jainism',"First Jain teacher shows people crafts","Rishabhanatha",454,"https://collections.vam.ac.uk/item/O141282/; https://jainpedia.org/manuscript/rsabhas-birth","Jains honour 24 great teachers. The first, Rishabhanatha, is said to have taught farming, fire and marriage long before history. The Kalpa Sutra, which tells of him, was probably written down at this time."+AP)
m(1372,'Jainism',"Mahavira's mother has fourteen dreams","Trishala, Mahavira",454,"https://collections.vam.ac.uk/item/O140370/kalpasutra-manuscript-page-unknown; https://www.metmuseum.org/en/art/collection/search/37788","Before Mahavira is born, his mother sees fourteen lucky signs in a dream. They mean that her son will be a great king or a great teacher. Jains still read the story aloud at a yearly festival."+AP)
# Buddhism
m(1156,'Buddhism',"Tales tell of Buddha's earlier lives","",350,H+"jatakas","The 547 Jataka tales show the Buddha in earlier births, as a king, a monkey or a deer, always learning to be kind and wise. Parts are very old; the collection grew over centuries."+AP,'BCE')
m(1303,'Buddhism',"Poem tells the Buddha's life story","Ashvaghosha",100,L+"asvaghosas-biography-buddha","The poet Ashvaghosha tells how Prince Siddhartha leaves his palace, stands firm against temptation and finds enlightenment. His poem is often seen as the first full life of the Buddha."+AP)
m(1572,'Buddhism',"Princess becomes goddess of mercy","Miaoshan",1100,S+"guanyin-deity","A Chinese legend tells of Princess Miaoshan, who gives up her body to heal her father and becomes Guanyin. In India this helper of all beings had been shown as a man."+AP)
# Christianity
m(1301,'Christianity',"Wise men follow a star to Bethlehem","",85,B+"magi","The Gospel of Matthew tells of wise men from the East who bring the baby Jesus gold, frankincense and myrrh. It does not say how many. Later tradition made them three kings."+AP)
m(1586,'Christianity',"Knights search for the Holy Grail","Chrétien de Troyes",1190,S+"arthurian-legend","A French poet sends one of King Arthur's knights on a search for a mysterious grail. Later writers said it was the cup that Jesus used at the Last Supper."+AP)
m(1616,'Christianity',"Saint George saves princess from dragon","Jacobus de Voragine",1265,L+"saint-george-and-dragon","The Golden Legend, a collection of saints' lives, tells how the soldier George defeats a dragon and saves a king's daughter. The story made him one of the best-known saints of Europe."+AP)
# China
m(1317,'China',"Pangu splits the egg of the world","Xu Zheng",250,B+"pangu-creates-world-taoist-creation-myth","The giant Pangu sleeps in a cosmic egg for eighteen thousand years. When it breaks, the light part becomes the sky and the heavy part the earth, and he stands between them. Xu Zheng wrote the oldest versions."+AP)
m(1170,'China',"Nüwa makes people out of clay","",220,H+"chinese-mythology","Nüwa, half woman and half snake, is a mother goddess in Chinese stories. She is said to have formed the first people from yellow earth. Chinese myths were first written down around the third century BCE.",'BCE')
# Shinto
m(1511,'Shinto',"Two gods stir the sea into islands","Izanagi, Izanami",712,H+"kojiki-and-nihon-shoki; "+B+"japanese-mythology","In the Kojiki, Izanagi and Izanami stand on the bridge of heaven and stir the sea with a spear. Drops falling from it make the first island, and the other islands of Japan follow.")
m(1512,'Shinto',"Sun goddess hides in a cave","Amaterasu",712,R+"political-science/amaterasu-mythology","Angry with her brother, the sun goddess Amaterasu shuts herself in a cave, and the world goes dark. The other gods lure her out, and light returns. Japan's emperors were said to descend from her.")
# Norse
m(1603,'Norse',"World made from the giant Ymir","Snorri Sturluson",1220,B+"norse-creation-cosmos","Fire and ice meet, and the giant Ymir forms from the drops. Odin and his brothers make the earth, sea and sky from his body. The story was written down in the Prose Edda, long after Iceland became Christian."+AP)
m(1604,'Norse',"Mistletoe kills Baldr the beloved","Snorri Sturluson",1220,B+"baldr-deity","Everything on earth has promised not to hurt the god Baldr, except the little mistletoe. The trickster Loki finds out and uses it. All the gods mourn, and the end of their world comes closer."+AP)
m(1617,'Norse',"Wolf breaks free at Ragnarok","",1270,B+"fenrir-mythology","The gods chained the giant wolf Fenrir, but at Ragnarok, the last battle, he breaks loose and swallows Odin. Then a new world rises. The poems of the Poetic Edda survive in a book made at this time."+AP)
# Celtic
m(1574,'Celtic',"Tribe of gods arrives in Ireland","",1100,B+"tuatha-de-danann-celthic-mythology; "+B+"irish-mythology","The Tuatha Dé Danann, people of the goddess Danu, are said to have come to Ireland in clouds, with magic treasures. Christian monks wrote down these old Irish stories in the Middle Ages."+AP)
m(1578,'Celtic',"King Arthur's story becomes famous","Geoffrey of Monmouth",1136,S+"king-arthur-legendary-british-king; "+S+"arthurian-legend","Geoffrey, a Welsh churchman, told Arthur's life as if it were history, with the wizard Merlin at his side. Whether a real Arthur ever lived is not known."+AP)
# Sikhism
m(1915,'Sikhism',"Stories of Guru Nanak told in pictures","Daya Ram Abrol, Alam Chand",1733,"https://sikhmuseum.com/words/manuscripts/manuscript3.html; "+B+"sikhism","Janamsakhis are stories about the life and journeys of Guru Nanak, first passed on by word of mouth. This hand-written book with 57 pictures is one of the best early collections that survive.")
# Aztec
m(1759,'Aztec',"World's fifth sun needs help to move","",1558,B+"legend-fifth-sun-mesoamerican-myth","Aztecs told that four worlds, each with its own sun, had ended before ours. The fifth sun moves only because the gods gave themselves for it. The story was written down after the Spanish conquest."+AP)
m(1774,'Aztec',"War god born to defend his mother","Huitzilopochtli, Coatlicue",1577,B+"birth-war-god-aztec-myth; https://florentinecodex.getty.edu/","A ball of feathers makes the goddess Coatlicue pregnant, and her other children want to kill her. Huitzilopochtli is born with his weapons and saves her. He led the Aztecs to their new home.")
G=lambda x:x if isinstance(x,str) else 'REL-%04d'%x
LK=[
(972,"LIT-1000","The flood in the Epic of Gilgamesh follows this older story.",L+"atrahasis-epic"),
(965,975,"Inanna of Uruk is the goddess of the story.",B+"inanna-deity"),
(1030,1032,"The Rigveda is the oldest source of the story.",B+"indra-deity"),
(1104,"LIT-1720","The poem retells the story of Adam and Eve.",""),
(1093,1094,"The same poet tells of Prometheus and Pandora.",B+"pandora-greek-mythology"),
(1158,"LIT-1210","Ovid also told the myths of Rome's beginnings.",""),
(1510,1511,"The Kojiki tells how the gods made the islands.",H+"kojiki-and-nihon-shoki"),
(1510,1512,"The Kojiki tells the story of the cave.",R+"political-science/amaterasu-mythology"),
(1512,2090,"State Shinto taught that emperors descend from the sun goddess.",H+"state-shinto"),
(1578,1586,"Chrétien built on the Arthur that Geoffrey had made famous.",S+"arthurian-legend"),
(1156,1303,"",""),
(1660,1915,"The stories are about the life of the first Guru.",B+"sikhism"),
(1062,"LIT-1420","",""),
(1603,"MUS-1810","",""),
("LANG-1280",1774,"The Florentine Codex holds the story in Nahuatl.","https://florentinecodex.getty.edu/"),
(1642,1774,"The Aztecs said that this god had led them to their city.",B+"birth-war-god-aztec-myth"),
(1541,1603,"The Edda keeps the old stories of these gods.",B+"odin-deity"),
(1153,1351,"The Puranas count the fish as Vishnu's first form.",L+"puranas"),
(1195,1572,"Guanyin came to China as a bodhisattva of Mahayana Buddhism.",S+"guanyin-deity"),
]
K=[(G(a),G(b),w,s) for a,b,w,s in LK if w and s]
ids={e[1] for e in E};K=[k for k in K]
json.dump({'events':E,'links':K},open('myth.json','w'),ensure_ascii=False);json.dump(MY,open('myth_subs.json','w'),ensure_ascii=False)
print(len(E),len(MY),len(K))

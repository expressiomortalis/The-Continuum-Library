# myth4b.py : Religion, round 4. Same pattern as myth2b.py; SU2 gives a sub-branch to events that existed before
import json
R='https://www.ebsco.com/research-starters/';B=R+'religion-and-philosophy/';H=R+'history/';L=R+'literature-and-writing/';S=R+'social-sciences-and-humanities/'
E=[];SU={};MY=[];AP=" The year is approximate."
def m(i,sub,t,f,y,s,n,c='CE',myth=0):
    k='REL-%04d'%i;E.append(('religion',k,t,f,str(y),c,s,n))
    if sub: SU[k]=sub
    if myth: MY.append(k)
GR='Greece and Rome';NA='North America'
m(2397,'',"Shaman's drum returned to the Sámi","Anders Poulsen",2022,"https://blogs.loc.gov/law/2022/02/return-of-a-smi-drum/; https://highnorthnews.com/en/denmark-gives-ownership-rare-sami-drum-norway","The Sámi live in the far north of Europe. Their shamans used painted drums to ask the spirits for help. This one was taken in 1691 from a man tried for witchcraft. Denmark gave it to a Sámi museum in Norway.")
m(1575,'Celtic',"Finn tastes the salmon of wisdom","Finn mac Cumhaill",1100,L+"finn-cycle-unknown","The boy Finn cooks a magic fish for his teacher and must not eat any. He burns his thumb on it, puts the thumb in his mouth and gets all its wisdom. He becomes Ireland's great hero."+AP,'CE',1)
m(1643,'Celtic',"Rhiannon rides a horse none can catch","Rhiannon, Pwyll",1350,"https://blog.oup.com/2013/08/mabinogion-first-branch-mabinogi/; https://www.ebsco.com/research-starters/literature-and-writing/mabinogion-unknown","Prince Pwyll of Wales chases a lady on a slow white horse, but never gets nearer. When he asks her to stop, she does: she has come to marry him. The tale is in the White Book of Rhydderch."+AP,'CE',1)
m(1658,'Jainism',"Neminatha turns back from his wedding","Neminatha, Rajimati",1475,"https://jainpedia.org/themes/people/women-in-the-jain-tradition/rajimati; https://api.vam.ac.uk/v2/object/O140363","On the way to his wedding, the prince hears animals crying. They are to be killed for the feast. He turns round, gives up everything and becomes the 22nd Jain teacher. Jain books of this time show it often."+AP,'CE',1)
m(2026,'Finland',"Mother brings Lemminkäinen back to life","Lemminkäinen, Elias Lönnrot",1835,L+"kalevala-elias-lonnrot; https://artsandculture.google.com/asset/aQHH2Cq4Yz-KEg","The young hero is killed at the river of the dead. His mother rakes the pieces of his body out of the water and joins them together. A bee brings honey from heaven, and he wakes up.",'CE',1)
m(1582,'Slavic',"Danes tear down the god Svantevit","Valdemar I, Absalon, Saxo Grammaticus",1168,"https://www.medievalists.net/2023/12/kill-god-christians-pagans/","Slavs on the island of Rügen, now in Germany, prayed to a huge wooden god with four heads. When the Danes took the place, they cut the statue down, and the islanders had to become Christians.")
m(1762,'Maya',"Friar burns the books of the Maya","Diego de Landa",1562,L+"maya-books-destruction; https://archaeology.org/issues/november-december-2025/features/acts-of-faith/","In the town of Maní, Diego de Landa burned 27 Maya books and thousands of holy figures, because he saw the devil's work in them. Many Maya were tortured. Only about four such books are known today.")
m(1986,'Polynesia',"Kapiʻolani defies the volcano goddess Pele","Kapiʻolani, Pele",1824,"https://sacred-texts.com/pac/hlov/hlov25.htm; https://home.nps.gov/articles/pele-and-hiiaka.htm","Hawaiians tell that the goddess Pele lives in the volcano Kīlauea. The chiefess Kapiʻolani, a new Christian, went down to the lava, ate Pele's holy berries and came back safe. Many still honour Pele.")
m(2065,'Polynesia',"Last birdman race on Rapa Nui","",1867,"https://theculturetrip.com/articles/on-the-trail-of-the-birdman-on-easter-island; https://artsandculture.google.com/asset/birdman-boulder/-QEzFc9ehfO2ng?hl=en","Each spring on Easter Island, men swam to a small rock to fetch the first egg of a seabird. The winner's chief became the holy birdman for a year. The race ended as the island turned Christian.")
m(2111,'Jainism',"Jain teachings presented in Chicago","Virchand Gandhi",1893,"https://pluralism.org/gandhi-virchand-raghavji; https://www.wttw.com/node/35588","Jain monks were not allowed to travel overseas, so they taught the young lawyer Virchand Gandhi for a year and sent him to the Parliament of Religions. He then gave talks on Jainism in America.")
m(2361,'West Africa',"Brazil protects its first Candomblé temple","",1984,"https://terra.bienal.org.br/Ile-Axe-Iya-Nasso-Oka-Terreiro-da-Casa-Branca; https://journals.usp.br/risco/article/download/45501/49110/54308","Enslaved Yoruba people took their gods to Brazil. In Salvador three African women founded the Casa Branca temple around 1830. After a heated debate, it became the first of its kind on the national heritage list.")
m(2367,'West Africa',"US court protects Santería worship","Ernesto Pichardo",1993,"https://firstamendment.mtsu.edu/article/church-of-the-lukumi-babalu-aye-v-city-of-hialeah/; "+B+"santeria","Santería grew in Cuba from Yoruba and Catholic beliefs. A city in Florida had banned its animal sacrifices, but not other ways of killing animals. All nine judges said that a law may not single out one faith.")
m(2370,'Inca',"Inca girl found on a frozen mountain","",1995,R+"science/peruvian-ice-maiden","Near the top of Mount Ampato in Peru, a melting glacier set free the body of a girl of about fourteen. The Inca had offered her to the gods some 550 years before. Gold and silver figures lay with her.")
m(2377,'Celtic',"Druidry accepted as a religion in Britain","",2010,"https://www.gov.uk/government/publications/druid-network; https://www.rnz.co.nz/news/world/58413/druids-given-religious-status","Modern druids honour nature and its spirits, and meet at places such as Stonehenge. After about five years, officials for England and Wales agreed that this is a religion in the eyes of the law.")
m(2378,'Maya',"Maya calendar starts a new cycle","",2012,"https://www.scientificamerican.com/article/neither-maya-nor-world-calendar-ends-december-21-2012/; https://www.worldhistory.org/article/416","On 21 December a cycle of more than 5,000 years ended in the old Maya calendar. Some people feared the end of the world, but the Maya had never said so. For them time goes in circles, and a new one began.")
m(2393,'Aboriginal Australia',"Mining company blasts sacred rock shelters","",2020,"https://www.aph.gov.au/Parliamentary_Business/Committees/Joint/Former_Committees/Northern_Australia_46P/CavesatJuukanGorge/Terms_of_Reference; https://csrm.uq.edu.au/publications/fixing-australia-s-shocking-record-of-indigenous-heritage-destruction-juukan-inquiry-offers-a-way-forward","People had used the caves at Juukan Gorge for 46,000 years, and they were holy to their owners. Rio Tinto blew them up to reach iron ore, which was legal. After an outcry, parliament asked for better laws.")
G=lambda x:x if isinstance(x,str) else 'REL-%04d'%x
TE=B+"theodosiuss-edicts-promote-christian-orthodoxy"
LK=[
(1200,2377,"Modern druids look back to these priests.","https://www.rnz.co.nz/news/world/58413/druids-given-religious-status"),
(1574,1575,"Both come from the old stories of Ireland.",""),
(1549,1582,"Here too the old Slavic idols were destroyed.",""),
(1582,2031,"The pillar was linked with the four-headed god.","https://ma.krakow.pl/en/tour/swiatowid-the-idol-from-zbruch/"),
(1120,2111,"Gandhi explained Mahavira's faith to the West.","https://pluralism.org/gandhi-virchand-raghavji"),
(2110,2111,"He spoke for the Jains at this meeting.","https://pluralism.org/gandhi-virchand-raghavji"),
(2025,2026,"The story is part of the same epic.",L+"kalevala-elias-lonnrot"),
("HIST-1630",1762,"The books held what the Maya had written for centuries.",L+"maya-books-destruction"),
(1762,"LANG-1755","",""),
("LANG-1150",2378,"The dates on such stones use the same long calendar.",""),
(1985,1986,"With the old laws gone, chiefs could turn to a new faith.",""),
("ART-1285",2065,"The birdman race came after the time of the great statues.",""),
(1655,2370,"The Inca of this age made such offerings on mountains.",R+"science/peruvian-ice-maiden"),
(1800,2361,"",""),
(2391,2393,"",""),
(2147,2391,"",""),
]
at={e['id'] for k,v in json.load(open('../state.json')).items() if k!='links' for e in v}|{e[1] for e in E}
K=[(G(a),G(b),w,s) for a,b,w,s in LK if w and s and G(a) in at and G(b) in at]
json.dump({'events':E,'links':K},open('myth4.json','w'),ensure_ascii=False);json.dump([SU,MY],open('myth4_subs.json','w'),ensure_ascii=False)
print(len(E),len(MY),len(K),[(G(a),G(b)) for a,b,w,s in LK if w and s and not(G(a) in at and G(b) in at)])

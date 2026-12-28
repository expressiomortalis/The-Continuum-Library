# rest7.py : Religion round 7 (28 Dec)
import json
R='https://www.ebsco.com/research-starters/';B=R+'religion-and-philosophy/';L=R+'literature-and-writing/';H=R+'history/';S=R+'social-sciences-and-humanities/'
AP=" The year is approximate."
E=[];SU={};MY=[];K=[]
def m(i,sub,t,f,y,s,n,c='CE',my=0,ap=0):
    k='REL-%04d'%i;n=n+(AP if ap else '');E.append(('religion',k,t,f,str(y),c,s,n))
    if sub: SU[k]=sub
    if my: MY.append(k)
    if len(n)>260: print('LONG',k,len(n))
b='BCE'


m(973,'Mesopotamia',"Goddess heals Enki in the pure land","Enki, Ninhursag",1775,"https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=t.1.1.1; "+B+"enki-and-ninhursaga","In the pure land of Dilmun, the water god Enki eats eight new plants without asking. The goddess Ninhursag curses him, and eight parts of his body hurt. Then she forgives him and gives birth to a healer for each.",b,1,1)
m(1016,'',"Stories of storm god Baal written down","Baal, Anat, Mot",1250,B+"baal-myth-ugarit","Clay tablets from Ugarit in Syria tell how Baal beats the Sea and builds a palace. Then Death swallows him and the land dries up. When he comes back, so does the rain. The Bible often speaks against his worship.",b,0,1)
m(1113,'Jainism',"Mahavira dies after a life of teaching","Mahavira",527,B+"vardhamana-founder-jainism; "+R+"biography/mahavira","Jains call Mahavira the last of 24 great teachers. He left his home at thirty and taught never to harm any living being. This is the traditional year of his death. Jains remember it at Diwali.",b)
m(1168,'Buddhism',"Ashoka marks the Buddha's birthplace","Ashoka",249,"https://whc.unesco.org/en/list/666/","Emperor Ashoka visited Lumbini, now in Nepal, and put up a stone pillar. Its words say that the Buddha was born here. The pillar was found again in 1896, and pilgrims from many countries come to it today.",b)
m(1308,'Greece and Rome',"Psyche breaks her promise to Cupid","Psyche, Cupid, Apuleius",160,"https://www.gutenberg.org/ebooks/1666; "+S+"eros-deity","Psyche may never see her husband's face. One night she lights a lamp and finds the god of love, who flies away. To win him back she does hard tasks for Venus. Apuleius tells it in his novel The Golden Ass.",'CE',1,1)
m(1410,'Christianity',"Columba founds a monastery on Iona","Columba",563,R+"biography/saint-columba; https://www.historicenvironment.scot/visit-a-place/places/iona-abbey-and-nunnery/history/","The Irish monk Columba sailed to the Scottish island of Iona with twelve companions. From their monastery the Christian faith spread through Scotland and northern England. Pilgrims have come ever since.")
m(1577,'Celtic',"Lugh defeats Balor of the deadly eye","Lugh, Balor",1100,S+"lugh-deity","One look from the giant Balor's single eye kills. Lugh, who is skilled in every art, shoots a stone through it and saves the gods of Ireland. The harvest festival Lughnasa is named after him.",'CE',1,1)
m(1609,'Norse',"Tyr loses a hand to the wolf","Tyr, Fenrir",1220,B+"tyr-deity","The gods want to tie up the huge wolf Fenrir with a magic ribbon. He agrees only if one of them puts a hand in his mouth. Tyr does it, and the trapped wolf bites it off. Tuesday is named after Tyr.",'CE',1,1)
m(1612,'Korea',"Koreans carve Buddhist scriptures on 80,000 blocks","",1248,"https://whc.unesco.org/en/list/737/","The Mongols had invaded Korea, and people hoped the Buddha would help them. Between 1237 and 1248 they cut the holy texts into about 80,000 wooden blocks. The temple Haeinsa still keeps them, almost undamaged.")
m(1896,'Christianity',"Amish break away from the Mennonites","Jakob Ammann",1693,S+"amish-culture","In Switzerland Jakob Ammann wanted stricter rules than other Anabaptists, and his followers became the Amish. Many moved to America. Most still live as farmers, wear plain clothes and use horses, not cars.",'CE',0,1)
m(2028,'Finland',"Väinämöinen finds magic words inside a giant","Väinämöinen, Antero Vipunen, Elias Lönnrot",1835,L+"kalevala-elias-lonnrot","Väinämöinen needs three magic words to finish his boat. He looks for the old giant Vipunen, who swallows him. In the giant's belly he lights a fire until Vipunen sings him all his spells and lets him out.",'CE',1)
m(2039,'Slavic',"Father Frost rewards a kind girl","Father Frost, Alexander Afanasyev",1855,L+"father-frost-russian-folktale","A stepmother has a girl left in the winter forest. Father Frost asks if she is warm. She answers politely though she freezes, and he gives her a fur coat and riches. Her rude stepsister gets nothing good.",'CE',1,1)
m(2107,'North America',"Buffalo teach the Blackfoot their dance","",1892,"https://www.ebsco.com/research-starters/dance/legend-buffalo-dance-blackfoot-myth; https://www.gutenberg.org/ebooks/11547","A girl must marry a buffalo so that her hungry people get food. When the herd kills her father, a magpie helps her sing him back to life. The buffalo then teach them the dance that honours the animals.",'CE',1)
m(2132,'Celtic',"Oisín comes home from the Land of Youth","Oisín, Niamh, Lady Gregory",1904,"https://www.ebsco.com/research-starters/history/ossian-irish-warrior-poet; https://www.gutenberg.org/ebooks/14465","Finn's son Oisín rides over the sea with Niamh to a land where no one grows old. Homesick, he returns, but three hundred years have passed. He touches the ground and is an old man. Lady Gregory retold the tale.",'CE',1)
m(2156,'North America',"Sun's sons lead the Zuni into daylight","Ruth Bunzel",1932,B+"talk-concerning-first-beginning-zuni-creation-myth","The Sun is lonely, for no one greets him. He sends two sons deep into the Earth, where people live in the dark. They climb up through several worlds into the light and look for their place, the pueblo of Zuni.",'CE',1,1)
m(2210,'West Africa',"Dogon elder explains how the world began","Ogotemmêli, Marcel Griaule",1948,"https://www.ebsco.com/research-starters/language-and-linguistics/dogon","In Mali the old hunter Ogotemmêli told a French researcher about the Nommo, water spirits who brought order and speech. It became a famous book. Later researchers found that other Dogon did not know parts of it.",'CE',1)
m(2355,'',"Michael Harner takes shamanism to the cities","Michael Harner",1980,H+"neoshamanism","For ages shamans in Siberia, the Americas and elsewhere have spoken with spirits. An American researcher wrote a guide so that anyone could try it with a drum. Some Indigenous people object to this use of their ways.")

G=lambda x:x if isinstance(x,str) else 'REL-%04d'%x
for a,b_,w,s in [
(1166,1168,"The same emperor also marked the holy places.","https://whc.unesco.org/en/list/666/"),
(1700,1896,"The Amish began as a split among these Anabaptists.",S+"amish-culture"),
(1575,2132,"Oisín is Finn's son.",H+"ossian-irish-warrior-poet"),
(2025,2028,"The tale is in the same epic.",L+"kalevala-elias-lonnrot"),
]:
    if w and s: K.append((G(a),G(b_),w,s))
at={e['id'] for k,v in json.load(open('../state.json')).items() if k!='links' for e in v}
print(len(E),len(MY),len(K),[x[1] for x in E if x[1] in at])
json.dump({'events':E,'links':K},open('rest7.json','w'),ensure_ascii=False);json.dump([SU,MY],open('rest7_subs.json','w'),ensure_ascii=False)

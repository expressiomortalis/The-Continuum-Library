# myth2b.py : Religion, round 2. SU = {id: sub-branch}, MY = ids that are mythology
import json
R='https://www.ebsco.com/research-starters/';B=R+'religion-and-philosophy/';H=R+'history/';L=R+'literature-and-writing/';S=R+'social-sciences-and-humanities/';P=R+'biography/';X=R+'ethnic-and-cultural-studies/'
E=[];SU={};MY=[];AP=" The year is approximate."
def m(i,sub,t,f,y,s,n,c='CE',myth=0):
    k='REL-%04d'%i;E.append(('religion',k,t,f,str(y),c,s,n))
    if sub: SU[k]=sub
    if myth: MY.append(k)
# where the new sub-branches leave
m(955,'',"Rainbow Serpent painted on Australian rocks","",4000,B+"rainbow-serpent-deity; https://whc.unesco.org/en/list/147/","Aboriginal people in northern Australia painted a great snake on rock walls four to six thousand years ago. It may be one of the oldest religious figures still honoured today."+AP,'BCE')
m(1549,'',"Kyiv baptised and its idols destroyed","Vladimir the Great",988,"https://www.encyclopediaofukraine.com/pages/V/O/VolodymyrtheGreat.htm; "+P+"vladimir-great","Prince Vladimir had put up statues of Slavic gods such as Perun, god of thunder. Then he became a Christian, had them destroyed and sent the people of Kyiv into the river to be baptised.")
m(1635,'',"Polynesians gather at sacred marae on Raiatea","",1300,"https://whc.unesco.org/en/list/1529/","A marae is a paved open-air place for gods and ancestors. Taputapuātea, on the island of Raiatea, was sacred to the god Oro, and people came to it from distant islands by canoe."+AP)
m(1655,'',"Inca make Cuzco their holy city","Pachacuti",1450,"https://whc.unesco.org/en/list/273/; "+H+"topa-inca","Under the ruler Pachacuti, Cuzco became the centre of the empire's government and religion. The Inca honoured the sun above all, and their rulers were seen as its children."+AP)
m(1756,'',"Finnish bishop lists the old gods","Mikael Agricola",1551,"https://journal.fi/scripta/article/view/67175/27473; https://doaj.org/article/6e821886cc404966bed4d91abce81705","In the foreword to his Finnish psalms, Agricola named the gods that people in Häme and Karelia had worshipped, such as Ukko, god of thunder. He wanted them forgotten, but saved their names.")
m(1800,'',"Yoruba honour goddess in Osogbo's forest","",1600,"https://whc.unesco.org/en/list/1118/","The town of Osogbo in Nigeria was founded beside a forest where the river goddess Osun is said to live. Most Yoruba towns once had such a sacred grove; this one is still used."+AP)
# mythology
m(1385,'Zoroastrianism',"Yima shelters life from deadly winter","Yima",500,"https://iranicaonline.org/articles/jamsid-i; "+H+"avesta","In the Avesta, Ahura Mazda warns the first king, Yima, of a terrible winter and floods. He builds an enclosure and brings in the best people, animals and plants. The Avesta was written down around this time.",'CE',1)
m(1400,'Hinduism',"Durga defeats the buffalo demon","",550,L+"devi-mahatmyam; https://collections.lacma.org/object/33458","No god can beat the demon Mahisha, who keeps changing his shape. The gods give their weapons to the goddess Durga, and she wins. The festival Durga Puja celebrates her."+AP,'CE',1)
m(1544,'Zoroastrianism',"Evil attacks a perfect world","",880,"https://iranicaonline.org/articles/bundahisn-primal-creation; "+B+"zoroastrian-ditheism","The Bundahishn, a book on the beginning of the world, tells how the good god made everything pure and the evil spirit then broke in. In the end good will win. It was put together from older texts."+AP,'CE',1)
m(1757,'Inca',"Viracocha makes sun, moon and people","",1551,B+"myth-viracocha","The Inca told that Viracocha made the sun, the moon and all living things, and then walked the earth dressed as a beggar. Spaniards wrote the story down after the conquest."+AP,'CE',1)
m(1830,'Inca',"Children of the Sun bring order","Manco Capac, Mama Ocllo",1609,B+"myth-viracocha","The Sun sends his son and daughter to Lake Titicaca to teach people farming, weaving and laws. They found Cuzco. Garcilaso de la Vega, the son of an Inca princess, published this version.",'CE',1)
m(2025,'Finland',"World made from a broken egg","Elias Lönnrot, Väinämöinen",1835,L+"kalevala-elias-lonnrot","A bird lays eggs on the knee of a being floating in the sea. They break and become earth, sky, sun and moon. Lönnrot joined old songs like this one into Finland's epic, the Kalevala.",'CE',1)
m(2033,'Finland',"Smith forges a mill of plenty","Ilmarinen, Louhi",1849,"https://www.finlit.fi/en/kalevala; "+L+"kalevala-elias-lonnrot","The smith Ilmarinen makes the Sampo, a magic mill that grinds out riches. Heroes steal it back from Louhi, the witch of the North, and it breaks in the sea. The longer Kalevala of this year is the one read today.",'CE',1)
m(2034,'Polynesia',"Children push Earth and Sky apart","Tāne, Rangi, Papa",1854,"https://teara.govt.nz/en/maori-creation-traditions","The Māori of New Zealand tell that Sky Father and Earth Mother held each other so close that their children lived in the dark. Tāne, god of the forest, pushed them apart, and light came in. The story was first printed around this time.",'CE',1)
m(2035,'Polynesia',"Māui fishes up islands","Māui",1855,B+"myth-maui","The trickster Māui pulls islands from the sea with a magic hook and catches the sun to make the day longer. Polynesians carried his stories across the Pacific long before they were printed."+AP,'CE',1)
m(2036,'Slavic',"Baba Yaga tales printed in Russia","Alexander Afanasyev",1855,L+"baba-yaga; "+B+"central-and-eastern-european-mythology-research-starters","Baba Yaga is a witch whose hut stands on chicken legs. She may eat children or help them if they are clever and kind. Afanasyev began to print hundreds of Russian folk tales in this year.",'CE',1)
m(2142,'West Africa',"Oduduwa drops sand to make land","Oduduwa, John Wyndham",1921,B+"gods-descend-heaven-yoruba-myth; https://open.maricopa.edu/worldmythologyvolume1godsandcreation/chapter/from-myths-of-ife-yoruba-creation-myth/","Yoruba people tell that Oduduwa came down on a chain to a world of water. He had sand poured out, and a bird with five claws scattered it into land. That place is Ife. This version was printed in 1921.",'CE',1)
m(2147,'Aboriginal Australia',"Rainbow Serpent stories compared across Australia","A. R. Radcliffe-Brown",1926,"https://open.sydneyuniversitypress.com.au/9781743323885/oar-the-design-plan-of-a-riteless-myth.html; https://www.encyclopedia.com/environment/encyclopedias-almanacs-transcripts-and-maps/rainbow-snake","Peoples far apart told of a huge snake that lives in deep waterholes, shows itself as the rainbow and gives or holds back water. A scholar compared their stories and used one name for it.",'CE',1)
m(2153,'West Africa',"Anansi the spider buys all stories","Anansi, Nyame",1930,L+"anansi; https://storymuseum.org.uk/1001-stories/anansi-and-the-collection-of-stories","The sky god Nyame owns every story. To buy them, the spider Anansi must catch a python, a leopard and hornets, and he does it by tricks. The tale from Ghana was printed in 1930; enslaved people had taken it to the Caribbean.",'CE',1)
m(2385,'Aboriginal Australia',"Seven Sisters flee across the desert","",2017,"https://nma.gov.au/about/media/media-releases-listing-by-year/2017/songlines-exhibition-opens-in-canberra; "+B+"seven-sisters-mythology","Seven sisters run from a man who can change his shape, and at last rise into the sky as stars. Their path crosses Australia's deserts. In 2017 Aboriginal elders and a museum in Canberra told it together.",'CE',1)
# history
m(1314,'Zoroastrianism',"Zoroastrianism becomes Persia's state religion","Ardashir I",224,R+"military-history-and-science/sasanian-empire","Ardashir founded the Sasanian Empire, which ruled Persia for four hundred years. It made Zoroastrianism its official religion, with fire temples and powerful priests.")
m(1547,'Zoroastrianism',"Parsis settle on India's west coast","",936,"https://www.encyclopedia.com/environment/encyclopedias-almanacs-transcripts-and-maps/parsis; https://iranicaonline.org/articles/parsi-communities-i-early-history","After Muslim armies conquered Persia, some Zoroastrians left by sea and settled in Gujarat, where they became known as Parsis. 936 is one traditional date; others are more than a century earlier.")
m(1432,'Islam',"Abu Bakr becomes the first caliph","Abu Bakr",632,X+"caliphate","When Muhammad died, Muslims had to choose a leader. Abu Bakr, his close friend, became caliph, or successor. Some thought that his cousin Ali should lead, and from this grew the Sunni and Shia branches.")
m(1530,'Islam',"Rabia teaches love for God alone","Rabia of Basra",770,P+"rabiah-al-adawiyah","Rabia, said to have once been enslaved, lived a poor life of prayer in Basra. She taught people to love God for himself, not for fear of hell or hope of paradise. She shaped Sufism."+AP)
m(1542,'Islam',"Sayings of the Prophet carefully collected","al-Bukhari",846,"https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/bukhari-al-810-870","Al-Bukhari travelled for years to gather reports about what Muhammad said and did, and kept only those he found sound. For Sunni Muslims his book ranks just after the Quran."+AP)
m(1667,'Islam',"Iran's new shah makes Shia Islam official","Ismail I",1501,H+"ismail-i","The young Ismail won Iran with an army of Sufi followers and was crowned in Tabriz. He made Shia Islam the state religion, and most Iranians are Shia today.")
m(2144,'Islam',"Turkey ends the caliphate","Mustafa Kemal Atatürk",1924,X+"caliphate","The Ottoman sultans had also been caliphs, leaders of Sunni Muslims. The new Turkish Republic abolished the office. No caliph since then has been widely accepted.")
m(2148,'Islam',"Muslim Brotherhood founded in Egypt","Hassan al-Banna",1928,H+"muslim-brotherhood-founded-egypt","A teacher in Ismailia started a society that wanted Islam to guide all of life. It opened schools and mosques, helped the poor and grew into a political force. Some governments have banned it.")
m(1665,'Hinduism',"Poet saints sing in everyday words","Kabir, Mirabai, Surdas",1500,H+"devotional-bhakti-traditions","Bhakti means loving devotion. Its poets sang to God in the languages people spoke, not in Sanskrit, and said that caste and learning did not matter. Their songs are still sung."+AP)
m(2115,'Hinduism',"Ramakrishna Mission joins faith and service","Vivekananda",1897,H+"vivekananda","Back from America, Vivekananda founded the mission in Calcutta in the name of his teacher Ramakrishna. For its monks, helping people is a way to serve God. It runs schools and hospitals.")
m(2160,'Hinduism',"Travancore opens temples to all castes","Chithira Thirunal Balarama Varma",1936,"https://theprint.in/pageturner/excerpt/how-this-travancore-king-sparked-off-temple-entry-reforms-for-dalit-citizens/637313; https://paperspast.natlib.govt.nz/newspapers/CHP19361114.2.96","Many Hindus had been kept out of temples because of their caste. After years of protest, the young ruler of Travancore, now in Kerala, let all Hindus into the state's temples. Other places followed later.")
m(2395,'Hinduism',"Durga Puja joins UNESCO's heritage list","",2021,"https://ich.unesco.org/en/RL/durga-puja-in-kolkata-00703","For ten days each autumn, Kolkata fills with clay figures of the goddess Durga made by local artists. The festival mixes worship and street art, and people of all classes and faiths come.")
m(1773,'Sikhism',"Amritsar founded around a holy pool","Guru Ram Das",1577,H+"ram-das-founds-amritsar; "+L+"golden-temple-sri-harmandir-sahib","The fourth Guru had a pool dug at a quiet spot in Punjab, and a town grew around it. In the water stands the Harmandir Sahib, later covered in gold and known as the Golden Temple."+AP)
m(1820,'Sikhism',"Guru Arjan put to death in Lahore","Guru Arjan, Jahangir",1606,"https://pluralism.org/the-development-of-the-sikh-community; https://www.bbc.co.uk/religion/religions/sikhism/history/history_1.shtml","The Mughal emperor Jahangir had the fifth Guru arrested, and he died in custody. For Sikhs he is their first martyr. The next Guru began to carry swords as well as teach.")
m(1890,'Sikhism',"Guru Tegh Bahadur beheaded in Delhi","Guru Tegh Bahadur, Aurangzeb",1675,"https://pluralism.org/the-development-of-the-sikh-community; https://www.bbc.co.uk/religion/religions/sikhism/history/history_1.shtml","The ninth Guru refused to give up his faith and was executed on the orders of the Mughal emperor Aurangzeb. Sikhs remember him for defending everyone's freedom to believe. A gurdwara marks the place.")
m(2360,'Sikhism',"Indian army storms the Golden Temple","Indira Gandhi, Jarnail Singh Bhindranwale",1984,"https://www.bbc.co.uk/religion/religions/sikhism/history/history_1.shtml","Armed Sikh militants had taken shelter in the holiest Sikh place. The army attacked, many people died and buildings were badly damaged. Months later the prime minister was killed, and thousands of Sikhs died in riots.")
m(2390,'Sikhism',"Border opened for Sikh pilgrims","",2019,"https://www.aljazeera.com/news/2021/11/18/pakistan-india-reopen-kartarpur-corridor-sikh-pilgrims-guru-nanak; https://www.voanews.com/south-central-asia/pakistan-opens-visa-free-border-crossing-indian-sikh-pilgrims","Guru Nanak spent his last years at Kartarpur, now in Pakistan just across the border. For his 550th birthday, India and Pakistan opened a path so that Indian pilgrims can visit without a visa.")
m(1548,'Jainism',"Giant statue of Bahubali carved from rock","Chavundaraya",981,"https://dcp-production-container.library.cornell.edu/catalog/ss:3856558; https://core.ac.uk/download/484057349.pdf","On a hill at Shravanabelagola in south India stands a man of granite over 17 metres high. Bahubali, son of the first Jain teacher, stood in thought so long that vines grew up his legs."+AP)
G=lambda x:x if isinstance(x,str) else 'REL-%04d'%x
J="https://iranicaonline.org/articles/jamsid-i"
LK=[
(955,2147,"The painted snake and the stories are about the same being.",B+"rainbow-serpent-deity"),
(1430,1432,"Muhammad died soon after his last pilgrimage, and Muslims needed a leader.",X+"caliphate"),
(1432,1480,"The question of who should lead Muslims led to the split.",X+"caliphate"),
(1480,1667,"Shia Islam now became the religion of a whole state.",H+"ismail-i"),
(1530,1546,"Al-Hallaj too spoke of burning love for God.",""),
(2144,2148,"The end of the caliphate moved al-Banna to act.",H+"muslim-brotherhood-founded-egypt"),
("HIST-4150",2144,"The new republic ended the last office of the old empire.",X+"caliphate"),
(1667,"HIST-5020","Iran had been a Shia country since the first Safavid shah.",H+"ismail-i"),
(1400,2395,"The festival celebrates the goddess and her victory.","https://ich.unesco.org/en/RL/durga-puja-in-kolkata-00703"),
(1180,1665,"The Gita teaches the way of loving devotion.",H+"devotional-bhakti-traditions"),
(1665,1810,"The Sikh scripture also holds poems by Kabir.",B+"sikhism"),
(1990,2115,"Vivekananda had been close to the Brahmo Samaj.",H+"vivekananda"),
(2110,2115,"Vivekananda came home from Chicago famous and founded the mission.",H+"vivekananda"),
(1660,1773,"The town was built by the fourth Guru after Nanak.",H+"ram-das-founds-amritsar"),
(1773,1820,"Guru Arjan had finished the temple in the pool.","https://pluralism.org/the-development-of-the-sikh-community"),
(1810,1820,"The Guru who had compiled the scripture was now seen as a threat.","https://www.bbc.co.uk/religion/religions/sikhism/history/history_1.shtml"),
(1890,1900,"The founder of the Khalsa was the son of the Guru who had been killed.","https://pluralism.org/the-development-of-the-sikh-community"),
(1773,2360,"The army attacked the temple in Amritsar.","https://www.bbc.co.uk/religion/religions/sikhism/history/history_1.shtml"),
(1660,2390,"The path leads to the place where Guru Nanak spent his last years.",P+"nanak"),
(1371,1548,"Bahubali was a son of the first Jain teacher.","https://core.ac.uk/download/484057349.pdf"),
(1060,1314,"The Sasanians made Zarathustra's religion official.",R+"military-history-and-science/sasanian-empire"),
(1062,1544,"The book tells how the two spirits fight over the world.",B+"zoroastrian-ditheism"),
(1062,1385,"Both come from the holy texts of the Avesta.",H+"avesta"),
(1314,1547,"The refugees had lived under the Sasanian state church.",H+"ancient-zoroastrianism"),
(1547,"MEDIA-1165","The paper's founder came from the Parsi community.","https://www.encyclopedia.com/environment/encyclopedias-almanacs-transcripts-and-maps/parsis"),
("GEO-1375",2034,"The Māori brought their stories to New Zealand.",H+"maori-people"),
(1655,1757,"Viracocha was one of the chief gods of the Inca.",B+"myth-viracocha"),
(1655,1830,"The story explains why the Inca rulers were children of the sun.",B+"myth-viracocha"),
(1756,2025,"Agricola's list already names Väinämöinen.","https://journal.fi/scripta/article/view/67175/27473"),
(2025,2033,"Lönnrot made the first Kalevala longer.","https://www.finlit.fi/en/kalevala"),
(1543,1549,"Christian books in a Slavic language helped the new faith to spread.",P+"saint-cyril-and-saint-methodius"),
("ART-1300",2142,"Ife is the city where the story takes place.",H+"yoruba-culture"),
# links that round 1 still lacked
(990,992,"The Book of the Dead shows Ra fighting the serpent.",B+"ra-deity"),
(990,1302,"Osiris rules the dead in both.",H+"cult-isis"),
(1030,1096,"",""),
(1090,1104,"",""),
(1104,1150,"Genesis is the first book of the Torah.",B+"genesis-creation-narrative"),
("LIT-1030",1099,"",""),
(1093,1098,"Zeus, Demeter and Hades were already part of Hesiod's family of gods.",H+"hesiod"),
(1154,"SPORT-9999","",""),
(1156,1303,"",""),
(1303,"ART-1150","",""),
("PHIL-1060",1156,"The tales are about the Buddha's earlier births.",H+"jatakas"),
("PHIL-1060",1303,"The poem tells how the Buddha found his teaching.",L+"asvaghosas-biography-buddha"),
(1120,1371,"Jains see Mahavira as the last of 24 teachers; this was the first.",B+"vardhamana-founder-jainism"),
(1120,1372,"The story is about Mahavira, who spread Jainism.",B+"vardhamana-founder-jainism"),
(1210,1301,"Matthew tells the life of Jesus from his birth.",B+"magi"),
(1305,1317,"Early Daoists shaped the old story in their own way.",B+"pangu-creates-world-taoist-creation-myth"),
(1541,1604,"Baldr is the son of Odin.",B+"baldr-deity"),
(1541,1617,"In the last battle the wolf kills Odin.",B+"fenrir-mythology"),
(1642,1759,"The Aztecs called themselves the people of the sun.",B+"legend-fifth-sun-mesoamerican-myth"),
(1150,1778,"",""),
(1373,1574,"Irish monks wrote the old stories down.",B+"irish-mythology"),
(965,1045,"",""),
("LANG-1280",1759,"",""),
]
at={e['id'] for k,v in json.load(open('../state.json')).items() if k!='links' for e in v}|{e[1] for e in E}
K=[(G(a),G(b),w,s) for a,b,w,s in LK if w and s and G(a) in at and G(b) in at]
json.dump({'events':E,'links':K},open('myth2.json','w'),ensure_ascii=False);json.dump([SU,MY],open('myth2_subs.json','w'),ensure_ascii=False)
print(len(E),len(MY),len(K),[(G(a),G(b)) for a,b,w,s in LK if w and s and not(G(a) in at and G(b) in at)])

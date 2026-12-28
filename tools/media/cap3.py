import json
C="""Horus and Seth crowning=Horus and Seth crown Pharaoh Ramesses III together
Contendings=The papyrus with the story, about 1150 BCE
Le roi Ramsès=Horus, with a falcon's head, and a pharaoh
Tempio C=Perseus kills Medusa, from a Greek temple in Sicily, 500s BCE
Gorgona=Medusa's face on a Greek roof tile
Perseo con=Perseus with the head of Medusa, Roman statue
NAMA Myst=Painted plaque from Eleusis that may show the rites
Great Eleusinian=Demeter and her daughter with a boy, copy of a Greek relief
General view=Ruins of the hall at Eleusis where the rites were held
Ishtar Gate at=The festival procession passed through the Ishtar Gate
Sirrush=Marduk's dragon on the Ishtar Gate
The Moon Goddess=Chang'e, Chinese painting, about 1500
Chang'e flies=Chang'e flies away from Yi, picture from an old book
Mid-Autumn=Lights for the Mid-Autumn Festival in Beijing
Edward Poynter=Orpheus leads Eurydice out, by Edward Poynter, 1862
Kratzenstein=He looks back and loses her, by Christian Kratzenstein, 1806
DSC00355=Animals listen to Orpheus, Roman mosaic
Kylix Theseus=Theseus drags out the Minotaur, Greek cup, about 420 BCE
Tondo Minotaur=The Minotaur on a Greek cup, about 515 BCE
Knossos silver=The labyrinth on a coin from Knossos, Crete
Temple Vesta=Remains of the temple of Vesta in Rome
VestalisMaxima=A head priestess of Vesta, 100s CE
Theodosiusi658=Theodosius I on a gold coin
1977 bis=The temple of Isis, moved to a higher island in the 1970s
Philae copt=A Christian altar inside the temple
S10.08=Stone lion at Philae, old colored photo
Naiku=The inner shrine at Ise
Ise Daijingu=Priests move to the new shrine at Ise, print from the 1800s
Susano-o no=Susanoo kills the serpent, Japanese painting, 1700s
Susanoo-no=Susanoo and the serpent, print by Yoshitoshi, 1800s
Chichen Itza 3=The pyramid of Kukulcan at Chichen Itza
Cenote-Kran=Crane used about 1905 to lift gifts out of the sacred well
Pueblo Bonito=Pueblo Bonito, the largest great house, from the air
PB kivas=Round rooms called kivas, used for ceremonies
Olaus=The temple as Olaus Magnus imagined it, 1555
The Royal Mounds=Old royal burial mounds at Uppsala today
Cuchulain in=Cú Chulainn in battle, by J. C. Leyendecker, 1911
Cudesires=The boy Cú Chulainn asks for weapons, by Stephen Reid
The third gift=The dwarfs make the hammer, by Elmer Boyd Smith
Claes=A silver hammer worn as a pendant in Viking times
Empiezan=Oldest known copy of the Popol Vuh, written about 1700
Vessel depicting=Gods at the court of the underworld on a Maya vase
Hero Twins=The hero twins, new painting after an old Maya vase
Codex Borgia=The lord of the dead and Quetzalcoatl as wind god
Quetzalcoatl tell=Quetzalcoatl in an Aztec book from the 1500s
Kaahumanu=Queen Kaʻahumanu, drawn by Louis Choris, 1816
Tamehameha=King Kamehameha II, 1824
Kamakahonu=The bay in Kona where the king ate with the women
Ernest Smith=Sky Woman falls, by the Seneca artist Ernest Smith, 1936
Stonish=Stone giants, drawn by David Cusick for his book
Zbruch=The pillar in an old drawing
PosagZe=The four sides of the pillar
Firebird=Ivan catches a feather of the Firebird, by Ivan Bilibin
Ivan Bilibin 019=A prince and princess ride the grey wolf, by Ivan Bilibin
Wind River=Plan of a Shoshone Sun Dance lodge, 1919
Cheyenne=Cheyenne people at a Sun Dance, about 1909
FranzBoas=Franz Boas, who wrote down the story
Intellectual=The Inuit shaman Unaleq and his wife Tûglik, 1920s
Washington=Washington Matthews, an army doctor who learned Navajo
Ye'ii=Navajo weaving with holy people, 1920s
The Raven Flood=Totem pole with another Raven story, Alaska
Tlingit totem=Tlingit totem pole in Ketchikan, Alaska
Peyote ceremony=A tipi ready for a ceremony
TCMI=Staff, rattle and fan used in the ceremony
Quanah=Quanah Parker, Comanche leader who spread the faith
Inti Raymi.jpg=The Inca is carried in at the festival, Cuzco
Inti Raymi2=A dancer at the festival
Cuzco Sacs=The festival in 1966
Emperor=Emperor Hirohito meets General MacArthur, September 1945
Yasukuni=Yasukuni Shrine in Tokyo, once run by the army and navy
Witchcraft=The museum of witchcraft that Gardner's partner founded
Wiccan=A Wiccan altar for the spring feast of Beltane, Wales
Confuciustomb=The grave of Confucius, attacked in 1966 and later repaired
SuzhouGarden=Carved figures with their heads knocked off, Suzhou
1966-08=The newspaper article that called for the attacks, 1966
Sveinbjörn=Sveinbjörn Beinteinsson at a ceremony, 1991
Þingblót=Members at Thingvellir, 2009
Coyolxāuhqui=Coyolxauhqui in the colors she may have had
Templo Mayor=The Great Temple's ruins in the middle of Mexico City
Eduardo=Eduardo Matos Moctezuma, who led the digging
Babalawo=An Ifa priest at work with the chain
Brooklyn Museum 75=Carved board used by Ifa priests
Tapper=Tapper for calling the god of wisdom, Yoruba
ULURU=Uluru in the evening light
Uluru petro=Old paintings on the rock at Uluru"""
C=[l.split('=',1) for l in C.splitlines()]
DROP=['Raven and the First','Gardner and Com','Mother of the Sea','John R. Swanton']
O=[];used=set()
for l in open('b_myth3.txt'):
    p=l.rstrip('\n').split('|')
    if p[0]=='I':
        if any(p[2].startswith(x) for x in DROP): continue
        h=[(a,b) for a,b in C if p[2].startswith(a)]
        if h: a,b=max(h,key=lambda t:len(t[0]));p[3]=b;used.add(a)
        assert p[3]!='LOOK' and len(p[3])<=62,(p,len(p[3]))
    O.append('|'.join(p))
print([a for a,b in C if a not in used])
open('b_myth3.txt','w').write('\n'.join(O)+'\n');print(len(O))
S="""Contendings=Chester Beatty Library;Chang'e flies=Old book picture;The Moon Goddess=Unidentified artist, after Tang Yin, The Met;Great Eleusinian=Gleb Simonov;NAMA Myst=Marsyas;Kylix Theseus=Marie-Lan Nguyen;Tondo Minotaur=Marie-Lan Nguyen;Edward Poynter=Edward Poynter;Kratzenstein=Christian Kratzenstein;Theodosiusi=Classical Numismatic Group;Philae copt=Rémih;Ise Daijingu=Japanese print, British Museum;S10.08=Brooklyn Museum;Cuchulain in=J. C. Leyendecker;Codex Borgia=Codex Borgia;Quetzalcoatl tell=Codex Telleriano-Remensis;Firebird=Ivan Bilibin;Zbruch=Old drawing;FranzBoas=Unknown author;Washington=National Library of Medicine;Ye'ii=Navajo weaver, McNay Art Museum;The Raven Flood=US National Archives;Tlingit totem=Unknown author;Witchcraft=fotodiscs4u;1966-08=China Pictorial;Tapper=Art Institute of Chicago;Brooklyn Museum 75=Brooklyn Museum;Templo Mayor=Mike Peel;Intellectual=Kaj Birket-Smith;Confuciustomb=Rolf Müller;Sveinbj=Jónína K. Berg;Þing=Lenka Kovářová;The Royal=Carl L. Thunberg"""
c=json.load(open('credit.json'));N=[o.split('|')[2] for o in O if o[0]=='I']
for s in S.split(';'):
    a,b=s.split('=');m=[n for n in N if n.startswith(a)];assert m,a
    for n in m: c[n]=b
json.dump(c,open('credit.json','w'),ensure_ascii=False)

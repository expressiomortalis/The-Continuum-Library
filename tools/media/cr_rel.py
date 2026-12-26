import json
C=json.load(open('credit.json'));N=sorted({l.rstrip('\n').split('|')[2] for l in open('b_rel.txt') if l[0]=='I'})
S="""Astasahasrika=The Met;MonasteroAntonio2=LorisRomito;AXUM=Classical Numismatic Group;Amaterasu cave=Utagawa Kunisada;Mural painting of Guru Nanak=Amritpal Singh Mann;PA07113=Jacob Burghart;Edit de nantes=Henry IV of France;C-613=ColBase, Tokyo National Museum;Besht Shul1=Klezmer;Voodoo.jpg=John Clark Ridpath;Swami Vivekananda-1893=Thomas Harrison;John t scopes=Watson Davis, Smithsonian Institution;Tennessee v=Smithsonian Institution;Great Isaiah=Ardon Bar Hama;0798-29=Hans Lachmann, Bundesarchiv;Haemi=Korea.net;Hunefer=Ancient Egyptian papyrus;Bestanddeelnr, 254-7064=Dutch National Archives;CardinalBea=Ambrosius007;BodhidharmaYoshi=Tsukioka Yoshitoshi;Cruz=x;Saint Grégoire=Vardan of Baghesh;Meister des Hild=Rupertsberg Codex, 1100s;Hildegard von Bingen.jpg=Rupertsberg Codex, 1100s"""
for q in S.split(';'):
    k,v=q.split('=');x=[n for n in N if k in n]
    if len(x)!=1: print(k,x);continue
    C[x[0]]=v
json.dump(C,open('credit.json','w'),ensure_ascii=False)

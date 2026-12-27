import json
C=json.load(open('credit.json'));N=sorted({l.rstrip('\n').split('|')[2] for l in open('b_lang.txt') if l[0]=='I'})
S="""Behistun relief=dynamomosquito and Pentocelo;Shuowen-子=Xu Shen, Xu Xuan;Toganoo=Minamoto no Kaneyuki (attributed);Azbuka 1574=Ivan Fyodorov;Early Yiddish=Simhah ben Yehudah;Orrmulum=Orm, about 1175;Charles-Michel de L=James Posselwhite;Gallaudet circa=Unknown photographer;Cardinal vowels=Ishwar;Saussure by=Frank-Henri Jullien;Jimmy Carter with=White House, US National Archives;Eyak lang=Ishwar, P. S. Burton;Sami Language Rec=Johanna Roto, Nordregio;Lesser Antilles=NASA MODIS;Transformer-model=Ashish Vaswani et al.;Human Language Fam=Industrius, Mttll;Kam-med=National Museum of Denmark;Stokoe=Lynn Johnson;Chomsky portrait 2017=Σ, Wugapodes, Jonnmann;Hengwrt=National Library of Wales;Edward Sapir=Unknown photographer;Indo-European mig=DEMIS Mapserver;Portrait photograph of Noam=W. U. S. van Lessen Kloeke;Navajo Indian comm=US National Archives;Photograph of Navajo=US National Archives;Linguist Joseph=Unknown photographer;Laurent clerc=Unknown photographer;ChoctawCoders=Unknown photographer"""
for q in S.split(';'):
    k,v=q.split('=');x=[n for n in N if k in n]
    if len(x)!=1: print(k,x);continue
    C[x[0]]=v
json.dump(C,open('credit.json','w'),ensure_ascii=False)

import json
C=json.load(open('credit.json'));N=sorted({l.rstrip('\n').split('|')[2] for l in open('b_myth.txt') if l[0]=='I'})
S="""Chaos Monster=Austen Henry Layard;Dunhuang Mara=Dunhuang painting, 900s;Pangu.jpg=Sancai Tuhui, 1609;Kobayashi Izanami=Kobayashi Eitaku;Rebuke of Adam=Charles-Joseph Natoire, The Met;Stgeorge=Gustave Moreau;Tissot The=James Tissot;Heinrich fueger=Heinrich Füger;Mignard=Pierre Mignard;Riders of th=John Duncan;Damsel of the Sanct=Dante Gabriel Rossetti;Audhumla=Nicolai Abildgaard;Dürer=Albrecht Dürer, National Gallery of Art;Indra, Chief=LACMA;Bhagavata Purana=LACMA;Woodpecker=Cleveland Museum of Art;Papyrus of Hunefer=Ancient Egyptian papyrus;Set speared=Ancient Egyptian papyrus"""
for q in S.split(';'):
    k,v=q.split('=');x=[n for n in N if k in n]
    if len(x)!=1: print(k,x);continue
    C[x[0]]=v
json.dump(C,open('credit.json','w'),ensure_ascii=False)

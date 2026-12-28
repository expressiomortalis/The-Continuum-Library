import json
s=json.load(open('state.json'));N={'trunk':'Trunk','ai':'AI'}
E={e['id']:(N.get(b,b.capitalize()),e) for b,l in s.items() if b!='links' for e in l}
E={k:(('Earth Science' if b=='Earth' else 'Sports' if b=='Sport' else b),e) for k,(b,e) in E.items()}
o=[];p=o.append;used=[]
def yr(e):return e['year']+' '+{'CE':'CE','BCE':'BCE'}.get(e['scale'],e['scale'].lower())
def tab(rows):
  p('| ID | Event | Year | Now | Suggested | Why |');p('|---|---|---|---|---|---|')
  for i,to,why in rows:
    b,e=E[i];used.append((i,to));p(f"| {i} | {e['title']} | {yr(e)} | {b} | {to} | {why} |")
  p('')
p('''# Reorganising the events: the plan (25 Dec 2026)

**Status: proposal. Nothing has been changed.** Approved groups are carried out in the Draft sheet only, not on the site and not in Team SYNAPSE (decided 25 Dec, 7:50 PM). Each group needs its own yes from the project lead.

## How I decided
1. Fits no branch: it stays on the Trunk.
2. Two or more branches clearly grew from it: it is a foundation and stays.
3. Belongs mainly to one subject: it moves to that branch.
4. **One addition I suggest:** the event a branch starts from always stays on the Trunk, even if it belongs to one subject. The site needs it there, and it gives a clear rule: the first law code stays, the second moves.

## Part 1: all inconsistencies
| # | What doesn't fit | Events | How I would solve it, and why | Mark |
|---|---|---|---|---|
| 1 | Early writing is in two places | TR-1990, 2020, 2440, 2620, 2680, 2710; LANG-1030, 1060, 1090, 1210 | See group 1. Cuneiform and hieroglyphs fed several branches; the other four led only to Language. | my decision |
| 2 | Early grammar is in two places | TR-2860; LANG-1120 | Move the Sanskrit grammar to Language. No other subject grew from it. | fix |
| 3 | Language starts 135,000 years ago, but its first event is from 3200 BCE | TR-0580, LANG-1000 | Keep the start: speech really is where language begins. Writing leaves no trace before about 3200 BCE, so the gap is honest. | leave |
| 4 | Biology starts at a medicine event | TR-2830 | Start Biology at the Academy (TR-2890), where Aristotle studied; that link already exists. Hippocratic medicine stays, because Medicine, Biology and Psychology all grew from it. | fix |
| 5 | The "last option" rule was never applied to the older Trunk events | whole Trunk | This plan does it. | fix |
| 6 | Pyramids and great stone buildings are split | TR-1300, 2200, 2230; ARCH-1000 | Move the three Trunk events to Architecture. | fix |
| 7 | Empires and states are split | TR-2050, 2320; HIST-1120, 1390 | Move both to History. | fix |
| 8 | Law codes are split | TR-2380, 2500; POL-1030, 1090 | Move Babylon's code. The first code stays, because Politics starts there. | fix |
| 9 | Early mathematics is split | TR-2065, 2155, 2470, 2560, 2950, 3130, 3160; MATH-1000 on | Move four that are only mathematics. Geometry, algebra and the number systems stay as foundations. | my decision |
| 10 | Schools are split | TR-2890; EDU-1030 | Leave the Academy: Biology, Philosophy, Astronomy and Education link to it. | leave |
| 11 | Money is split | TR-2740; ECON-1000, 1030 | Move the first coins to Economics. | fix |
| 12 | Light is split | TR-3220; PHY-1030 | Move it to Physics. Its link to photography stays. | fix |
| 13 | Religion, Sports and Music also have long empty starts | TR-0610, 0700, 0820 | Leave: these are the oldest traces of each subject. | leave |
| 14 | **New:** democracy is on the Trunk, but Rome's votes and laws are on Politics | TR-2800; POL-1030, 1045 | Move it to Politics. | fix |
| 15 | **New:** three branches hold an event older than their own start | PHY-0970 (600 BCE, start 300 BCE); COMP-1000 (100 BCE, start 820 CE); PHIL-1000 (700 BCE, start 585 BCE) | Give Physics and Computing an earlier start (Part 4). Leave Philosophy: both dates are approximate, and no earlier Trunk event suits it. | fix |
| 16 | **New:** two branches start at events of another subject | TR-2920 logic starts Psychology; TR-2950 geometry starts Physics | Start Psychology at Hippocratic medicine, which led to the four humours (PSY-1030), and Physics at the royal cubit. Both old events stay as foundations. | fix |
| 17 | **New:** early sculpture is on the Trunk, later sculpture on Art | TR-0850, 0940; ART-1000, 1030 | Move both to Art. This also fills part of its empty start. | fix |
| 18 | **New:** glass is on the Trunk, porcelain on Chemistry | TR-2245; CHEM-1180 | Move glass to Chemistry. It could also stay with pottery and metals. | my decision |
| 19 | **New:** printing is split between the Trunk and Media | TR-3190, 3250, 3310; MEDIA-1030 | Leave: they are steps towards the press, and six branches grew from the press. | leave |
| 20 | **New:** the model of the heavens is on the Trunk, other models on Astronomy | TR-3100; AST-1030, 1060 | Leave: Physics and Geography grew from it as well. | my decision |
| 21 | **New:** the same event twice | PHY-3720, ENG-2770 (blue LED, 1992) | Merge into ENG-2770, which has the links, and carry over the picture or video. The total then drops by one, to 1,901. | fix |
| 22 | **New:** astronomy is split between Physics and Astronomy | 8 events, group 11 | Move them to Astronomy. | my decision |
| 23 | **New:** History holds events whose twins are on another branch | 13 events, group 12 | Move them next to their twins. | my decision |
| 24 | **New:** smaller splits: vaccines, telegraph, social media, game consoles | 6 events, group 13 | Move them next to their twins. | my decision |

## Part 2: Trunk events, group by group
The new IDs fit the time order and leave room on both sides.

### Group 1: scripts
**A. Keep early writing on the Trunk.** Best case: writing is a basic that everything uses, and the rulebook names it as one. Cuneiform led to Language, Literature, Geography and Politics. Then the Indus script (LANG-1030) should come to the Trunk, and to be fair Maya writing (LANG-1150) as well, since it was also a separate invention. Brahmi, small seal script and Cyrillic grew out of older scripts, yet so did the Phoenician and Greek alphabets, so they would have to come too, and then the Korean alphabet of 1443 as well. The Trunk grows by six, against your "last option" rule.

**B. Move all of it to Language.** Best case: every script is in one place, in time order, and the rule is simple. But the Trunk loses writing, one of its most important basics, and History needs a new start: the growth of Uruk into a city (TR-1960). Cuneiform would become LANG-0970 and hieroglyphs LANG-0985.

**C. My suggestion, in between: the invention of writing stays, the later scripts move.** Cuneiform and hieroglyphs stay, because several branches grew from them. The four scripts that led only to Language join the others there. This is what your own test gives. The weak point: scripts are still in two places, but now for a clear reason.
''')
tab([('TR-1990','stays (B: LANG-0970)','Language, Literature, Geography and Politics grew from it. History starts here.'),
('TR-2020','stays (B: LANG-0985)','Led to Language and to the written records of medicine and mathematics.'),
('TR-2440','LANG-1036','Leads only to the Phoenician alphabet.'),
('TR-2620','LANG-1042','Leads only to later scripts, both on Language.'),
('TR-2680','LANG-1046','Leads only to the Greek alphabet and Brahmi.'),
('TR-2710','LANG-1050','Leads only to Cyrillic and the phonetic alphabet, both on Language.')])
p('### Group 2: grammar');tab([('TR-2860','LANG-1055','Purely about language. The first Greek grammar is already there.')])
p('### Group 3: great buildings');tab([('TR-1300','ARCH-0940','A stone wall and tower: architecture, and nothing else grew from it.'),
('TR-2200','ARCH-1010','Its links to branches all go to Architecture, where the first stone pyramid is.'),
('TR-2230','ARCH-1020','A stone monument with no links to other branches.'),
('TR-0340','stays (close call)','A building of a kind, but far older than the start of Architecture (9600 BCE).'),
('TR-2140','stays (close call)','City life is a basic. It stays with Çatalhöyük and Uruk.')])
p('### Group 4: states and empires');tab([('TR-2050','HIST-0940','The founding of a state, like China or Persia on History.'),
('TR-2320','HIST-0970','An empire, like the others on History.'),
('TR-1960','stays (close call)','The growth of cities led to writing, a basic for everything else.')])
p('### Group 5: law and government');tab([('TR-2500','POL-0970','A law code, like the Twelve Tables on Politics.'),
('TR-2800','POL-1015','A form of government. The debt reform before it and the philosophy after it stay linked.'),
('TR-2380','stays','Politics starts here.')])
p('### Group 6: early mathematics');tab([('TR-2065','MATH-0880','Written sums: mathematics only.'),('TR-2155','MATH-0910','A multiplication table: mathematics only.'),
('TR-2470','MATH-0940','A list of number triples: mathematics only.'),
('TR-2560','MATH-0970','Mathematics starts here today, but older mathematics would now come before it. The new start is the number signs (TR-1930).'),
('TR-2950','stays','Mathematics, Philosophy and Music grew from it.'),('TR-3160','stays','Mathematics and Computing grew from it.'),
('TR-3130','stays (close call)','Leads only to Mathematics so far, but it belongs with the number systems that everyone uses.')])
p('Number systems and counting (TR-0790, 1030, 1930, 2080, 2410, 3280) stay together: counting is a basic.\n')
p('### Group 7: money');tab([('TR-2740','ECON-1045','Money. Silver and cowrie shells are already on Economics.')])
p('### Group 8: early art');tab([('TR-0850','ART-0910','Sculpture, like the Nok figures on Art.'),('TR-0940','ART-0940','Sculpture, too. Its link to pottery stays.'),
('TR-0670','stays (close call)','Older than the start of Art, and one of the first signs of symbols of any kind.')])
p('### Group 9: light and glass');tab([('TR-3220','PHY-1045','The work before it and the law of refraction after it are both on Physics.'),
('TR-2245','CHEM-0970','A new material made by heating, like porcelain on Chemistry.')])
p('### Group 10: close calls I would leave');tab([('TR-2830','stays','Medicine, Biology and Psychology grew from it. If it moves: MED-1015.'),
('TR-2890','stays','Biology, Philosophy, Astronomy and Education link to it.'),
('TR-3100','stays','Astronomy, Physics and Geography grew from it. If it moves: AST-1165.'),
('TR-2980','stays','A library for every subject. Moving it to Education would also be possible.'),
('TR-3190','stays','A step towards the printing press. If it moves: MEDIA-1010.'),
('TR-3250','stays','The same. If it moves: MEDIA-1020.'),
('TR-1870','stays','It belongs with the dugout canoe: boats are a basic.'),
('TR-2650','stays','Copper, gold, bronze and iron stay together. Five branches grew from bronze.')])
p('''Whole families that stay because no branch fits: early humans and tools; fire, food and drink; farming and animals; clothing, thread and textiles; calendars and time (TR-1315, 2290, 2590, 3055, 3115, 3340); measuring (TR-2095, 2170); wells, canals and tracks; the Silk Road; papermaking. The printing press stays because six branches grew from it.

## Part 3: events on the wrong branch
New IDs follow once a group is approved.

### Group 11: astronomy now on Physics''')
A='Astronomy'
tab([('PHY-1090',A,'The model of the heavens. The older idea of a moving Earth (AST-1060) is there.'),('PHY-1150',A,'About the paths of planets. Two of the events it was built on are already there (AST-1360, AST-1390).'),
('PHY-1180',A,"Galileo's Moon craters of the same year are on Astronomy (AST-1420)."),('PHY-1210',A,'About planets; it belongs with elliptical orbits.'),
('PHY-2950',A,'Andromeda as another galaxy and the beginning of the universe are there.'),('PHY-3520',A,'The ripples in the same afterglow are there (AST-2950).'),
('PHY-3790',A,'The age of the universe is there (AST-3130).'),('PHY-3970',A,'The giant black hole in the Milky Way is there (AST-3100).')])
p('Newton, the eclipse of 1919, relativity and gravitational waves stay on Physics: they are about physical laws.\n')
p('### Group 12: events now on History')
tab([('HIST-1060','Sports','The modern Olympic Games are there.'),('HIST-1750','Politics','Roman law and the Tang code are there.'),
('HIST-1990','Religion','A split of the church; the Sunni-Shia split is there.'),('HIST-2170','Politics',"England's parliament of 1265 is there."),
('HIST-2620','Geography','The route around southern Africa is there.'),('HIST-2650','Religion',"England's break from Rome is there."),
('HIST-2710','Geography','A voyage of exploration, like the others there.'),('HIST-3160','Engineering','The steam engines before and after it are there.'),
('HIST-3790','Engineering','The Panama Canal is there.'),('HIST-3880','Politics','Women elected in Finland is there.'),
('HIST-4510','Politics','The League of Nations is there.'),('HIST-4570','Politics','The Genocide Convention of the same year is there.'),
('HIST-4900',A,'The first human in space and the first spacewalk are there.')])
p('''Left on History, close calls: the March on Washington, the Atlantic voyage of 1492, the slave trade and abolition, the Black Death, the Great Depression and COVID-19. All of them changed whole societies.

### Group 13: smaller splits''')
tab([('BIO-1420','Medicine','Inoculation and the other vaccines are there.'),('BIO-1840','Medicine',"Koch's next discovery, the cause of tuberculosis, is there."),
('COMP-1270','Engineering','The telephone and the radio signal are there.'),('COMP-3670','Media','Twitter is there.'),('COMP-3700','Media','Netflix and Douyin are there.'),
('MEDIA-1930','Computing','Pong, which grew from it, is there.')])
p('### Group 14: the duplicate');tab([('PHY-3720','merge into ENG-2770','The same invention by the same three people. ENG-2770 has two links, this one has none.')])
p('Pairs that look alike but are two different events, so both stay: gunpowder in 850 and 1044, insulin in 1921 and 1922, X-rays in 1895 and 1896, the first atomic test and the bombs on Japan.\n')
p('''## Part 4: where the 24 branches start
These starts are set in the site's code, not in Draft, so approved changes wait until the site is updated.

| Branch | Start now | Right? | New start |
|---|---|---|---|''')
D='Language TR-0580,Religion TR-0610,Sports TR-0700,Art TR-0730,Geography TR-0760,Music TR-0820,Architecture TR-1180,Economics TR-1330,Chemistry TR-1630,Astronomy TR-1690,Engineering TR-1840,History TR-1990,Media TR-2110,Education TR-2260,Literature TR-2350,Politics TR-2380,Medicine TR-2530,Mathematics TR-2560,Philosophy TR-2770,Biology TR-2830,Psychology TR-2920,Physics TR-2950,Earth Science TR-3010,Computing TR-3160'
C={'Mathematics':('no, if group 6 is approved','TR-1930'),'Biology':('no, it is about medicine','TR-2890'),'Psychology':('no, it is about logic','TR-2830'),'Physics':('no, it is geometry, and younger than PHY-0970','TR-2095'),'Computing':('no, it is younger than COMP-1000','TR-2965'),
'History':('yes; only with option B it needs a new one','(B: TR-1960)'),'Philosophy':('yes, although PHIL-1000 is slightly older',''),'Earth Science':('yes, although it is close to Geography','')}
for x in D.split(','):
  n,i=x.rsplit(' ',1);r,t=C.get(n,('yes',''))
  if t.startswith('TR'):t+=' '+E[t][1]['title']
  p(f"| {n} | {i} {E[i][1]['title']} | {r} | {t} |")
open('plan.md','w').write('\n'.join(o)+'\n')
# checks
import re
ids={i for i in E}
new=[re.findall(r'^[A-Z]+-\d{4}$',t)[0] for i,t in used if re.match(r'^[A-Z]+-\d{4}$',t)]
print('moves with new id',len(new),'clash',[n for n in new if n in ids],'dups',len(new)-len(set(new)))
def y(e):
  v=float(e['year'].replace(',',''));c=e['scale'];return v if c=='CE' else -v if c=='BCE' else -v*{'T':1e3,'M':1e6,'B':1e9}[c[0]]
allv={i:y(e) for i,(b,e) in E.items()}
for i,t in used:
  if t in new: allv[t]=y(E[i][1]);allv.pop(i,None)
for pre in {n.split('-')[0] for n in new}:
  q=sorted(k for k in allv if k.startswith(pre+'-'));bad=[(a,b) for a,b in zip(q,q[1:]) if allv[a]>allv[b]];print(pre,bad)
print('unknown full ids',[x for x in re.findall(r'\b[A-Z]{2,5}-\d{4}\b','\n'.join(o)) if x not in ids and x not in new])
print(len(used),len({i for i,_ in used}));print(wc:=len('\n'.join(o)))

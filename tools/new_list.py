import json,re
S=json.load(open('state.json')); K=[k for k in S if k!='links']
N='''politics|Common people's votes become law in Rome||287|BCE|the Hortensian Law; end of the struggle of the orders
politics|Independent African countries form a union||1963|CE|Organisation of African Unity, Addis Ababa
politics|Citizenship extended across the Roman Empire|Caracalla|212|CE|the Antonine Constitution
politics|Southeast Asian countries form ASEAN||1967|CE|
politics|Court recognises Indigenous land rights in Australia|Eddie Mabo|1992|CE|Mabo decision, High Court of Australia
medicine|Early public hospital opens at Caesarea|Basil of Caesarea|369|CE|the Basileias; year varies by source (about 369 to 372)
medicine|First recorded plague pandemic begins||541|CE|Plague of Justinian; check HISTORY and MEDICINE in all_events.txt first
medicine|State-ordered book of medicines compiled in China|Su Jing|659|CE|Tang pharmacopoeia, Xinxiu bencao
chemistry|Alcohol distilled for use as medicine|Taddeo Alderotti|1280|CE|distilled wine, aqua vitae, in 13th-century Italy; check the best date
chemistry|Strong acids described in alchemy texts||1310|CE|texts under the name Geber (pseudo-Geber); date approximate
chemistry|Early chemistry textbook published|Andreas Libavius|1597|CE|Alchemia
chemistry|Gases told apart from ordinary air|Jan Baptist van Helmont|1648|CE|he made the word "gas"; Ortus medicinae published 1648
psychology|London hospital takes in mentally ill patients||1403|CE|Bethlem (Bedlam): records of mentally ill patients from 1403 or earlier
psychology|Memory and emotions studied through experience|Juan Luis Vives|1538|CE|De anima et vita
psychology|Large study of melancholy published|Robert Burton|1621|CE|The Anatomy of Melancholy
philosophy|Yoga practice set out in short verses|Patanjali|400|CE|Yoga Sutras; date approximate and debated
religion|Kingdom of Aksum adopts Christianity|Ezana, Frumentius|330|CE|Ethiopia; date approximate
religion|Vodou ceremony precedes revolt in Haiti|Dutty Boukman|1791|CE|Bois Caïman; details are debated by historians
religion|Hare Krishna society founded in New York|A. C. Bhaktivedanta Swami Prabhupada|1966|CE|ISKCON
religion|Native American religious freedom protected by law||1978|CE|American Indian Religious Freedom Act
religion|First pope from Latin America elected|Francis|2013|CE|
art|Kangaroo painted on rock in Australia||17.3|Thousand years ago|Kimberley, dated in 2021 with mud wasp nests, about 17,300 years
art|Giant stone figures raised on Rapa Nui||1250|CE|moai of Easter Island; date range about 1250 to 1500
art|Porcelain seeds fill a London gallery hall|Ai Weiwei|2010|CE|Sunflower Seeds, Tate Modern
art|Dinner Party honours women in history|Judy Chicago|1979|CE|
earth|Oldest known mineral grains dated|Simon Wilde, John Valley|2001|CE|zircon crystals of 4.4 billion years, Jack Hills, Australia
earth|Ice core records 800,000 years of climate||2004|CE|EPICA, Antarctica; check whether 2004 (740,000 years) or 2007/2008 fits the title better
literature|Persepolis tells an Iranian childhood in pictures|Marjane Satrapi|2000|CE|
literature|Novel recalls the Nigerian civil war|Chimamanda Ngozi Adichie|2006|CE|Half of a Yellow Sun
literature|Hindi novel wins International Booker Prize|Geetanjali Shree, Daisy Rockwell|2022|CE|Tomb of Sand
language|Indonesian chosen as language of unity||1928|CE|Youth Pledge
language|Swahili spelling and grammar standardised||1930|CE|Inter-Territorial Language Committee
language|Māori language nests open for young children||1982|CE|Kōhanga reo, New Zealand
media|Video film starts Nigeria's home movie boom|Kenneth Nnebue|1992|CE|Living in Bondage; Nollywood
media|Electronic reader brings books to screens||2007|CE|Amazon Kindle
education|Timbuktu grows into a centre of learning||1450|CE|Sankoré; mosque, scholars and manuscripts; choose the date the source supports
education|Countries pledge basic education for all||1990|CE|Jomtien, Thailand
history|Kushite kings rule Egypt|Piye|744|BCE|the 25th dynasty; year varies by source
history|Srivijaya controls trade through Malacca Strait||683|CE|Sumatra; inscription of 683
history|Swahili trading towns grow rich||1000|CE|Kilwa, Mombasa, Mogadishu; date approximate
architecture|Steep pyramids built for rulers at Meroë||300|BCE|kingdom of Kush, now Sudan; date approximate
geography|Lapita seafarers settle islands of the Pacific||1100|BCE|Tonga, Samoa, Fiji, Vanuatu; date approximate; ancestors of the Polynesians
geography|Earth's size worked out from a mountain|Al-Biruni|1020|CE|at Nandana; date approximate
geography|Polynesian voyagers settle New Zealand||1280|CE|date approximate, about 1250 to 1300
geography|Canoe sails to Tahiti without instruments|Mau Piailug|1976|CE|Hōkūleʻa
engineering|Eel traps built of stone at Budj Bim||6.6|Thousand years ago|Gunditjmara people, Australia
engineering|Windmills grind grain in Persia||900|CE|vertical-axis mills of Sistan; date approximate
engineering|Machine for cooling by evaporation patented|Jacob Perkins|1834|CE|first working vapour-compression refrigeration
engineering|Wind turbine makes electricity|James Blyth|1887|CE|Scotland; Charles Brush in the USA a little later
biology|New wheat varieties multiply harvests|Norman Borlaug|1965|CE|the Green Revolution, India and Pakistan; choose the year the source supports'''.split('\n')
P=[dict(zip(('branch','title','figures','year','scale','hint'),x.split('|'))) for x in N]
for i,x in enumerate(P): x['id']=f'NEW-{i+1:04d}'
print(len(P)); T={e['title'].lower():e['id'] for k in K for e in S[k]}
print('same title',[x['title'] for x in P if x['title'].lower() in T])
key=r'hortens|arthashastra|kautilya|caracalla|antonin|asean|mabo|basil|plague|pharmacop|alderotti|pseudo-geber|libavius|helmont|bethlem|bedlam|vives|burton|patanjali|ezana|aksum|vodou|iskcon|krishna|pope|rapa nui|easter island|benin|judy chicago|zircon|ice core|persepolis|adichie|geetanjali|youth pledge|swahili|nollywood|kindle|e-reader|timbuktu|jomtien|kush|srivijaya|great zimbabwe|lapita|biruni|hokule|budj|windmill|perkins|blyth|brush|borlaug'
for k in K:
    for e in S[k]:
        if re.search(key,e['title']+' '+e['figures']+' '+e['note'],re.I): print('  exists?',e['id'],e['year'],e['title'],'|',re.search(key,e['title']+' '+e['figures']+' '+e['note'],re.I).group())
json.dump(P,open('cards/new_all.json','w'),ensure_ascii=False,indent=1)

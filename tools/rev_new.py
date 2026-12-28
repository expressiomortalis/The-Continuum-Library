import json,sys
S=json.load(open('state.json')); at={e['id']:e['title'] for k in S if k!='links' for e in S[k]}; at.update({x['id']:'*'+x['title'] for x in json.load(open('cards/new_all.json'))})
for n in sys.argv[1:]:
    for x in json.load(open(f'cards/done_N_{n}.json')):
        print(f"{x['id']} {x['branch']} [{x['verdict']}] {x['title']} | {x['figures']} | {x['year']} {x['scale']}\n   {x['note']} ({len(x['note'].split())})\n   {' ; '.join(x['sources'])}")
        for l in x['links']: print('   L',at.get(l['from'],l['from']+' ??'),'->',at.get(l['to'],l['to']+' ??'),':',l['why'])
        if x['comment']: print('   C',x['comment'][:260])

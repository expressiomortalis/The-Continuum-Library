# syncreq.py BRANCH EVENTFILES,.. COMMIT [other branches whose links changed] : prints the two Sheets requests (1: formula + new rows, 2: paste values)
import json,sys
R='/home/claude/data/r2/';d=json.load(open(R+'state.json'));W=json.load(open(R+'sync_where.json'));S=json.load(open(R+'sheet_ids.json'));S['trunk']=850672434
b,fs,c,*o=sys.argv[1:];N={e[1] for f in fs.split(',') for e in json.load(open(R+'gaps/'+f))['events'] if e[0]==b}
I=[i+2 for i,e in enumerate(d[b]) if e['id'] in N];runs=[]
for i in I:
    if runs and runs[-1][1]==i: runs[-1][1]=i+1
    else: runs.append([i,i+1])
a=[{"updateCells":{"start":{"sheetId":990001,"rowIndex":0,"columnIndex":0},"rows":[{"values":[{"userEnteredValue":{"formulaValue":f'=IMPORTDATA("https://raw.githubusercontent.com/expressiomortalis/The-Continuum-Library/{c}/draft.csv")'}}]}],"fields":"userEnteredValue"}}]
a+=[{"insertDimension":{"range":{"sheetId":S[b],"dimension":"ROWS","startIndex":x,"endIndex":y},"inheritFromBefore":True}} for x,y in runs]
print(json.dumps(a));p=[]
for k in [b,*o]:
    s,n=W[k]
    for x,y in ((0,6),(7,18)): p.append({"copyPaste":{"source":{"sheetId":990001,"startRowIndex":s,"endRowIndex":s+n,"startColumnIndex":x,"endColumnIndex":y},"destination":{"sheetId":S[k],"startRowIndex":2,"endRowIndex":2+n,"startColumnIndex":x,"endColumnIndex":y},"pasteType":"PASTE_VALUES"}})
    p.append({"findReplace":{"find":"⏎","replacement":"\n","range":{"sheetId":S[k],"startRowIndex":2,"endRowIndex":2+n,"startColumnIndex":17,"endColumnIndex":18}}})
print();print(json.dumps(p,ensure_ascii=False));print(len(I),'rows',W[b])

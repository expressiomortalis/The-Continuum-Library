# split.py : IMPORTDATA refuses files over 2 MB, so draft.csv is also written as draft-1.csv, draft-2.csv, draft-3.csv.
# Prints the sync row index where each part starts.
import csv
R=list(csv.reader(open('/home/claude/data/sheetsync/draft.csv')));n=(len(R)+2)//3
for k in range(3):
    csv.writer(open(f'/home/claude/data/sheetsync/draft-{k+1}.csv','w',newline='')).writerows(R[k*n:(k+1)*n]);print('part',k+1,'sync row index',k*n)

# epmc.py PMCID name... : figures of an open-access paper (CC BY only!) from Europe PMC -> raw/PMCID_name
import zipfile,os,sys,subprocess,time
p,*w=sys.argv[1:]
for t in range(6):
    subprocess.run(['curl','-sL','-m','240','-o','/tmp/'+p+'.zip',f'https://www.ebi.ac.uk/europepmc/webservices/rest/{p}/supplementaryFiles?includeInlineImage=true'])
    try: z=zipfile.ZipFile('/tmp/'+p+'.zip');break
    except Exception: time.sleep(5)
else: sys.exit(p+' failed')
for i in z.infolist():
    if i.filename.lower().endswith(('.jpg','.png')) and (not w or any(x in i.filename for x in w)): open(f'raw/{p}_'+os.path.basename(i.filename),'wb').write(z.read(i));print(i.filename,i.file_size)

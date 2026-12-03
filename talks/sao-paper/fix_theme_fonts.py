import sys,zipfile,shutil,re
f=sys.argv[1]; tmp=f+'.tmp'
zi=zipfile.ZipFile(f); zo=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED)
for it in zi.infolist():
    d=zi.read(it.filename)
    if it.filename.startswith('ppt/theme/theme') and it.filename.endswith('.xml'):
        s=d.decode('utf-8')
        s=s.replace('<a:ea typeface=""/>','<a:ea typeface="맑은 고딕"/>')
        s=re.sub(r'<a:font script="Hang" typeface="[^"]*"/>','<a:font script="Hang" typeface="맑은 고딕"/>',s)
        d=s.encode('utf-8')
    zo.writestr(it,d)
zo.close(); shutil.move(tmp,f)

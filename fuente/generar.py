"""python3 fuente/generar.py: genera el español, las 11 traducciones y la 404 desde fuente/src.html"""
import sys,re,os,base64
A=os.path.dirname(os.path.abspath(__file__)); D=os.path.dirname(A); I=A+'/idiomas/'
src=open(A+'/src.html').read(); F=base64.b64encode(open(A+'/i.woff2','rb').read()).decode()
X=base64.b64encode(open(A+'/i-ext.woff2','rb').read()).decode(); rango=open(A+'/i-ext-rango.txt').read()
lee=lambda c:open(I+c+'.txt').read().rstrip('\n').split('\n')
ES=lee('es'); L=[('en','EN'),('pt-BR','PT'),('fr','FR'),('de','DE'),('it','IT'),('nl','NL'),('ja','日本'),('ko','한국'),('zh-Hans','中文'),('ar','ع'),('hi','हि')]
PED=re.findall(r'<p class="pedido.*?</p>',src); T=[re.findall(r'data-t="([^"]+)"',x) for x in PED]
OMC={'{omc}':'<a class="ir" href="https://omc.com">omc.com</a>','{adobe}':'<a class="ir" href="https://adobe.omc.com/aom">adobe.omc.com/aom</a>'}
def pedido(x,t):
    x=re.sub(r'\*(.+?)\*',r'<b>\1</b>',x)
    return re.sub(r'\[(\d):(.+?)\]',lambda m:f'<em data-t="{t[int(m[1])-1]}">{m[2]}</em>',x)
llano=lambda x:re.sub(r'\[\d:(.+?)\]',r'\1',x.replace('*',''))
marca=lambda s,c:s.replace(f'lang="{c}" hreflang="{c}"',f'lang="{c}" hreflang="{c}" aria-current="page"')
def sale(ruta,s):
    os.makedirs(os.path.dirname(ruta),exist_ok=True); open(ruta,'w').write(s.replace('__FONT__',F))
textos=lambda s:re.findall(r'>([^<>]{3,})<',s[s.index('<body'):].split('<script')[0])
sale(D+'/index.html',marca(src,'es')); mal=0; pref=ES.index('Pedido de muestra: ')
for c,corto in L:
    s=src; tr=lee(c.lower()); assert len(tr)==len(ES),c
    if c=='fr': tr=[re.sub(r' ([:;?!»])','\u00a0\\1',x).replace('« ','«\u00a0') for x in tr]
    malos=[x for x in tr if re.search('["\'<>`]',x)]; assert not malos,(c,malos)
    np=0; pares=[]
    for a,b in zip(ES,tr):
        if a[0]=='“':
            v=PED[np]; cl=v[:v.index('>')+1]
            pares.append((v,f'{cl}<span class="oculto">{tr[pref]}{llano(b)}</span><span aria-hidden="true">{pedido(b,T[np])}</span></p>')); np+=1
        elif '|' in a: pares.append(tuple(''.join(f'<span>{y}</span>' for y in x.split('|')) for x in (a,b)))
        elif '{omc}' in a:
            for k,v in OMC.items(): a=a.replace(k,v); b=b.replace(k,v)
            pares.append((a,b))
        elif a!=ES[pref]: pares.append((a,b))
    marcas={}
    for n,(a,b) in enumerate(sorted(pares,key=lambda x:-len(x[0]))):
        k=f'\x00{n}\x00'; marcas[k]=b
        if len(a)>30 or a[0]==':': v=s.count(a); s=s.replace(a,k)
        elif a=='Anuncio de ': v=s.count(a); s=s.replace("'"+a+"'","'"+k+"'").replace('"'+a+'Miga','"'+k+'Miga')
        else: s,v=re.subn(r'(?:(?<=[>"\'])|(?<=</b> ))'+re.escape(a)+r'(?=[<"\'])',lambda m:k,s)
        if not v: mal+=1; print(c,'no encontrado:',a[:70])
    for k,b in marcas.items(): s=s.replace(k,b)
    s=s.replace('<html lang="es">',f'<html lang="{c}">').replace('<span lang="es">ES</span>',f'<span lang="{c}">{corto}</span>')
    if c in ('en','ja','ko','zh-Hans','hi'): s=s.replace('59,4×84,1','59.4×84.1').replace('59,4 × 84,1','59.4 × 84.1')
    s=re.sub(r'(?<=["\'`])medios/','../medios/',s)
    s=re.sub(r'(<a href=")((?:[a-z-]+/)?index\.html" lang=)',r'\1../\2',s)
    if c in ('en','pt-BR','fr','de','it','nl'):
        s=s.replace('\n:root{','\n@font-face{font-family:"Inter Hilo";src:url(data:font/woff2;base64,'+X+') format("woff2");font-weight:400 600;font-display:block;unicode-range:'+rango+'}\n:root{',1)
    s=marca(s,c)
    if re.search(r'["\'`(]medios/',s): mal+=1; print(c,'ruta sin ajustar')
    es=set(textos(src)); print(c,len(s),'sin cambio:',sorted({x for x in textos(s) if x in es}))
    sale(f'{D}/{c.lower()}/index.html',s)
sale(D+'/404.html',open(A+'/404src.html').read())
sys.exit(mal>0)

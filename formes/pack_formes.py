# formes regionales -> combat/lot21.js a lot23.js et src/formesdata.js
import sys,os,io,json,glob,re,subprocess,base64,numpy as np
sys.path[:0]=['/home/claude/bvl/formes','/home/claude/bvl']
from PIL import Image
from multiprocessing import Pool
from liste import *
import couleurs,starters3,orvane14
import pack6
R='/home/claude/pokeapi/';AN='sprites/pokemon/versions/generation-v/black-white/animated/';T='/tmp/fr/gif/';OV='/home/claude/everything-is-metamorph/sprites/Gen 1-7 OV SPrites/'
BY={ID[l[0]]:l for l in L};DS={'':'','back/':'back/','shiny/':'shiny/','back/shiny/':'back/shiny/'}
def gif(d,n):
    p=T+d.replace('/','_')+f'{n}.gif'
    if not os.path.exists(p):
        os.makedirs(T,exist_ok=True);b=subprocess.run(['git','show',f'HEAD:{AN}{d}{n}.gif'],cwd=R,capture_output=True).stdout
        if len(b)<100:raise SystemExit(f'manque {d}{n}')
        open(p,'wb').write(b)
    return p
lit0=pack6.lit
def lit(p):
    d,n=re.match(r'(.*?)(\d+)\.gif$',p[len(pack6.A):]).groups();l=BY[int(n)]
    if l[2]!=O:return lit0(gif(d,l[4]))
    ch='shiny/' in d;F,D=lit0(gif(d.replace('shiny/',''),l[4]));o=[]
    if l[4] in starters3.B:
        o,ERR[l[1]]=starters3.forme(l[4],F,'back' in d,ch);return o,D
    for f in F:
        q,e=couleurs.peint(f,l[4],0,ch);o.append(q);ERR[l[1]]=max(ERR.get(l[1],0),e)
    if l[4] in orvane14.NS:o=orvane14.orne(l[4],int('back' in d),F,o,D,ch)
    return o,D
ERR={};pack6.lit=lit;pack6.O='/tmp/fr/combat/';os.makedirs(pack6.O,exist_ok=True)
def fait(n):
    r=pack6.fait(n);out=r[1]
    for j,d in enumerate(('','back/')):
        if out[j][5]>.9:continue
        # chromatique d'une autre taille : on compare les images une a une, cadrees sur le dessin
        F,_=lit(pack6.A+d+f'{n}.gif');S,_=lit(pack6.A+d+f'shiny/{n}.gif');pal={};t=0
        def cad(f):ys,xs=np.where(f[...,3]>0);return f[ys.min():ys.max()+1,xs.min():xs.max()+1]
        for f in F[::3]:
            f=cad(f)
            for s in S:
                s=cad(s)
                if s.shape==f.shape and (s[...,3]==f[...,3]).all():
                    m=f[...,3]>0;t+=1
                    for a,b in zip((f[m][:,:3].astype(int)@[65536,256,1]).tolist(),(s[m][:,:3].astype(int)@[65536,256,1]).tolist()):pal.setdefault(a,{}).setdefault(b,0);pal[a][b]+=1
                    break
        tb=sum(sum(q.values()) for q in pal.values());tm=sum(max(q.values()) for q in pal.values());out[j][6]={a:max(q,key=q.get) for a,q in pal.items() if max(q,key=q.get)!=a};out[j][5]=round(tm/max(1,tb),4);print('repris',n,d,t,out[j][5])
    return r,dict(ERR)
if __name__=='__main__':
    for l in L:
        for d in DS if l[2]!=O else('','back/'):gif(d,l[4])
    with Pool(2) as p:Q=p.map(fait,sorted(BY),chunksize=2)
    print('ecarts de couleur',{k:v for _,e in Q for k,v in e.items() if v>12});Q=[q for q,_ in Q];print('combat',sum(r[2] for r in Q)/1e6,'Mo, max',max((r[2],BY[r[0]][1]) for r in Q))
    AND={}
    coul=lambda p:(lambda a:np.unique(a[a[...,3]>127][:,:3].astype(np.int32)@[65536,256,1]))(np.array(Image.open(p).convert('RGBA')));rgb=lambda v:np.array([v>>16,v>>8&255,v&255])
    for n,out,_ in Q:
        f,b=out
        if b[5]<.995:
            cf=coul(pack6.O+f'{n}.webp');cb=coul(pack6.O+f'{n}b.webp');F=np.stack([cf>>16,cf>>8&255,cf&255],1);P={}
            for c in cb.tolist():
                d=np.abs(F-rgb(c)).sum(1);j=int(d.argmin());o=int(cf[j]);v=f[6].get(o)
                if v is None:continue
                if d[j]==0:P[c]=v
                elif d[j]<90:q=np.clip(rgb(c)+rgb(v)-rgb(o),0,255);P[c]=int(q[0])<<16|int(q[1])<<8|int(q[2])
            b[6]=P
        AND[n]=[[o[0],o[1],o[2],o[3],[x if i%2==0 else max(10,round(x/10)*10) for i,x in enumerate(o[4])],{str(k):v for k,v in o[6].items()}] for o in(f,b)]
        if max(f[0],f[1],b[0],b[1])>156:print('trop grand',n)
        if f[5]<.99:print('chromatique imparfait',BY[n][1],BY[n][2],f[5],b[5])
    b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
    for k in range(21,24):
        X={n:[b64(pack6.O+f'{n}.webp'),b64(pack6.O+f'{n}b.webp')] for n in sorted(BY) if (n-1)//25+1==k}
        open(f'/home/claude/bvl/combat/lot{k}.js','w').write(f'cbLot({k},'+json.dumps(X,separators=(',',':'))+');\n');print('lot',k,len(X))
    PM={};PS={}
    for n,l in BY.items():
        o=[]
        for s in('','s'):
            if l[2]==O:
                a=np.array(Image.open(glob.glob(OV+f'gen */{l[4]:03d}.png')[0]).convert('RGBA'))[::2,::2].copy();a[a[...,3]<128]=0;a[a[...,3]>0,3]=255;a,e=(starters3.petit(a,l[4],s=='s'),0) if l[4] in starters3.B else couleurs.peint(a,l[4],1,s=='s')
                if e>24:print('petit',l[1],e)
            else:a=np.array(Image.open(f'/home/claude/bvl/formes/petit/{l[5]}{s}.png').convert('RGBA'))
            Image.fromarray(a).save(f'/tmp/fr/combat/p{n}{s}.png');b=io.BytesIO();Image.fromarray(a).save(b,'WEBP',lossless=True,method=6,exact=False);o.append(base64.b64encode(b.getvalue()).decode())
            if not s:
                S=a.shape[0]//4;m=a[...,3]>0;base=max(np.where(m[r*S:(r+1)*S].any(1))[0].max() for r in range(4))+1;ys,xs=np.where(m[:S,:S]);PM[n]=[S,int(base),int(xs.min()),int(ys.min()),int(xs.max()-xs.min()+1),int(ys.max()-ys.min()+1)]
        PS[n]=o
    RW=[];HB={};TL={};FO={}
    for n,l in sorted(BY.items()):
        s=l[7];tot=sum(s);r=.05 if len(l)>14 and l[14] else round(max(.24,min(.78,1.02-.00165*tot)),2)
        RW.append([n,nom(l),l[6],list(s),r,l[11],[l[9][0],[ID[k] for k in l[9][1]]] if l[9] else 0,l[12],l[13] if len(l)>13 else 0,l[14] if len(l)>14 else 0]);TL[n]=l[8];FO[n]=[l[3] if l[3]<800 else 0,l[2]]
        for z,(j,u) in l[10].items():HB.setdefault(z,{'j':[],'u':[]});j and HB[z]['j'].append([f'p{n}',j]);u and HB[z]['u'].append([f'p{n}',u])
    J=lambda o:json.dumps(o,separators=(',',':'),ensure_ascii=False,default=int)
    js=('/* V00.24 : formes regionales, fabrique par formes/pack_formes.py */\nconst FORMI='+J({l[0]:n for n,l in BY.items()})+',FORMT='+J(TL)+',FORMO='+J(FO)+',FORMH='+J(HB)+',SIGF='+J({ID[k]:list(v) for k,v in SG.items()})+';\nRAW.push(\n'+',\n'.join(J(r) for r in RW)+');\nfor(const z in FORMH)if(HAB[z])for(const c of["j","u"])HAB[z][c].push(...FORMH[z][c]);\nObject.assign(PM,'+J(PM)+');\nObject.assign(PS,'+J(PS)+');\nconst ANDF='+J(AND)+';\n')
    open('/home/claude/bvl/src/formesdata.js','w',encoding='utf8').write(js);print('formesdata',len(js)/1e6,'Mo')

# les 28 lettres de Zarbi -> src/zarbidata.js, combat/lot24.js et lot25.js. B a Z : numeros 576 a 600, ! : 601, ? : 602 (images seulement, l'espece reste la 201)
import sys,os,io,json,subprocess,base64,re,numpy as np
sys.path[:0]=['/home/claude/bvl'];from PIL import Image
import pack6
R='/home/claude/pokeapi/';AN='sprites/pokemon/versions/generation-v/black-white/animated/';OV='/home/claude/everything-is-metamorph/sprites/Gen 1-7 OV SPrites/gen 2/';T='/tmp/zb/';os.makedirs(T,exist_ok=True)
NOM={575+i:(chr(97+i) if i<26 else ('exclamation','question')[i-26]) for i in range(1,28)}
lit0=pack6.lit
def lit(p):
    d,n=re.match(r'(.*?)(\d+)\.gif$',p[len(pack6.A):]).groups();q=T+d.replace('/','_')+n+'.gif'
    if not os.path.exists(q):
        b=subprocess.run(['git','show',f'HEAD:{AN}{d}201-{NOM[int(n)]}.gif'],cwd=R,capture_output=True).stdout;assert len(b)>100,(d,n);open(q,'wb').write(b)
    return lit0(q)
pack6.lit=lit;pack6.O=T;AND={};PM={};PS={};LOT={24:{},25:{}}
for n in NOM:
    _,out,t=pack6.fait(n)
    for o in out:assert o[5]>.99,(n,o[5])
    AND[n]=[[o[0],o[1],o[2],o[3],[x if i%2==0 else max(10,round(x/10)*10) for i,x in enumerate(o[4])],{str(k):v for k,v in o[6].items()}] for o in out]
    LOT[(n-1)//25+1][n]=[base64.b64encode(open(T+f'{n}{b}.webp','rb').read()).decode() for b in('','b')]
    PS[n]=[]
    for s in('','s'):
        a=np.array(Image.open(OV+f'201{s}_{n-575}.png').convert('RGBA'))[::2,::2].copy();a[a[...,3]<128]=0;a[a[...,3]>0,3]=255
        b=io.BytesIO();Image.fromarray(a).save(b,'WEBP',lossless=True,method=6);PS[n].append(base64.b64encode(b.getvalue()).decode())
        if not s:
            S=a.shape[0]//4;m=a[...,3]>0;base=max(np.where(m[r*S:(r+1)*S].any(1))[0].max() for r in range(4))+1;ys,xs=np.where(m[:S,:S]);PM[n]=[S,int(base),int(xs.min()),int(ys.min()),int(xs.max()-xs.min()+1),int(ys.max()-ys.min()+1)]
J=lambda o:json.dumps(o,separators=(',',':'),default=int)
for k,X in LOT.items():open(f'/home/claude/bvl/combat/lot{k}.js','w').write(f'cbLot({k},{J(X)});\n')
# un groupe de lettres par region ; Zarbi vit dans un endroit ancien ou etrange de chacune
Z={'ruines':(5,8),'steles':(2.2,2),'falaise':(1.9,3.4),'carriere':(1.9,3.4),'glacier':(1.9,3.4),'ciel':(1.9,3.4)}
open('/home/claude/bvl/src/zarbidata.js','w').write('/* les 28 lettres de Zarbi, fabrique par formes/zarbi.py */\nObject.assign(PM,'+J(PM)+');\nObject.assign(PS,'+J(PS)+');\nconst ANDZ='+J(AND)+';\nfor(const[z,j,u]of '+J([[k,*v] for k,v in Z.items()])+'){HAB[z].j.push(["p201",j]);HAB[z].u.push(["p201",u])}\n')
print(len(PM),os.path.getsize('/home/claude/bvl/src/zarbidata.js'),[os.path.getsize(f'/home/claude/bvl/combat/lot{k}.js') for k in LOT],PM[576],AND[576][0][:4])

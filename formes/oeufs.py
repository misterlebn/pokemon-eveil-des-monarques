# src/oeufdata.js : groupes d'oeuf, sexes et duree (csv du depot PokeAPI/pokeapi), et l'image d'oeuf (PokeAPI/sprites, sprites/pokemon/egg.png)
import csv,sys,json,io,base64,numpy as np
sys.path.insert(0,'/home/claude/bvl/formes')
from liste import *
from PIL import Image
D='/tmp/papi/data/v2/csv/';G={};R={}
for r in csv.DictReader(open(D+'pokemon_egg_groups.csv')):G.setdefault(int(r['species_id']),[]).append(int(r['egg_group_id']))
for r in csv.DictReader(open(D+'pokemon_species.csv')):R[int(r['id'])]=(int(r['gender_rate']),int(r['hatch_counter'] or 20))
o={n:[G[n],*R[n]] for n in range(1,494)}
for l in L:o[ID[l[0]]]=[G[l[3]],*R[l[3]]]
i=Image.open(sys.argv[1]).convert('RGBA');i=i.crop(i.getbbox());c=Image.new('RGBA',(40,40));X,Y=(40-i.width)//2,38-i.height;c.paste(i,(X,Y))
# relief : une boule, comme les Balls du jeu
y,x=np.mgrid[0:40,0:40].astype(float);nx=np.clip((x+.5-X-i.width/2)/(i.width/2),-.95,.95);ny=np.clip(-(y+.5-Y-i.height/2)/(i.height/2),-.95,.95);q=np.sqrt(nx**2+ny**2);k=np.where(q>.95,.95/np.maximum(q,1e-6),1);nx*=k;ny*=k;nz=np.sqrt(1-nx**2-ny**2)
N=Image.fromarray((np.stack([nx,ny,nz],-1)*127.5+127.5).round().astype(np.uint8))
q=np.array(c).astype(float);q[...,:3]*=[.80,.77,.70];S=Image.fromarray(q.round().astype(np.uint8))
def u(im):b=io.BytesIO();im.save(b,'WEBP',lossless=True,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
open('/home/claude/bvl/src/oeufdata.js','w').write('/* V00.26 : [groupes d oeuf, part de femelles sur 8 (-1 : sans sexe), duree], fabrique par formes/oeufs.py */\nconst OEU='+json.dumps(o,separators=(',',':'))+',OEUI="'+u(c)+'";\nASSETS.oeuf={a:"'+u(S)+'",n:"'+u(N)+'",ext:.48,cy:.432,pitch:0,f:1,v:1,k:"h",S:40,q:1,H:.72};\n')

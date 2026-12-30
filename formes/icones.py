# src/icones.js : icones d'objets, depot PokeAPI/sprites (sprites/items)
import subprocess,io,base64,json
from PIL import Image
M=dict(potion='max-potion',rappel='revive',bonbon='rare-candy',fer='armorite-ore',feu='fire-stone',eau='water-stone',foudre='thunder-stone',plante='leaf-stone',lune='moon-stone',soleil='sun-stone',glace='ice-stone',nuit='dusk-stone',pecl='shiny-stone',aube='dawn-stone',fil='linking-cord',electr='electirizer',magmar='magmarizer',protec='protector',amelio='up-grade',cd='dubious-disc',metal='metal-coat',roche='kings-rock',draco='dragon-scale',belec='prism-scale',tissu='reaper-cloth',dento='deep-sea-tooth',ecailo='deep-sea-scale',griffe='razor-claw',croc='razor-fang',obsi='black-augurite',tourbe='peat-block')
O={}
for k,n in M.items():
    im=Image.open(io.BytesIO(subprocess.run(['git','show',f'HEAD:sprites/items/{n}.png'],capture_output=True,cwd='/home/claude/pokeapi').stdout)).convert('RGBA');im=im.crop(im.getbbox());m=max(im.size)
    if m>48:im=im.resize((round(im.width*48/m),round(im.height*48/m)),Image.LANCZOS)
    s=max(im.size)+2;c=Image.new('RGBA',(s,s));c.paste(im,((s-im.width)//2,(s-im.height)//2));b=io.BytesIO();c.save(b,'WEBP',lossless=True,method=6);O[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
open('/home/claude/bvl/src/icones.js','w').write('/* V00.26 : icones d objets, depot PokeAPI/sprites, dossier sprites/items. Fabrique par formes/icones.py */\nObject.assign(IT,'+json.dumps(O,separators=(',',':'))+');\n')

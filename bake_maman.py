# la mere du heros : la villageoise, vetements et cheveux recolores
import json,re,base64,io,colorsys,sys
from PIL import Image
def recol(im,H):
    im=im.convert('RGBA');p=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=p[x,y]
            if a<8: continue
            h,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255);d=h*360
            if s>.12 and 130<d<215: h=342/360;s=min(1,s*.95);v=min(1,v*1.12)
            elif s>.42 and (d<48 or d>340) and H(x/im.width,y/im.height)=='bas': h=228/360;s*=.62
            elif s>.42 and 12<d<48 and H(x/im.width,y/im.height)=='haut': h=20/360;s=min(1,s*1.05);v*=.72
            p[x,y]=tuple(int(c*255+.5) for c in colorsys.hsv_to_rgb(h,s,v))+(a,)
    return im
def b64(im):
    o=io.BytesIO();im.save(o,'WEBP',lossless=True,quality=100,method=6,exact=True);return base64.b64encode(o.getvalue()).decode()
def go(src,feuille,out):
    s=open(src+feuille,encoding='utf8').read();i=s.index('"femme":{');e=json.JSONDecoder().raw_decode(s[i+8:])[0]
    im=Image.open(io.BytesIO(base64.b64decode(e['a'].split(',')[1])));S=e['S'];n=im.width//S
    # les cheveux : la moitie haute, sans toucher a la peau claire (v haut)
    z=lambda x,y:(lambda t:'haut' if t<.57 else 'bas' if t>.62 else '')((y*im.height%S)/S)
    e['a']='data:image/webp;base64,'+b64(recol2(im,z))
    d=open(src+'dresdata.js',encoding='utf8').read();j=d.index('"femme":[');q=json.JSONDecoder().raw_decode(d[j+8:])[0]
    pi=Image.open(io.BytesIO(base64.b64decode(q[2])));q[2]=b64(recol2(pi,lambda x,y:'haut' if y<.4 else 'bas' if y>.62 else ''))
    open(src+out,'w',encoding='utf8').write('/* la mere du heros */\nconst MAMAN_='+json.dumps(q)+';\nObject.assign(ASSETS,{"maman":'+json.dumps(e)+'});\n')
    im.convert('RGBA');return e,q
def recol2(im,z):return recol(im,z)
if __name__=='__main__':
    go(sys.argv[1],sys.argv[2],'mamandata.js')

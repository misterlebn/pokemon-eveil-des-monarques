# fabrique formes/couleurs_auto.json : palettes par regles de teinte (teinte min, max, saturation min, max, clarte min, max, rampe du sombre au clair), sur toutes les images d'un sprite
import numpy as np,colorsys,glob,json
from PIL import Image
A='/home/claude/pokeapi/sprites/pokemon/versions/generation-v/black-white/animated/';G='/home/claude/everything-is-metamorph/sprites/Gen 1-7 OV SPrites/'
F=[
([318,319],'0e1424',150,[(180,265,20,101,0,101,{318:'12182c 1d2a48 2f4468 8fb6c8',319:'4c5a86 8fa0cc c4d2f0 eef4ff'}),(20,75,30,101,0,101,'0f6a78 1fb0b4 5ff0dc c8fff2'),(330,20,20,101,0,101,{318:'5b2a78 8d4bb8 c98cf0 ecd0ff',319:'0f6a78 2fd0c8 9ffff0'}),(0,360,0,30,20,101,{318:'5a7088 e8f4ff',319:'6d7898 dfe8f8'})]),
([403,404,405],'14203c',285,[(180,235,30,101,30,101,'24408c 3f78dc 7cc0ff'),(15,60,30,101,0,101,'c08a00 ffd21c fff3a0'),(0,360,0,40,10,90,'5f82b4 a4c6e6 dcedf9 ffffff')]),
([72,73],'0c0a1c',110,[(185,225,20,101,20,101,'1c1448 34248a 5a46c8 8a7cf0'),(325,15,40,101,0,101,'8a6a00 e0b000 ffe640 fffbc0'),(20,75,15,101,0,101,'7a1f5c c23f90 f08cc4'),(225,280,0,12,20,101,'7a1f5c c23f90 f08cc4'),(0,360,0,20,20,101,'7a1f5c d060a0 ffd8f0')]),
([453,454],'100c08',70,[(210,250,28,101,30,101,'7a4c06 e8a814 ffd83a fff08c'),(215,250,15,34,0,30,'14120e 201c18 2c2620'),(340,20,30,101,0,101,'0c5c8c 18a8e0 8ce8ff'),(20,60,50,101,0,101,'18a8e0 8ce8ff'),(0,360,0,20,20,101,'3a342c e8e4d8')])]
H=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)],float);hx=lambda v:'%02x%02x%02x'%tuple(int(round(x)) for x in v)
def ramp(R,u):x=u*(len(R)-1);i=min(int(x),len(R)-2);return R[i]+(R[i+1]-R[i])*(x-i)
def table(cs,n,out,regles):
    g={};M={}
    for c in cs:
        h,l,s=colorsys.rgb_to_hls(*[x/255 for x in c]);h*=360;l*=100;s*=100
        if l<9:M[c]=H(out);continue
        for k,(a,b,s0,s1,l0,l1,R) in enumerate(regles):
            if (a<=h<=b if a<=b else h>=a or h<=b) and s0<=s<=s1 and l0<=l<=l1:g.setdefault(k,[]).append((l,c));break
        else:M[c]=np.array(c,float)
    for k,L in g.items():
        R=regles[k][6];R=[H(x) for x in (R[n] if isinstance(R,dict) else R).split()];lo=min(x[0] for x in L);hi=max(x[0] for x in L)
        for l,c in L:M[c]=ramp(R,(l-lo)/(hi-lo) if hi-lo>6 else .6)
    return {hx(c):hx(v) for c,v in M.items()}
O={}
for N,out,ch,R in F:
    for n in N:
        cs={}
        for d in('','back/'):
            im=Image.open(A+d+f'{n}.gif')
            for i in range(im.n_frames):
                im.seek(i);a=np.array(im.convert('RGBA'));u,k=np.unique(a[a[...,3]>127][:,:3],axis=0,return_counts=True)
                for c,q in zip(map(tuple,u.tolist()),k.tolist()):cs[c]=cs.get(c,0)+q
        a=np.array(Image.open(glob.glob(G+f'gen */{n:03d}.png')[0]).convert('RGBA'));p=set(map(tuple,np.unique(a[a[...,3]>127][:,:3],axis=0).tolist()))
        O[n]=[table(cs,n,out,R),table(p,n,out,R),ch]
json.dump(O,open('/home/claude/bvl/formes/couleurs_auto.json','w'),indent=0);print({n:(len(v[0]),len(v[1])) for n,v in O.items()})

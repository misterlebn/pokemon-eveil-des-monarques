# V00.34 : details dessines sur les 14 autres formes d'Orvane. Chaque detail est accroche a un point du corps (repere sur la premiere image), puis suivi d'image en image.
# orne(n, dos, F, P, D, chrom) : F images d'origine (suivi), P images recoloriees, D durees. Le chromatique tourne toutes les couleurs du meme angle : la table de couleurs reste exacte.
import numpy as np,couleurs
HT,CO=16,14
ICE='ffffff c4ecff 7cc0f4 4a78c8 22365c';ACI='f4f8ff b4c0d8 7c88a8 485070 120c18';NOIR='8ce8ff 18a8e0 3a342c 201c18 100c08';OR_='fffbd0 ffe640 e0b000 8a6a00 0c0a1c'
FEU='fff4c0 ffc83c ff7a1c b8300c';SPEC='eafff8 8cffe0 28c8b0 107070';BLEU='ffffff a8f4ff 30c0ff'
# K cristal (x,y,angle,longueur,largeur,palette) ; F flamme (x,y,hauteur) ; A arcs autour (x,y,rayon) ; E arc entre deux points ; L lanterne (x,y,dx,dy,r) ; G eclat ; H pointe chauffee (x,y,r) ; S souffle (x,y,sens) ; Z zebrure
X={
(359,0):[('K',37,28,-72,11,4,ACI),('K',42,29,-58,10,4,ACI),('K',47,37,-25,8,3,ACI),('K',34,24,-88,9,3,ACI),('K',18,46,-160,7,3,ACI),('G',13,11,0),('G',9,18,1),('G',52,15,2),('G',39,21,3)],
(359,1):[('K',27,25,-112,11,4,ACI),('K',33,26,-98,10,4,ACI),('K',22,27,-128,8,3,ACI),('K',18,38,-165,8,3,ACI),('K',50,37,-10,7,3,ACI),('G',56,8,0),('G',23,17,2),('G',30,18,3)],
(405,0):[('K',27,3,-62,12,4,ICE),('K',36,12,-28,11,4,ICE),('K',37,24,-6,9,4,ICE),('K',11,7,-104,9,3,ICE),('K',45,29,-80,12,4,ICE),('K',55,34,-30,9,3,ICE),('K',19,37,96,6,3,ICE),('K',24,36,88,5,2,ICE),('A',64,45,10),('A',22,22,7)],
(405,1):[('K',55,2,-108,12,4,ICE),('K',45,7,-140,11,4,ICE),('K',37,11,-160,11,4,ICE),('K',28,25,-112,12,4,ICE),('K',20,33,-150,9,3,ICE),('K',42,19,-172,9,3,ICE),('A',8,43,10)],
(404,0):[('K',20,3,-84,10,4,ICE),('K',39,24,-24,8,3,ICE),('K',42,27,-72,9,3,ICE),('K',5,21,-158,6,3,ICE),('K',20,31,96,5,2,ICE),('K',25,31,86,4,2,ICE),('A',57,36,9)],
(404,1):[('K',46,4,-94,10,4,ICE),('K',28,24,-164,8,3,ICE),('K',24,28,-108,9,3,ICE),('K',57,26,-18,7,3,ICE),('A',10,39,9)],
(403,0):[('K',18,4,-88,8,3,ICE),('K',22,8,-58,6,3,ICE),('K',24,25,90,4,2,ICE),('K',28,24,82,3,2,ICE),('A',44,17,8)],
(403,1):[('K',34,3,-92,8,3,ICE),('K',29,6,-122,6,3,ICE),('K',22,23,-120,5,3,ICE),('A',7,14,8)],
(228,0):[('K',27,17,-98,8,3,ICE),('K',33,17,-78,9,3,ICE),('K',38,20,-62,7,3,ICE),('K',42,20,-48,6,3,ICE),('K',14,16,92,4,2,ICE),('S',6,13,-1)],
(228,1):[('K',14,17,-104,9,3,ICE),('K',20,15,-88,8,3,ICE),('K',8,18,-118,7,3,ICE),('K',2,17,-140,6,3,ICE),('S',41,13,1)],
(229,0):[('K',25,31,-104,10,4,ICE),('K',31,32,-88,12,4,ICE),('K',37,32,-70,10,4,ICE),('K',62,17,-78,10,4,ICE),('K',28,18,96,6,3,ICE),('K',14,6,-102,9,3,ICE),('K',22,8,-72,7,3,ICE),('K',9,27,92,4,2,ICE),('S',2,25,-1)],
(229,1):[('K',43,30,-112,10,4,ICE),('K',50,28,-96,12,4,ICE),('K',57,26,-82,9,4,ICE),('K',16,20,-102,10,4,ICE),('K',48,15,96,6,3,ICE),('K',55,15,92,6,3,ICE),('K',62,4,-82,9,3,ICE),('S',77,21,1)],
(318,0):[('F',17,6,12,SPEC),('F',30,6,13,SPEC),('F',24,12,9,SPEC),('F',43,11,9,SPEC),('F',51,28,7,SPEC),('L',15,24,-10,-9,3)],
(318,1):[('F',23,5,12,SPEC),('F',32,6,12,SPEC),('F',19,12,9,SPEC),('F',4,14,9,SPEC),('L',41,24,8,-10,3)],
(319,0):[('F',39,4,12,SPEC),('F',37,20,11,SPEC),('F',43,28,12,SPEC),('F',50,36,12,SPEC),('F',64,49,9,SPEC),('F',7,33,8,SPEC),('L',14,38,-13,-10,4)],
(319,1):[('F',22,4,12,SPEC),('F',22,19,11,SPEC),('F',17,30,12,SPEC),('F',6,31,10,SPEC),('F',12,39,9,SPEC),('L',57,24,11,-11,4)],
(454,0):[('K',34,14,-52,9,4,NOIR),('K',42,17,-46,10,4,NOIR),('K',49,24,-34,8,3,NOIR),('Z',44,20,5,8),('Z',43,37,4,8),('Z',25,8,4,6),('A',22,30,9),('A',10,46,7),('A',57,46,7)],
(454,1):[('K',30,12,-130,9,4,NOIR),('K',23,18,-138,10,4,NOIR),('K',15,26,-146,8,3,NOIR),('Z',41,7,4,6),('Z',39,40,4,8),('Z',52,42,3,6),('A',9,47,7),('A',57,51,7),('A',49,27,6)],
(453,0):[('K',27,11,-52,7,3,NOIR),('K',32,17,-32,7,3,NOIR),('K',34,24,-14,5,3,NOIR),('Z',29,12,3,6),('Z',17,37,3,6),('A',27,19,8),('A',8,38,5)],
(453,1):[('K',11,11,-134,7,3,NOIR),('K',9,18,-158,7,3,NOIR),('K',7,25,-168,5,3,NOIR),('Z',25,38,3,6),('A',29,18,8),('A',34,43,5)],
(73,0):[('K',48,23,-90,13,4,OR_),('K',43,24,-118,8,3,OR_),('K',53,24,-62,8,3,OR_),('E',38,27,57,27),('A',45,39,6),('A',9,73,7),('A',53,83,7),('A',73,68,6)],
(73,1):[('K',33,21,-90,13,4,OR_),('K',28,23,-118,8,3,OR_),('K',38,22,-62,8,3,OR_),('E',24,26,42,25),('A',8,66,6),('A',32,80,7),('A',76,69,7)],
(72,0):[('K',25,13,-90,9,3,OR_),('K',21,14,-122,6,3,OR_),('K',29,14,-58,6,3,OR_),('E',14,20,32,18),('A',11,63,6),('A',42,63,6)],
(72,1):[('K',28,15,-90,9,3,OR_),('K',24,16,-122,6,3,OR_),('K',32,16,-58,6,3,OR_),('E',15,22,34,21),('A',13,62,6),('A',43,65,6)],
(95,0):[('F',27,12,10,FEU),('F',35,10,13,FEU),('F',46,8,14,FEU),('F',56,13,12,FEU),('F',63,24,10,FEU),('F',72,46,8,FEU),('H',13,1,14)],
(95,1):[('F',30,7,11,FEU),('F',41,2,14,FEU),('F',56,8,13,FEU),('F',70,14,11,FEU),('F',19,25,10,FEU),('F',3,52,8,FEU),('H',90,6,13)],
(208,0):[('F',46,7,12,FEU),('F',58,9,14,FEU),('F',67,15,12,FEU),('F',29,7,11,FEU),('F',82,45,9,FEU),('H',89,10,13),('H',48,51,11),('H',87,67,10),('H',61,49,8),('H',30,78,9)],
(208,1):[('F',40,5,12,FEU),('F',54,1,13,FEU),('F',66,1,11,FEU),('F',29,23,11,FEU),('F',18,42,9,FEU),('H',8,18,12),('H',54,51,12),('H',8,57,10),('H',42,52,9),('H',40,61,7),('H',56,74,9),('H',25,79,8)]}
hx=couleurs.h
# couleurs qui battent, par espece : couleur du dessin -> version la plus claire
BAT={95:'e0551a>ff9a30 c2471a>e87020 8a2a10>c84414',208:'d24d1c>ff9430 c2471a>e87020',72:'d9ab00>ffd840 e0b000>ffe878',73:'c59700>f0c820 8a6a00>c89a10',454:'18a8e0>50d0ff 0c5c8c>1890c8',453:'18a8e0>50d0ff'}
def suit(F,x,y,G=13):
    r=5;Q=[np.pad(np.dstack([f[...,:3].astype(int)*(f[...,3:]>0),(f[...,3:]>0)*255]),((44,44),(44,44),(0,0))) for f in F];t=Q[0][y+44-r:y+45+r,x+44-r:x+45+r];o=[];px,py=0,0;vu={}
    for f,q in zip(F,Q):
        k=f.tobytes()
        if k not in vu:
            b=None
            for dy in range(-G,G+1):
                for dx in range(-13,14):
                    X_,Y_=x+dx+44,y+dy+44
                    if X_<r or Y_<r or X_+r+1>q.shape[1] or Y_+r+1>q.shape[0]:continue
                    c=np.abs(q[Y_-r:Y_+r+1,X_-r:X_+r+1]-t).sum()+90*(abs(dx-px)+abs(dy-py))+30*(abs(dx)+abs(dy))
                    if b is None or c<b[0]:b=(c,dx,dy)
            vu[k]=b[1:]
        px,py=vu[k];o.append((x+px,y+py))
    return o
def orne(n,dos,F,P,D,chrom):
    H,W=F[0].shape[:2];tot=sum(D);cyc=max(1,round(tot/(760 if n in(95,208,318,319) else 1040)));t=0;ph=[]
    for d in D:ph.append(int(t/tot*cyc*4)%4);t+=d
    C=couleurs.C[n][2];coul=lambda s:(lambda c:tuple(int(v) for v in(couleurs.tourne(c,C) if chrom else c)))(hx(s));L=X[n,dos];G=30 if n in(72,73) else 13;S=[suit(F,a[1],a[2],G) for a in L];S2=[suit(F,a[3],a[4],G) if a[0]=='E' else None for a in L]
    bat=[(coul(a),coul(b)) for a,b in(q.split('>') for q in BAT.get(n,'').split())];out=[]
    for f,p in enumerate(P):
        b=np.zeros((H+HT+2,W+2*CO,4),np.uint8);b[HT:HT+H,CO:CO+W]=p;corps=b[...,3]>0;q=ph[f]
        def pt(x,y,c,dev=0):
            x=int(round(x))+CO;y=int(round(y))+HT
            if 0<=y<b.shape[0] and 0<=x<b.shape[1] and (dev or not corps[y,x]):b[y,x]=(*c,255)
        k=(0,.5,1,.5)[q]
        for a,c in bat:
            m=(b[...,:3]==a).all(-1)&corps
            if m.any() and k:b[m,:3]=[int(round(u+(v-u)*k)) for u,v in zip(a,c)]
        for a,s,s2 in zip(L,S,S2):
            x,y=s[f];T=a[0]
            if T=='K':
                _,_,_,an,lo,la,pal=a;c=[coul(v) for v in pal.split()];u=np.array([np.cos(np.radians(an)),np.sin(np.radians(an))]);v=np.array([-u[1],u[0]]);
                if v[0]*.6+v[1]<0:v=-v     # v regarde vers le bas : cote sombre
                g={}
                for j in range(-lo-4,lo+5):
                    for i in range(-lo-4,lo+5):
                        l=i*u[0]+j*u[1];w=i*v[0]+j*v[1];la_=la/2*(1 if l<lo*.35 else max(0,(lo-l)/(lo*.65)))+.25
                        if -4<=l<=lo and abs(w)<=la_:g[i,j]=0 if w<-la_*.35 else 1 if w<la_*.2 else 2
                        if g.get((i,j))==0 and l>lo*.72:g[i,j]=0
                for i,j in g:
                    for di,dj in((1,0),(-1,0),(0,1),(0,-1)):
                        if (i+di,j+dj) not in g:pt(x+i+di,y+j+dj,c[4])
                for (i,j),z in g.items():pt(x+i,y+j,c[z if (i*u[0]+j*u[1])>0 else min(3,z+1)])
            elif T=='F':
                _,_,_,h,pal=a;c=[coul(v) for v in pal.split()];z=(q+x*7)%4
                for j in range(-2,h+1):
                    r=j/h;w=(h*.30)*(1-r)**.75*(1.05 if j<h*.3 else 1);cx=np.sin(r*3.4+z*np.pi/2)*1.9*r+(.5 if z&1 else 0);hh=h-(z%2)*2
                    if j>hh:continue
                    for i in range(-6,7):
                        e=abs(i-cx)
                        if e<=w:pt(x+i,y-j,c[0] if e<w*.38 and r<.42 else c[1] if e<w*.62 and r<.66 else c[2])
                        elif e<=w+1:pt(x+i,y-j,c[3])
                if z in(0,2):pt(x+(-2 if z else 2),y-h-2,c[2]);
                if z==1:pt(x+1,y-h-3,c[1])
            elif T in'AE':
                c=[coul(v) for v in(OR_.split()[:3] if n in(72,73) else 'ffffff fff3a0 ffd21c'.split() if n in(403,404,405) else BLEU.split())];rg=np.random.default_rng(int(a[1])*31+int(a[2])+q*7+n)
                if T=='E':
                    if q==3:continue
                    x2,y2=s2[f];p0=[(x,y)]
                    for i in range(1,6):u=i/6;p0.append((x+(x2-x)*u,y+(y2-y)*u-np.sin(u*np.pi)*13+(3 if (i+q)&1 else -2)))
                    J=[p0+[(x2,y2)]]
                else:
                    if q==(a[1]//5)%4:continue
                    J=[]
                    for z in range(2):
                        an=rg.random()*6.283;R=a[3];J.append([(x+np.cos(an)*R*.35,y+np.sin(an)*R*.35)]+[(x+np.cos(an+(.38 if i&1 else -.3))*R*(.45+.28*i),y+np.sin(an+(.38 if i&1 else -.3))*R*(.45+.28*i)) for i in(1,2,3)])
                for Q in J:
                    for (xa,ya),(xb,yb) in zip(Q,Q[1:]):
                        m=int(max(abs(xb-xa),abs(yb-ya)))+1
                        for i in range(m+1):
                            X_,Y_=xa+(xb-xa)*i/m,ya+(yb-ya)*i/m;pt(X_,Y_+1,c[2]);pt(X_,Y_,c[1] if i%3 else c[0],1)
            elif T=='L':
                _,_,_,dx,dy,r=a;c=[coul(v) for v in SPEC.split()];o=coul('0e1424');N=14;by=(0,-1,-1,0)[q]
                pts=[(x+dx*u,y+dy*u-np.sin(u*np.pi)*6+by*u) for u in np.linspace(0,1,N*2)]
                for u,v in pts:pt(u,v-1,o);pt(u,v+1,o)
                for u,v in pts:pt(u,v,c[3],1)
                X_,Y_=x+dx,y+dy+r+by;R=r+(.5 if q in(1,2) else 0)
                for j in range(-r-3,r+4):
                    for i in range(-r-3,r+4):
                        d=np.hypot(i,j)
                        if d<=R:pt(X_+i,Y_+j,c[0] if np.hypot(i+1,j+1)<r*.55 else c[1] if d<r*.75 else c[2],1)
                        elif d<=R+1:pt(X_+i,Y_+j,o,1)
                for i,j in((r+4,0),(-r-4,0),(0,r+4),(0,-r-4)):
                    if q&1:pt(X_+i,Y_+j,c[2])
            elif T=='G' and a[3]==q:
                w=coul('ffffff');m=coul('fff0b0')
                for i,j,k_ in((0,0,w),(1,0,w),(-1,0,w),(0,1,w),(0,-1,w),(2,0,m),(-2,0,m),(0,2,m),(0,-2,m)):pt(x+i,y+j,k_,1)
            elif T=='H':
                c=[coul(v) for v in FEU.split()];Y,Xx=np.where(corps);d=np.hypot(Xx-CO-x,Y-HT-y)+((Xx*7+Y*5)%3)*.8;R=a[3]*(.82+.18*k)
                sb=b[Y,Xx,:3].astype(int).sum(1)>70
                for z,(l0,l1) in enumerate(((0,.26),(.26,.5),(.5,.76),(.76,1))):
                    m=(d>=l0*R)&(d<l1*R)&sb;b[Y[m],Xx[m],:3]=c[z]
            elif T=='S':
                c=[coul(v) for v in ICE.split()]
                for i in range(6):
                    u=((i*3+q*3)%12)/12;X_=x+a[3]*(2+u*11);Y_=y+((i*5)%7-3)*(.4+u)-u*2
                    if u<.85:
                        pt(X_,Y_,c[0 if u<.4 else 1]);
                        if u<.5:pt(X_+a[3],Y_,c[1]);pt(X_,Y_+1,c[2])
            elif T=='Z':
                o=coul('201c18');cl={coul(v) for v in 'ffd83a e8a814 fff08c 7a4c06'.split()}
                for l in range(2):
                    for i in range(a[4]):
                        z=(i%4 if i%4<3 else 1);X_=x+l*4+i*.55+z-1;Y_=y+i-a[4]//2+l
                        for e in(0,1):
                            xx,yy=int(round(X_))+CO+e,int(round(Y_))+HT
                            if 0<=yy<b.shape[0] and 0<=xx<b.shape[1] and tuple(int(v) for v in b[yy,xx,:3]) in JA[n,chrom]:b[yy,xx,:3]=o
        out.append(b)
    return out
JA={}
for n in(453,454):
    for ch in(0,1):JA[n,bool(ch)]={tuple(int(z) for z in(couleurs.tourne(hx(v),couleurs.C[n][2]) if ch else hx(v))) for v in couleurs.C[n][0].values() if (lambda c:c[0]>110 and c[0]>c[2]*1.8)(hx(v))}
NS={n for n,_ in X}

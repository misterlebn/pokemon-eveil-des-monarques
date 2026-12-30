import sys;ARG=sys.argv[1:];sys.argv=['x'];exec(open('/tmp/fr/prop2.py').read().split("CW,CH=420")[0])
# couleurs d'origine, dans l'ordre d'usage
B={6:'ef8429 ce5242 084252 000000 843118 efde7b 217394 efb55a e74210 ffd610 ffffff f7a510 cecece',
254:'84ce6b 000000 429c42 186329 214a21 398439 298431 184a29 e74a39 bd2121 b5e794 4aad4a ce9c08 e7de42 5a5208',
395:'102142 103973 528ce7 101010 ffffff 295a94 bd8c6b 9cceff efce63 ffe784 73a5ef deefff 4a73ad 7b5242'}
P=[
(6,'A','Dracaufeu','dragon feu','Le dragon des braises','4a3a86 2e2260 c8380c 0c0818 1a1240 f0a030 ff9420 7a64c0 ff5a10 ffe45c fff4d8 ffb020 d8ccf0'),
(6,'B','Dracaufeu','dragon feu','Le dragon pourpre','c02a44 861838 1c1430 100810 540c28 e8b860 3c2c60 e86a68 c020c0 ffb0ff fff0dc f060f0 d8c8a8'),
(254,'A','Jungko','plante elec','La feuille foudre','5ccf98 04140e 249870 b88800 14584c 1c7c60 ffd81c 7c5c00 ff8c1c c85808 b8f4cc 38b484 20b8e8 a0f4ff 085878'),
(254,'B','Jungko','plante elec',"L'orage de la jungle",'f0dc4c 100c04 c89c18 0c5838 6c5010 a47c14 1c9458 083c2c 1c78d8 104c9c fff8b0 d8b024 18b0e0 a8f4ff 084c70'),
(395,'A','Pingoléon','eau glace','Le roi de la banquise','5c8cc4 88b4e0 d4eefc 10203c ffffff 6ca0d0 4878b0 ecfaff 48d8f0 b8fcff e0f4ff ffffff a4c8e8 2c5088'),
(395,'B','Pingoléon','eau glace',"L'empereur des abysses gelés",'141c50 283890 30c8d8 080c24 e8f4ff 2c58a8 88a0c8 90f4f4 a8d8f4 f0fcff 60e0e8 ffffff 3c80b8 50648c')]
def carte_c(n,new):return dict(zip([tuple(int(c[i:i+2],16) for i in(0,2,4)) for c in B[n].split()],[np.array([int(c[i:i+2],16) for i in(0,2,4)],float) for c in new.split()]))
key=lambda a:a[...,0].astype(int)<<16|a[...,1].astype(int)<<8|a[...,2]
k3=lambda c:c[0]<<16|c[1]<<8|c[2]
def applique(a,M):
    b=a.copy();k=key(a)
    for c,v in M.items():b[(k==k3(c))&(a[...,3]>0),:3]=np.clip(v,0,255).round().astype(np.uint8)
    return b
def petitc(n,M):
    a=petit(n);b=a.copy();k=key(a);O=list(M)
    for c in np.unique(a[a[...,3]>0][:,:3],axis=0).tolist():
        q=min(O,key=lambda o:sum((x-y)**2 for x,y in zip(o,c)));dl=(sum(c)-sum(q))/3;b[(k==k3(c))&(a[...,3]>0),:3]=np.clip(M[q]+dl*.5,0,255).astype(np.uint8)
    return b
PAD=8
def pt(b,x,y,c,sur=False):
    if 0<=y<b.shape[0] and 0<=x<b.shape[1] and (sur or b[y,x,3]==0):b[y,x]=(*c,255)
def forme(n,v,new):
    M=carte_c(n,new);fr,du=gif(n);N=len(fr);out=[];ks=[tuple(int(c[i:i+2],16) for i in(0,2,4)) for c in B[n].split()]
    for f,a in enumerate(fr):
        a=np.pad(a,((PAD,2),(PAD,PAD),(0,0)));t=2*np.pi*f/N;m=dict(M);k=key(a);op=a[...,3]>0;est=lambda *I:op&np.isin(k,[k3(ks[i]) for i in I])
        H_,W=op.shape
        if n==6 and v=='A': # ailes incandescentes
            s=.5+.5*np.sin(t*3);m[ks[2]]=M[ks[2]]*(1-s*.25)+np.array([255,120,20])*s*.25;m[ks[6]]=M[ks[6]]*(1-s*.35)+np.array([255,220,90])*s*.35
        b=applique(a,m)
        if n==254: # eclair qui court dans la queue
            q=est(3,6,7);ys,xs=np.where(q)
            if len(xs):
                zz=np.abs((ys%10)-5)*1.6;ph=((xs+zz-xs.min())*.12-round(f/N*6*4)/4)%2;e=ph<.27;q2=(xs>W*.5)&(ys>H_*.45);e&=q2
                for x,y in zip(xs[e],ys[e]):b[y,x,:3]=(255,255,214) if v=='A' else (170,250,255)
        # silhouette
        if n==395: # stalactites sous les ailes
            c1,c2=[tuple(int(z) for z in M[ks[i]]) for i in(7,9)];ed=tuple(int(z) for z in M[ks[5]])
            cx=int(round(np.where(op)[1].mean()))
            for x in range(W):
                L=[0,0,3,0,0,5,0,0,2,0,0,4,0][(x-cx)%13]
                if not L:continue
                ys=np.where(op[:,x])[0]
                if not len(ys):continue
                y=ys.max()
                if y<H_*.86 and est(0,1,2,3,5,10)[max(0,y-3):y+1,x].any():
                    for j in range(1,L+1):pt(b,x,y+j,c2 if j<L else c1)
                    for j in range(1,L):pt(b,x-1,y+j,ed) if j<L-1 else None;pt(b,x+1,y+j,ed) if j<L-1 else None
            cr=est(8,9) # couronne plus haute
            for x in range(1,W-1):
                ys=np.where(cr[:int(H_*.35),x])[0]
                if len(ys):
                    y=ys.min();g=[np.where(cr[:int(H_*.35),z])[0] for z in(x-1,x+1)]
                    if all(not len(q) or q.min()>y for q in g):
                        for j in range(1,5):pt(b,x,y-j,c2 if j<4 else c1)
        if n==6: # crete d'epines sur le haut des ailes
            c=tuple(int(z) for z in M[ks[5 if v=='B' else 11]]);ed=tuple(int(z) for z in M[ks[3]]);w=est(2,6);xs=np.where(w)[1];x0=xs.min()
            for x in range(W):
                if (x-x0)%9!=4:continue
                ys=np.where(op[:,x])[0]
                if not len(ys):continue
                y=ys.min()
                if y<np.where(w)[0].min()+12 and w[y:y+12,x].any() and not est(8,9,11)[y:y+6,x].any():
                    for j in range(1,5):
                        for z in((-1,0,1) if j<3 else (0,)):pt(b,x+z,y-j,c)
                    for z,j in((-2,1),(2,1),(-2,2),(2,2),(-1,3),(1,3),(-1,4),(1,4),(0,5)):pt(b,x+z,y-j,ed)
        out.append(b)
    return out,du,petitc(n,M)
CW,CH=430,330;fond=Image.new('RGB',(CW*3,CH*2),'#17332b');d=ImageDraw.Draw(fond);S=[]
for i,(n,v,nom,ty,sous,new) in enumerate(P):
    x,y=i//2*CW,i%2*CH;d.rounded_rectangle((x+6,y+6,x+CW-6,y+CH-6),12,fill='#dfe8dc');d.text((x+20,y+16),f'{nom} {v}',font=ft(20),fill='#17332b');d.text((x+20,y+43),sous,font=ft(14,0),fill='#3b5249');xx=x+20
    for k in ty.split():
        t,c=TY[k];w=d.textlength(t,font=ft(13));d.rounded_rectangle((xx,y+66,xx+w+14,y+86),6,fill=c);d.text((xx+7,y+68),t,font=ft(13),fill='#1c1c1c');xx+=w+20
    fr,du,p=forme(n,v,new);S.append((x,y+CH-16,[Image.fromarray(f) for f in fr],du,Image.fromarray(p)))
def pas(k):
    a=fond.copy()
    for X,by,fr,du,p in S:
        m=(k*90)%sum(du);s=0
        for f,t in zip(fr,du):
            s+=t
            if m<s:break
        z=2.25;b=f.resize((int(f.width*z),int(f.height*z)),0);a.paste(b,(int(X+10+(340-b.width)/2),by-b.height+4),b);c=p.width//4;r=(k//16)%4;q=p.crop((k//3%4*c,r*c,k//3%4*c+c,r*c+c)).resize((72,72),0);a.paste(q,(X+CW-86,by-74),q)
    return a
if ARG and ARG[0]=='zoom':
    z=Image.new('RGB',(1560,1000),'#dfe8dc')
    for r,i in enumerate((0,2,4,5)):
        F=S[i][2]
        for c in range(4):
            f=F[10+c*2];f=f.resize((f.width*(3 if r<3 else 3),f.height*3),0);z.paste(f,(c*390 if r<4 else 0,r*250-10),f) if r<4 else 0
    z.save('/tmp/fr/z.png');sys.exit()
O=[pas(k) for k in range(64)];O[5].save('/tmp/fr/v.png')
if ARG:
    Q=[o.quantize(220,dither=0) for o in O];Q[0].save(ARG[0],save_all=True,append_images=Q[1:],duration=90,loop=0)

# V00.26 : Dracaufeu, Jungko et Pingoleon d'Orvane. Dessins retouches a partir des sprites animes : couleurs, epines, eclair, glace.
# forme(n, F, dos, chrom) -> images. Le chromatique est l'autre version proposee a Nolan : meme dessin, autre palette.
import numpy as np
B={6:'ef8429 ce5242 084252 000000 843118 efde7b 217394 efb55a e74210 ffd610 ffffff f7a510 cecece',
254:'84ce6b 000000 429c42 186329 214a21 398439 298431 184a29 e74a39 bd2121 b5e794 4aad4a ce9c08 e7de42 5a5208',
395:'102142 103973 528ce7 101010 ffffff 295a94 bd8c6b 9cceff efce63 ffe784 73a5ef deefff 4a73ad 7b5242'}
N={6:'c02a44 861838 1c1430 100810 540c28 e8b860 3c2c60 e86a68 c020c0 ffb0ff fff0dc f060f0 d8c8a8',
254:'f0dc4c 100c04 c89c18 0c5838 6c5010 a47c14 1c9458 083c2c 1c78d8 104c9c fff8b0 d8b024 18b0e0 a8f4ff 084c70',
395:'5c8cc4 88b4e0 d4eefc 10203c ffffff 6ca0d0 4878b0 ecfaff 48d8f0 b8fcff e0f4ff f6fcff a4c8e8 2c5088'}
S={6:'4a3a86 2e2260 c8380c 0c0818 1a1240 f0a030 ff9420 7a64c0 ff5a10 ffe45c fff4d8 ffb020 d8ccf0',
254:'5ccf98 04140e 249870 b88800 14584c 1c7c60 ffd81c 7c5c00 ff8c1c c85808 b8f4cc 38b484 20b8e8 a0f4ff 085878',
395:'141c50 283890 30c8d8 080c24 e8f4ff 2c58a8 88a0c8 90f4f4 a8d8f4 f0fcff 60e0e8 ffffff 3c80b8 50648c'}
hx=lambda c:np.array([int(c[i:i+2],16) for i in(0,2,4)])
PAL={n:[np.array([hx(c) for c in Q[n].split()]) for Q in(B,N,S)] for n in B}
# ailes qui rougeoient : 5 paliers entre deux couleurs, un pour un entre normal et chromatique
AILE=[((28,20,48),(58,18,60),(200,56,12),(232,92,20)),((60,44,96),(110,40,104),(255,148,32),(255,200,72))]
PAD=8
def indices(a,n):
    m=a[...,3]>0;u,i=np.unique(a[m][:,:3].astype(int),axis=0,return_inverse=True);d=np.abs(u[:,None]-PAL[n][0][None]).sum(-1);k=np.full(a.shape[:2],-1);k[m]=d.argmin(1)[i.ravel()];return k,int(d.min(1).max()) if len(u) else 0
def forme(n,F,dos,chrom):
    P=PAL[n][2 if chrom else 1];out=[];e=0;T=len(F)
    for f,a in enumerate(F):
        a=np.pad(a,((PAD,2),(PAD,PAD),(0,0)));k,q=indices(a,n);e=max(e,q);op=k>=0;H,W=k.shape;b=np.zeros((H,W,4),np.uint8);b[op]=np.c_[P[k[op]],np.full(op.sum(),255)]
        est=lambda *I:np.isin(k,I)
        def pt(x,y,c):
            if 0<=y<H and 0<=x<W and b[y,x,3]==0:b[y,x]=(*[int(v) for v in P[c]],255)
        if n==6:
            s=round((.5+.5*np.sin(2*np.pi*f/T*3))*4)/4
            for j,(n0,n1,s0,s1) in zip((2,6),AILE):
                c0,c1=(s0,s1) if chrom else (n0,n1);b[k==j]=(*[int(round(x+(y-x)*s)) for x,y in zip(c0,c1)],255)
            w=est(2,6)
            if w.any():
                ys_,xs_=np.where(w);x0,y0=xs_.min(),ys_.min()
                for x in range(x0-2,xs_.max()+3):
                    if (x-x0)%9!=4 or not 0<=x<W:continue
                    ys=np.where(op[:,x])[0]
                    if not len(ys):continue
                    y=ys.min()
                    if y<y0+12 and w[y:y+12,x].any() and not est(8,9,11)[y:y+6,x].any():
                        for j in range(1,5):
                            for z in((-1,0,1) if j<3 else(0,)):pt(x+z,y-j,5)
                        for z,j in((-2,1),(2,1),(-2,2),(2,2),(-1,3),(1,3),(-1,4),(1,4),(0,5)):pt(x+z,y-j,3)
        if n==254:
            q=est(3,6,7);ys,xs=np.where(q)
            if len(xs):
                g=(ys>H*(.30 if dos else .45))&((xs>W*.5)|dos);zz=np.abs((ys%10)-5)*1.6;ph=((xs+zz-xs.min())*.12-round(f/T*24)/4)%2;z=(ph<.27)&g
                b[ys[z],xs[z]]=(255,255,214,255) if chrom else (170,250,255,255)
        if n==395:
            cx=int(round(np.where(op)[1].mean()))
            for x in range(W):
                L=[0,0,3,0,0,5,0,0,2,0,0,4,0][(x-cx)%13];ys=np.where(op[:,x])[0]
                if not L or not len(ys):continue
                y=ys.max()
                if y<H*(.93 if dos else .86) and est(0,1,2,3,5,10)[max(0,y-3):y+1,x].any():
                    for j in range(1,L+1):pt(x,y+j,9 if j<L else 7)
                    for j in range(1,L-1):pt(x-1,y+j,5);pt(x+1,y+j,5)
            c=est(8,9)[:int(H*.35)]
            for x in range(1,W-1):
                ys=np.where(c[:,x])[0]
                if len(ys):
                    y=ys.min()
                    if all(not len(q) or q.min()>y for q in(np.where(c[:,z])[0] for z in(x-1,x+1))):
                        for j in range(1,5):pt(x,y-j,9 if j<4 else 7)
        out.append(b)
    return out,e
def petit(a,n,chrom):
    k,_=indices(a,n);O=PAL[n][0];P=PAL[n][2 if chrom else 1];m=k>=0;b=a.copy();d=(a[m][:,:3].astype(int).sum(1)-O[k[m]].sum(1))/6;b[m,:3]=np.clip(P[k[m]]+d[:,None],0,255).astype(np.uint8);return b

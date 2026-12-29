# petits sprites 4x4 des formes regionales -> formes/petit/ID.png et IDs.png (cellules de 32 pixels)
# Alola et Galar : planches des Followers. Hisui et Paldea : geometrie de la version chromatique (propre), couleurs relevees sur la planche normale
import numpy as np
from PIL import Image
B='/mnt/user-data/uploads/Jeu_everything-is-Métamorph/sprites/';F=B+'Graphics/Characters/Followers/';O='/home/claude/bvl/formes/petit/'
lit=lambda p:np.array(Image.open(p).convert('RGBA'))
def net(a):
    a=a[::2,::2].copy();a[a[...,3]<128]=0;a[a[...,3]>0,3]=255;return a
def ecrit(k,a,s):Image.fromarray(a).save(O+k+('s' if s else '')+'.png')
DIR='RATTATA_1 RATICATE_1 RAICHU_1 SANDSHREW_1 SANDSLASH_1 VULPIX_1 NINETALES_1 DIGLETT_1 DUGTRIO_1 MEOWTH_1 PERSIAN_1 GEODUDE_1 GOLEM_1 GRIMER_1 MUK_1 EXEGGUTOR_1 MAROWAK_1 MEOWTH_2 PONYTA_1 RAPIDASH_1 SLOWPOKE_1 SLOWBRO_1 SLOWKING_1 FARFETCHD_1 WEEZING_1 MRMIME_1 CORSOLA_1 ZIGZAGOON_1 LINOONE_1 ARTICUNO_1_fly ZAPDOS_1 MOLTRES_1_fly OBSTAGOON PERRSERKER CURSOLA SIRFETCHD MRRIME'.split()
for k in DIR:
    for s in(0,1):ecrit(k.replace('_fly',''),net(lit(F+('Shiny/' if s else '')+k+'.png')),s)
g=lit(F+'../../../Gen 1-9 OV SPrites/Gen 1-7 OV SPrites/75_1.png');print('graveler double',(g[::2,::2]==g[1::2,1::2]).all(-1).mean());ecrit('GRAVELER_1',net(g),0);ecrit('GRAVELER_1',net(lit(F+'Shiny/GRAVELER_1.png')),1)
H=lit(B+'Gen 1-9 OV SPrites/gen 8-9/hgss_hisuian_pokemon_overworld_sprites_.jpg')[...,:3].astype(int)
P=lit(B+'Gen 1-9 OV SPrites/gen 8-9/gen_9_paldea_pokemon_overworld_sprites_.png')[...,:3].astype(int)
PL=dict(TYPHLOSION_1=(H,64,0),WYRDEER=(H,192,0),KLEAVOR=(H,256,0),QWILFISH_1=(H,320,0),OVERQWIL=(H,384,0),URSALUNA=(H,0,128),GROWLITHE_1=(H,384,128),ARCANINE_1=(H,448,128),VOLTORB_1=(H,0,256),ELECTRODE_1=(H,64,256),SNEASEL_1=(H,128,256),SNEASLER=(H,192,256),
 TAUROS_1=(P,0,13*118.2857),TAUROS_2=(P,59.143,13*118.2857),TAUROS_3=(P,2*59.143,13*118.2857),WOOPER_1=(P,3*59.143,13*118.2857),CLODSIRE=(P,2*59.143,6*118.2857))
for k,(S,x0,y0) in PL.items():
    c=net(lit(F+'Shiny/'+k+'.png'));ecrit(k,c,1);n=c.copy();q=1 if S is H else 59.143/64
    fond=np.median(S[int(y0)+2:int(y0)+6,int(x0)+1:int(x0)+3].reshape(-1,3),0)
    # cellule normale f (2 poses), ramenee a 32 pixels
    def cel(r,f):
        Y=(y0+(r*32+np.arange(32)+.5)*q).astype(int);X=(x0+(f*32+np.arange(32)+.5)*q).astype(int);return S[np.clip(Y,0,S.shape[0]-1)][:,np.clip(X,0,S.shape[1]-1)]
    vote={};iou=[]
    for r in range(4):
        for f in range(4):
            z=c[r*32:r*32+32,f*32:f*32+32];A=z[...,3]>0;best=None
            for g in(0,1):
                m=cel(r,g);M=np.abs(m-fond).sum(-1)>60
                for dx in range(-6,7):
                    for dy in range(-6,7):
                        M2=np.roll(M,(dy,dx),(0,1));i=(A&M2).sum()/max(1,(A|M2).sum())
                        if best is None or i>best[0]:best=(i,np.roll(m,(dy,dx),(0,1)))
            iou.append(best[0]);er=best[1]
            for y,x in zip(*np.where(A)):vote.setdefault(tuple(z[y,x,:3].tolist()),[]).append(er[y,x])
    for col,v in vote.items():
        v=np.array(v);m=np.median(v,0).astype(int)
        if sum(col)<60:m=np.array([16,14,16])
        n[(c[...,:3]==col).all(-1)&(c[...,3]>0),:3]=m
    print(k,'iou %.2f'%np.mean(iou),{'%02x%02x%02x'%a:'%02x%02x%02x'%tuple(np.median(np.array(v),0).astype(int).tolist()) for a,v in vote.items()});ecrit(k,n,0)

# bois de Cerbyllin : la planche normale les donne plus clairs que la mediane
for f in('WYRDEER',):
    a=lit(O+f+'.png');c=lit(O+f+'s.png')
    for k,v in{(255,219,170):(222,200,152),(235,184,133):(176,146,100)}.items():a[(c[...,:3]==k).all(-1)&(c[...,3]>0),:3]=v
    ecrit(f,a,0)

# couleurs des formes d'Orvane : numero -> (grand sprite, petit sprite, decalage de teinte du chromatique)
def d(s):return dict(x.split('>') for x in s.split())
C={
95:(d('101010>140a0c 292121>8a2a10 524a4a>e0551a 847b7b>33262a bdb5b5>4d3b3e dcd5d5>75585a ded6d6>75585a f7efef>ffd06a ffffff>ffd06a'),
 d('000000>140a0c 303030>c2471a 504848>33262a 686060>4d3b3e 808080>54413f 909090>5f4a4c c0c0c0>75585a e8e8f8>ffd06a'),205),
208:(d('101010>140a0c 393952>d24d1c 4a638c>33262a 7b94a5>4d3b3e bdcec6>75585a dee7de>a07c78 ffffff>ffd06a d65242>ffe27a'),
 d('000000>140a0c 304050>c2471a 587890>33262a 8098a8>4d3b3e a0b8c8>5f4a4c c0d0e0>75585a e8e8f8>a07c78 c03838>ffe27a'),205),
228:(d('080808>22365c 101821>22365c 292931>a9c6e2 292929>a9c6e2 4a4a52>cfe4f3 a59cad>5f90d8 ffffff>ffffff ad7352>4a74bd b57b5a>5c8bd0 734229>2c4a86 f7a57b>9cc8f7 8c1800>2a4fae'),
 d('000000>22365c 687070>cfe4f3 505058>a9c6e2 483850>3f67b0 282830>5f83b8 383840>8db0d2 e8e8f8>ffffff a8a0b8>5f90d8 888090>4a74bd e0b8a0>9cc8f7 b88860>5c8bd0 706078>3a64ad 886040>2c4a86 b0b8c0>b4e2ff'),130),
229:(d('000000>22365c 182129>22365c 313139>8db0d2 4a4a52>c4dcef 84738c>3a64ad a59cad>6a9de0 ced6d6>b4e2ff 632910>26407a a55a4a>3f67b0 f79c84>86bdf5 841021>2a4fae 9c2939>2a4fae ffffff>ffffff'),
 d('000000>22365c 505058>a9c6e2 a8a0b8>6a9de0 483850>3a64ad 687070>c4dcef 282830>8db0d2 e8e8f8>ffffff 888090>5585cc e0b8a0>86bdf5 886040>26407a b88860>3f67b0 383840>a9c6e2 901828>2a4fae 706078>3a64ad'),130),
359:(d('000000>120c18 b5b5d6>4b4768 ffffff>6f6a90 feffff>6f6a90 d6deef>8f8ab0 d5ddee>8f8ab0 8c8cad>353152 8b8cac>353152 636384>d79a2c 424a6b>9c6414 737bad>f3c659 525a7b>c08420 293939>2a1c12 ce2921>58e0ff ff7b73>b8f6ff 7b2931>1f7fa8'),
 d('000000>120c18 e8e8f8>6f6a90 283040>7a4c10 b0b8c8>4b4768 7880a0>353152 d0d8e8>5f5a80 606880>d79a2c 404860>b07818 404858>b07818 802020>58e0ff'),170)}
import colorsys,json,numpy as np
C.update({int(k):tuple(v) for k,v in json.load(open('/home/claude/bvl/formes/couleurs_auto.json')).items()})
h=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)])
def tourne(rgb,deg):
    r=np.array(rgb)/255.;a,l,s=colorsys.rgb_to_hls(*r);q=colorsys.hls_to_rgb((a+deg/360)%1,l,s);return np.round(np.array(q)*255).astype(int)
def peint(a,n,petit,chrom):
    M=C[n][1 if petit else 0];K=np.array([h(k) for k in M]);V=np.array([h(v) for v in M.values()])
    if chrom:V=np.array([tourne(v,C[n][2]) for v in V])
    m=a[...,3]>0;px=a[m][:,:3].astype(int);u,i=np.unique(px,axis=0,return_inverse=True);D=np.abs(u[:,None]-K[None]).sum(-1);j=D.argmin(1);o=a.copy();o[m,:3]=V[j][i.ravel()]
    return o,int(D.min(1).max())

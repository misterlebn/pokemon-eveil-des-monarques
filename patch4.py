# deroulement des combats (V00.07) : talents, objets, priorites, dresseurs malins. A lancer apres patch2.py
D='/home/claude/bvl/src/battle.js';s=open(D,encoding='utf8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);s=s.replace(a,b)
R("b.easy=G.team.length<2&&!b.boss;","b.easy=G.team.length<2&&!b.boss;b.met=null;b.pie={};b.nsw=b.npo=0;b.air=o.air||(b.tr?/^rocket|amos|lambda_|giovanni/.test(b.tr.k)?'rocket':'champion':b.boss?'champion':'sauvage');for(const c of[...o.foes,...G.team]){delete c.cs;delete c.lu}")
R("await say(`À toi, ${SP[first.sp].n} !`,.7);","await say(`À toi, ${SP[first.sp].n} !`,.7);await arrive(b.vA=b.A,b.E);await arrive(b.E,b.A);")
R("a.st=a.st.filter(s=>s.k==='garde'||--s.t>0||(s.k==='fige'&&s.t>=0&&false))};","a.st=a.st.filter(s=>s.k==='garde'||s.k==='dodo'||--s.t>0);await finTour(a,a===A?E:A)};")
R("const c=G.team.find(c=>c.id===+v);if(!forced)await anim(.25,u=>A.sc=1-u);await enter(A,c);await say(`À toi, ${SP[c.sp].n} !`,.6);return true};","const c=G.team.find(c=>c.id===+v);if(!forced||A.c.hp>0){await quitte(A);await anim(.25,u=>A.sc=1-u)}await enter(A,c);await say(`À toi, ${SP[c.sp].n} !`,.6);await arrive(A,E);return true};\n const dort=async(a)=>{const f=has(a,'fige'),d=has(a,'dodo'),n=SP[a.c.sp].n;if(d){if(--d.t<=0){a.st=a.st.filter(s=>s!==d);addSt(a,'veil','Éveillé',4);plates();await say(`${n} se réveille !`,.8);return false}plates();await say(`${n} dort profondément.`,.9);return true}if(f){a.st=a.st.filter(s=>s!==f);plates();await say(`${n} est figé et ne peut pas bouger.`,1);return true}if(has(a,'lent')&&has(a,'lent').n==='Paralysé'&&rnd()<.2){await say(`${n} est paralysé, il n'arrive pas à attaquer !`,.9);return true}return false};")
R("const sp=a=>statOf(a.c,3)*(has(a,'lent')?.6:1)*(has(a,'hate')?1.35:1);","const sp=vites;let ek=null;const pense=()=>ek||(ek=choixE(E,A,!!(b.tr&&b.tr.malin>1)||b.boss));")
i=s.index("  const eMove=()=>{");j=s.index("  const pl=async()=>{");s=s[:i]+s[j:]
i=s.index("  const pl=async()=>{");j=s.index("  if(act.k==='mv'){",i)
s=s[:i]+"""  const pl=async()=>{if(await dort(A))return;await strike(A,E,act.v,true);if(A.dt){A.dt=0;if(E.c.hp>0&&A.c.hp>0)await swap(true)}};
  const en=async()=>{if(skipE){skipE=0;await say(`${SP[E.c.sp].n} ne t'a pas vu venir !`,.9);return}if(await dort(E))return;let k=pense();if(MV[k].c>E.el)k='griffe';await strike(E,A,k,false);if(E.dt){E.dt=0;const n=suivant(b,A);if(n&&A.c.hp>0&&E.c.hp>0){await quitte(E);await anim(.25,u=>E.sc=1-u);await enter(E,n);G.seen[n.sp]=1;await say(`${b.tr.n.split(',')[0]} envoie ${SP[n.sp].n} !`,.6);await arrive(E,A)}}};
  const id=skipE?null:idee(b);if(id){if(act.k==='mv'||act.k==='baie'||act.k==='eq'){await faitIdee(b,id);skipE=2}}
"""+s[j:]
R("if(act.k==='mv'){const me=skipE||sp(A)*rnd(.9,1.1)>=sp(E);for(const w of me?[pl,en]:[en,pl]){if(A.c.hp>0&&E.c.hp>0)await w()}}","if(act.k==='mv'){const pa=PRI(act.v,A),pe=skipE?-9:PRI(pense(),E),me=skipE||(pa!==pe?pa>pe:sp(A)*rnd(.9,1.1)>=sp(E));if(skipE===2)skipE=0,await pl();else for(const w of me?[pl,en]:[en,pl]){if(A.c.hp>0&&E.c.hp>0)await w()}}")
R("if(E.c.hp>0&&A.c.hp>0)await en()}","if(E.c.hp>0&&A.c.hp>0){if(skipE===2)skipE=0;else await en()}}")
R("for(const a of[A,E])if(a.c.hp>0)await endTurn(a);","for(const a of[A,E])if(a.c.hp>0)await endTurn(a);await finMeteo();")
R("const n=b.foes.find(c=>c.hp>0);if(!n){out='win';break}G.seen[n.sp]=1;await say(`${b.tr.n.split(',')[0]} envoie ${SP[n.sp].n} !`,.6);await enter(E,n);await wait(.3)}","const n=suivant(b,A);if(!n){out='win';break}G.seen[n.sp]=1;await say(`${b.tr.n.split(',')[0]} envoie ${SP[n.sp].n} !`,.6);await enter(E,n);await wait(.3);if(A.c.hp>0)await arrive(E,A);b.arr=A.c.hp<=0}")
R("if(!G.team.some(c=>c.hp>0)){out='ko';break}await swap(true)}}","if(!G.team.some(c=>c.hp>0)){out='ko';break}await swap(true);if(b.arr){b.arr=0;await arrive(E,A)}}}")
i=s.index("   for(const[l,k]of SP[c.sp].m)if(l===c.lv&&!c.mv.includes(k)&&!act)appr(c,k);");j=s.index("   const ev=SP[c.sp].evo;",i)
s=s[:i]+"   for(const[l,k]of SP[c.sp].m)if(l===c.lv&&!c.mv.includes(k)){const o=appr(c,k);if(act&&o!=='peut')await say(`${SP[c.sp].n} apprend ${MV[k].n}${o&&o!=='plus'?' à la place de '+o:''} !`,1.1)}\n"+s[j:]
R("const base=Math.round((8+foe.lv*7.2)*(BT.tr?1.35:1)*(BT.boss?2.2:1));","const base=(BT.tr?1.35:1)*(BT.boss?2.2:1);")
R("const x=Math.round(base*(act?1:.8)*(foe.al?1.8:1));","const x=xpGain(foe.lv,c.lv,base*(act?1:.8)*(foe.al?1.8:1)*(c.it==='oeuf'?1.4:1));")
R("await say(`${n} dort profondément.`,.9)","fxMal(a,'dodo');await say(`${n} dort profondément.`,.9)")
R("await say(`${n} est figé et ne peut pas bouger.`,1)","fxMal(a,'fige');await say(`${n} est figé et ne peut pas bouger.`,1)")
R("await say(`${n} est paralysé, il n'arrive pas à attaquer !`,.9)","fxMal(a,'para');await say(`${n} est paralysé, il n'arrive pas à attaquer !`,.9)")
R("const br=has(a,'brule');if(br&&a.c.hp>0){","const br=has(a,'brule');if(br&&a.c.hp>0){fxMal(a,br.n==='Empoisonné'?'poison':'brule');")
R("async function faint(a){AU.s('ko');","async function faint(a){AU.s('ko');AU.cri(a.c.sp,{bas:1});")
R("for(const[l,k]of SP[nw].m)if(l<=c.lv&&!c.mv.includes(k)&&c.mv.length<4)c.mv.push(k);","c.me=[...new Set([...(c.me||[]),...c.mv])];for(const[l,k]of SP[nw].m)if(l<=c.lv&&!c.mv.includes(k)&&c.mv.length<4)c.mv.push(k);")
R("needS(a.c.sp).H+","hautB(a)+")
R("drawEnt('hero',s.hx,s.hz,s.hd,0,{s:1.04,sq:1+.006*Math.sin(G.t*2.4)});if(s.tr)drawEnt(","if(!CBN())drawEnt('hero',s.hx,s.hz,s.hd,0,{s:1.04,sq:1+.006*Math.sin(G.t*2.4)});if(s.tr)drFace(s.tr.k,s.tx,s.tz)||drawEnt(")
R("$('#blog').classList.remove('on');for(const w of G.wild)w.gone=1;","$('#blog').classList.remove('on');dosEntre();for(const w of G.wild)w.gone=1;")
R("const first=G.team.find(c=>c.hp>0);await enter(b.A,first);","const first=G.team.find(c=>c.hp>0);await dosLance();await enter(b.A,first);")
R("drawEnt(spk(a.c),a.x+a.ox,a.z+a.oz,a.dir,a.an||0,{s:sz,up:fl+(a.up||0),sq:(a.sq||1)*(1+.018*Math.sin(G.t*2.8+a.o)),lean:a.lean||0,em:a.fl>0?-Math.min(1,a.fl*5):a.em||1});","const oo={s0:(a.sc===undefined?1:a.sc)*(a.boss?1.25:1)*(a.c.al?1.3:1),up:fl+(a.up||0),sq:a.sq||1,lean:a.lean||0,em:a.fl>0?-Math.min(1,a.fl*5):a.em||1};if(!cbDraw(a===s.A?'A':'E',a,oo))drawEnt(spk(a.c),a.x+a.ox,a.z+a.oz,a.dir,a.an||0,Object.assign(oo,{s:sz,sq:oo.sq*(1+.018*Math.sin(G.t*2.8+a.o))}));")
R("b.tr=o.tr||null;b.foes=o.foes;","b.tr=o.tr||null;b.foes=o.foes;cbPrep(o.foes);")
R("await arrive(b.vA=b.A,b.E);await arrive(b.E,b.A);","if(o.apres)await o.apres(b);await arrive(b.vA=b.A,b.E);await arrive(b.E,b.A);")
open(D,'w',encoding='utf8').write(s)
s=open(D,encoding='utf8').read();R("const say=async(","let say=async(");open(D,'w',encoding='utf8').write(s)

g='/home/claude/bvl/src/game.js';q=open(g,encoding='utf8').read();a="p=G.mode==='boss'?.72:G.cp"
assert q.count(a)==1;open(g,'w',encoding='utf8').write(q.replace("drawEnt(n.k,n.x,n.z,n.dir,0,{s:1.02,","drawEnt(n.k,n.x,n.z,n.dir,n.riv||n.bal?n.an||0:0,{s:1.02*(n.sc===undefined?1:n.sc),").replace("['sec','Secousses de caméra'],","['sec','Secousses de caméra'],['anime','Sprites animés en combat'],['voix','Voix du début du jeu'],").replace("opt:{son:true,","opt:{anime:true,voix:true,son:true,").replace(a,"p=G.mode==='boss'?(G.bp||.72):G.cp"))

m='/home/claude/bvl/src/main.js';q=open(m,encoding='utf8').read();a='jouerIntro().then(depart)'
assert q.count(a)==1;open(m,'w',encoding='utf8').write(q.replace(a,'accueil().then(()=>jouerIntro()).then(depart)'))

# V00.14 : qualite automatique (src/fluide.js)
q=open(g,encoding='utf8').read()
for a,b in[('<select id="opt-q"><option value="0">','<select id="opt-q"><option value="3">Automatique</option><option value="0">'),("$('#opt-q').value=G.opt.q;$('#opt-q').onchange=e=>{G.opt.q=+e.target.value;G.autoQ=0;quality(G.opt.q)}","$('#opt-q').value=choixQ();$('#opt-q').onchange=e=>metsQ(+e.target.value)")]:
 assert q.count(a)==1,a;q=q.replace(a,b)
open(g,'w',encoding='utf8').write(q)

# V00.15 : niveaux et evolutions (src/niveaux.js)
q=open(g,encoding='utf8').read()
for a,b in[("['p74',13],['p104',14],['p75',14],['p95',15]","['p74',15],['p104',16],['p111',16],['p95',18]"),("['p54',10],['p60',10],['p120',12]","['p54',12],['p60',13],['p120',15]"),("const lv=Math.max(...n.tm.map(t=>t[1]));","const lv=nivT(n.k,n.tm);")]:
 assert q.count(a)==1,a;q=q.replace(a,b)
open(g,'w',encoding='utf8').write(q)

# V00.18 : le badge juste apres la victoire, avant les dialogues et la stele
q=open(g,encoding='utf8').read()
for a,b in[("f[n.g]=1;await S(n.k+'1');","f[n.g]=1;save();await badgeVue({foret:'Badge Prisme',lac:'Badge Cascade',ruines:'Badge Roche'}[n.g]);await S(n.k+'1');"),
("toast(`Tu obtiens le ${{foret:'Badge Prisme',lac:'Badge Cascade',ruines:'Badge Roche'}[k]} !`+(n<3?` Encore ${3-n} stèle${n<2?'s':''}.`:' Les trois stèles brillent.')","toast((n<3?`La stèle s'éveille. Encore ${3-n} stèle${n<2?'s':''}.`:'Les trois stèles brillent.')")]:
 assert q.count(a)==1,a;q=q.replace(a,b)
open(g,'w',encoding='utf8').write(q)

# V00.20 : un Pokemon qui a plusieurs voies d'evolution n'evolue pas tout seul
g2=g.replace('game.js','battle.js');q=open(g2,encoding='utf8').read()
a="if(ev&&c.lv>=ev[0])BT.evo.push(c)";assert q.count(a)==1
q=q.replace(a,"annE(c);void ev")  # V00.21 : jamais d'evolution automatique
open(g2,'w',encoding='utf8').write(q)

# V00.22 : plusieurs parties, donc une cle de sauvegarde qui change ; objets au sol
g3=g.replace('game.js','game.js');q=open(g3,encoding='utf8').read()
a="const SK='monarques1',ANC=";assert q.count(a)==1
q=q.replace(a,"let SK='monarques1';const ANC=")
open(g3,'w',encoding='utf8').write(q)

# V00.23 : dialogues reecrits, partie contenue dans game.js
import json
q=open(g3,encoding='utf8').read()
for a,b in json.load(open('/home/claude/bvl/textes_game.json',encoding='utf8')):
    assert q.count(a)>=1,a;q=q.replace(a,b)
open(g3,'w',encoding='utf8').write(q)

for a,b in [("['auto','Timing automatique en combat']","['auto','Sans timing en combat ni à la pêche']")]:
    q=open(g3,encoding='utf8').read();assert q.count(a)==1,a;open(g3,'w',encoding='utf8').write(q.replace(a,b))
gb=g3.replace('game.js','battle.js');q=open(gb,encoding='utf8').read();a="await say('Appuie quand la lumière passe dans l\\'arc doré !',.3);const ok"
assert q.count(a)==1,a;open(gb,'w',encoding='utf8').write(q.replace(a,"const ok"))
gm=g3.replace('game.js','main.js');q=open(gm,encoding='utf8').read();a="'Marche avec le rond à gauche. Bouton Agir pour parler.'"
assert q.count(a)==1,a;open(gm,'w',encoding='utf8').write(q.replace(a,"'Glisse ton pouce à gauche pour marcher. Le bouton de droite sert à parler.'"))
q=open(gb,encoding='utf8').read();a="await say(`Ajouté au Pokédex : ${SP[n.sp].d}`,2.8)"
assert q.count(a)==1,a;open(gb,'w',encoding='utf8').write(q.replace(a,"await say(SP[n.sp].d?`Ajouté au Pokédex : ${SP[n.sp].d}`:`Les données de ${SP[n.sp].n} ont été ajoutées au Pokédex !`,SP[n.sp].d?2.8:1.6)"))

q=open(gb,encoding='utf8').read()
for a,b in [("AU.s('grelot');const S=pos(A,.7)(),T=pos(E,.8)();","AU.s('grelot');const S=pos(A,.7)(),T=pos(E,.8)(),tq=lanceT(E);"),("l:Math.sin(u*18)*.5})});AU.s('ok');R.flashC=[1,.9,.9]","l:Math.sin(u*18)*.5})});await tq;AU.s('ok');R.flashC=[1,.9,.9]")]:
    assert q.count(a)==1,a;q=q.replace(a,b)
open(gb,'w',encoding='utf8').write(q)

q=open(g3,encoding='utf8').read();a="'Nº '+s.slice(1)";assert q.count(a)==1,a;open(g3,'w',encoding='utf8').write(q.replace(a,"noS(s)"))

q=open(g3,encoding='utf8').read()
for a,b in [("[['p1',79.4,118.4],['p4',80.6,120.4],['p7',79.6,122.4]]","[['p252',79.4,118.4],['p4',80.6,120.4],['p393',79.6,122.4]]"),("['p1',3,1.2,0]","['p252',3,1.2,0]"),("['p25',2,-.3,1]","['p393',2,-.3,1]")]:
    assert q.count(a)==1,a;q=q.replace(a,b)
open(g3,'w',encoding='utf8').write(q)

gm=g3.replace('game.js','main.js');q=open(gm,encoding='utf8').read();a="TI[2]=P(2.6,-1.3);TI[3]=P(1.5,2.8)";assert q.count(a)==1,a;open(gm,'w',encoding='utf8').write(q.replace(a,"TI[2]=P(3.12,3.05);TI[3]=P(1.62,2.75)"))

q=open(g3,encoding='utf8').read()
for a,b in [("['voix','Voix du début du jeu'],...(NOEL","['voix','Voix du début du jeu'],['fx','Beaux effets : ombres de contact, reflets, rayons'],['flou','Flou de mouvement quand on va vite'],...(NOEL"),("G.opt[o[0]]=e.target.checked;AU.on=G.opt.son;AU.set()","G.opt[o[0]]=e.target.checked;AU.on=G.opt.son;AU.set();metsFx(1)"),("opt:{anime:true,","opt:{fx:true,flou:!matchMedia('(prefers-reduced-motion:reduce)').matches,anime:true,")]:
    assert q.count(a)==1,a;q=q.replace(a,b)
open(g3,'w',encoding='utf8').write(q)

# V00.29 : bruits, empreintes et poussiere dans src/pas.js
q=open(g3,encoding='utf8').read();i=q.index("if(Math.floor(p.an/4)!==Math.floor(pa/4)&&!G.sneak){");e="c:[.42,.34,.25],k:5,a:.32,l:.7})}";j=q.index(e,i)+len(e);open(g3,'w',encoding='utf8').write(q[:i]+'pasHero(m)'+q[j:])

# V00.31 : aptitudes (src/aptitudes.js), vitesse a pied et en selle
q=open(g3,encoding='utf8').read();a="G.sneak?1.7:G.run?6.4:3.9;p.dir=";assert q.count(a)==1;open(g3,'w',encoding='utf8').write(q.replace(a,"G.sneak?1.7:G.run?6.4:3.9;tgt*=aptV();p.dir="))

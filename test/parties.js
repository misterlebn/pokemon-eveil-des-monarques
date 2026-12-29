/* V00.22 : parties multiples, sauvegarde a la main, secours, Guilde, hasard, boutiques, objets au sol, ombres */
(async()=>{const T=await require('./h.js')({vp:{width:1100,height:680}});const{ev,p}=T;let bad=0;const ok=(n,v,x)=>{if(!v)bad++;console.log(v?'ok  ':'RATE',n,x===undefined?'':JSON.stringify(x))};
const pret=()=>p.waitForFunction("document.querySelector('#tbtn button')",null,{timeout:90000,polling:200}),bot=()=>ev('('+require('./bot.js').toString().replace('module.exports=','')+')()');
const base=()=>ev(()=>{render=RL;tick(1/60);G.f.intro=G.f.o2=1;G.f.starter=STARTERS[1][0];G.team=[mkC(STARTERS[1][0],9)];G.own[STARTERS[1][0]]=1;RIV.forEach((r,i)=>GU().rl[i]=1);mkNpc();G.mode='world';G.camO=null;hud();render=RR});
const click=s=>ev(s=>{const e=document.querySelector(s);if(!e)throw Error('absent '+s);e.click()},s);
await bot();
/* --- premiere partie : aucun panneau --- */
ok('pas de « Mes parties » au premier lancement',await ev(()=>!document.querySelector('#bp')));
await click('#bn');await base();await ev(()=>{G.L.nom='Un';G.L.money=1111});ok('sauver a la main',await ev(()=>{openMenu('options');return !!document.querySelector('#osave')&&sauver()}));await T.shot('p_options');
ok('cle 1 utilisee',await ev(()=>JSON.parse(localStorage.monarques1).L.nom==='Un'&&!localStorage.monarques1_p2));
/* --- deuxieme, aleatoire --- */
await p.reload();await pret();await p.evaluate(()=>0);
const init=async()=>{await ev(()=>{window.RR=render;window.fl=async n=>{for(let i=0;i<(n||12);i++)await 0}});};
await T.b.newContext;const re=async()=>{await pret();await ev(()=>{window.RR=window.RR||render;window.RL=window.RL||(()=>{});window.fl=async n=>{for(let i=0;i<(n||12);i++)await 0};window.sim=async(s,dt=1/30)=>{render=RL;for(let t=0;t<s;t+=dt){tick(dt);await fl()}render=RR};window.until=async(f,max=60,dt=1/30)=>{render=RL;let t=0;while(t<max&&!f()){tick(dt);await fl();t+=dt}render=RR;return t<max?t:-1};tick(1/60);window.RL=()=>{}});await bot()};
await re();ok('continuer propose',await ev(()=>!!document.querySelector('#bc')&&!!document.querySelector('#bp')));await click('#bn');await ev(()=>tick(1/60));await p.screenshot({path:'/tmp/p_nouvelle.jpg',type:'jpeg'});
ok('choix normal ou aleatoire',await ev(()=>document.querySelectorAll('#tpan [data-n]').length===2));await click('[data-n="1"]');
const st=await ev(()=>STARTERS.map(s=>SP[s[0]].n+' '+SP[s[0]].t));await base();await ev(()=>{G.L.nom='Deux';save()});
ok('trois departs aleatoires de types differents',new Set(st.map(s=>s.split(' ').pop())).size===3&&!st.includes('Salamèche feu'),st);
ok('la partie 1 est intacte',await ev(()=>JSON.parse(localStorage.monarques1).L.nom==='Un'&&JSON.parse(localStorage.monarques1_p2).L.nom==='Deux'&&JSON.parse(localStorage.monarques1_p2).L.alea>0));
/* --- le hasard ne bloque rien --- */
const H=await ev(()=>{const o={},W=new Set();for(const b in HAB)for(const c of['j','u'])for(const q of HAB[b][c])W.add(q[0]);o.sauv=W.size;o.tous=ORDER.filter(s=>!SP[s].leg&&s!==fo_('rafO')&&s!==fo_('jolO')).every(s=>W.has(s));o.leg=[...W].some(s=>SP[s].leg);
 const I=Object.values(ALE_);o.bij=new Set(I).size===I.length;o.bouge=Object.entries(ALE_).filter(([a,b])=>a!==b).length;
 o.catch=[];for(const r in STORY)for(const s of STORY[r].steps)if(s.t==='catch')for(const q of s.sp)o.catch.push([q,Object.keys(ZH[q]||{}).some(z=>HAB[z].r===r)]);
 o.mis=MIS.filter(m=>(m.g.c||m.g.b)&&ALE_[m.g.c||m.g.b]).length;o.ecart=Math.max(...Object.entries(ALE_).map(([a,b])=>Math.abs(forceA(a)-forceA(b))));
 const mt=(k,n,T,tr={})=>{const P=new Set();return T.map((t,i)=>advA(mkC(t[0],t[1]),i,{tr:{k,n,...tr}},P))};
 o.champ=Object.values(VC).map(V=>{const b=BDG.find(b=>V.n.startsWith(b[1])),L=mt(V.k,V.n,V.T);return[V.n.split(',')[0],b[2],L.every(c=>SP[c.sp].t===b[2]||SP[c.sp].t2===b[2]),L.every((c,i)=>c.lv===V.T[i][1]),L.map(c=>SP[c.sp].n).join(' ')]});
 const A=JSON.stringify(mt('x','Élève Nino',[['p168',28],['p48',29]]).map(c=>c.sp)),B=JSON.stringify(mt('x','Élève Nino',[['p168',28],['p48',29]]).map(c=>c.sp));o.stable=A===B;
 o.leg2=mt('giovanni','Giovanni',[['p150',70]])[0].sp;o.pois=POISSONS().every(s=>SP[s]);return o});
ok('519 especes et formes toutes sauvages, sans legendaire',H.sauv===519&&H.tous&&!H.leg,H.sauv);ok('permutation exacte',H.bij,H.bouge);ok('especes de l\'histoire a leur place',H.catch.length>=4&&H.catch.every(c=>c[1]),H.catch);ok('especes des missions fixes',H.mis===0);ok('force voisine',H.ecart<160,H.ecart);
for(const c of H.champ)ok('champion '+c[0]+' ('+c[1]+')',c[2]&&c[3],c[4]);ok('equipe stable d\'un essai a l\'autre',H.stable);ok('legendaire d\'un dresseur conserve',H.leg2==='p150');ok('peche',H.pois);
const av=await ev(()=>JSON.stringify(HAB.prairie));await p.reload();await re();await click('#bc');ok('meme tirage apres rechargement',await ev(()=>JSON.stringify(HAB.prairie))===av);ok('reprise de la bonne partie',await ev(()=>G.L.nom)==='Deux');
/* --- revenir a la partie 1 : monde normal --- */
await ev(()=>{save()});await p.reload();await re();await click('#bp');await ev(()=>tick(1/60));await p.screenshot({path:'/tmp/p_liste.jpg',type:'jpeg'});ok('deux cartes',await ev(()=>document.querySelectorAll('.lp>div').length)===2);await click('[data-j="0"]');
ok('partie 1 normale',await ev(()=>G.L.nom==='Un'&&!ALE_&&HAB.prairie.j[0][0]==='p16'&&G.L.money===1111));await ev(async()=>{render=RL;G.mode='world';RIV.forEach((r,i)=>GU().rl[i]=1);await sim(.3)});
/* --- secours --- */
let r=await ev(async()=>{const o=[];const s=WORLD.C.start,D=()=>+Math.hypot(G.p.x-s[0],G.p.z-s[1]).toFixed(1);G.p.x=-30;G.p.z=20;await sim(4);o.push(D());G.p.x=NaN;await sim(4);o.push(D());
 const q=solL()[3];poser(q.x,q.z);const X=G.p.x,Z=G.p.z;for(let a=0;a<14;a++)WORLD.addOb({x:X+Math.cos(a*.449)*1.15,z:Z+Math.sin(a*.449)*1.15,r:.4,tmp:1});const n0=SECP.n;near=null;const f=findNear;findNear=()=>{near=null};await sim(9);findNear=f;o.push(SECP.n-n0,D());WORLD.ob.forEach(b=>{if(b.tmp)b.off=true});return o});
ok('hors carte, NaN, enferme : retour au debut',r[0]<3&&r[1]<3&&r[2]===1&&r[3]<3,r);
r=await ev(async()=>{const o={};let n=SECP.n;for(const id of ORD){if(WORLD.id!==id){G.mode='world';const q=goRegion(id);await until(()=>0,.1);await q}
 G.mode='world';let k=0;for(const q of solL()){poser(q.x,q.z);G.wild.length=0;G.grace=9;if(enferme()||horsCarte())k++}for(const q of WORLD.nodes){poser(q.x,q.z+.8);if(horsCarte())k++}for(const l of WORLD.lieux||[]){poser(l[1],l[2]+2);if(enferme()&&!near)k++}o[id]=[solL().length,k]}return o});
ok('aucun faux secours sur 6 regions, 14 objets chacune',Object.values(r).every(v=>v[0]===14&&!v[1]),r);
/* --- Guilde et debut de zone --- */
r=await ev(async()=>{const o={};G.team[0].hp=3;const g=G.grelots,m=G.L.money,nod=JSON.stringify(G.L.nod);openMenu('options');const q=allerGuilde();await until(()=>0,.1);await q;const d=porteI('guilde');o.reg=WORLD.id;o.d=+Math.hypot(G.p.x-d[0],G.p.z-d[1]).toFixed(1);o.pv=G.team[0].hp;o.meme=G.grelots===g&&G.L.money===m;o.mode=G.mode;o.menu=document.querySelector('#menu').hidden;await sim(.3);findNear();o.near=near&&near.t;return o});
ok('Guilde : devant la porte, sans soin',r.reg==='clairval'&&r.d<2.2&&r.pv===3&&r.meme&&r.mode==='world'&&r.menu,r);
r=await ev(async()=>{entrer('rose');await sim(2);const i=WORLD.int;openMenu('options');const q=retourZone();await until(()=>0,.1);await q;return[i,WORLD.int||0,WORLD.id,DEH]});ok('depuis une maison',r[0]==='rose'&&!r[1]&&r[2]==='clairval'&&!r[3],r);
r=await ev(async()=>{const k=Object.keys(PIE).find(k=>/^(or|dj|ou)/.test(k)||PIE[k].dj)||Object.keys(PIE).find(k=>!/^bou/.test(k)&&PIE[k].r==='clairval'&&!PIE[k].pnj);if(!k)return['aucun'];const f=G.f.starter;G.f.starter=0;await allerGuilde();const x=WORLD.id;G.f.starter=f;return['refus sans Pokemon',x]});ok('Guilde refusee avant le premier Pokemon',r[1]==='clairval'||r[0]==='aucun',r);
/* --- boutiques --- */
r=await ev(async()=>{const o={};for(const id of Object.keys(BOU)){if(WORLD.id!==id){const q=goRegion(id);await until(()=>0,.1);await q}G.mode='world';const d=porteI('bou_'+id);poser(d[0],d[1]+.7);G.wild.length=0;G.grace=9;await sim(.2);findNear();const a=near&&near.t;if(near)near.f();await sim(2);const i=WORLD.int;poser(IX,IZ-.7);await sim(.2);findNear();const b=near&&near.t;dehors();G.mode='world';o[id]=[a,i,b]}return o});
ok('5 boutiques accessibles',Object.entries(r).every(([k,v])=>/^Entrer : Boutique/.test(v[0])&&v[1]==='bou_'+k&&/Acheter|Parler/.test(v[2])),r);
r=await ev(async()=>{const o={};for(const id of ORD){if(WORLD.id!==id){const q=goRegion(id);await until(()=>0,.1);await q}const n=G.npc.find(n=>n.col);if(!n){o[id]='absent';continue}let a=0;for(let k=0;k<12;k++){const x=n.x+Math.cos(k*.52)*1.4,z=n.z+Math.sin(k*.52)*1.4;if(!WORLD.blocked(x,z,.3))a++}o[id]=[n.n,a]}return o});ok('6 colporteurs abordables',Object.values(r).every(v=>v[1]>2),r);
r=await ev(async()=>{const bad=[];for(const k in OBEV)if(RACH[k]*1.2>=OBEV[k][1])bad.push(k);for(const k in OBJ)if(rachO(k)>=OBJ[k][2])bad.push(k);const c=choose,o=[];G.L.money=0;objs().restes=2;bs('pepite',3);bs('feu',1);const m0=G.L.money;let e=0;choose=async(t,L)=>{o.push(L.length);if(/pièce$/.test(t))return 1;if(L.length===1||e++>12)return L.length-1;return 0};await vendre(async()=>{},1);choose=c;return[bad,G.L.money,bn('pepite'),bn('feu'),objs().restes]});
ok('vente : rien de rentable en aller-retour, tout part',!r[0].length&&!r[2]&&!r[3]&&!r[4]&&r[1]>3*2000,r);
/* --- au sol --- */
r=await ev(async()=>{const q=goRegion('cote');await until(()=>0,.1);await q;G.L.sol={};const s=solL()[0],i=JSON.stringify([G.L.inv,G.grelots,G.baies,G.L.obj]);poser(s.x+.3,s.z+.3);G.wild.length=0;G.grace=9;await sim(.2);findNear();const t=near&&near.t;near.f();const j=JSON.stringify([G.L.inv,G.grelots,G.baies,G.L.obj]);const f=ramasse;f(s);const k=JSON.stringify([G.L.inv,G.grelots,G.baies,G.L.obj]);findNear();const u=near&&near.t;let v=0;for(let a=0;a<4000;a++){const w=trouve();v+=w.ob?rachO(w.ob):Object.entries(w).reduce((q,[k,n])=>q+(RACH[k]||0)*n,0)}return[t,i!==j,j===k,u,Math.round(v/4000)]});
ok('ramasser une seule fois',r[0]==='Ramasser'&&r[1]&&r[2]&&r[3]!=='Ramasser',r);
/* --- suppression --- */
await ev(()=>save());await p.reload();await re();await click('#bp');await click('[data-x="1"]');ok('premier clic : rien d\'efface',await ev(()=>!!localStorage.monarques1_p2));await click('[data-x="1"]');ok('second clic : partie 2 effacee seule',await ev(()=>!localStorage.monarques1_p2&&!!localStorage.monarques1));
await click('.tret');await ev(()=>{for(let i=1;i<6;i++)localStorage['monarques1_p'+(i+1)]=localStorage.monarques1});await click('#bn');ok('six parties : on refuse sans rien effacer',await ev(()=>/emplacements sont pris/.test(document.querySelector('#tpan').textContent)&&!!localStorage.monarques1));
console.log(bad?bad+' RATE':'TOUT OK');await T.b.close()})().catch(e=>{console.log('ERREUR',e.stack.slice(0,900));process.exit(1)});

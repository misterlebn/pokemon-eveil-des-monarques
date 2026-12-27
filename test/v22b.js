(async()=>{const T=await require('./h.js')({vp:{width:1280,height:720}});const{ev}=T;
await ev(async()=>{G.L.nom='Nolan';RIV.forEach((r,i)=>GU().rl[i]=1);G.f.intro=G.f.o2=1;G.f.starter='p4';G.team=[mkC('p4',19)];G.own.p4=1;G.tod=.42;G.L.money=5400;G.L.rp=400;bs('pepite',2);bs('poudre',3);objs().restes=1;bs('feu',1);document.querySelector('#title').hidden=true;document.querySelector('#hud').hidden=false;mkNpc();mkMap();G.mode='world';hud();render=RL;tick(1/60);await sim(.2);openMenu('carte');await new Promise(r=>setTimeout(r,250))});await T.shot('w_carte');
await ev(()=>{openMenu('options')});await T.shot('w_opt');
await ev(async()=>{closeMenu();const n=G.npc.find(n=>n.col);poser(n.x+.4,n.z+1.3);G.wild.length=0;G.grace=99;await sim(1.5);G.mode='cine';vendre(async()=>{},1.2)});await T.shot('w_vendre');
await T.b.close()})()

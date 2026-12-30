// aucun plan de film ne met la camera dans un mur, sous le sol, ou derriere une maison. node test/films.js
(async()=>{let ko=0;for(const[w,h]of[[1280,720],[1024,768],[412,880]]){const T=await require('./h.js')({vp:{width:w,height:h}});const{ev}=T;
await ev('('+require('./bot.js').toString().replace('module.exports=','')+')()');
const r=await ev(async()=>{localStorage.clear();document.querySelector('#bn').click();await sim(5);Object.assign(G.f,{intro:1,starter:'p4',trio:1});G.L.nom='Nolan';G.team=[mkC('p4',20)];const o=[];
 const vus=[];const F0=film;film=(L,x)=>{vus.push([window.NF||'?',L]);return Promise.resolve(true)};
 for(const[n,f]of Object.entries({voix:MONDE,intro:INTRO,fin:()=>FINAL(typeof etat==='function'?etat():{team:G.team})}))try{vus.push([n,f()])}catch(e){o.push([n,'erreur '+e.message])}
 film=F0;
 for(const[n,L]of vus)L.forEach((S,i)=>{if(!S.a)return;const V=typeof cadre==='function'?cadre(S):S,A=V.a,B=V.b||A;let mur=0,sol=0,vue=0;for(let u=0;u<=1.001;u+=.1){const q=A.map((v,j)=>mix(v,B[j],u));if(haut()&&S.pz)q[3]*=S.pz;const ty=(S.y0!==undefined?S.y0:hy(A[0],A[1]))+q[2],cp=Math.cos(q[4]),P=d=>[q[0]+Math.sin(q[5])*cp*d,ty+Math.sin(q[4])*d,q[1]+Math.cos(q[5])*cp*d],E=P(q[3]);if(dansMur(...E,.15))mur++;if(E[1]<WORLD.h(E[0],E[2])+.1)sol++;for(let d=3;d<q[3];d+=.5)if(dansMur(...P(d),-.15)){vue++;break}}o.push([n,i,(S.txt&&S.txt[0]||[])[2]||'',mur,sol,vue,V.dy||V.dp||0])});return o});
for(const x of r){const m=x.length<4||x[3]||x[4]||x[5];if(m)ko++;if(m||x[6])console.log(m?'KO':'ok',w,JSON.stringify(x))}console.log(w,'plans',r.length,'erreurs',T.errs.length);await T.b.close()}console.log('KO',ko)})().catch(e=>{console.log('ERREUR',e.message.slice(0,600));process.exit(1)});

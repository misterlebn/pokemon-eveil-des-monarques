/* ================= V00.24 : formes regionales =================
 Donnees : src/formesdata.js, fabrique par formes/pack_formes.py a partir de formes/liste.py. Numeros 501 a 572, apres les 493. */
Object.assign(AND,ANDF);
const noS=s=>{const f=FORMO[s.slice(1)];return f?f[0]?`Nº ${f[0]}, ${f[1]}`:`Forme de ${f[1]}`:'Nº '+s.slice(1)},fo_=k=>'p'+FORMI[k];
for(const n in FORMT)SP['p'+n].tl=FORMT[n];
/* un Pokemon ordinaire qui peut aussi prendre une forme regionale : le joueur choisit, comme pour Evoli */
for(const[a,b]of[[104,'ossA'],[109,'smoG'],[156,'typH'],[439,'mimG']]){const S=SP['p'+a];S.evo=[S.evo[0],[...[].concat(S.evo[1]),fo_(b)]];S.br=1}
SP.p234.evo=[40,fo_('cerH')];
/* V00.26 : en Orvane, les trois starters finissent toujours dans leur forme de la region */
SP.p5.evo=[36,fo_('draO')];SP.p253.evo=[36,fo_('junO')];SP.p394.evo=[36,fo_('pinO')];VOLEURS.add(fo_('draO'));
OBEV.obsi=['Obsidienne',8000,3,'r',30,[]];OBEV.tourbe=['Bloc de Tourbe',8000,3,'r',FILN,[]];NOMI.obsi='Obsidienne';NOMI.tourbe='Bloc de Tourbe';
for(const[a,o,b,l]of[['p25','foudre','raiA',1],['p102','plante','noaA',1],[fo_('sabA'),'glace','sbrA',1],[fo_('gouA'),'glace','feuA',1],[fo_('graA'),'fil','groA',FILN],[fo_('ramG'),'roche','roiG',FILN],[fo_('calH'),'feu','arcH',1],[fo_('volH'),'plante','ektH',1],[fo_('farH'),'griffe','frxH',1],['p123','obsi','hacH',30],['p217','tourbe','ursH',FILN],[fo_('oniO'),'feu','steO',30]]){const S=SP[a];(S.obe=S.obe||[]).push([o,fo_(b),l]);S.fil=S.obe.map(x=>x[1])}
/* les trois oiseaux de Galar : apres l'histoire, comme les autres grands legendaires */
LEGS.marais.push([FORMI.sulG,80,8]);LEGS.volcan.push([FORMI.eleG,80,8]);LEGS.gel.push([FORMI.artG,80,8]);
for(const k of['artG','eleG','sulG'])VOLEURS.add(fo_(k));for(const k of['mimG','glaG','roiG','frxH','berG'])GRIMPEURS.add(fo_(k));
/* meme voix que la forme d'origine */
const criF=AU.cri;AU.cri=function(s,...a){const f=FORMO[String(s).slice(1)];return criF.call(this,f&&f[0]?'p'+f[0]:s,...a)};
/* le Professeur Chen suit la collection et envoie ses remerciements */
const nbF=o=>Object.keys(FORMO).filter(n=>G.own['p'+n]&&(!o||FORMO[n][1]==='Orvane')).length,
CADF=[['f1',()=>nbF()>=1,{hyper:3},'Une forme régionale ! Le même Pokémon, mais il a changé pour vivre ailleurs. Le Professeur Chen t\'envoie'],['f10',()=>nbF()>=10,{hyper:8,eclat:3},'Dix formes régionales ! Le Professeur Chen t\'envoie'],['f30',()=>nbF()>=30,{bonbon:4,eclat:6},'Trente formes régionales ! Le Professeur Chen t\'envoie'],['o11',()=>nbF(1)>=Object.values(FORMO).filter(f=>f[1]==='Orvane').length,{master:1,bonbon:3},'Toutes les formes d\'Orvane ! Le Professeur Chen t\'envoie'],['f66',()=>nbF()>=Object.keys(FORMO).length,{master:2,a:40000},'Toutes les formes régionales ! Le Professeur Chen t\'envoie']];
function bilanF(){const v=G.L.fr||(G.L.fr={});let d=900;for(const[k,ok,w,t]of CADF)if(!v[k]&&ok()){v[k]=1;const g=give(w);setTimeout(()=>toast(`${t} : ${g}.`,5600),d);d+=5800}}
const catF=onCatch;onCatch=function(c,...a){const r=catF(c,...a);if(FORMO[c.sp.slice(1)])bilanF();return r};
const evoF=onEvo;onEvo=function(s,...a){const r=evoF(s,...a);if(FORMO[String(s).slice(1)])bilanF();return r};
/* noms plus longs : les types passent a la ligne au lieu d'etre coupes */
document.head.insertAdjacentHTML('beforeend','<style>.l1{flex-wrap:wrap;row-gap:3px}.l1 b{flex:1 1 auto;white-space:nowrap;overflow:visible}.l1 .ty,.l1>span{flex:0 0 auto}.l1 small{flex:0 0 auto}</style>');

/* V00.25 : Krabby et Mystherbe d'Orvane ont laisse leur place (numeros 560 a 565). Ceux deja captures deviennent la nouvelle forme, au meme niveau, avec ses attaques */
const loadF=load;load=function(o){loadF(o);if(G.L.fov===2)return;G.L.fov=2;for(const c of[...G.team,...G.box]){const n=+String(c.sp).slice(1);if(n<560||n>565)continue;const r=c.hp/Math.max(1,maxHp(c)),k=mkC(c.sp,c.lv);c.mv=k.mv;c.me=k.me;c.hp=c.hp<=0?0:Math.max(1,Math.min(maxHp(c),Math.round(maxHp(c)*Math.min(1,r))))}};
/* filet : aucun texte ne doit montrer le repere « Red » a la place du prenom du joueur */
if(!/shot/.test(location.hash)){const RT=/\bRed\b|\bRED\b|\bRégis\b|[{\[][^{}\[\]|]*\|[^{}\[\]|]*[}\]]/,ote=n=>{if(n.nodeType===3){if(RT.test(n.data)){const v=tx(n.data);if(v!==n.data)n.data=v}}else for(const q of n.childNodes)ote(q)},O=new MutationObserver(L=>{for(const m of L){if(m.type==='characterData')ote(m.target);for(const n of m.addedNodes)ote(n)}});for(const q of['#dlg','#cho','#toast','#feed','#blog','#menu','#goal','#hud']){const e=$(q);if(e)O.observe(e,{childList:true,subtree:true,characterData:true})}}

/* ================= V00.24 : formes regionales =================
 Donnees : src/formesdata.js, fabrique par formes/pack_formes.py a partir de formes/liste.py. Numeros 501 a 566, apres les 493. */
Object.assign(AND,ANDF);
const noS=s=>{const f=FORMO[s.slice(1)];return f?f[0]?`Nº ${f[0]}, ${f[1]}`:`Forme de ${f[1]}`:'Nº '+s.slice(1)},fo_=k=>'p'+FORMI[k];
for(const n in FORMT)SP['p'+n].tl=FORMT[n];
/* un Pokemon ordinaire qui peut aussi prendre une forme regionale : le joueur choisit, comme pour Evoli */
for(const[a,b]of[[104,'ossA'],[109,'smoG'],[156,'typH'],[439,'mimG']]){const S=SP['p'+a];S.evo=[S.evo[0],[...[].concat(S.evo[1]),fo_(b)]];S.br=1}
SP.p234.evo=[40,fo_('cerH')];
OBEV.obsi=['Obsidienne',8000,3,'r',30,[]];OBEV.tourbe=['Bloc de Tourbe',8000,3,'r',FILN,[]];NOMI.obsi='Obsidienne';NOMI.tourbe='Bloc de Tourbe';
for(const[a,o,b,l]of[['p25','foudre','raiA',1],['p102','plante','noaA',1],[fo_('sabA'),'glace','sbrA',1],[fo_('gouA'),'glace','feuA',1],[fo_('graA'),'fil','groA',FILN],[fo_('ramG'),'roche','roiG',FILN],[fo_('calH'),'feu','arcH',1],[fo_('volH'),'plante','ektH',1],[fo_('farH'),'griffe','frxH',1],['p123','obsi','hacH',30],['p217','tourbe','ursH',FILN],[fo_('oniO'),'feu','steO',30],[fo_('ortO'),'nuit','rafO',1],[fo_('ortO'),'lune','jolO',1]]){const S=SP[a];(S.obe=S.obe||[]).push([o,fo_(b),l]);S.fil=S.obe.map(x=>x[1])}
/* les trois oiseaux de Galar : apres l'histoire, comme les autres grands legendaires */
LEGS.marais.push([FORMI.sulG,80,8]);LEGS.volcan.push([FORMI.eleG,80,8]);LEGS.gel.push([FORMI.artG,80,8]);
for(const k of['artG','eleG','sulG'])VOLEURS.add(fo_(k));for(const k of['mimG','glaG','roiG','frxH','berG'])GRIMPEURS.add(fo_(k));
/* meme voix que la forme d'origine */
const criF=AU.cri;AU.cri=function(s,...a){const f=FORMO[String(s).slice(1)];return criF.call(this,f&&f[0]?'p'+f[0]:s,...a)};
/* le Professeur Chen suit la collection et envoie ses remerciements */
const nbF=o=>Object.keys(FORMO).filter(n=>G.own['p'+n]&&(!o||FORMO[n][1]==='Orvane')).length,
CADF=[['f1',()=>nbF()>=1,{hyper:3},'Une forme régionale ! Le même Pokémon, mais il a changé pour vivre ailleurs. Le Professeur Chen t\'envoie'],['f10',()=>nbF()>=10,{hyper:8,eclat:3},'Dix formes régionales ! Le Professeur Chen t\'envoie'],['f30',()=>nbF()>=30,{bonbon:4,eclat:6},'Trente formes régionales ! Le Professeur Chen t\'envoie'],['o11',()=>nbF(1)>=11,{master:1,bonbon:3},'Toutes les formes d\'Orvane ! Le Professeur Chen t\'envoie'],['f66',()=>nbF()>=Object.keys(FORMO).length,{master:2,a:40000},'Toutes les formes régionales ! Le Professeur Chen t\'envoie']];
function bilanF(){const v=G.L.fr||(G.L.fr={});let d=900;for(const[k,ok,w,t]of CADF)if(!v[k]&&ok()){v[k]=1;const g=give(w);setTimeout(()=>toast(`${t} : ${g}.`,5600),d);d+=5800}}
const catF=onCatch;onCatch=function(c,...a){const r=catF(c,...a);if(FORMO[c.sp.slice(1)])bilanF();return r};
const evoF=onEvo;onEvo=function(s,...a){const r=evoF(s,...a);if(FORMO[String(s).slice(1)])bilanF();return r};
/* noms plus longs : les types passent a la ligne au lieu d'etre coupes */
document.head.insertAdjacentHTML('beforeend','<style>.l1{flex-wrap:wrap;row-gap:3px}.l1 b{flex:1 1 auto;white-space:nowrap;overflow:visible}.l1 .ty,.l1>span{flex:0 0 auto}.l1 small{flex:0 0 auto}</style>');

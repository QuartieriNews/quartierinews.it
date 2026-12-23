{
/* Le pagine social già aperte: per aggiungerne una basta una riga. */
const SOCIAL={ostia:['ostiadavicino','ostiadavicino'],prati:['pratidavicino','pratidavicino'],monteverde:['monteverde.davicino','monteverdedavicino'],garbatella:['garbatelladavicino','garbatelladavicino'],centocelle:['centocelledavicino','centocelledavicino'],montesacro:['montesacrodavicino','montesacrodavicino']};
/* Le tappe del giro automatico, una da una parte diversa di Roma */
const GIRO=['trastevere','corviale','ostia','tor-bella-monaca','garbatella','eur','san-basilio','testaccio','infernetto','centocelle','primavalle','ponte-di-nona'];
const VERSO={ostia:3.75,trastevere:.95,prati:2.5,corviale:.95,testaccio:.3,eur:3.0,garbatella:.2,'tor-bella-monaca':.4,'monteverde':1.1,'san-lorenzo':4.6,'centro-storico':.6};
const $=i=>document.getElementById(i),fermo=matchMedia('(prefers-reduced-motion: reduce)').matches,rete=navigator.connection||{};
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim(),slug=s=>norm(s).replace(/ /g,'-');
const L=[],per={};
DATI.p.forEach(([id,n,m,x,y,sub])=>{const p={id,n,m,x:x/1000,y:y/1000,g:1,k:norm(n)};L.push(p);per[id]=p;p.sub=sub.map(([sn,sx,sy])=>{const s={id:slug(sn),n:sn,m,pag:p,x:(sx??x)/1000,y:(sy??y)/1000,g:0,sua:sx!=null,k:norm(sn)};L.push(s);if(!per[s.id])per[s.id]=s;return s})});
DATI.agro.forEach(([n,m,x,y])=>{const s={id:slug(n),n,m,x:x/1000,y:y/1000,g:0,sua:true,k:norm(n)};L.push(s);if(!per[s.id])per[s.id]=s});
per.lido=per['ostia-lido']=per.ostia;

/* ---------- il nome che sorge dietro i tetti ---------- */
const nome=$('nome'),h1=nome.querySelector('h1'),su=$('su'),nEl=$('n'),mis=document.createElement('canvas').getContext('2d');let testo='Roma',fs=100;
function componi(t){testo=t;mis.font='100px "Bebas Neue"';const W=innerWidth,H=$('scena').clientHeight,T=t.toUpperCase(),larg=Math.min(W*.95,1500),alt=H*(W<H?.20:.30);
 const w=x=>mis.measureText(x).width+4,un=Math.min(larg/w(T)*100,alt/.86);let best={fs:un,r:[T]};
 const tagli=[...T.matchAll(/[ -]/g)].map(m=>m.index);for(const i of tagli){const a=T.slice(0,i+(T[i]==='-'?1:0)).trim(),b=T.slice(i+1).trim();if(!a||!b)continue;const f=Math.min(larg/Math.max(w(a),w(b))*100,alt*1.12/1.72);if(f>best.fs*1.12)best={fs:f,r:[a,b]}}
 fs=best.fs;nEl.style.fontSize=fs+'px';nEl.replaceChildren(...best.r.map(r=>{const b=document.createElement('b');b.textContent=r;return b}));posa()}
let oy=.4;function posa(){h1.style.transform=`translateY(${(-(1-oy)*$('scena').clientHeight+fs*.10).toFixed(1)}px)`}
let cambio=0;async function nomina(prima,t){const io=++cambio;nome.classList.add('giu');await new Promise(r=>setTimeout(r,fermo?0:560));if(io!==cambio)return;su.textContent=prima;componi(t)}
function sorgi(){nome.classList.remove('giu')}

/* ---------- la scena ---------- */
const cv=$('c');let R=null;try{R=Roma(cv,'roma/')}catch(e){console.error(e)}
let attivo=null,tour=!fermo&&!rete.saveData,tappa=0,timer=0,visibile=true,ultimo=0,mano=0,fot=0,lenti=0,ntar=0;
const T=[],targhe=$('targhe');L.forEach(l=>{const b=document.createElement('button');b.type='button';b.className='t';b.tabIndex=-1;const s=document.createElement('span');s.textContent=l.n;b.append(s);b.addEventListener('click',()=>vai(l,true));l.el=b});
const PRI=['ostia','trastevere','eur','prati','cesano','trigoria','centocelle','tor-bella-monaca','san-basilio','primavalle','montesacro','infernetto','corviale','ponte-di-nona','cassia','olgiata','settecamini','spinaceto','garbatella','acilia','borghesiana','prima-porta','cinecitta','ponte-galeria','selva-candida','morena','la-storta','talenti','laurentino','pigneto-torpignattara','casalotti','castel-di-leva'];
PRI.forEach((id,i)=>{if(per[id])per[id].pr=i});
function targa(){ /* sceglie i nomi che ci stanno, senza sovrapporli */
 const V=R.V,vicino=V.d<5,pos=[],W=R.W,H=R.H,max=vicino?(W<600?5:9):(W<600?9:24),bs=$('basso').getBoundingClientRect(),sc=$('scena').getBoundingClientRect(),bt=bs.top-sc.top-6,bl=bs.left-sc.left,br=bs.right-sc.left;
 const cand=L.filter(l=>vicino?(l!==attivo&&(l.g||l.sua)&&Math.hypot(l.x-R.cam.x,l.y-R.cam.y)<Math.max(3.2,V.d*3.4)&&Math.hypot(l.x-R.cam.x,l.y-R.cam.y)>.22&&(!attivo||l.n!==attivo.n)):l.g).sort((a,b)=>vicino?Math.hypot(a.x-R.cam.x,a.y-R.cam.y)-Math.hypot(b.x-R.cam.x,b.y-R.cam.y):(a.pr??99)-(b.pr??99)||(b.on|0)-(a.on|0));
 const via=R.volo&&R.volo.t<R.volo.T*.82;let n=0;for(const l of L)l.vuole=false;
 if(!via)for(const l of cand){if(n>=max)break;const q=R.proietta(l.x,l.y,.02*V.zs*(vicino?1.2:.6));if(!q)continue;const w=l.n.length*7.6+18,x=q[0],y=q[1];if(x-w/2<4||x+w/2>W-4||y-46<oy*H+4||y>H-8)continue;if(y>bt&&x+w/2>bl&&x-w/2<br)continue;if(pos.some(p=>Math.abs(p[0]-x)<(p[2]+w)/2+8&&Math.abs(p[1]-y)<34))continue;pos.push([x,y,w]);l.vuole=true;n++}
 for(const l of L)if(l.vuole!==!!l.on){l.on=l.vuole;if(l.on){if(!l.el.isConnected)targhe.append(l.el);l.el.style.zIndex=1;requestAnimationFrame(()=>l.el.classList.toggle('on',!!l.on))}else{l.el.classList.remove('on');l.via=performance.now()}}}
function muoviTarghe(){const V=R.V,v=V.d<5;for(const l of L)if(l.on||l.via){if(!l.on&&performance.now()-l.via>500){l.via=0;l.el.remove();continue}const q=R.proietta(l.x,l.y,.02*V.zs*(v?1.2:.6));if(q)l.el.style.transform=`translate(${q[0].toFixed(1)}px,${q[1].toFixed(1)}px)`}}

const rgb=c=>`rgb(${c.map(v=>v|0)})`,cielo=$('cielo'),stelle=$('stelle');let cieloK='';
function dipingi(){const V=R.V,c=V.col,h=oy*100,dif=Math.atan2(Math.sin(V.sun[2]>-9?R.sole(R.minuti).az-(R.cam.yaw+R.giro.yaw):0),Math.cos(R.sole(R.minuti).az-(R.cam.yaw+R.giro.yaw))),al=V.al;const k=[...c.alto,...c.oriz].map(v=>v>>1).join()+h.toFixed(1)+dif.toFixed(2);if(k===cieloK)return;cieloK=k;
 let g=`linear-gradient(${rgb(c.alto)} 0%,${rgb(c.alto.map((v,i)=>{const r=Math.exp(-Math.pow((al-.5)/6.5,2))*.62;return (v*.55+c.oriz[i]*.45)*(1-r)+[222,124,150][i]*r}))} ${(h*.60).toFixed(1)}%,${rgb(c.oriz)} ${(h+1).toFixed(1)}%)`;
 if(Math.abs(dif)<1.35&&al>-7){const x=50+Math.tan(dif*.72)*62,y=h-Math.max(al,-2)*1.15,p=Math.max(0,1-Math.max(al-4,0)/26);g=`radial-gradient(circle at ${x.toFixed(1)}% ${y.toFixed(1)}%,rgba(255,250,228,${al>-1.5?.95:0}) 0,rgba(255,236,186,${(.75*p+.15).toFixed(2)}) ${W2(2.2)}px,rgba(255,190,110,${(.42*p).toFixed(2)}) ${W2(12)}px,transparent ${W2(52)}px),`+g}
 cielo.style.background=g;stelle.style.opacity=Math.max(0,c.notte*1.4-.5).toFixed(2)}
const W2=p=>(Math.min(R.W,R.H)*p/100).toFixed(0);
function stella(){const w=stelle.width=innerWidth,h=stelle.height=$('scena').clientHeight,x=stelle.getContext('2d');let s=11;const r=()=>(s=s*16807%2147483647)/2147483647;for(let i=0;i<w*h/5200;i++){const b=r();x.globalAlpha=.25+.75*b*b;x.fillStyle='#fff';x.beginPath();x.arc(r()*w,r()*h*.5,.5+b*b*1.1,0,7);x.fill()}}

const LUNA='<path d="M20 14.2A8.5 8.5 0 0 1 9.8 4a8.5 8.5 0 1 0 10.2 10.2z"/>',sv=$('ora').querySelector('svg'),SOLE=sv.innerHTML;let not=null;
function orologio(){if(R){const n=R.sole(R.minuti).al<-1;if(n!==not){not=n;sv.innerHTML=n?LUNA:SOLE}}const m=R?R.sole(R.minuti).ora:0,t=String(m/60|0).padStart(2,'0')+':'+String(m%60|0).padStart(2,'0');$('orol').textContent=t;$('orab').textContent=t;if(document.activeElement!==$('minuti'))$('minuti').value=m}
function giornata(){const a=[];for(let i=0;i<=16;i++){const c=R.luce(R.sole(i/16*1439).al);a.push(rgb(c.alto.map((v,k)=>v*.4+c.oriz[k]*.6))+' '+(i/16*100).toFixed(0)+'%')}$('minuti').style.setProperty('--giorno',`linear-gradient(90deg,${a})`)}

/* la qualità si regola sul tempo vero di disegno: su un portatile vecchio si alleggerisce da sola */
function costo(f){const p=performance.now(),g=R.gl;f();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,UNO);return performance.now()-p}
const UNO=new Uint8Array(4);
function quadro(ts){if(!visibile)return;requestAnimationFrame(quadro);const dt=(ts-ultimo)/1000;ultimo=ts;if(!(dt>0))return;fot++;const f=()=>passo(Math.min(dt,.09));
 if(prova){banco(dt,f);return}
 if(fot>5&&fot%(fot<80?9:45)===0){const c=costo(f);if(c>400){if(++lenti>3){visibile=false;semplice();return}}else lenti=0;if(c>26){if(R.dpr>.76)R.dpr=Math.max(.75,R.dpr*(c>50?.72:.86));else if(c>40&&R.quanti>.26)R.quanti-=.25}return}
 f()}

/* quartierinews.it/#prova mostra quanto costa disegnare su quel dispositivo */
const prova=location.hash==='#prova',tab={};let pd=null;function banco(dt,f){const q=[1,.75,.5,.25][fot%4];R.quanti=q;const c=costo(f),k=(R.cam.d>9?'lontano ':'vicino  ')+q;(tab[k]=tab[k]||[]).push(c);if(fot%6)return;if(!pd){pd=document.createElement('pre');pd.style.cssText='position:absolute;left:8px;top:110px;margin:0;padding:8px;background:#000c;color:#fff;font:12px/1.4 monospace;z-index:9;white-space:pre-wrap;max-width:80%';$('scena').append(pd)}const g=R.gl,x=g.getExtension('WEBGL_debug_renderer_info');pd.textContent=(x?g.getParameter(x.UNMASKED_RENDERER_WEBGL):'')+'\n'+R.W.toFixed(0)+'x'+R.H.toFixed(0)+' dpr '+R.dpr.toFixed(2)+', un quadro ogni '+(dt*1000).toFixed(0)+' ms\n'+Object.keys(tab).sort().map(k=>{const o=[...tab[k]].sort((a,b)=>a-b);return k+': '+o[o.length>>1].toFixed(0)+' ms (max '+o[o.length-1].toFixed(0)+')'}).join('\n')}
function passo(dt){R.passo(dt);if(!fermo&&!R.volo&&!mano)R.cam.yaw+=dt*(R.cam.d<5?.028:.010);if(!mano){inerzia*=Math.pow(.02,dt);R.giro.yaw+=inerzia*dt}R.disegna(dt);oy+=(R.V.oriz-oy)*Math.min(1,dt*9);posa();dipingi();if(ntar++%12===0)targa();muoviTarghe()}

/* ---------- andare in un quartiere ---------- */
const frase=$('frase'),azioni=$('azioni');
function pulsanti(l){azioni.replaceChildren();if(!l)return;const p=l.pag||l,sc=SOCIAL[p.id];const add=(tag,t,f)=>{const e=document.createElement(tag);e.innerHTML=t;f(e);azioni.append(e)};
 add('a','<span>Avvisami<span class="lunga"> quando apre</span></span>',e=>e.href='mailto:info@quartierinews.it?subject='+encodeURIComponent('Avvisami quando apre '+l.n)+'&body='+encodeURIComponent('Ciao Quartieri News, scrivetemi quando apre la pagina di '+l.n+'.'));
 add('button','<span class="lunga">Manda a un vicino</span><span class="corta">Condividi</span>',e=>{e.type='button';e.addEventListener('click',async()=>{const u='https://quartierinews.it/#'+l.id,t='Guarda '+l.n+' dall\u2019alto, edificio per edificio';try{if(navigator.share)await navigator.share({title:'Quartieri News',text:t,url:u});else{await navigator.clipboard.writeText(u);e.textContent='Link copiato'}}catch(x){if(x.name!=='AbortError')e.textContent=u.replace('https://','')}})});
 if(sc)add('a','<span><span class="lunga">Seguici su </span>Instagram</span>',e=>{e.href='https://www.instagram.com/'+sc[0]+'/'});
 add('button','<span><span class="lunga">Tutta </span>Roma</span>',e=>{e.type='button';e.addEventListener('click',()=>lontano())})}
async function vai(l,io){if(io){fineGiro();history.replaceState(null,'','#'+l.id);scrollTo({top:0,behavior:fermo?'auto':'smooth'})}
 attivo=l;const p=l.pag;frase.textContent=l.sua===false&&p?`${l.n}, zona ${p.n}. Municipio ${l.m}.`:`Municipio ${l.m}.${R?' Gli edifici sono quelli veri: c\u2019è anche casa tua?':''}`;if(io)pulsanti(l);else azioni.replaceChildren();
 $('q').value='';if(!R||!R.pronta){nomina('Da vicino,',l.n).then(sorgi);inAttesa=l;return}
 const f=nomina('Da vicino,',l.n);const g=R.prepara(l.x,l.y);const v=R.VIC(),so=R.sole(R.minuti);
 /* al tramonto e all'alba si guarda verso il sole; altrimenti il verso piu' bello del posto */
 const yaw=so.al>-5&&so.al<7?so.az+(l.x>0?-.32:.32):VERSO[l.id]??so.az+Math.PI+(Math.random()-.5)*2.6;
 if(fermo){await Promise.all([g,f]);Object.assign(R.cam,{x:l.x,y:l.y,...v});sorgi();R.libera();return}
 await Promise.race([g,new Promise(r=>setTimeout(r,900))]);if(attivo!==l)return;const w=R.vola({x:l.x,y:l.y,...v,yaw});const t=R.volo.T;await f;setTimeout(()=>{if(attivo===l)sorgi()},Math.max(0,t*1000*.62-560));await w;R.libera()}
function lontano(auto){if(!auto){fineGiro();history.replaceState(null,'',location.pathname+location.search)}attivo=null;azioni.replaceChildren();frase.textContent='Questa è Roma, edificio per edificio. Scrivi il tuo quartiere e ci voliamo dentro.';const f=nomina('Da lontano,','Roma');if(!R||!R.pronta){f.then(sorgi);return Promise.resolve()}const a=R.LONT();if(fermo){Object.assign(R.cam,a);f.then(sorgi);return Promise.resolve()}const w=R.vola(a);f.then(()=>setTimeout(sorgi,1700));return w}
let inAttesa=null;
function fineGiro(){tour=false;clearTimeout(timer)}
const TAPPE=innerWidth<600||rete.type==='cellular'?4:6;
async function prossima(){if(!tour)return;if(document.hidden||!visibile){timer=setTimeout(prossima,1500);return}if(tappa>=TAPPE){await lontano(true);return}const l=per[ordine[tappa++]];await vai(l,false);if(!tour)return;const s=per[ordine[tappa]];if(s&&tappa<TAPPE)R.prepara(s.x,s.y);timer=setTimeout(prossima,5600)}
const ordine=[...GIRO];{const k=Math.floor(Math.random()*GIRO.length);ordine.push(...ordine.splice(0,k))}

/* ---------- ricerca ---------- */
const q=$('q'),lista=$('lista');let tro=[],sel=0;
function trova(s){const k=norm(s);if(!k)return[];const v=l=>{const a=l.k.replace(/ /g,''),b=k.replace(/ /g,'');return a===b?0:l.k.startsWith(k)||a.startsWith(b)?1:l.k.split(' ').some(w=>w.startsWith(k))?2:a.includes(b)?3:9};return L.map(l=>[v(l)*10+(l.g?0:1)+l.k.length*.02,l]).filter(a=>a[0]<90).sort((a,b)=>a[0]-b[0]).slice(0,innerHeight<620?4:6).map(a=>a[1])}
function mostra(){tro=trova(q.value);sel=0;lista.replaceChildren();if(!norm(q.value)){lista.hidden=true;q.setAttribute('aria-expanded','false');return}
 if(!tro.length){const li=document.createElement('li');li.className='no';li.textContent='Non lo troviamo. Scrivici a info@quartierinews.it e lo aggiungiamo.';lista.append(li)}
 tro.forEach((l,i)=>{const li=document.createElement('li');li.id='o'+i;li.setAttribute('role','option');li.setAttribute('aria-selected',i===sel);const b=document.createElement('b'),s=document.createElement('span');b.textContent=l.n;s.textContent=(l.pag?l.pag.n+', ':'')+'Municipio '+l.m;li.append(b,s);li.addEventListener('pointerdown',e=>{e.preventDefault();scegli(l)});lista.append(li)});lista.hidden=false;q.setAttribute('aria-expanded','true');q.setAttribute('aria-activedescendant',tro.length?'o'+sel:'')}
function scegli(l){lista.hidden=true;q.setAttribute('aria-expanded','false');q.blur();vai(l,true)}
q.addEventListener('input',()=>{fineGiro();mostra()});q.addEventListener('focus',()=>{fineGiro();mostra()});q.addEventListener('blur',()=>{lista.hidden=true;q.setAttribute('aria-expanded','false')});
q.addEventListener('keydown',e=>{if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();if(!tro.length)return;sel=(sel+(e.key==='ArrowDown'?1:-1)+tro.length)%tro.length;[...lista.children].forEach((c,i)=>c.setAttribute('aria-selected',i===sel));q.setAttribute('aria-activedescendant','o'+sel)}else if(e.key==='Escape'){lista.hidden=true}});
$('cerca').addEventListener('submit',e=>{e.preventDefault();fineGiro();if(tro.length&&norm(q.value))scegli(tro[sel]);else if(!norm(q.value)){const g=L.filter(l=>l.g&&l!==attivo);scegli(g[Math.floor(Math.random()*g.length)])}});
/* suggerimenti che cambiano nel campo */
const esempi=['Tufello','Infernetto','Torpignattara','Corviale','Vigna Clara','Quarticciolo','San Basilio','Trullo','Monteverde Vecchio','Finocchio','Balduina','Spinaceto','Casal Palocco','Serpentara'];let ie=0;if(!fermo)setInterval(()=>{if(document.activeElement!==q&&visibile)q.placeholder='Per esempio '+esempi[ie++%esempi.length]},2600);

/* ---------- gesti: trascini e la città gira, tocchi e ci vai ---------- */
let g0=null,inerzia=0;
cv.addEventListener('pointerdown',e=>{if(!R||!R.pronta)return;g0={x:e.clientX,y:e.clientY,t:e.timeStamp,lx:e.clientX,m:0};mano=1;inerzia=0;cv.classList.add('preso');if(e.pointerType==='mouse')cv.setPointerCapture(e.pointerId)});
cv.addEventListener('pointermove',e=>{if(!g0)return;const dx=e.clientX-g0.lx,dt=Math.max(1,e.timeStamp-g0.t)/1000;g0.m=Math.max(g0.m,Math.hypot(e.clientX-g0.x,e.clientY-g0.y));if(g0.m>6){fineGiro();const k=2.6/R.W;R.giro.yaw+=dx*k;inerzia=inerzia*.6+dx*k/dt*.4;if(e.pointerType==='mouse')R.giro.p=Math.max(-10,Math.min(26,(g0.p??(g0.p=R.giro.p))+(e.clientY-g0.y)*.09))}g0.lx=e.clientX;g0.t=e.timeStamp});
const lascia=e=>{if(!g0)return;const b=g0;g0=null;mano=0;cv.classList.remove('preso');if(e.type==='pointerup'&&b.m<6&&R.pronta){const r=cv.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,vic=R.V.d<5;let m=null,md=90;for(const l of L){if(l===attivo||!(l.g||vic&&l.sua))continue;const p=R.proietta(l.x,l.y,0);if(!p||p[1]<oy*R.H)continue;const d=Math.hypot(p[0]-x,p[1]-y);if(d<md){md=d;m=l}}if(m)vai(m,true)}};
cv.addEventListener('pointerup',lascia);cv.addEventListener('pointercancel',lascia);

/* ---------- la luce ---------- */
$('ora').addEventListener('click',()=>{const l=$('luce');l.hidden=!l.hidden;$('ora').setAttribute('aria-expanded',!l.hidden);if(!l.hidden){fineGiro();orologio();$('minuti').focus({preventScroll:true})}});
$('minuti').addEventListener('input',e=>{if(R){R.minuti=+e.target.value;orologio()}});$('adesso').addEventListener('click',()=>{if(R){R.minuti=null;$('minuti').blur();orologio()}});
document.addEventListener('pointerdown',e=>{if(!$('luce').hidden&&!$('luce').contains(e.target)&&!$('ora').contains(e.target)){$('luce').hidden=true;$('ora').setAttribute('aria-expanded','false')}});

/* ---------- elenco e piede ---------- */
const ROM=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV'];
ROM.forEach(m=>{const d=document.createElement('div');d.className='mun';const h=document.createElement('h3');h.textContent='Municipio '+m;const c=document.createElement('div');const b=(l,g)=>{const e=document.createElement('button');e.type='button';if(g)e.className='g';e.textContent=l.n;e.addEventListener('click',()=>vai(l,true));c.append(e)};L.filter(l=>l.g&&l.m===m).forEach(p=>{b(p,1);p.sub.forEach(s=>b(s,0))});L.filter(l=>!l.g&&!l.pag&&l.m===m).forEach(l=>b(l,0));d.append(h,c);$('elenco').append(d)});
Object.entries(SOCIAL).forEach(([id,[ig,fb]])=>{const s=document.createElement('span');s.innerHTML=`${per[id].n} <a href="https://www.instagram.com/${ig}/" aria-label="${per[id].n} su Instagram">Instagram</a> <a href="https://www.facebook.com/${fb}" aria-label="${per[id].n} su Facebook">Facebook</a>`;$('soc').append(s)});

/* ---------- avvio ---------- */
const chiesto=()=>per[slug(decodeURIComponent(location.hash.slice(1)||new URLSearchParams(location.search).get('q')||''))];
addEventListener('hashchange',()=>{const l=chiesto();if(l&&l!==attivo)vai(l,true)});
function semplice(){R=null;fineGiro();targhe.replaceChildren();frase.textContent='Scrivi il tuo quartiere: avrà la sua pagina.';stelle.style.opacity=0;cielo.style.background='none';$('scena').style.background='#4d9be6 url(roma/sfondo.jpg) center 40%/cover';cv.hidden=true;$('ora').hidden=true;$('attesa').hidden=true;oy=.36;if(attivo){const l=attivo;vai(l,false)}else{componi('Roma');sorgi();const l=chiesto();if(l)vai(l,true)}}
nome.classList.add('giu');
const car=document.fonts?Promise.all([document.fonts.load('100px "Bebas Neue"'),document.fonts.load('italic 40px "Instrument Serif"')]).catch(()=>{}):Promise.resolve();
car.then(()=>{componi('Roma');if(!R){semplice();return}
 const tel=Math.min(innerWidth,innerHeight)<600;R.quanti=tel?(navigator.deviceMemory&&navigator.deviceMemory<4?.5:.75):1;R.dpr=Math.min(devicePixelRatio||1,tel?1.75:1.6);R.misura();stella();Object.assign(R.cam,R.LONT());R.cam.d*=1.28;
 new ResizeObserver(()=>{R.misura();stella();componi(testo);if(!attivo&&!R.volo)Object.assign(R.cam,{...R.LONT(),yaw:R.cam.yaw})}).observe($('scena'));
 new IntersectionObserver(e=>{const v=e[0].isIntersecting;if(v&&!visibile){visibile=true;ultimo=performance.now();requestAnimationFrame(quadro)}visibile=v},{threshold:.02}).observe($('scena'));
 setTimeout(sorgi,250);
 R.carica(p=>{$('attesa').style.transform=`scaleX(${p})`}).then(()=>{$('attesa').style.opacity=0;giornata();orologio();setInterval(orologio,20000);requestAnimationFrame(t=>{ultimo=t;requestAnimationFrame(quadro)});
  const l=inAttesa||chiesto();if(l){fineGiro();setTimeout(()=>vai(l,true),fermo?0:2400)}else if(!fermo){R.vola(R.LONT(),5.5);const s=per[ordine[0]];if(tour){setTimeout(()=>tour&&R.prepara(s.x,s.y),2500);timer=setTimeout(prossima,7200)}}else Object.assign(R.cam,R.LONT())}).catch(e=>{console.error(e);semplice()})});
window.qn={R,vai:id=>vai(per[id],true),lontano,passo,ferma(){visibile=false;fineGiro()},per,sorgi,componi,nomina};
}

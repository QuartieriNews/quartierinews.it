"""La homepage «presto online»: python3 presto.py <altezza computer> <altezza telefono>. Riusa i pezzi di home.py (la versione a sito aperto)."""
import json,sys
exec(open('/home/claude/marchio/home.py').read().split("corpo=f'''")[0])
ACQ=json.load(open('/home/claude/marchio/acque.json'))['acqua']
FERMO='''
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
@media (max-width:700px){
.solo-largo{display:none!important}
.testa{padding-top:14px!important}.testa svg{width:186px;height:31px}
.eroe{padding-top:16px!important;gap:26px!important}
.eroe .titolo{font-size:18.4vw!important}
.eroe .colonna{gap:12px!important}
.eroe .intro{font-size:18px!important;line-height:1.36!important}
.eroe .campi{gap:9px!important}
.eroe .campo{flex:1 0 100%!important}
.eroe .campo label{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.eroe .campo input{min-height:52px!important}
.eroe .invio{width:100%;min-height:54px!important}
.eroe .nota{flex:1 0 100%!important;font-size:15px!important}
.eroe .avviso{min-height:0!important}
}
@media (prefers-reduced-motion:reduce){x-dc *,body *{transition:none!important}}'''
def tit(a,b,s1,s2,c2='inherit',tag='h2',inriga=True,extra=''):
    m='margin-left: .16em' if inriga else 'display: block; margin-top: .02em'
    d='' if inriga else 'display: block; '
    return f'<{tag} style="margin: 0; line-height: .92; {extra}"><span style="{d}{BB}; font-size: {s1}">{a}</span><span style="{IS}; font-size: {s2}; color: {c2}; {m}">{b}</span></{tag}>'
PAD='padding-top: clamp(44px, 4.2vw, 60px); padding-bottom: clamp(44px, 4.2vw, 60px)'
CAMPO=f'width: 100%; min-width: 0; min-height: 56px; box-sizing: border-box; border: 0; padding: 0 18px; background: {CR}; color: {INK}; font: 500 18px Inter, sans-serif'
# ---------- la storia della Q: la mappa vera, il puntino che va da Acilia a Roma e a Ostia
BLU='#1F6E9C'
COLO='M'+'L'.join(p for p in F['col'][1:].split('L') if float(p.split()[1])>112)
storia_q=f'''<section id="storia" style="background: {INK}; color: {CR}; overflow: clip"><div style="{W}; display: flex; flex-wrap: wrap; align-items: stretch; gap: 0 clamp(24px, 4vw, 64px)">
<div style="flex: 1.05 1 340px; min-width: 0; position: relative; overflow-x: visible; overflow-y: clip"><svg viewBox="-206 -142 330 392" width="100%" height="100%" role="img" aria-label="La mappa di Roma: il Raccordo e la strada per il mare disegnano una Q. Acilia sta accanto alla coda, fuori dal cerchio." style="display: block; overflow: visible; min-height: 400px">
<path d="{ACQ}" fill="{BLU}"></path>
<path d="{COLO}" fill="none" stroke="{CR}" stroke-width="3" stroke-dasharray="7 6"></path>
{q(CR)}
<g fill="{CR}"><text x="0" y="-32" text-anchor="middle" stroke="{INK}" stroke-width="9" stroke-linejoin="round" style="{BB}; font-size: 50px; paint-order: stroke">Roma</text><text x="-119" y="134" text-anchor="end" stroke="{INK}" stroke-width="7" stroke-linejoin="round" style="{BB}; font-size: 25px; paint-order: stroke">Acilia</text><text x="-176" y="201" text-anchor="middle" style="{BB}; font-size: 25px">Ostia</text><text x="-196" y="240" style="{IS}; font-size: 30px">il mare</text></g>
<circle cx="-166.4" cy="168.2" r="5" fill="{CR}"></circle><circle cx="-98.2" cy="114.5" r="5" fill="{CR}" stroke="{INK}" stroke-width="5"></circle>
<g style="transform: translate({{{{gx}}}}px, {{{{gy}}}}px); transition: transform 1.3s cubic-bezier(.6, .05, .3, 1)"><circle r="17" fill="{INK}"></circle><circle r="11.5" fill="{ORO}"></circle></g>
</svg></div>
<div style="flex: 1 1 400px; min-width: 0; {PAD}; display: flex; flex-direction: column; gap: 17px">
{tit('Questa Q','è una strada','clamp(72px, 8.6vw, 122px)','clamp(58px, 7vw, 100px)',ORO,inriga=False)}
<p style="margin: 0; font-size: 20px; line-height: 1.55; max-width: 580px">Chi ha immaginato Quartieri News viene da Acilia. E chi viene da Acilia la strada la conosce: di qua si va a Roma, di là si va a Ostia. La stanghetta della Q è quella strada. Il cerchio è il Raccordo, che si attraversa all’andata e al ritorno.</p>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 18px 30px; padding: 6px 0">
<div role="group" aria-label="Dove si va" style="position: relative; flex: 0 0 250px; display: flex; flex-direction: column; gap: 10px; padding: 12px 0 20px"><span aria-hidden="true" style="position: absolute; left: 118px; top: 0; bottom: 0; width: 12px; background: #a4a8ac"></span>
<button type="button" onClick="{{{{aRoma}}}}" aria-pressed="{{{{suRoma}}}}" style="position: relative; align-self: flex-end; width: 216px; height: 54px; padding: 0; border: 0; background: transparent; color: #fff; cursor: pointer; font: 700 21px Inter, sans-serif; letter-spacing: .04em"><svg aria-hidden="true" width="216" height="54" viewBox="0 0 216 54" style="position: absolute; left: 0; top: 0"><path d="M8 2H188L213 27L188 52H8Q2 52 2 46V8Q2 2 8 2Z" fill="{{{{cRoma}}}}" stroke="#fff" stroke-width="3"></path></svg><span style="position: relative; display: block; padding-right: 20px">ROMA</span></button>
<button type="button" onClick="{{{{aCasa}}}}" aria-pressed="{{{{suCasa}}}}" style="position: relative; align-self: center; width: 196px; height: 54px; border: 4px solid {INK}; box-shadow: 0 0 0 3px {{{{cCasa}}}}; border-radius: 6px; background: {{{{cCasa}}}}; color: {INK}; cursor: pointer; font: 700 21px Inter, sans-serif; letter-spacing: .04em; margin: 3px 0">ACILIA</button>
<button type="button" onClick="{{{{aOstia}}}}" aria-pressed="{{{{suOstia}}}}" style="position: relative; align-self: flex-start; width: 216px; height: 54px; padding: 0; border: 0; background: transparent; color: #fff; cursor: pointer; font: 700 21px Inter, sans-serif; letter-spacing: .04em"><svg aria-hidden="true" width="216" height="54" viewBox="0 0 216 54" style="position: absolute; left: 0; top: 0"><path d="M208 2H28L3 27L28 52H208Q214 52 214 46V8Q214 2 208 2Z" fill="{{{{cOstia}}}}" stroke="#fff" stroke-width="3"></path></svg><span style="position: relative; display: block; padding-left: 20px">OSTIA</span></button></div>
<p role="status" style="flex: 1 1 210px; margin: 0; min-height: 112px; display: flex; align-items: center; font-size: 19px; line-height: 1.5"><span>{{{{tappa}}}}</span></p></div>
<p style="margin: 0; font-size: 20px; line-height: 1.55; max-width: 580px">In mezzo, dal finestrino, sfilano quartieri interi che sul giornale finiscono quasi solo quando succede qualcosa di brutto.</p>
<p style="margin: 0; font-size: 20px; line-height: 1.55; max-width: 580px">Quartieri News nasce lì in mezzo, una sera, in un comitato di quartiere. Un tavolo, qualche sedia, il parco da pulire, la festa da organizzare, il lampione che non si accende. Chi usciva da quella stanza sapeva cose che due strade più in là non sapeva nessuno.</p>
<p style="margin: 0; {IS}; font-size: clamp(31px, 2.9vw, 41px); line-height: 1.12; color: {ORO}; max-width: 600px">Da lì il desiderio: che ogni quartiere di Roma avesse qualcuno che lo racconta. Tutti, non solo il nostro.</p>
</div></div></section>'''
# ---------- gli avvisi: il disordine e l'ordine
AVV=[('Che','si fa?',[('Parrocchia','Domenica tombola alle 17. Salone grande, stufa accesa.','#fff',(-10,30,-6)),('Centro anziani','Giovedì si balla. Cercansi cavalieri.',ORO,(20,-28,5))]),
('Che','si decide?',[('Municipio','Commissione Lavori pubblici. Punto 4: riapertura della via.','#dfe8ec',(-22,-30,5)),('Comitato di quartiere','Martedì si parla dell’autobus. Venite, che in tre non ci ascoltano.','#fff',(5,30,-5))]),
('Che','è successo?',[('Gruppo dei residenti','Ma qualcuno sa perché manca l’acqua?',ORO,(16,18,-8)),('Scala B, vicino all’ascensore','Si è perso Ugo, gatto rosso. Risponde, quando vuole.','#fff',(-16,6,7))]),
('Chi','ci pensa?',[('Doposcuola','Cerchiamo due volontari per matematica. Pazienza inclusa.','#dfe8ec',(-6,-34,-4)),('Amici del parco','Sabato si pulisce. I guanti li portiamo noi.','#fff',(-24,10,6))])]
k=0; col=''; MESSO=[]
for a,b,ns in AVV:
    car=''
    for chi,che,bg,mv in ns:
        car+=f'<li style="background: {bg}; padding: 16px 16px 20px; box-sizing: border-box; min-height: 148px; display: flex; flex-direction: column; gap: 8px; box-shadow: 0 1px 0 rgba(29,37,48,.25), 0 8px 18px rgba(29,37,48,.16); transform: {{{{v{k}}}}}; transition: transform .8s cubic-bezier(.3, 1.25, .5, 1)"><span style="font-size: 15px; line-height: 1.3; font-weight: 600; color: #4a515c">{chi}</span><span style="font-size: 18px; line-height: 1.35; font-weight: 500">{che}</span></li>'; MESSO.append(mv); k+=1
    col+=f'<div style="display: flex; flex-direction: column; gap: 14px; min-width: 0"><h3 style="margin: 0; line-height: 1; white-space: nowrap; opacity: {{{{ordH}}}}; transition: opacity .5s"><span style="{BB}; font-size: clamp(30px, 3.2vw, 44px)">{a}</span><span style="{IS}; font-size: clamp(27px, 2.8vw, 38px); margin-left: .16em">{b}</span></h3><ul style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 14px">{car}</ul></div>'
avvisi=f'''<section id="perche"><div style="{W}; {PAD}"><div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 18px 56px; margin-bottom: clamp(20px, 3vw, 36px)">
{tit('Le notizie ci sono già.','Stanno in quindici posti diversi.','clamp(54px, 7vw, 100px)','clamp(35px, 3.8vw, 55px)',inriga=False,extra='flex: 1 1 560px; min-width: 0')}
<div style="flex: 0 1 420px; display: flex; flex-direction: column; align-items: flex-start; gap: 18px"><p style="margin: 0; font-size: 19px; line-height: 1.5">La bacheca del Municipio, la pagina del comitato, il foglietto della parrocchia, la circolare della scuola. Ognuno rimette insieme il suo quartiere da solo, come può. O lascia perdere.</p><button type="button" onClick="{{{{sistema}}}}" aria-pressed="{{{{ordine}}}}" style="{BTN}; background: {INK}; color: {CR}">{{{{ordB}}}}</button></div></div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 26px clamp(12px, 2vw, 26px)">{col}</div>
<p role="status" style="margin: 40px 0 0; font-size: 17px; line-height: 1.5">{{{{ordT}}}}</p></div></section>'''
# ---------- le domande
D3=[('Che','si fa?','Mercati, concerti, feste di via, partite. Con il giorno, l’ora e il portone giusto.'),('Che','è successo?','Le notizie sotto casa. Accanto a ognuna, chi l’ha detto.'),('Chi','era?','Il nome sulla targa della tua via. Ci passi sotto ogni giorno e non vi siete mai presentati.')]
righe=''.join(f'<div style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 32px; padding: clamp(12px, 1.3vw, 18px) 0 clamp(14px, 1.5vw, 20px); border-top: 2px solid {INK}"><h3 style="margin: 0; flex: 1 1 420px; line-height: .95"><span style="{BB}; font-size: clamp(60px, 5.3vw, 74px)">{a}</span><span style="{IS}; font-size: clamp(50px, 4.5vw, 63px); margin-left: .16em">{b}</span></h3><p style="margin: 0; flex: 1 1 300px; font-size: 19px; line-height: 1.5; max-width: 440px">{c}</p></div>' for a,b,c in D3)
def pannello(bg,a,b,num,sotto,testo,fonte,azione=''):
    return f'''<article style="position: relative; background: {bg}; color: {CR}">{PUNT()}<div style="position: relative; height: 100%; box-sizing: border-box; padding: clamp(24px, 3vw, 44px); display: flex; flex-direction: column; gap: 18px">
<h3 style="margin: 0; line-height: .95"><span style="{BB}; font-size: clamp(52px, 5.4vw, 74px)">{a}</span><span style="{IS}; font-size: clamp(44px, 4.6vw, 63px); color: {ORO}; margin-left: .16em">{b}</span></h3>
<p style="margin: 0; {BB}; font-size: clamp(104px, 10.6vw, 150px); line-height: .82; padding-top: .06em">{num}</p>
<p style="margin: 0; font-size: 20px; line-height: 1.5; font-weight: 500">{sotto}</p>
<p style="margin: 0; font-size: 19px; line-height: 1.55">{testo}</p>{azione}
<p style="margin: auto 0 0; padding-top: 8px; font-size: 15px; line-height: 1.45">{fonte}</p></div></article>'''
pan=pannello(COL['II'],'Che','si decide?','350 ore','abbondanti di sedute dei Municipi, registrate in un mese solo: giugno 2026. Per vederle tutte servono due settimane, notti comprese.','È lì che si parla dell’autobus, del parco, del senso unico sotto casa. Te lo racconteremo in tre righe: che cosa hanno deciso, chi ha votato sì, chi ha votato no e perché. L’idea, poi, te la fai tu.','Consigli e commissioni dei Municipi pubblicati online. Conteggio di Quartieri News.')
pan+=pannello(COL['III'],'Chi','ci pensa?','6.247','enti del terzo settore hanno sede a Roma. E poi ci sono i comitati: ne abbiamo contati 211, e quasi due su tre non hanno neanche un sito.','In ogni quartiere c’è qualcuno che ha le chiavi: del centro anziani, del campetto, della sala sotto la parrocchia. Apre, chiude, rimette a posto le sedie. Qui avrà un nome, un orario e un posto per chiedere una mano.','Registro unico nazionale del Terzo settore, 24 ottobre 2026. Comitati: censimento di Quartieri News, ottobre 2026.',f'<div><a href="mailto:info@quartierinews.it?subject=Ho%20le%20chiavi" style="{BTN}; background: {CR}; color: {INK}">Hai le chiavi? Scrivici</a></div>')
domande=f'''<section id="pagina"><div style="{W}; padding-top: clamp(8px, 1vw, 16px); padding-bottom: clamp(44px, 5vw, 72px)">
<h2 style="margin: 0 0 24px; font-size: 21px; line-height: 1.45; font-weight: 500; max-width: 600px">Quando apre, ogni pagina risponderà alle domande che si fanno al bar, in ascensore e dal ferramenta.</h2>{righe}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)); gap: 2px; margin-top: clamp(14px, 2vw, 28px)">{pan}</div></div></section>'''
# ---------- la visione: le scale del palazzo
SC=[('Piano terra','Ci','abiti','Dormi qui, parcheggi qui. La spesa, a volte, altrove.',186),('Primo piano','Lo','conosci','Sai chi era quello della tua via, perché la strada è chiusa, chi apre il campetto.',256),('Secondo piano','Ci','tieni','Se il parco è sporco ti dà fastidio come se fosse casa tua. Infatti lo è.',326),('Terzo piano','Dai','una mano','Un sabato con i guanti, due ore di compiti, una sera in Municipio ad ascoltare.',396)]
scale=''.join(f'<li style="background: {INK}; color: {CR}; box-sizing: border-box; padding: 22px clamp(16px, 1.8vw, 26px) 24px; min-height: clamp(0px, calc((100vw - 940px) * 99), {h}px); display: flex; flex-direction: column; gap: 8px"><span style="font-size: 16px; font-weight: 600; color: {ORO}">{p}</span><h3 style="margin: 0; line-height: .95; white-space: nowrap"><span style="{BB}; font-size: clamp(40px, 3.8vw, 55px)">{a}</span><span style="{IS}; font-size: clamp(35px, 3.3vw, 48px); margin-left: .16em">{b}</span></h3><p style="margin: 0; font-size: 18px; line-height: 1.5">{t}</p></li>' for p,a,b,t,h in SC)
visione=f'''<section id="idea" style="background: {ORO}"><div style="{W}; padding-top: clamp(44px, 5vw, 72px)">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 16px 56px">{tit('A che','serve?','clamp(84px, 11vw, 156px)','clamp(72px, 9.4vw, 134px)')}<p style="flex: 0 1 500px; margin: 0; font-size: 21px; line-height: 1.5; font-weight: 500">È difficile voler bene a un posto che non conosci. Noi partiamo da lì: ti raccontiamo il tuo quartiere, e il resto delle scale lo fai con i vicini. L’ascensore non c’è.</p></div>
<ol style="list-style: none; margin: clamp(24px, 1vw, 24px) 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, max(200px, min(340px, calc((940px - 100vw) * 99)))), 1fr)); gap: 2px; align-items: end">{scale}</ol></div></section>
<section style="background: {INK}; color: {CR}"><div style="{W}; padding-top: clamp(28px, 3vw, 44px); padding-bottom: clamp(36px, 4vw, 60px); display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 20px 48px"><p style="flex: 1 1 460px; margin: 0; {IS}; font-size: clamp(38px, 4.4vw, 62px); line-height: 1.05">Una comunità è un posto dove qualcuno ti saluta.</p><a href="#cima" style="{BTN}; background: {ORO}; color: {INK}">Avvisami quando apre</a></div></section>'''
def storia2(n,m,dopo,t):
    c=n.replace('Quartiere ',''); return storia(n,m,dopo,t).replace('clamp(270px, 24vw, 340px)','clamp(270px, 21vw, 300px)').replace('</article>',f'<a href="https://www.instagram.com/{SOC[c][0]}/" style="position: relative; align-self: flex-start; color: {CR}; font-size: 16px; font-weight: 600; padding: 10px 0">{c} da vicino su Instagram</a></article>')
storie=f'''<section id="storie" style="background: {CR}"><div style="{W}; {PAD}">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 14px 48px; margin-bottom: 30px"><h2 style="margin: 0; {BB}; font-size: clamp(60px, 7vw, 98px); line-height: .9">Ogni posto ha un perché</h2><p style="margin: 0; font-size: 19px; line-height: 1.5; max-width: 370px">Il sito apre presto, le storie sono già in giro: una al giorno, sulle pagine dei primi sei quartieri.</p></div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 320px), 1fr)); gap: 2px">{''.join(storia2(*s) for s in ST)}</div></div></section>'''
hero=f'''<div style="position: relative; background: {{{{bg}}}}; color: {{{{fg}}}}; transition: background-color .4s"><sc-if value="{{{{scelto}}}}" hint-placeholder-val="{{{{false}}}}">{PUNT()}</sc-if>
<header style="position: relative">
<div class="testa" style="position: relative; {W}; padding-top: 22px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px 32px">
<a href="#cima" aria-label="Quartieri News, torna in cima" style="color: {{{{fg}}}}; display: block"><svg width="262" height="44" viewBox="{F["riga"]["box"][0]:.0f} {F["riga"]["box"][1]:.0f} {F["riga"]["box"][2]-F["riga"]["box"][0]:.0f} {F["riga"]["box"][3]-F["riga"]["box"][1]+1:.0f}" aria-hidden="true" style="display: block"><g fill="{{{{fg}}}}"><path d="{F["riga"]["q"]}"></path><path d="{F["riga"]["u"]}"></path><path d="{F["riga"]["n"]}"></path></g></svg></a>
<nav aria-label="Principale" class="solo-largo" style="display: flex; flex-wrap: wrap; gap: 0 clamp(14px, 2vw, 28px); font-size: clamp(15px, 1.3vw, 17px); font-weight: 500">{''.join(f'<a href="#{i}" style="color: {{{{fg}}}}; text-decoration: none; padding: 10px 0">{t}</a>' for i,t in [('storia','La storia'),('pagina','Cosa ci trovi'),('idea','A che serve'),('citofono','Citofonaci')])}</nav>
</div></header>
<section id="cima" style="position: relative"><div class="eroe" style="position: relative; {W}; padding-top: clamp(20px, 2.4vw, 32px); padding-bottom: clamp(36px, 2.6vw, 38px); display: flex; flex-wrap: wrap; align-items: center; gap: 24px 48px">
<div class="colonna" style="flex: 1 1 460px; min-width: 0; display: flex; flex-direction: column; gap: 20px">
<sc-if value="{{{{roma}}}}" hint-placeholder-val="{{{{true}}}}"><h1 class="titolo" style="margin: 0; {BB}; font-size: clamp(84px, 11.2vw, 158px); line-height: .86">Di che<br>quartiere <br class="solo-largo">sei?</h1></sc-if>
<sc-if value="{{{{scelto}}}}" hint-placeholder-val="{{{{false}}}}"><h1 style="margin: 0; line-height: .88"><span style="display: block; {BB}; font-size: {{{{fs}}}}; overflow-wrap: anywhere">{{{{nome}}}}</span><span style="display: block; {IS}; font-size: clamp(60px, 7.4vw, 104px); color: {ORO}; line-height: 1">da vicino</span></h1></sc-if>
<sc-if value="{{{{aperto}}}}" hint-placeholder-val="{{{{true}}}}"><p class="intro" style="margin: 0; font-size: 21px; line-height: 1.45; max-width: 540px"><strong style="font-weight: 700">Quartieri News apre presto.</strong> <span>{{{{dove}}}}</span><span class="solo-largo"> Lascia l’email e ti scriviamo il giorno che apre.</span></p>
<form class="campi" onSubmit="{{{{invia}}}}" action="/api/avvisami" method="post" novalidate style="display: flex; flex-wrap: wrap; gap: 12px; max-width: 560px">
<div class="campo" style="flex: 1 1 230px; min-width: 0; display: flex; flex-direction: column; gap: 7px"><label for="email" style="font-size: 16px; font-weight: 600">La tua email</label><input id="email" name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="send" value="{{{{email}}}}" onChange="{{{{scriviE}}}}" placeholder="La tua email" style="{CAMPO}"></div>
<div class="campo" style="flex: 1 1 200px; min-width: 0; display: flex; flex-direction: column; gap: 7px"><label for="quartiere" style="font-size: 16px; font-weight: 600">Il tuo quartiere</label><input id="quartiere" name="quartiere" list="elenco-quartieri" enterkeyhint="send" value="{{{{testo}}}}" onChange="{{{{scrivi}}}}" autocomplete="off" placeholder="Il tuo quartiere" style="{CAMPO}"><datalist id="elenco-quartieri">{opz}</datalist></div>
<div style="flex: 1 0 100%; display: flex; flex-wrap: wrap; align-items: center; gap: 10px 20px"><button type="submit" class="invio" style="{BTN}; background: {{{{fg}}}}; color: {{{{bg}}}}">{{{{bottone}}}}</button><span class="nota" style="flex: 1 1 190px; font-size: 16px; line-height: 1.4">Una sola email, il giorno dell’apertura. <a href="#privacy" style="color: {{{{fg}}}}">Privacy</a></span></div></form></sc-if>
<sc-if value="{{{{fatto}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display: flex; flex-direction: column; gap: 14px; max-width: 560px"><p style="margin: 0; {IS}; font-size: clamp(44px, 4.6vw, 64px); line-height: 1">Fatto. Ti citofoniamo noi.</p><p style="margin: 0; font-size: 20px; line-height: 1.5; overflow-wrap: anywhere">{{{{conferma}}}}</p><div style="display: flex; flex-wrap: wrap; gap: 10px"><button type="button" onClick="{{{{manda}}}}" style="{BTN}; background: {{{{fg}}}}; color: {{{{bg}}}}">{{{{mandaT}}}}</button><button type="button" onClick="{{{{rifai}}}}" style="{BTN}; background: transparent; color: {{{{fg}}}}; box-shadow: inset 0 0 0 2px {{{{fg}}}}">Ho sbagliato email</button></div></div></sc-if>
<p class="avviso" role="status" style="margin: 0; min-height: 24px; font-size: 16px; line-height: 1.5; font-weight: 600">{{{{avviso}}}}</p>
<sc-if value="{{{{indietro}}}}" hint-placeholder-val="{{{{false}}}}"><div><button type="button" onClick="{{{{torna}}}}" style="{BTN}; background: transparent; color: {CR}; box-shadow: inset 0 0 0 2px {CR}">Tutta Roma</button></div></sc-if>
</div>
<div style="flex: 1.1 1 340px; min-width: 0">{mappa.replace("min(100%, 660px)","min(100%, 612px)")}<p style="margin: 6px 0 0; text-align: center; font-size: 16px; line-height: 1.4">Ottantanove puntini: tocca il tuo.</p></div>
</div></section></div>'''
fine=open('/home/claude/marchio/home.py').read().split("corpo=f'''")[1].split("</div>'''")[0]
fine='<section id="tutti"'+fine.split('<section id="tutti"')[1]
fine=eval("f'''"+fine+"'''")
fine=fine.replace('clamp(40px, 6vw, 84px)','clamp(40px, 4.2vw, 60px)').replace('clamp(60px, 9.4vw, 128px)','clamp(60px, 7.6vw, 106px)').replace('clamp(48px, 7.6vw, 104px)','clamp(48px, 6.2vw, 86px)').replace('clamp(25px, 3vw, 38px)','clamp(24px, 2.7vw, 35px)')
fine=fine.replace('Intanto ci trovi qui, tutti i giorni','Intanto ci trovi qui').replace('padding-top: clamp(44px, 5vw, 72px); padding-bottom: 36px','padding-top: clamp(40px, 3vw, 44px); padding-bottom: 30px')
fine=fine.replace('Mappa: Raccordo, Colombo e nomi dei luoghi © OpenStreetMap.','Mappe: strade, costa e nomi dei luoghi © OpenStreetMap; fiumi, Geoportale di Roma Capitale.')
corpo=f'<div style="background: {CR}; color: {INK}; font-family: Inter, sans-serif; overflow-x: clip">\n{hero}\n{storia_q}\n{avvisi}\n{domande}\n{visione}\n{storie}\n{fine}\n</div>'
DATI=json.dumps([[n,m,x,y,f,SU[n]] for n,m,x,y,f,_ in P],ensure_ascii=False,separators=(',',':'))
ZN={p[0]:k for k,p in enumerate(P)}
ZONE=json.dumps([[z,ZN[n]] for _,n,_,_,_,sub in F['p'] for z in sub],ensure_ascii=False,separators=(',',':'))
TAPPE=[[-98.2,114.5,'Si parte da qui: sedici chilometri da piazza Venezia, nove da Ostia. Fuori dal Raccordo, come un quartiere su tre.'],[-12.2,-9,'Di qua c’è la Roma dei telegiornali: la cupola, i ministeri, il traffico in diretta.'],[-166.4,168.2,'Di là c’è il mare. Ci si va pure a gennaio, solo per guardarlo.']]
script=f'''state = {{ i: -1, zona: '', testo: '', email: '', avviso: '', invio: false, fatto: false, copiato: false, tappa: 0, ordine: false }};
Q = {DATI};
Z = {ZONE};
C = {json.dumps(COL)};
T = {json.dumps(TAPPE,ensure_ascii=False)};
M = {json.dumps(MESSO)};
pul(s) {{ return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(); }}
vai(i, zona) {{ this.setState({{ i, zona: zona || '', testo: i < 0 ? '' : zona || this.Q[i][0], avviso: '' }}); }}
cerca(t, preciso) {{
const k = this.pul(t); if (!k) return null;
const prove = [(n) => n === k, (n) => (' ' + n + ' ').includes(' ' + k + ' '), (n) => k.length > 2 && (' ' + n).includes(' ' + k)];
for (const ok of preciso ? prove.slice(0, 1) : prove) {{
const i = this.Q.findIndex((q) => ok(this.pul(q[0]))); if (i >= 0) return {{ i }};
const z = this.Z.find((q) => ok(this.pul(q[0]))); if (z) return {{ i: z[1], zona: z[0] }};
}}
return null;
}}
iscrivi() {{
const email = this.state.email.trim(), t = this.state.testo;
const k = this.cerca(t), dove = k ? {{ i: k.i, zona: k.zona || '', testo: k.zona || this.Q[k.i][0] }} : {{}};
if (!email) return this.setState({{ ...dove, avviso: 'Ci manca la tua email.' }});
if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{{2,}}$/.test(email)) return this.setState({{ ...dove, avviso: 'Questa email non torna: ricontrolla la chiocciola.' }});
if (this.state.invio) return;
this.setState({{ ...dove, email, invio: true, avviso: '' }});
this.spedisci({{ email, quartiere: dove.testo || t.trim(), municipio: k ? this.Q[k.i][1] : '' }}).then((ok) => this.setState(ok ? {{ fatto: true, invio: false }} : {{ invio: false, avviso: 'Non ha suonato. Riprova tra un attimo, o scrivici a info@quartierinews.it.' }}));
}}
spedisci() {{ return Promise.resolve(true); }}
slug(t) {{ return this.pul(t).replace(/ /g, '-'); }}
async manda() {{
const s = this.Q[this.state.i], url = 'https://quartierinews.it/' + (s ? this.slug(this.state.zona || s[0]) : '');
try {{ if (navigator.share) await navigator.share({{ title: 'Quartieri News', text: s ? 'Apre la pagina di ' + s[0] + '. Ci avvisano loro.' : 'Apre una pagina per ogni quartiere di Roma. C’è anche il nostro.', url }}); else {{ await navigator.clipboard.writeText(url); this.setState({{ copiato: true }}); }} }} catch (e) {{ }}
}}
renderVals() {{
const {{ i, zona, testo, email, avviso, invio, fatto, copiato, tappa, ordine }} = this.state, s = this.Q[i], on = !!s, bg = on ? this.C[s[1]] : '{ORO}', fg = on ? '{CR}' : '{INK}';
const l = on ? s[0].length : 0, ignoto = !on && testo.trim(), giu = {{}};
this.M.forEach((m, k) => {{ giu['v' + k] = ordine ? 'none' : 'translate(' + m[0] + '%, ' + m[1] + 'px) rotate(' + m[2] + 'deg)'; }});
return {{
...giu, bg, fg, seg: fg, roma: !on, scelto: on, testo, email, avviso, fatto, aperto: !fatto, indietro: on && !fatto,
nome: on ? s[0] : '',
fs: l > 16 ? 'clamp(50px, 6.6vw, 94px)' : l > 11 ? 'clamp(60px, 8vw, 116px)' : l > 8 ? 'clamp(76px, 10.4vw, 150px)' : 'clamp(96px, 13vw, 190px)',
dove: on ? (zona ? zona + ' sta qui dentro, nella pagina di ' + s[0] + '. ' : '') + 'Municipio ' + s[1] + (s[4] ? ', fuori dal Raccordo e dentro il giornale.' : '.') + '' : 'Ottantanove pagine, tutta Roma: una è la tua.',
bottone: invio ? 'Suoniamo…' : 'Avvisami quando apre',
conferma: 'Scriviamo a ' + email + ' il giorno che apre ' + (on ? 'la pagina di ' + s[0] + (zona ? ', con dentro ' + zona : '') : 'il sito') + '.' + (ignoto ? ' «' + testo.trim() + '» ancora non lo troviamo: lo cerchiamo noi.' : ''),
scrivi: (e) => {{ const t = e.target.value, k = this.cerca(t, true); this.setState(k ? {{ testo: t, i: k.i, zona: k.zona || '', avviso: '' }} : {{ testo: t, i: -1, zona: '', avviso: '' }}); }},
scriviE: (e) => this.setState({{ email: e.target.value, avviso: '' }}),
invia: (e) => {{ e.preventDefault(); this.iscrivi(); }},
rifai: () => this.setState({{ fatto: false, copiato: false }}),
manda: () => this.manda(), mandaT: copiato ? 'Link copiato' : 'Mandalo a un vicino',
torna: () => this.vai(-1),
gx: this.T[tappa][0], gy: this.T[tappa][1], tappa: this.T[tappa][2],
suCasa: tappa === 0 ? 'true' : 'false', suRoma: tappa === 1 ? 'true' : 'false', suOstia: tappa === 2 ? 'true' : 'false',
cCasa: tappa === 0 ? '{ORO}' : '#fff', cRoma: tappa === 1 ? '{COL["X"]}' : '#24466b', cOstia: tappa === 2 ? '{COL["X"]}' : '#24466b',
aCasa: () => this.setState({{ tappa: 0 }}), aRoma: () => this.setState({{ tappa: 1 }}), aOstia: () => this.setState({{ tappa: 2 }}),
ordine: ordine ? 'true' : 'false', ordH: ordine ? 1 : 0, ordB: ordine ? 'Rimetti in disordine' : 'Metti in ordine',
ordT: ordine ? 'Ecco: una pagina sola, la tua. Il nostro lavoro è questo.' : 'Gli avvisi sono inventati. Il disordine no.',
sistema: () => this.setState({{ ordine: !ordine }}),
punti: this.Q.map((t, k) => ({{ n: t[0], l: ((t[2] + 190) / 3.6).toFixed(2) + '%', t: ((t[3] + 218) / 4.3).toFixed(2) + '%', d: k === i ? '24px' : '9px', c: k === i || (t[5] && !on) ? '{ORO}' : t[5] ? bg : fg, o: k === i ? '0 0 0 9px ' + bg : 'none', vai: () => this.vai(k) }})),
alfa: this.Q.map((t, k) => ({{ n: t[0], k, vai: () => this.vai(k) }})).sort((a, b) => a.n.localeCompare(b.n, 'it'))
}};
}}'''
hD,hT=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (8000,8000)
tavola('Homepage','Quartieri News, presto online',1440,hD,corpo,script,FERMO)
open('/home/claude/marchio/tela/project/HomepageTelefono.dc.html','w').write(open('/home/claude/marchio/tela/project/Homepage.dc.html').read().replace('<title>Quartieri News, presto online</title>','<title>Quartieri News, presto online, sul telefono</title>').replace(f'"width":1440,"height":{hD}',f'"width":390,"height":{hT}'))

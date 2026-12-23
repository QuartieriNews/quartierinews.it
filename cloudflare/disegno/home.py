from dati import *
import json
SOC={'Prati':['pratidavicino','pratidavicino'],'Ostia':['ostiadavicino','ostiadavicino'],'Monteverde':['monteverde.davicino','monteverdedavicino'],'Garbatella':['garbatelladavicino','garbatelladavicino'],'Centocelle':['centocelledavicino','centocelledavicino'],'Montesacro':['montesacrodavicino','montesacrodavicino']}
W=f'max-width: 1320px; margin: 0 auto; padding-left: clamp(18px, 4vw, 56px); padding-right: clamp(18px, 4vw, 56px); box-sizing: border-box'
def pt(n): return next(p for p in P if p[0]==n)
# --- la mappa: una Q con 89 pulsanti
mappa=f'''<div style="position: relative; width: min(100%, 660px); aspect-ratio: 360 / 430; margin: 0 auto">
<svg viewBox="-190 -218 360 430" width="100%" height="100%" aria-hidden="true" style="position: absolute; left: 0; top: 0; display: block"><path d="{F["q"]}" fill="{{{{seg}}}}"></path></svg>
<sc-for list="{{{{punti}}}}" as="p" hint-placeholder-count="89"><button type="button" onClick="{{{{p.vai}}}}" aria-label="{{{{p.n}}}}" title="{{{{p.n}}}}" style="position: absolute; left: {{{{p.l}}}}; top: {{{{p.t}}}}; width: 24px; height: 24px; margin: -12px 0 0 -12px; padding: 0; border: 0; background: transparent; cursor: pointer; display: grid; place-items: center"><span style="display: block; width: {{{{p.d}}}}; height: {{{{p.d}}}}; border-radius: 50%; background: {{{{p.c}}}}; box-shadow: {{{{p.o}}}}"></span></button></sc-for>
</div>'''
ST=[('Montesacro','III','senza tram?','Al centro del Viadotto dei Presidenti c’è una corsia fatta apposta per il tram. Il tram non è mai passato.'),
('Ostia','X','i cancelli?','A Castelporziano la spiaggia si chiama «i Cancelli». Prima c’era una rete, e i romani la tagliavano con le cesoie.'),
('Garbatella','VIII','in piazza?','La doccia in casa quasi nessuno ce l’aveva. Così la fecero in piazza, in una sala rotonda, come alle terme.'),
('Monteverde','XII','il biscione?','Nelle fontane di Villa Sciarra c’è il serpente dei Visconti. Che ci fa a Roma?'),
('Centocelle','V','sottoterra?','Sotto il prato del parco ci sono ville romane. Nel 1923 quello che spuntava fu buttato giù per fare una pista.'),
('Quartiere Prati','I','così?','Dalle strade di Prati il Cupolone si vede poco. C’è chi giura che l’abbiano fatto apposta.')]
def storia(n,m,dopo,t):
    p=pt(n.replace('Quartiere ',''))
    return f'''<article style="position: relative; background: {COL[m]}; color: {CR}; padding: 22px 24px 24px; display: flex; flex-direction: column; gap: clamp(8px, 1vw, 14px); min-height: clamp(270px, 24vw, 340px); box-sizing: border-box">{PUNT()}
<div style="position: relative; display: flex; align-items: center; justify-content: space-between; gap: 12px"><span style="font-size: 17px; font-weight: 600">{n}</span><svg width="50" height="60" viewBox="-190 -218 360 430" aria-hidden="true">{q(CR)}<circle cx="{p[2]}" cy="{p[3]}" r="32" fill="{COL[m]}"></circle><circle cx="{p[2]}" cy="{p[3]}" r="23" fill="{ORO}"></circle></svg></div>
<h3 style="position: relative; margin: auto 0 0; line-height: .9"><span style="display: block; {BB}; font-size: clamp(68px, 6vw, 84px)">Perché</span><span style="display: block; {IS}; font-size: clamp(52px, 4.3vw, 60px); color: {ORO}">{dopo}</span></h3>
<p style="position: relative; margin: 0; font-size: 17px; line-height: 1.5">{t}</p></article>'''
DOM=[('Che','si fa?','Mercati, concerti, feste di via, partite. Con il giorno, l’ora e il portone giusto.'),
('Che','si decide?','Quello che passa in Municipio, in tre righe. Anche chi era contrario, e perché.'),
('Che','è successo?','Le notizie sotto casa. Accanto a ognuna, chi l’ha detto.'),
('Chi','era?','Il nome sulla targa della tua via. Ci passi sotto ogni giorno e non vi siete mai presentati.')]
dom=''.join(f'<div style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 32px; padding: clamp(14px, 1.6vw, 22px) 0 clamp(16px, 1.7vw, 24px); border-top: 2px solid {INK}"><h3 style="margin: 0; flex: 1 1 420px; line-height: .95"><span style="{BB}; font-size: clamp(64px, 8.4vw, 112px)">{a}</span><span style="{IS}; font-size: clamp(54px, 7.2vw, 96px); margin-left: .16em">{b}</span></h3><p style="margin: 0; flex: 1 1 300px; font-size: 19px; line-height: 1.5; max-width: 440px">{c}</p></div>' for a,b,c in DOM)
RUB=[('Quizzone','del quartiere','Una domanda, tre risposte, la ruota che gira. Chi sbaglia offre il caffè.'),('Vip','del quartiere','Gente cresciuta qui che poi è andata lontano. Si comincia da quando giocava in cortile.'),('Tutti','al campo','Le partite di casa: chi gioca, a che ora, dove. La sciarpa la porti tu.')]
rub=''.join(f'<div style="flex: 1 1 280px; display: flex; flex-direction: column; gap: 10px"><h3 style="margin: 0; line-height: .95"><span style="{BB}; font-size: 50px">{a}</span><span style="{IS}; font-size: 43px; margin-left: .16em">{b}</span></h3><p style="margin: 0; font-size: 17px; line-height: 1.5; max-width: 360px">{c}</p></div>' for a,b,c in RUB)
nomi=['Rossi','Q','Bianchi','De Santis','Proietti']
tast=''.join(f'<div style="display: flex; align-items: center; gap: 12px"><span style="flex: 1; height: 44px; box-sizing: border-box; padding: 0 12px; background: {ORO if n=="Q" else "#f4f1ea"}; color: {INK}; display: flex; align-items: center; font-size: 17px; font-weight: 500">{riga(INK,24) if n=="Q" else n}</span><span style="width: 36px; height: 36px; border-radius: 50%; background: #e8e6e0; box-shadow: inset 0 -3px 0 rgba(0,0,0,.22), 0 0 0 3px #6d7074"></span></div>' for n in nomi)
cit=f'<div aria-hidden="true" style="width: 300px; box-sizing: border-box; padding: 24px 22px 26px; background: #a4a8ac; border-radius: 12px; box-shadow: inset 0 0 0 2px #c9ccce, 0 3px 0 #5d6063, 0 16px 28px rgba(0,0,0,.28); display: flex; flex-direction: column; gap: 14px"><div style="height: 58px; background: repeating-linear-gradient(#6d7074 0 3px, #a4a8ac 3px 10px)"></div>{tast}</div>'
soc=''.join(f'<li style="display: flex; gap: 14px; font-size: 16px; line-height: 1.4"><span style="min-width: 98px; font-weight: 600">{n}</span><a href="https://www.instagram.com/{a}/" style="color: {CR}">Instagram</a><a href="https://www.facebook.com/{b}" style="color: {CR}">Facebook</a></li>' for n,(a,b) in SOC.items())
opz=''.join(f'<option value="{n}"></option>' for n in sorted({p[0] for p in P}|{z for x in F['p'] for z in x[5]}))
BTN=f'min-height: 56px; box-sizing: border-box; border: 0; padding: 0 26px; font: 600 18px Inter, sans-serif; cursor: pointer; display: inline-flex; align-items: center; justify-content: center; text-decoration: none'
corpo=f'''<div style="background: {CR}; color: {INK}; font-family: Inter, sans-serif; overflow-x: clip">
<div style="position: relative; background: {{{{bg}}}}; color: {{{{fg}}}}"><sc-if value="{{{{scelto}}}}" hint-placeholder-val="{{{{false}}}}">{PUNT()}</sc-if>
<header style="position: relative">
<div style="position: relative; {W}; padding-top: 22px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px 32px">
<a href="#cima" aria-label="Quartieri News, torna in cima" style="color: {{{{fg}}}}; display: block"><svg width="262" height="44" viewBox="{F["riga"]["box"][0]:.0f} {F["riga"]["box"][1]:.0f} {F["riga"]["box"][2]-F["riga"]["box"][0]:.0f} {F["riga"]["box"][3]-F["riga"]["box"][1]+1:.0f}" aria-hidden="true" style="display: block"><g fill="{{{{fg}}}}"><path d="{F["riga"]["q"]}"></path><path d="{F["riga"]["u"]}"></path><path d="{F["riga"]["n"]}"></path></g></svg></a>
<nav aria-label="Principale" style="display: flex; flex-wrap: wrap; gap: 0 clamp(16px, 2vw, 28px); font-size: 17px; font-weight: 500"><a href="#pagina" style="color: {{{{fg}}}}; text-decoration: none; padding: 10px 0">Cosa trovi</a><a href="#storie" style="color: {{{{fg}}}}; text-decoration: none; padding: 10px 0">Storie</a><a href="#tutti" style="color: {{{{fg}}}}; text-decoration: none; padding: 10px 0">Quartieri</a><a href="#citofono" style="color: {{{{fg}}}}; text-decoration: none; padding: 10px 0">Citofonaci</a></nav>
</div></header>
<section id="cima" style="position: relative"><div style="position: relative; {W}; padding-top: clamp(20px, 3vw, 36px); padding-bottom: clamp(36px, 5vw, 64px); display: flex; flex-wrap: wrap; align-items: center; gap: 24px 48px">
<div style="flex: 1 1 460px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
<sc-if value="{{{{roma}}}}" hint-placeholder-val="{{{{true}}}}"><h1 style="margin: 0; {BB}; font-size: clamp(84px, 11.6vw, 164px); line-height: .86">Di che<br>quartiere<br>sei?</h1><p style="margin: 0; font-size: 21px; line-height: 1.45; max-width: 480px">Quartieri News è il giornale di ogni quartiere di Roma. Le pagine sono ottantanove: una è la tua.</p></sc-if>
<sc-if value="{{{{scelto}}}}" hint-placeholder-val="{{{{false}}}}"><h1 style="margin: 0; line-height: .88"><span style="display: block; {BB}; font-size: {{{{fs}}}}; overflow-wrap: anywhere">{{{{nome}}}}</span><span style="display: block; {IS}; font-size: clamp(60px, 7.4vw, 104px); color: {ORO}; line-height: 1">da vicino</span></h1><p style="margin: 0; font-size: 21px; line-height: 1.45; max-width: 480px">{{{{dove}}}}</p></sc-if>
<form onSubmit="{{{{invia}}}}" style="display: flex; flex-wrap: wrap; gap: 10px; max-width: 540px"><label for="quartiere" style="flex: 1 0 100%; font-size: 16px; font-weight: 600">{{{{eti}}}}</label><input id="quartiere" list="elenco-quartieri" value="{{{{testo}}}}" onChange="{{{{scrivi}}}}" autocomplete="off" placeholder="Il tuo quartiere" style="flex: 1 1 170px; min-width: 0; min-height: 56px; box-sizing: border-box; border: 0; padding: 0 18px; background: {CR}; color: {INK}; font: 500 18px Inter, sans-serif"><datalist id="elenco-quartieri">{opz}</datalist><button type="submit" style="{BTN}; background: {{{{fg}}}}; color: {{{{bg}}}}">Portami lì</button></form>
<p role="status" style="margin: 0; min-height: 24px; font-size: 16px; line-height: 1.5">{{{{avviso}}}}</p>
<sc-if value="{{{{scelto}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display: flex; flex-wrap: wrap; gap: 10px"><button type="button" onClick="{{{{torna}}}}" style="{BTN}; background: transparent; color: {CR}; box-shadow: inset 0 0 0 2px {CR}">Tutta Roma</button></div></sc-if>
</div>
<div style="flex: 1.15 1 340px; min-width: 0">{mappa}<p style="margin: 6px 0 0; text-align: center; font-size: 16px; line-height: 1.4">Ottantanove puntini: tocca il tuo.</p></div>
</div></section></div>
<section id="pagina"><div style="{W}; padding-top: clamp(40px, 6vw, 84px); padding-bottom: clamp(40px, 5vw, 72px)">
<h2 style="margin: 0 0 30px; font-size: 21px; line-height: 1.45; font-weight: 500; max-width: 560px">Ogni pagina risponde alle domande che si fanno al bar, in ascensore e dal ferramenta.</h2>{dom}</div></section>
<section id="storie" style="background: {INK}; color: {CR}"><div style="{W}; padding-top: clamp(40px, 6vw, 84px); padding-bottom: clamp(40px, 6vw, 84px)">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 14px 48px; margin-bottom: 34px"><h2 style="margin: 0; {BB}; font-size: clamp(60px, 8vw, 108px); line-height: .9">Ogni posto ha un perché</h2><p style="margin: 0; font-size: 19px; line-height: 1.5; max-width: 420px">Storie che non sa neanche chi ci abita da quarant’anni. Se una la sapevi già, scrivici: vogliamo conoscerti.</p></div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 320px), 1fr)); gap: 2px">{''.join(storia(*s) for s in ST)}</div>
<div style="display: flex; flex-wrap: wrap; gap: 36px 48px; margin-top: 60px">{rub}</div>
</div></section>
<section id="tutti" style="background: {ORO}"><div style="{W}; padding-top: clamp(40px, 6vw, 84px); padding-bottom: clamp(40px, 6vw, 84px)">
<h2 style="margin: 0; {BB}; font-size: clamp(60px, 9.4vw, 128px); line-height: .88">Fuori dal Raccordo,</h2><p style="margin: 0 0 18px; {IS}; font-size: clamp(48px, 7.6vw, 104px); line-height: 1">dentro il giornale.</p>
<p style="margin: 0 0 30px; font-size: 19px; line-height: 1.5; max-width: 560px">Un quartiere su tre sta dall’altra parte del Raccordo. Qui ci sono tutti, in ordine alfabetico: nessuno viene prima.</p>
<div style="display: flex; flex-wrap: wrap; gap: 0 18px">
<sc-for list="{{{{alfa}}}}" as="a" hint-placeholder-count="89"><a href="#cima" onClick="{{{{a.vai}}}}" style="{BB}; font-size: clamp(25px, 3vw, 38px); line-height: 1; padding: clamp(4px, .45vw, 6px) 0; color: {INK}; text-decoration: none; white-space: nowrap">{{{{a.n}}}}</a></sc-for>
</div></div></section>
<section id="citofono" style="background: {CR}; color: {INK}"><div style="{W}; padding-top: clamp(40px, 6vw, 84px); padding-bottom: clamp(40px, 6vw, 84px); display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 40px 64px">
<div style="flex: 1 1 420px; min-width: 0; display: flex; flex-direction: column; gap: 20px"><h2 style="margin: 0; {BB}; font-size: clamp(84px, 12vw, 172px); line-height: .86">Citofonaci</h2><p style="margin: 0; font-size: 21px; line-height: 1.5; max-width: 520px">Il cantiere fermo, la festa del palazzo, la targa sbagliata, il gatto del mercato. Se nel tuo quartiere lo sanno tutti e a Roma nessuno, è una notizia.</p><div><a href="mailto:info@quartierinews.it" style="{BTN}; background: {ORO}; color: {INK}">Scrivi a info@quartierinews.it</a></div></div>
<div style="flex: 0 1 300px">{cit}</div>
</div></section>
<footer style="background: {INK}; color: {CR}"><div style="{W}; padding-top: clamp(44px, 5vw, 72px); padding-bottom: 36px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 40px 64px">
<div style="flex: 1 1 380px; min-width: 0; display: flex; flex-direction: column; gap: 20px">{cap(CR,w=300)}<p style="margin: 0; line-height: 1"><span style="{BB}; font-size: 60px">Roma</span><span style="{IS}; font-size: 52px; color: {ORO}; margin-left: .16em">da vicino</span></p><p style="margin: 0; font-size: 17px; line-height: 1.55; max-width: 460px">Da lontano Roma è una cupola e un ingorgo. Da vicino è il bar che ha cambiato gestione, la strada chiusa da ottobre, la targa che leggi da vent’anni senza sapere chi era. Noi stiamo lì.</p></div>
<div style="flex: 0 1 340px"><h2 style="margin: 0 0 14px; font-size: 17px; line-height: 1.4; font-weight: 600">Intanto ci trovi qui, tutti i giorni</h2><ul style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 9px">{soc}</ul></div>
<p style="flex: 1 0 100%; margin: 0; padding-top: 22px; border-top: 1px solid rgba(251,246,236,.3); font-size: 15px; line-height: 1.5">© 2026 Quartieri News, Roma. Mappa: Raccordo, Colombo e nomi dei luoghi © OpenStreetMap.</p>
</div></footer>
</div>'''
DATI=json.dumps([[n,m,x,y,f,SU[n]] for n,m,x,y,f,_ in P],ensure_ascii=False,separators=(',',':'))
ZN={p[0]:k for k,p in enumerate(P)}
ZONE=json.dumps([[z,ZN[n]] for _,n,_,_,_,sub in F['p'] for z in sub],ensure_ascii=False,separators=(',',':'))
script=f'''state = {{ i: -1, zona: '', testo: '', avviso: '' }};
Q = {DATI};
Z = {ZONE};
C = {json.dumps(COL)};
pul(s) {{ return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(); }}
vai(i, zona) {{ this.setState({{ i, zona: zona || '', testo: '', avviso: '' }}); }}
cerca(t) {{
const k = this.pul(t); if (!k) return null;
const prove = [(n) => n === k, (n) => (' ' + n + ' ').includes(' ' + k + ' '), (n) => k.length > 2 && n.startsWith(k)];
for (const ok of prove) {{
const i = this.Q.findIndex((q) => ok(this.pul(q[0]))); if (i >= 0) return {{ i }};
const z = this.Z.find((q) => ok(this.pul(q[0]))); if (z) return {{ i: z[1], zona: z[0] }};
}}
return null;
}}
renderVals() {{
const {{ i, zona, testo, avviso }} = this.state, s = this.Q[i], on = !!s, bg = on ? this.C[s[1]] : '{ORO}', fg = on ? '{CR}' : '{INK}';
const l = on ? s[0].length : 0;
return {{
bg, fg, seg: fg, roma: !on, scelto: on, testo, avviso,
nome: on ? s[0] : '',
fs: l > 16 ? 'clamp(50px, 6.6vw, 94px)' : l > 11 ? 'clamp(60px, 8vw, 116px)' : l > 8 ? 'clamp(76px, 10.4vw, 150px)' : 'clamp(96px, 13vw, 190px)',
dove: on ? (zona ? zona + ' sta qui dentro, nella pagina di ' + s[0] + '. ' : '') + 'Municipio ' + s[1] + '. ' + (s[4] ? 'Fuori dal Raccordo, dentro il giornale.' : 'Dentro il Raccordo, e adesso anche dentro il giornale.') : '',
eti: on ? 'Non è casa tua?' : 'Comincia da casa',
scrivi: (e) => this.setState({{ testo: e.target.value, avviso: '' }}),
invia: (e) => {{ e.preventDefault(); const k = this.cerca(testo); if (k) this.vai(k.i, k.zona); else this.setState({{ avviso: testo.trim() ? 'Questo non lo troviamo. Prova con il quartiere accanto, o citofonaci.' : 'Scrivi un nome e ci andiamo.' }}); }},
torna: () => this.vai(-1),
punti: this.Q.map((t, k) => ({{ n: t[0], l: ((t[2] + 190) / 3.6).toFixed(2) + '%', t: ((t[3] + 218) / 4.3).toFixed(2) + '%', d: k === i ? '24px' : '9px', c: k === i || (t[5] && !on) ? '{ORO}' : t[5] ? bg : fg, o: k === i ? '0 0 0 9px ' + bg : 'none', vai: () => this.vai(k) }})),
alfa: this.Q.map((t, k) => ({{ n: t[0], k, vai: () => this.vai(k) }})).sort((a, b) => a.n.localeCompare(b.n, 'it'))
}};
}}'''
import sys
hD,hT=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (5200,8000)
tavola('Homepage','Homepage',1440,hD,corpo,script)
open('/home/claude/marchio/tela/project/HomepageTelefono.dc.html','w').write(open('/home/claude/marchio/tela/project/Homepage.dc.html').read().replace('<title>Homepage</title>','<title>Homepage sul telefono</title>').replace(f'"width":1440,"height":{hD}',f'"width":390,"height":{hT}'))

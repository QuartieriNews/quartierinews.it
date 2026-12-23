(() => {
class DCLogic { setState(s) { this.state = { ...this.state, ...s }; disegna(); } }
/*LOGICA*/
const LEGAMI = /*LEGAMI*/[];
const c = new Component(), $$ = (q) => [...document.querySelectorAll(q)];
const get = (o, p) => p.trim().split('.').reduce((a, k) => (a == null ? a : a[k]), o);
const nodi = LEGAMI.map((b) => $$('[data-b~="' + b.k + '"]').map((e) => ({ e, i: +e.dataset.i, v: null })));
const se = $$('[data-se]');
let V = c.renderVals();
function ambito(b, i) { return b.l ? { ...V, [b.s]: V[b.l][i] } : V; }
function disegna() {
  V = c.renderVals();
  se.forEach((e) => { e.hidden = !V[e.dataset.se]; });
  LEGAMI.forEach((b, n) => {
    if (b.a[0] === '@') return;
    nodi[n].forEach((x) => {
      const s = ambito(b, x.i), v = b.t.replace(/\{\{([^}]*)\}\}/g, (_, p) => get(s, p) ?? '');
      if (v === x.v) return; x.v = v;
      if (b.a === 'testo') x.e.textContent = v; else if (b.a === 'value') { if (x.e.value !== v) x.e.value = v; } else x.e.setAttribute(b.a, v);
    });
  });
}
LEGAMI.forEach((b, n) => {
  if (b.a[0] !== '@') return;
  const tipo = b.a === '@change' ? 'input' : b.a.slice(1);
  nodi[n].forEach((x) => x.e.addEventListener(tipo, (ev) => { if (x.e.localName === 'a') ev.preventDefault(); get(ambito(b, x.i), b.t)(ev); }));
});
/* da dove arriva chi si iscrive: il link usato, niente altro */
const q = new URLSearchParams(location.search), via = decodeURIComponent(location.pathname).replace(/^\/|\/$/g, '');
const casa = (() => { try { return new URL(document.referrer).hostname; } catch (e) { return ''; } })();
const social = (casa.match(/instagram|facebook|tiktok|google/) || [])[0];
const fonte = [q.get('da') || q.get('utm_source') || social || (casa && casa !== location.hostname ? casa : 'diretto'), via && '/' + via].filter(Boolean).join(' ');
c.spedisci = async (dati) => {
  try {
    const r = await fetch('/api/avvisami', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ ...dati, da: fonte, sito: document.querySelector('[name=sito]').value }) });
    return r.ok;
  } catch (e) { return false; }
};
/* scegliere un quartiere cambia l'indirizzo e riporta in cima, dove c'e' il modulo */
const vai = c.vai.bind(c);
c.vai = (i, zona) => {
  vai(i, zona);
  history.replaceState(null, '', '/' + (i < 0 ? '' : c.slug(zona || c.Q[i][0])) + location.search);
  document.title = i < 0 ? 'Quartieri News · Di che quartiere sei?' : (zona || c.Q[i][0]) + ' da vicino · Quartieri News';
  if (scrollY > 0) scrollTo(0, 0);
};
const nome = via || decodeURIComponent(location.hash.slice(1)), k = nome && c.cerca(nome.replace(/-/g, ' '), true);
if (k) vai(k.i, k.zona); else disegna();
})();

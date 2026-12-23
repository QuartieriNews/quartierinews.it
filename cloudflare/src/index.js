// quartierinews.it: le pagine stanno in /pubblico, qui passano solo le iscrizioni e gli indirizzi dei quartieri (/ostia, /tufello...)
import LUOGHI from './luoghi.json';

const EMAIL = /^[^\s@<>",;:]+@[^\s@<>",;:]+\.[^\s@<>",;:.]{2,}$/;
const corto = (v, n) => String(v ?? '').replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, n);
const slug = (t) => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

async function alFoglio(env, r) {
  const x = await fetch(env.FOGLIO_URL, {
    method: 'POST', signal: AbortSignal.timeout(20000),
    headers: { 'content-type': 'application/json', 'x-qn-sito': env.FOGLIO_CHIAVE, 'user-agent': 'QuartieriNewsSito/1.0' },
    body: JSON.stringify({ email: r.email, quartiere: r.quartiere, municipio: r.municipio, da: r.da })
  });
  if (!x.ok) throw new Error('foglio ' + x.status);
  await x.arrayBuffer();
  await env.DB.prepare('UPDATE iscritti SET foglio = 1 WHERE email = ? AND quartiere = ?').bind(r.email, r.quartiere).run();
}

async function iscrivi(req, env, ctx, url) {
  const modulo = !(req.headers.get('content-type') || '').includes('json');
  const risposta = (ok, stato) => modulo
    ? (ok ? Response.redirect(new URL('/fatto', url), 303) : Response.redirect(new URL('/?errore=1', url), 303))
    : Response.json({ ok }, { status: stato, headers: { 'cache-control': 'no-store' } });
  const da = req.headers.get('origin');
  if (da && da !== 'null' && new URL(da).host !== url.host) return risposta(false, 403);
  const { success } = await env.FRENO.limit({ key: req.headers.get('cf-connecting-ip') || 'x' });
  if (!success) return risposta(false, 429);
  let b;
  try { b = modulo ? Object.fromEntries(await req.formData()) : await req.json(); } catch { return risposta(false, 400); }
  if (corto(b.sito, 10)) return risposta(true, 200); // un robot ha riempito il campo nascosto
  const email = corto(b.email, 255).toLowerCase();
  if (email.length > 254 || !EMAIL.test(email)) return risposta(false, 422);
  const scritto = corto(b.quartiere, 60), l = LUOGHI[slug(scritto)];
  const r = { email, quartiere: l ? l[0] + (l[1] !== l[0] ? ' (' + l[1] + ')' : '') : scritto, municipio: l ? l[2] : '', da: corto(b.da, 80) || 'modulo' };
  let nuovo = true;
  try {
    // una riga per persona; se torna con un altro quartiere, la riga si aggiorna
    const x = await env.DB.prepare(`INSERT INTO iscritti (email, quartiere, municipio, da, quando) VALUES (?1, ?2, ?3, ?4, ?5)
      ON CONFLICT(email) DO UPDATE SET quartiere = ?2, municipio = ?3, foglio = 0 WHERE ?2 <> '' AND quartiere <> ?2`)
      .bind(r.email, r.quartiere, r.municipio, r.da, new Date().toISOString()).run();
    nuovo = x.meta.changes > 0;
  } catch (e) {
    console.error('scorta', e.message);
    try { await alFoglio(env, r); return risposta(true, 200); } catch (e2) { console.error('foglio', e2.message); return risposta(false, 503); }
  }
  if (nuovo) ctx.waitUntil(alFoglio(env, r).catch((e) => console.error('foglio', e.message)));
  return risposta(true, 200);
}

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    if (url.protocol === 'http:' && url.hostname.endsWith('quartierinews.it')) { url.protocol = 'https:'; return Response.redirect(url, 301); }
    if (url.pathname === '/api/avvisami') return req.method === 'POST' ? iscrivi(req, env, ctx, url) : new Response('Solo POST', { status: 405, headers: { allow: 'POST' } });
    if (req.method !== 'GET' && req.method !== 'HEAD') return new Response(null, { status: 405 });
    if (url.pathname === '/') return env.ASSETS.fetch(req);
    let s = ''; try { s = slug(decodeURIComponent(url.pathname)); } catch {}
    const l = !url.pathname.slice(1).replace(/\/$/, '').includes('/') && LUOGHI[s];
    if (l) {
      if (url.pathname !== '/' + s) return Response.redirect(new URL('/' + s + url.search, url), 301);
      const p = await env.ASSETS.fetch(new URL('/', url)), t = l[0] + ' da vicino', u = 'https://quartierinews.it/' + s;
      const d = `Le notizie, gli eventi e le storie di ${l[0]}${l[1] !== l[0] ? ', nella pagina di ' + l[1] : ''}. Apriamo presto: lascia l’email e ti avvisiamo.`;
      const metti = (v) => ({ element: (e) => { e.setAttribute('content', v); } });
      return new HTMLRewriter().on('title', { element: (e) => { e.setInnerContent(t + ' · Quartieri News'); } })
        .on('meta[property="og:title"]', metti(t)).on('meta[property="og:url"]', metti(u))
        .on('meta[property="og:description"]', metti(d)).on('meta[name="description"]', metti(d))
        .on('link[rel="canonical"]', { element: (e) => { e.setAttribute('href', u); } }).transform(p);
    }
    const p = await env.ASSETS.fetch(new URL('/404', url));
    return new Response(p.body, { status: 404, headers: p.headers });
  },
  // ogni ora riprova le righe che non sono arrivate al foglio
  async scheduled(_, env) {
    const { results } = await env.DB.prepare('SELECT * FROM iscritti WHERE foglio = 0 LIMIT 40').all();
    for (const r of results) { try { await alFoglio(env, r); } catch (e) { console.error('foglio', e.message); break; } }
  }
};

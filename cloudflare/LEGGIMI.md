# La pagina «presto online» su Cloudflare

Online dal 23 dicembre 2026 come Worker `quartierinews`. La pagina 3D (`index.html` e `roma/` nella radice) resta qui ma non è quella pubblicata.

- `disegno/`: il disegno. `presto.py` scrive `tela/project/Homepage.dc.html`, la stessa pagina che sta sulla tela del marchio.
- `sorgente/costruisci.py`: dal disegno al sito (`pubblico/` e `src/luoghi.json`). I percorsi puntano a `/home/claude/marchio` (= `disegno/`) e `/home/claude/sito` (= questa cartella).
- `src/index.js`: il Worker. Riceve le iscrizioni (`/api/avvisami`), risponde agli indirizzi dei quartieri (`/ostia`, `/tufello`…) e ogni ora riprova le righe non arrivate al foglio.
- `prova.py [indirizzo]`: controlla che email e pulsante stiano nella prima schermata del telefono e prova tutti i comandi. Con un secondo argomento fa anche un'iscrizione vera.

Pubblicare: `npm i`, `npx wrangler login --device`, `npx wrangler deploy`. I due segreti (`FOGLIO_URL`, `FOGLIO_CHIAVE`) stanno solo su Cloudflare: mai qui.

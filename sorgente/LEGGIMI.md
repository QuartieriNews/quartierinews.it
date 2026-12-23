# Pagina «coming soon» di quartierinews.it: Roma in 3D

- `pagina.html`, `pagina.js`, `motore.js`: struttura, interfaccia, disegno 3D (WebGL2, senza librerie; `earcut` 2.2.4 per i tetti).
- `build.py -d` unisce tutto in `index.html` e copia i dati in `roma/`; `-a` prepara la variante per l'anteprima (tessere raccolte per riga). I percorsi in testa ai file sono quelli della chat che l'ha fatta.
- `dati/`: come sono stati scaricati e preparati edifici, terreno, acque, parchi e nomi. `quartieri.json` è l'elenco (pagine, zone, posizioni in metri da piazza Venezia).
- Per aggiungere una pagina social aperta: una riga in `SOCIAL`, in `pagina.js`.
- `quartierinews.it/#prova` mostra quanto costa disegnare sul dispositivo che si sta usando.

Fonti: Geoportale di Roma Capitale (edifici 2020, acque, parchi, municipi); OpenStreetMap (nomi, costa, Raccordo), ODbL.

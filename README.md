# Portfolio di Lodovico

Sito: **https://progectrl.github.io/**

Pagina centrale per presentare i progetti sui social: una scheda per progetto, una pagina dedicata con descrizione, link all'app e al codice, un testo pronto da incollare su LinkedIn o sotto un video, e un'immagine di anteprima (1200×630) che compare quando il link viene condiviso.

## Aggiungere o modificare un progetto

1. Modifica `progetti.json` (testi, link, colore, testo per i social).
2. Rigenera il sito:

   ```bash
   pip install pillow
   python strumenti/genera.py
   ```

3. Fai commit di tutto: pagine in `progetti/`, `index.html` e immagini in `og/`.

Per mostrare i link a LinkedIn, YouTube o agli articoli in alto nella home, riempi i campi in `sito.social` di `progetti.json`: quelli vuoti non compaiono.

## Struttura

| Percorso | Contenuto |
|---|---|
| `progetti.json` | dati di tutti i progetti |
| `strumenti/genera.py` | genera le pagine e le immagini di anteprima |
| `index.html`, `progetti/*/index.html` | pagine generate (non modificarle a mano) |
| `og/*.png` | immagini di anteprima per i social |
| `assets/stile.css` | stile, con tema chiaro e scuro automatico |

Dopo aver cambiato un'immagine di anteprima, LinkedIn può mostrare ancora quella vecchia per qualche giorno: si aggiorna subito incollando il link nel [Post Inspector](https://www.linkedin.com/post-inspector/).

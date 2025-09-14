# mitmproxy Web Crawling Enhancer

Un script per [mitmproxy](https://mitmproxy.org/) che ottimizza il web crawling rimuovendo le restrizioni di indicizzazione e simulando un browser reale per un accesso più approfondito ai contenuti web.

Nasce principalmente da uno specifico caso d'uso: la necessità di scansionare siti web in area di sviluppo, per i quali solitamente è limitata o bloccata la scansione dei crawler tramite l'utilizzo di direttive meta robots noindex o robots.txt disallow.

Agire a livello di proxy sulla propria macchina è un modo veloce ed efficace per simulare una scansione nel web pubblico, eliminando le restrizioni.

## 🎯 Caratteristiche

- **Bypass meta robots**: Rimuove i tag `<meta name="robots">` per superare le restrizioni di indicizzazione
- **Simulazione browser reale**: Imposta User-Agent moderno per evitare rilevamento bot
- **Localizzazione italiana**: Imposta Accept-Language su italiano per bypassare restrizioni geografiche
- **Robots.txt vuoto**: Risponde con robots.txt vuoto per permettere crawling completo
- **Preservazione struttura**: Utilizza regex per mantenere intatta la struttura HTML originale
- **Compatibilità universale**: Funziona con tutti i siti web che utilizzano meta robots standard

## 📋 Prerequisiti

- Python 3.6+
- mitmproxy

## 🚀 Installazione

1. **Installa mitmproxy** (scegli un metodo):

   **Opzione A - Installer Windows (Raccomandato)**:
   - Scarica da [mitmproxy.org](https://mitmproxy.org/)
   - Esegui l'installer `.exe`
   
   **Opzione B - pip**:
   ```bash
   pip install mitmproxy
   ```

2. **Scarica lo script**:
   ```bash
   git clone https://github.com/tuousername/mitmproxy-web-crawling-enhancer.git
   cd mitmproxy-web-crawling-enhancer
   ```

## 💻 Utilizzo

### Avvio base (da terminale)
```bash
mitmdump -s modify_all.py
```

### Con porta personalizzata
```bash
mitmdump -s modify_all.py --listen-port 8080
```

### In modalità interattiva (GUI)
```bash
mitmproxy -s modify_all.py
```

**Differenze tra le modalità:**
- **`mitmdump`**: Modalità da terminale, mostra solo i log
- **`mitmproxy`**: Interfaccia grafica interattiva per ispezionare il traffico

## ⚙️ Configurazione Proxy

### Browser
1. Imposta il proxy HTTP/HTTPS su `127.0.0.1:8080`
2. Installa il certificato CA di mitmproxy (disponibile su `http://mitm.it`)

### Sistema operativo
- **Windows**: Impostazioni di sistema → Proxy
- **macOS**: Preferenze di sistema → Rete → Avanzate → Proxy
- **Linux**: Impostazioni di rete del desktop environment

## 🔧 Come funziona

### Funzione `request(flow)`
- **Simulazione browser**: Imposta User-Agent come Chrome 124 moderno per evitare rilevamento bot
- **Localizzazione**: Imposta Accept-Language su italiano per bypassare restrizioni geografiche
- **Headers ottimizzati**: Modifica le intestazioni HTTP per apparire come traffico legittimo

### Funzione `response(flow)`
- **Bypass robots.txt**: Risponde con robots.txt vuoto per permettere crawling completo
- **Rimozione meta robots**: Elimina i tag `<meta name="robots">` dalle risposte HTML
- **Preservazione contenuti**: Mantiene intatta la struttura HTML originale usando regex

### Pattern regex supportati
```html
<!-- Pattern 1: name e content -->
<meta name="robots" content="noindex,nofollow">

<!-- Pattern 2: content e name (ordine inverso) -->
<meta content="noindex,nofollow" name="robots">

<!-- Pattern 3: solo name -->
<meta name="robots">
```

## 📁 Struttura del progetto

```
mitmproxy-web-crawling-enhancer/
├── modify_all.py              # Script principale
├── README.md                  # Documentazione
├── LICENSE                    # Licenza MIT
└── .gitignore                # File esclusi da git
```

## 🛠️ Funzionalità Avanzate

### Bypass delle Restrizioni
- **Meta robots**: Rimuove `noindex`, `nofollow`, `noarchive` e altre direttive
- **Robots.txt**: Sostituisce con file vuoto per permettere crawling completo
- **User-Agent**: Simula browser moderno per evitare rilevamento bot
- **Localizzazione**: Bypassa restrizioni geografiche con headers italiani

### Compatibilità
- **Siti dinamici**: Funziona con JavaScript e contenuti generati dinamicamente
- **CDN**: Compatibile con Cloudflare, Akamai e altri servizi CDN
- **Framework**: Supporta WordPress, Drupal, Joomla e altri CMS

## ⚠️ Note importanti

- **Uso responsabile**: Utilizza questo strumento solo su siti di cui sei proprietario o hai autorizzazione
- **Rispetto dei ToS**: Verifica sempre i termini di servizio dei siti web
- **Certificato SSL**: Installa sempre il certificato CA di mitmproxy per HTTPS
- **Performance**: Lo script è ottimizzato per non impattare le performance

## 🔍 Troubleshooting

**Nota**: Risolvi i problemi da solo. Ecco alcuni suggerimenti generali:

### Problemi comuni
- **Proxy non funziona**: Verifica configurazione e certificato CA
- **Errori SSL**: Rigenera certificato con `mitmdump --set confdir=~/.mitmproxy`
- **Meta robots non rimossi**: Controlla pattern regex nel codice
- **Siti bloccano accesso**: Modifica User-Agent o Accept-Language nel codice

### Risorse per debug
- Log di mitmproxy per errori
- Documentazione mitmproxy per configurazione
- Test regex online per verificare pattern

## 📝 Licenza

Questo progetto è rilasciato sotto licenza MIT. Vedi il file `LICENSE` per i dettagli.

## 🤝 Contributi

**Fork libero**: Sentiti libero di fare fork e modificare questo script per le tue esigenze.

- Non sono richiesti contributi al repository principale
- Modifica il codice come preferisci
- Condividi le tue modifiche se vuoi, ma non è obbligatorio

## 📞 Supporto

**⚠️ IMPORTANTE**: Questo script è fornito "così com'è" senza supporto tecnico.

- Non aprire issue per problemi di configurazione o utilizzo
- Non chiedere aiuto per modifiche o personalizzazioni
- Usa solo se sai esattamente cosa fa e come funziona
- Modifica il codice come preferisci per le tue esigenze

### Risorse utili:
- [Documentazione mitmproxy](https://docs.mitmproxy.org/)
- [Guida regex Python](https://docs.python.org/3/library/re.html)

## ✍️ Crediti

![Search Foundry](https://github.com/Search-Foundry/seo-tool-skeleton/raw/master/screenshots/SearchFoundryLogo.svg)


- A cura di [Martino Mosna](https://www.martinomosna.com), parte del collettivo [Search Foundry](https://www.searchfoundry.pro)

## Licenza

Questo progetto è distribuito con licenza [MIT](LICENSE).

---
© 2025 Martino Mosna - Founding member of Search Foundry

Made with ❤️ and 🤖

Questo progetto è rilasciato a scopo didattico e sperimentale.

Se ti è stato utile, lascia una ⭐️ su GitHub!

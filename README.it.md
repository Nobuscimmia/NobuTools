<div align="center">

<img src="docs/icons.png" width="420" alt="Le icone dei cinque strumenti">

# NobuTools

**Cinque piccoli strumenti per Windows che mettono in ordine i file.**
Ognuno è un solo exe che fa una cosa. Niente da installare.

[English](README.md) · **Italiano**

[**⬇ Scarica**](../../releases/latest) · [Quale mi serve?](#quale-mi-serve) · [⚠️ Da leggere prima di usare gli estrattori](#️-da-leggere-prima-di-usare-gli-estrattori)

![Versione](https://img.shields.io/badge/versione-1.0-4fc3f7)
![Python](https://img.shields.io/badge/Python-Tkinter-3776AB?logo=python&logoColor=white)
![Piattaforma](https://img.shields.io/badge/piattaforma-Windows%2010%2F11-444)

</div>

---

## Quale mi serve?

| Strumento | Cosa fa | I tuoi file |
|---|---|---|
| [🖼️ NobuClaudepngConverter](#️-nobuclaudepngconverter) | Trasforma disegni SVG e pagine HTML in immagini PNG | restano come sono |
| [🔢 NobuSequenzialRename](#-nobusequenzialrename) | Rinomina tutti i file di una cartella con numeri in fila | **rinominati** |
| [📂 Nobufoldextractor](#-nobufoldextractor) | Raccoglie i file di tutte le sottocartelle in una cartella sola | **spostati** |
| [🎬 Nobustrmextractor 4.0](#-nobustrmextractor-40) | Lo stesso, ma solo per i file `.strm` | **spostati** |
| [🗜️ Nobuzipextractor](#️-nobuzipextractor) | Estrae tutti gli ZIP di una cartella | **ZIP cancellati** |

## ⚠️ Da leggere prima di usare gli estrattori

> [!CAUTION]
> **Nobuzipextractor cancella per sempre ogni ZIP dopo averlo estratto.** Non finisce nel Cestino. Gli ZIP che non riesce a estrarre restano al loro posto.

> [!WARNING]
> **Nobufoldextractor e Nobustrmextractor spostano i file: non li copiano.** Non si può annullare e non resta traccia di dove stava ogni file. Nobufoldextractor prende **tutti** i file, anche quelli nascosti, e poi toglie le cartelle rimaste vuote.

Partono appena scegli la cartella, senza chiedere conferma. Quindi:

- **provali prima su una copia** della cartella;
- non scegliere mai un disco intero, `C:\`, *Programmi*, la tua cartella utente o quella di un programma installato.

## Scaricare e installare

Dalla pagina **[Releases](../../releases/latest)** scarica lo strumento che ti serve, oppure **`NobuTools-1.0.zip`** con tutti e cinque. Non serve Python.

I file non hanno la firma digitale, quindi Windows può mostrare *«PC protetto da Windows»*: clicca **Ulteriori informazioni → Esegui comunque**. I primi secondi sono lenti perché ogni exe si scompatta da sé.

---

## 🖼️ NobuClaudepngConverter

Crea immagini PNG da disegni **SVG** e pagine **HTML**, come le grafiche e le pagine che Claude scrive per te.

<div align="center"><img src="docs/screenshots/png-converter.png" width="700" alt="Due SVG e una pagina HTML convertiti in PNG"></div>

**Come si usa**

1. Premi **+ Aggiungi** e scegli uno o più file `.svg`, `.html` o `.htm`.
2. Scegli la **Cartella output**, o lasciala vuota per salvare accanto agli originali.
3. Per gli SVG imposta la **Scala**: 2.0x raddoppia la grandezza in pixel, fino a 5x.
4. Per le pagine HTML imposta **larghezza e altezza** dell'immagine.
5. Premi **CONVERTI**.

**Da sapere**

- Per le pagine HTML serve **Google Chrome** (o un browser compatibile) sul PC. Per gli SVG no.
- Nell'exe lascia **Motore HTML** su *Auto*: la pagina viene fotografata nella misura che hai scelto. *Playwright* e *Pagina intera* funzionano solo avviando dal sorgente.
- Un PNG con lo stesso nome viene sostituito.
- Gli SVG con effetti complessi o caratteri particolari possono venire diversi: in quel caso metti l'SVG in una pagina HTML.

## 🔢 NobuSequenzialRename

Dà nomi in fila ai file di una cartella. Ideale per gli episodi di una serie, le foto o le scansioni.

<div align="center"><img src="docs/screenshots/sequential-rename.png" width="700" alt="Anteprima di dieci episodi rinominati in ordine"></div>

**Come si usa**

1. Premi **Sfoglia…** e scegli la cartella.
2. In **Pattern nome** scrivi il nome del **primo** file, per esempio `Il Faro s01ep01`. L'ultimo numero cresce di uno a ogni file.
3. Scegli le estensioni da rinominare, o lascia **Tutte**.
4. Premi **🔍 Anteprima** e controlla le due colonne.
5. Premi **✅ Rinomina!** e conferma.

**Da sapere**

- L'ordine è quello naturale: `episodio 2` viene prima di `episodio 10`.
- Le estensioni non cambiano e i file nelle sottocartelle non vengono toccati.
- **Non si può annullare**: l'anteprima è il momento per controllare.

## 📂 Nobufoldextractor

Tira fuori i file da tutte le sottocartelle e li mette insieme in una cartella nuova, `File_estratti`.

> [!WARNING]
> **Sposta tutti i file** della cartella e delle sottocartelle, e toglie le cartelle rimaste vuote.

<div align="center"><img src="docs/screenshots/folder-extractor.png" width="520" alt="Nobufoldextractor a lavoro finito"></div>

**Come si usa**

1. Premi **📂 Seleziona Cartella e Inizia**.
2. Scegli la cartella principale. **Il lavoro parte subito.**
3. Alla fine ti dice quanti file ha spostato. Li trovi in `File_estratti`, dentro la cartella che hai scelto.

Due file con lo stesso nome vengono tenuti entrambi: il secondo diventa `nome_1`.

## 🎬 Nobustrmextractor 4.0

La stessa idea, solo per i file **`.strm`**, i piccoli file di collegamento usati dai media center come Kodi e Jellyfin.

> [!WARNING]
> **Sposta** i file `.strm`. Copertine, sottotitoli e gli altri file restano dove sono, e così le cartelle.

<div align="center"><img src="docs/screenshots/strm-extractor.png" width="560" alt="Nobustrmextractor a lavoro finito"></div>

**Come si usa**

1. Premi **📂 Seleziona Cartella e Inizia** e scegli la cartella che contiene tutti i film. **Il lavoro parte subito.**
2. Trovi i file in `File_estratti`, dentro la cartella che hai scelto. I nomi doppi diventano `nome_1.strm`.

Se il tuo media center legge quella cartella, poi aggiorna la sua libreria.

## 🗜️ Nobuzipextractor

Estrae tutti gli ZIP di una cartella, ognuno in una cartella col suo nome.

> [!CAUTION]
> Dopo un'estrazione riuscita **lo ZIP viene cancellato per sempre**, senza passare dal Cestino. Se vuoi tenere gli ZIP, fanne prima una copia.

<div align="center"><img src="docs/screenshots/zip-extractor.png" width="324" alt="Messaggio finale: due ZIP estratti, uno rimasto al suo posto"></div>

**Come si usa**

1. Aprilo: una finestra ti chiede subito la cartella. Per rinunciare premi **Annulla**.
2. Scegli la cartella con gli ZIP. **Il lavoro parte subito** e mentre lavora non si vede nessuna finestra.
3. Alla fine un messaggio ti dice quanti ZIP ha estratto e quali no. Quelli sono ancora al loro posto.

**Da sapere**

- Non guarda nelle sottocartelle e non apre gli ZIP con la password.
- Se esiste già una cartella con lo stesso nome, i file uguali lì dentro vengono sostituiti.

---

## Avviare dal sorgente

Serve Python 3.10 o più recente. Solo NobuClaudepngConverter ha bisogno di librerie in più.

```powershell
pip install -r requirements.txt
python NobuClaudepngConverter/NobuClaudepngConverter.py
python NobuSequenzialRename/NobuSequenzialRename.py
python extractors/Nobufoldextractor.py
python extractors/Nobustrmextractor4.0.py
python extractors/Nobuzipextractor.py
```

Avviato come script, NobuClaudepngConverter crea accanto a sé la cartella `_nbcdeps`: il pulsante **Installa dipendenze** mette lì le librerie, compresi Playwright e Chromium.

Per creare gli exe usa `build.bat` e `COMPILA_IN_EXE.bat` nelle prime due cartelle. Per un estrattore:

```powershell
pyinstaller --onefile --windowed --icon extractors/Nobuzipextractor.ico extractors/Nobuzipextractor.py
```

## Crediti

[svglib](https://github.com/deeplook/svglib), [ReportLab](https://www.reportlab.com), [rlPyCairo](https://pypi.org/project/rlPyCairo/), [html2image](https://github.com/vgalin/html2image), [Pillow](https://python-pillow.org). Progetto indipendente, non affiliato ad Anthropic.

---

<div align="center">
<sub>© 2026 Nobuscimmia. Tutti i diritti riservati.</sub>
</div>

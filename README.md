<div align="center">

<img src="docs/icons.png" width="420" alt="Icons of the five tools">

# NobuTools

**Five small Windows tools for tidying up files.**
Each one is a single exe that does one job. Nothing to install.

**English** · [Italiano](README.it.md)

[**⬇ Download**](../../releases/latest) · [Which one do I need?](#which-one-do-i-need) · [⚠️ Read before using the extractors](#️-read-before-using-the-extractors)

![Version](https://img.shields.io/badge/version-1.0-4fc3f7)
![Python](https://img.shields.io/badge/Python-Tkinter-3776AB?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-444)

</div>

---

## Which one do I need?

| Tool | What it does | Your files |
|---|---|---|
| [🖼️ NobuClaudepngConverter](#️-nobuclaudepngconverter) | Turns SVG drawings and HTML pages into PNG images | stay as they are |
| [🔢 NobuSequenzialRename](#-nobusequenzialrename) | Renames all the files of a folder with consecutive numbers | **renamed** |
| [📂 Nobufoldextractor](#-nobufoldextractor) | Gathers the files of all the subfolders into one folder | **moved** |
| [🎬 Nobustrmextractor 4.0](#-nobustrmextractor-40) | The same, but only for `.strm` files | **moved** |
| [🗜️ Nobuzipextractor](#️-nobuzipextractor) | Extracts all the ZIPs of a folder | **ZIPs deleted** |

The interfaces are in Italian.

## ⚠️ Read before using the extractors

> [!CAUTION]
> **Nobuzipextractor permanently deletes every ZIP after extracting it.** It does not go to the Recycle Bin. ZIPs that fail to extract are kept.

> [!WARNING]
> **Nobufoldextractor and Nobustrmextractor move the files: they do not copy them.** There is no undo, and no record of where each file came from. Nobufoldextractor takes **every** file, hidden ones included, and then removes the empty folders.

They start as soon as you choose the folder, without asking for confirmation. So:

- **try them first on a copy** of the folder;
- never choose a whole drive, `C:\`, *Program Files*, your user folder or the folder of an installed program.

## Download & install

From the **[Releases](../../releases/latest)** page download the tool you need, or **`NobuTools-1.0.zip`** with all five. Python is not needed.

The files are not code-signed, so Windows may show *"Windows protected your PC"*: click **More info → Run anyway**. The first seconds are slow because each exe unpacks itself.

---

## 🖼️ NobuClaudepngConverter

Makes PNG images out of **SVG** drawings and **HTML** pages, such as the graphics and pages that Claude writes for you.

<div align="center"><img src="docs/screenshots/png-converter.png" width="700" alt="Two SVGs and an HTML page converted to PNG"></div>

**How to use it**

1. Press **+ Aggiungi** (*Add*) and choose one or more `.svg`, `.html` or `.htm` files.
2. Choose the **Cartella output** (*Output folder*), or leave it empty to save next to the originals.
3. For SVGs set the **Scala** (*Scale*): 2.0x doubles the size in pixels, up to 5x.
4. For HTML pages set the **width and height** of the picture.
5. Press **CONVERTI**.

**Good to know**

- HTML pages need **Google Chrome** (or a compatible browser) on the PC. SVGs do not.
- In the exe, leave **Motore HTML** (*HTML engine*) on *Auto*: the page is photographed at the size you set. *Playwright* and *Pagina intera* (*Full page*) only work when running from source.
- An existing PNG with the same name is replaced.
- SVGs with complex effects or special fonts can look different: in that case put the SVG in an HTML page.

## 🔢 NobuSequenzialRename

Gives the files of a folder consecutive names. Ideal for the episodes of a series, photos or scans.

<div align="center"><img src="docs/screenshots/sequential-rename.png" width="700" alt="Preview of ten episodes renamed in order"></div>

**How to use it**

1. Press **Sfoglia…** (*Browse*) and choose the folder.
2. In **Pattern nome** write the name of the **first** file, for example `Il Faro s01ep01`. The last number grows by one for each file.
3. Choose the extensions to rename, or leave **Tutte** (*All*).
4. Press **🔍 Anteprima** (*Preview*) and check the two columns.
5. Press **✅ Rinomina!** (*Rename*) and confirm.

**Good to know**

- The order is the natural one: `episode 2` comes before `episode 10`.
- Extensions do not change, and the files in the subfolders are not touched.
- **There is no undo**: the preview is the moment to check.

## 📂 Nobufoldextractor

Takes the files out of all the subfolders and puts them together in a new folder, `File_estratti`.

> [!WARNING]
> It **moves every file** of the folder and its subfolders, and removes the folders left empty.

<div align="center"><img src="docs/screenshots/folder-extractor.png" width="520" alt="Nobufoldextractor after finishing"></div>

**How to use it**

1. Press **📂 Seleziona Cartella e Inizia** (*Choose folder and start*).
2. Choose the main folder. **The job starts immediately.**
3. At the end it tells you how many files were moved. You find them in `File_estratti`, inside the folder you chose.

Two files with the same name are both kept: the second becomes `name_1`.

## 🎬 Nobustrmextractor 4.0

The same idea, only for **`.strm`** files, the small link files used by media centres such as Kodi and Jellyfin.

> [!WARNING]
> It **moves** the `.strm` files. Covers, subtitles and the other files stay where they are, and so do the folders.

<div align="center"><img src="docs/screenshots/strm-extractor.png" width="560" alt="Nobustrmextractor after finishing"></div>

**How to use it**

1. Press **📂 Seleziona Cartella e Inizia** and choose the folder that contains all the films. **The job starts immediately.**
2. You find the files in `File_estratti`, inside the folder you chose. Duplicate names become `name_1.strm`.

If your media centre reads that folder, update its library afterwards.

## 🗜️ Nobuzipextractor

Extracts all the ZIPs of a folder, each into its own folder with the same name.

> [!CAUTION]
> After a successful extraction **the ZIP is deleted for good**, without going through the Recycle Bin. If you want to keep the ZIPs, make a copy first.

<div align="center"><img src="docs/screenshots/zip-extractor.png" width="324" alt="Final message: two ZIPs extracted, one left in place"></div>

**How to use it**

1. Open it: a window immediately asks you for the folder. To give up, press **Cancel**.
2. Choose the folder with the ZIPs. **The job starts immediately** and no window is shown while it works.
3. At the end a message tells you how many ZIPs were extracted and which ones failed. Those are still in their place.

**Good to know**

- It does not look in subfolders, and it does not open password-protected ZIPs.
- If a folder with the same name already exists, files with the same names inside it are replaced.

---

## Running from source

You need Python 3.10 or later. Only NobuClaudepngConverter needs extra libraries.

```powershell
pip install -r requirements.txt
python NobuClaudepngConverter/NobuClaudepngConverter.py
python NobuSequenzialRename/NobuSequenzialRename.py
python extractors/Nobufoldextractor.py
python extractors/Nobustrmextractor4.0.py
python extractors/Nobuzipextractor.py
```

Run as a script, NobuClaudepngConverter creates a `_nbcdeps` folder next to itself: its **Installa dipendenze** button puts the libraries there, Playwright and Chromium included.

To create the exes use `build.bat` and `COMPILA_IN_EXE.bat` in the first two folders. For an extractor:

```powershell
pyinstaller --onefile --windowed --icon extractors/Nobuzipextractor.ico extractors/Nobuzipextractor.py
```

## Credits

[svglib](https://github.com/deeplook/svglib), [ReportLab](https://www.reportlab.com), [rlPyCairo](https://pypi.org/project/rlPyCairo/), [html2image](https://github.com/vgalin/html2image), [Pillow](https://python-pillow.org). Independent project, not affiliated with Anthropic.

---

<div align="center">
<sub>© 2026 Nobuscimmia. All rights reserved.</sub>
</div>

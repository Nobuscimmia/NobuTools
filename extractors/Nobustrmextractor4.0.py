import os
import sys
import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

# ====================== FUNZIONE PRINCIPALE ======================
def estrai_tutti_strm():
    # Selezione della cartella
    cartella_principale = filedialog.askdirectory(
        title="Seleziona la cartella 'Films' (quella con tutte le cartelle dei film)"
    )
    
    if not cartella_principale:
        return

    cartella_principale = Path(cartella_principale).resolve()
    cartella_destinazione = cartella_principale / "File_estratti"

    cartella_destinazione.mkdir(exist_ok=True)

    totale_trovati = 0
    spostati = 0

    progress["value"] = 0
    status_label.config(text="🔍 Scansionando tutte le cartelle dei film...")

    # Scansione completa
    for root_dir, dirs, files in os.walk(cartella_principale):
        if Path(root_dir) == cartella_destinazione:
            continue

        for file in files:
            if file.lower().endswith('.strm'):
                percorso_file = Path(root_dir) / file
                totale_trovati += 1

                destinazione = cartella_destinazione / file

                # Gestione duplicati
                contatore = 1
                while destinazione.exists():
                    nome_base = file[:-5]
                    destinazione = cartella_destinazione / f"{nome_base}_{contatore}.strm"
                    contatore += 1

                try:
                    shutil.move(str(percorso_file), str(destinazione))
                    spostati += 1
                    status_label.config(text=f"✅ Spostato: {file}")
                except Exception as e:
                    print(f"Errore spostando {file}: {e}")

                # Aggiorna la barra di progresso in modo sicuro
                if totale_trovati > 0:
                    progress["value"] = min(100, (spostati / totale_trovati) * 100)
                finestra.update_idletasks()   # ← corretto

    # Messaggio finale
    messagebox.showinfo(
        "✅ Completato!",
        f"Operazione terminata!\n\n"
        f"File .strm trovati: {totale_trovati}\n"
        f"File .strm spostati: {spostati}\n\n"
        f"Destinazione:\n{cartella_destinazione}"
    )

    status_label.config(text="✅ Operazione completata!")
    progress["value"] = 100


# ====================== INTERFACCIA GRAFICA ======================
finestra = tk.Tk()
finestra.title("NobuSTRM Extractor 4.0")
finestra.geometry("720x500")
finestra.resizable(False, False)
if getattr(sys, "frozen", False):
    finestra.iconbitmap(sys.executable)

tk.Label(finestra, text="NobuSTRM Extractor 4.0", font=("Helvetica", 18, "bold")).pack(pady=20)

tk.Label(finestra, text="Seleziona la cartella \n"
                        "Lo script estrarrà tutti i file .strm da tutte le sottocartelle",
         font=("Helvetica", 11), justify="center").pack(pady=10)

btn = tk.Button(finestra, text="📂 Seleziona Cartella e Inizia", 
                font=("Helvetica", 12, "bold"),
                bg="#1976D2", fg="white", height=2, width=40,
                command=estrai_tutti_strm)
btn.pack(pady=40)

progress = ttk.Progressbar(finestra, length=600, mode='determinate')
progress.pack(pady=15)

status_label = tk.Label(finestra, text="Pronto - Clicca sul pulsante per iniziare", font=("Helvetica", 10))
status_label.pack(pady=10)

tk.Label(finestra, text="Versione corretta per la tua struttura di cartelle", fg="gray").pack(side="bottom", pady=30)

finestra.mainloop()
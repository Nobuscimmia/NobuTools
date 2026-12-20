import os
import sys
import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

def estrai_file_con_gui():
    # Scegli la cartella principale
    cartella_principale = filedialog.askdirectory(title="Seleziona la cartella principale")
    
    if not cartella_principale:
        return  # L'utente ha premuto "Annulla"

    cartella_principale = Path(cartella_principale)
    cartella_destinazione = cartella_principale / "File_estratti"

    # Crea la cartella di destinazione se non esiste
    try:
        cartella_destinazione.mkdir(exist_ok=True)
    except Exception as e:
        messagebox.showerror("Errore", f"Impossibile creare la cartella:\n{e}")
        return

    totale_file = 0
    file_spostati = 0

    # Barra di progresso
    progress["maximum"] = 100
    progress["value"] = 0
    status_label.config(text="Analisi in corso...")

    # Camminiamo tra tutte le cartelle
    for cartella, dirs, files in os.walk(cartella_principale, topdown=False):
        for file in files:
            percorso_file = Path(cartella) / file

            # Saltiamo i file che sono già dentro "File_estratti"
            if percorso_file.parent == cartella_destinazione:
                continue

            totale_file += 1
            destinazione = cartella_destinazione / file

            # Gestione nomi duplicati
            contatore = 1
            while destinazione.exists():
                nome_base = file.rsplit('.', 1)[0] if '.' in file else file
                est = file.rsplit('.', 1)[1] if '.' in file else ''
                destinazione = cartella_destinazione / f"{nome_base}_{contatore}.{est}" if est else cartella_destinazione / f"{nome_base}_{contatore}"
                contatore += 1

            try:
                shutil.move(str(percorso_file), str(destinazione))
                file_spostati += 1
                status_label.config(text=f"Spostato: {file}")
            except Exception as e:
                print(f"Errore spostando {file}: {e}")

            # Aggiorna barra di progresso
            if totale_file > 0:
                progress["value"] = (file_spostati / totale_file) * 100
            root.update_idletasks()

    # Rimuove le cartelle vuote (opzionale)
    for cartella, dirs, files in os.walk(cartella_principale, topdown=False):
        if not os.listdir(cartella) and Path(cartella) != cartella_principale and Path(cartella) != cartella_destinazione:
            try:
                os.rmdir(cartella)
            except:
                pass

    # Messaggio finale
    messagebox.showinfo(
        "Completato ✓",
        f"Operazione terminata!\n\n"
        f"File totali trovati: {totale_file}\n"
        f"File spostati: {file_spostati}\n\n"
        f"I file sono stati salvati in:\n{cartella_destinazione}"
    )

    status_label.config(text="Pronto")
    progress["value"] = 100


# ====================== INTERFACCIA GRAFICA ======================
root = tk.Tk()
root.title("Estrattore di File - by Nobu")
root.geometry("600x400")
root.resizable(False, False)
if getattr(sys, "frozen", False):
    root.iconbitmap(sys.executable)

# Titolo
tk.Label(root, text="Estrattore di File", font=("Helvetica", 18, "bold")).pack(pady=20)

tk.Label(root, text="Seleziona la cartella che contiene tutte le sottocartelle.\n"
                    "Tutti i file verranno spostati in una nuova cartella chiamata 'File_estratti'.",
         font=("Helvetica", 10), justify="center").pack(pady=10)

# Pulsante principale
btn = tk.Button(root, text="📂 Seleziona Cartella e Inizia", 
                font=("Helvetica", 12, "bold"),
                bg="#4CAF50", fg="white", height=2, width=30,
                command=estrai_file_con_gui)
btn.pack(pady=30)

# Barra di progresso
progress = ttk.Progressbar(root, length=500, mode='determinate')
progress.pack(pady=10)

status_label = tk.Label(root, text="Pronto", font=("Helvetica", 10))
status_label.pack(pady=5)

# Footer
tk.Label(root, text="Script creato con ❤️ da Grok", fg="gray").pack(side="bottom", pady=20)

root.mainloop()
import os
import zipfile
from tkinter import filedialog, messagebox, Tk

def estrai_zip():
    # Finestra per scegliere la cartella
    root = Tk()
    root.withdraw()  # Nasconde la finestra principale
    cartella = filedialog.askdirectory(title="Scegli la cartella con i file ZIP")
    
    if not cartella:
        print("❌ Nessuna cartella selezionata. Uscita.")
        return
    
    print(f"✅ Cartella selezionata: {cartella}\n")
    
    # Trova tutti i file .zip nella cartella
    file_zip = [f for f in os.listdir(cartella) if f.lower().endswith('.zip')]
    
    if not file_zip:
        print("⚠️ Nessun file .zip trovato nella cartella.")
        messagebox.showinfo("Nobuzipextractor", "Nessun file .zip trovato nella cartella.")
        return
    
    estratti = 0
    errori = []
    for zip_file in file_zip:
        percorso_zip = os.path.join(cartella, zip_file)
        nome_cartella = os.path.splitext(zip_file)[0]          # nome senza .zip
        percorso_estrazione = os.path.join(cartella, nome_cartella)
        
        # Crea la cartella (se esiste già, non dà errore)
        os.makedirs(percorso_estrazione, exist_ok=True)
        
        print(f"📦 Estraendo: {zip_file} → cartella '{nome_cartella}'")
        
        try:
            with zipfile.ZipFile(percorso_zip, 'r') as zip_ref:
                zip_ref.extractall(percorso_estrazione)
            # Elimina il file zip solo se l'estrazione è andata a buon fine
            os.remove(percorso_zip)
            estratti += 1
            print(f"   ✅ Estratto e eliminato: {zip_file}\n")
        except Exception as e:
            errori.append(f"{zip_file}: {e}")
            print(f"   ❌ Errore con {zip_file}: {e}\n")
    
    riepilogo = f"ZIP estratti e cancellati: {estratti}"
    if errori:
        riepilogo += "\n\nNon estratti (lo ZIP è ancora al suo posto):\n" + "\n".join(errori)
    print(riepilogo)
    messagebox.showinfo("Nobuzipextractor", riepilogo)
    root.destroy()

if __name__ == "__main__":
    estrai_zip()
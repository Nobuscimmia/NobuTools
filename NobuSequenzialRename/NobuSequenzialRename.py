import os
import re
import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

# ─────────────────────────────────────────────
#  Helpers
# ─────────────────────────────────────────────

def natural_sort_key(s):
    return [int(c) if c.isdigit() else c.lower() for c in re.split(r'(\d+)', s)]


def parse_pattern(pattern: str):
    # toglie solo una vera estensione (.mkv, .mp4, .jpg), non i punti del titolo ("Mr. Robot s01ep01")
    base = re.sub(r'(?<=.)\.(?:[a-z]{2,4}|mp[34]|m4[av]|7z)$', '', pattern, flags=re.I)
    matches = list(re.finditer(r'\d+', base))
    if not matches:
        raise ValueError("Il pattern deve contenere almeno un numero (es. 'Alf s01ep01').")
    last = matches[-1]
    prefix = base[:last.start()]
    number_str = last.group()
    start = int(number_str)
    width = len(number_str)
    suffix_after_number = base[last.end():]
    return prefix, suffix_after_number, start, width


def rename_files(folder: str, pattern: str, extensions: list, preview: bool = False):
    prefix, suffix_after, start, width = parse_pattern(pattern)

    all_files = [
        f for f in os.listdir(folder)
        if os.path.isfile(os.path.join(folder, f))
    ]

    if extensions:
        ext_lower = [e.lower().lstrip('.') for e in extensions]
        all_files = [f for f in all_files if f.rsplit('.', 1)[-1].lower() in ext_lower]

    if not all_files:
        raise ValueError("Nessun file trovato con le estensioni selezionate.")

    all_files.sort(key=natural_sort_key)

    renames = []
    for i, fname in enumerate(all_files):
        _, dot, ext = fname.rpartition('.')
        ext_part = (dot + ext) if dot else ''
        number_str = str(start + i).zfill(width)
        new_name = f"{prefix}{number_str}{suffix_after}{ext_part}"
        renames.append((fname, new_name))

    if not preview:
        new_names = [r[1] for r in renames]
        if len(new_names) != len(set(new_names)):
            raise ValueError("Conflitto: due o più file avrebbero lo stesso nuovo nome.")

        temp_map = {}
        for old, new in renames:
            if old == new:
                continue
            temp = "__tmp__" + old
            os.rename(os.path.join(folder, old), os.path.join(folder, temp))
            temp_map[temp] = new

        for temp, new in temp_map.items():
            os.rename(os.path.join(folder, temp), os.path.join(folder, new))

    return renames


# ─────────────────────────────────────────────
#  GUI
# ─────────────────────────────────────────────

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("NobuSequenzialRename")
        self.resizable(False, False)
        self.configure(padx=16, pady=16)

        # Set window icon if the .ico is next to the exe/script
        ico_path = self._find_icon()
        if ico_path:
            try:
                self.iconbitmap(ico_path)
            except Exception:
                pass

        # ── Row 0: header ──
        header = tk.Frame(self, bg="#1a1a2e")
        header.grid(row=0, column=0, columnspan=3, sticky="ew", pady=(0, 12))
        tk.Label(header, text="  N", bg="#1a1a2e", fg="#4fc3f7",
                 font=("Segoe UI", 16, "bold")).pack(side="left")
        tk.Label(header, text="obuSequenzialRename", bg="#1a1a2e", fg="#e8f4f8",
                 font=("Segoe UI", 11)).pack(side="left")
        tk.Label(header, text="  rinominatore sequenziale di file  ", bg="#1a1a2e", fg="#7a9bb5",
                 font=("Segoe UI", 9)).pack(side="right")

        # ── Row 1: folder ──
        tk.Label(self, text="Cartella:").grid(row=1, column=0, sticky="w")
        self.folder_var = tk.StringVar()
        tk.Entry(self, textvariable=self.folder_var, width=52).grid(row=1, column=1, padx=4)
        tk.Button(self, text="Sfoglia…", command=self._browse).grid(row=1, column=2)

        # ── Row 2: pattern ──
        tk.Label(self, text="Pattern nome:").grid(row=2, column=0, sticky="w", pady=(8, 0))
        self.pattern_var = tk.StringVar(value="Serie s01ep01")
        tk.Entry(self, textvariable=self.pattern_var, width=52).grid(row=2, column=1, padx=4, pady=(8, 0))
        help_lbl = tk.Label(self, text="(?)", fg="#1565c0", cursor="hand2",
                             font=("Segoe UI", 9, "underline"))
        help_lbl.grid(row=2, column=2, pady=(8, 0))
        help_lbl.bind("<Button-1>", self._show_help)

        # ── Row 3: extensions ──
        tk.Label(self, text="Estensioni:").grid(row=3, column=0, sticky="nw", pady=(8, 0))
        ext_frame = tk.Frame(self)
        ext_frame.grid(row=3, column=1, sticky="w", pady=(8, 0))
        self.ext_vars = {}
        for ext in ["mkv", "mp4", "avi", "mov", "flv", "wmv", "ts", "m4v", "Tutte"]:
            v = tk.BooleanVar(value=(ext == "Tutte"))
            cb = tk.Checkbutton(ext_frame, text=ext, variable=v,
                                command=self._on_ext_toggle)
            cb.pack(side="left")
            self.ext_vars[ext] = v

        # ── Row 4: preview table ──
        tk.Label(self, text="Anteprima:").grid(row=4, column=0, sticky="nw", pady=(12, 0))
        frame = tk.Frame(self)
        frame.grid(row=4, column=1, columnspan=2, pady=(12, 0))
        cols = ("Vecchio nome", "Nuovo nome")
        self.tree = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=320)
        vsb = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        self.tree.pack(side="left")
        vsb.pack(side="left", fill="y")

        # ── Row 5: buttons ──
        btn_frame = tk.Frame(self)
        btn_frame.grid(row=5, column=0, columnspan=3, pady=(12, 0))
        tk.Button(btn_frame, text="🔍  Anteprima", width=18, command=self._preview).pack(side="left", padx=6)
        self.rename_btn = tk.Button(btn_frame, text="✅  Rinomina!", width=18,
                                     command=self._rename, state="disabled",
                                     bg="#2e7d32", fg="white")
        self.rename_btn.pack(side="left", padx=6)
        tk.Button(btn_frame, text="✖  Esci", width=10, command=self.destroy).pack(side="left", padx=6)

        self._pending = []

    def _find_icon(self):
        """Locate .ico next to the script or frozen exe."""
        if getattr(sys, 'frozen', False):
            base = os.path.dirname(sys.executable)
        else:
            base = os.path.dirname(os.path.abspath(__file__))
        ico = os.path.join(base, "NobuSequenzialRename.ico")
        if os.path.exists(ico):
            return ico
        return sys.executable if getattr(sys, 'frozen', False) else None

    def _show_help(self, event=None):
        msg = (
            "Inserisci il pattern che vuoi usare per il PRIMO file.\n"
            "Il numero finale viene incrementato per ogni file.\n\n"
            "Esempi:\n"
            "  Alf s01ep01   →  Alf s01ep01, Alf s01ep02 …\n"
            "  Film_001      →  Film_001, Film_002 …\n"
            "  Doc_EP_1      →  Doc_EP_1, Doc_EP_2 …\n\n"
            "I file vengono ordinati in modo naturale prima di\n"
            "assegnare i numeri."
        )
        messagebox.showinfo("Come usare il pattern", msg)

    def _on_ext_toggle(self):
        if self.ext_vars["Tutte"].get():
            for k, v in self.ext_vars.items():
                if k != "Tutte":
                    v.set(False)

    def _browse(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_var.set(folder)

    def _selected_extensions(self):
        if self.ext_vars["Tutte"].get():
            return []
        return [k for k, v in self.ext_vars.items() if k != "Tutte" and v.get()]

    def _preview(self):
        folder = self.folder_var.get().strip()
        pattern = self.pattern_var.get().strip()
        if not folder:
            messagebox.showerror("Errore", "Seleziona una cartella.")
            return
        if not os.path.isdir(folder):
            messagebox.showerror("Errore", "Cartella non trovata.")
            return
        if not pattern:
            messagebox.showerror("Errore", "Inserisci un pattern.")
            return
        try:
            renames = rename_files(folder, pattern, self._selected_extensions(), preview=True)
        except ValueError as e:
            messagebox.showerror("Errore", str(e))
            return
        for row in self.tree.get_children():
            self.tree.delete(row)
        for old, new in renames:
            tag = "same" if old == new else ""
            self.tree.insert("", "end", values=(old, new), tags=(tag,))
        self.tree.tag_configure("same", foreground="gray")
        self._pending = renames
        self._pending_args = (folder, pattern, self._selected_extensions())
        self.rename_btn.config(state="normal")

    def _rename(self):
        if not self._pending:
            messagebox.showwarning("Nessuna anteprima", "Esegui prima l'anteprima.")
            return
        if not messagebox.askyesno("Conferma",
                                    f"Rinominare {len(self._pending)} file?\n"
                                    "Questa operazione non è annullabile."):
            return
        try:
            rename_files(*self._pending_args, preview=False)  # esattamente ciò che mostra l'anteprima
            messagebox.showinfo("Fatto!", f"{len(self._pending)} file rinominati con successo.")
            self._pending = []
            self.rename_btn.config(state="disabled")
            for row in self.tree.get_children():
                self.tree.delete(row)
        except Exception as e:
            messagebox.showerror("Errore durante la rinomina", str(e))


if __name__ == "__main__":
    app = App()
    app.mainloop()

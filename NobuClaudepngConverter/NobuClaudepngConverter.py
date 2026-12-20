#!/usr/bin/env python3
"""
NobuClaudepngConverter
Modalita .py  -> usa _nbcdeps/ per installare dipendenze al volo
Modalita .exe -> dipendenze gia bundlate da PyInstaller
Per creare il .exe: esegui build.bat
"""

import os
import re
import sys
import subprocess
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

IS_FROZEN = getattr(sys, "frozen", False)

# Percorso dell'icona (bundlata nell'exe o accanto allo script)
def _icon_path():
    if IS_FROZEN:
        import os
        return os.path.join(sys._MEIPASS, "NobuClaudepngConverter.ico")
    return str(Path(__file__).parent / "NobuClaudepngConverter.ico")

if IS_FROZEN:
    DEPS_DIR = None
else:
    DEPS_DIR = Path(__file__).parent / "_nbcdeps"
    DEPS_DIR.mkdir(exist_ok=True)

BG        = "#0d0d1a"
BG2       = "#14142b"
BG3       = "#1c1c3a"
CARD      = "#181830"
ACCENT    = "#f0a500"
ACCENT2   = "#ff5e78"
FG        = "#e8e8f0"
FG_DIM    = "#7070a0"
SUCCESS   = "#4cdb8a"
ERROR     = "#ff5e78"
FONT_BOLD  = ("Segoe UI", 10, "bold")
FONT_SMALL = ("Segoe UI", 9)
FONT_MONO  = ("Consolas", 9)


# ── Conversione diretta (frozen) ────────────────────────────────────────────

def _frozen_svg(inp: Path, outp: Path, scale: float) -> str:
    errors = []
    try:
        from svglib.svglib import svg2rlg
        from reportlab.graphics import renderPM
        d = svg2rlg(str(inp))
        if d is None:
            raise ValueError("svglib non ha letto il file")
        d.width *= scale; d.height *= scale
        d.transform = (scale, 0, 0, scale, 0, 0)
        renderPM.drawToFile(d, str(outp), fmt="PNG")
        return f"OK:svglib"
    except ImportError as e:
        errors.append(f"svglib import: {e}")
    except Exception as e:
        errors.append(f"svglib: {e}")
    try:
        import cairosvg
        cairosvg.svg2png(url=str(inp), write_to=str(outp), scale=scale)
        return "OK:cairosvg"
    except ImportError as e:
        errors.append(f"cairosvg import: {e}")
    except Exception as e:
        errors.append(f"cairosvg: {e}")
    return "FAIL:" + " | ".join(errors)


def _frozen_html(inp: Path, outp: Path, width: int, height: int,
                 method: str, full_page: bool) -> str:
    errors = []

    def via_h2i():
        from html2image import Html2Image
        hti = Html2Image(output_path=str(outp.parent), size=(width, height))
        hti.screenshot(html_file=str(inp), save_as=outp.name)
        return "html2image"

    def via_pw():
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": width, "height": height})
            pg.goto(inp.resolve().as_uri())
            pg.screenshot(path=str(outp), full_page=full_page)
            b.close()
        return "playwright"

    runners = ([via_pw] if method == "playwright"
               else [via_h2i] if method == "html2image"
               else [via_h2i, via_pw])
    for fn in runners:
        try:
            return "OK:" + fn()
        except ImportError as e:
            errors.append(f"{fn.__name__} import: {e}")
        except Exception as e:
            errors.append(f"{fn.__name__}: {e}")
    return "FAIL:" + " | ".join(errors)


# ── Conversione via sottoprocesso (script) ──────────────────────────────────

_WORKER = r"""
import sys, re
from pathlib import Path
deps = sys.argv[9]
if deps and deps not in sys.path:
    sys.path.insert(0, deps)
mode   = sys.argv[1]
inp    = Path(sys.argv[2])
outp   = Path(sys.argv[3])
scale  = float(sys.argv[4])
width  = int(sys.argv[5])
height = int(sys.argv[6])
method = sys.argv[7]
full_p = sys.argv[8] == "1"

def svg_svglib():
    from svglib.svglib import svg2rlg
    from reportlab.graphics import renderPM
    d = svg2rlg(str(inp))
    if d is None: raise ValueError("file non leggibile")
    d.width *= scale; d.height *= scale
    d.transform = (scale, 0, 0, scale, 0, 0)
    renderPM.drawToFile(d, str(outp), fmt="PNG")
    return "svglib"

def svg_cairosvg():
    import cairosvg
    cairosvg.svg2png(url=str(inp), write_to=str(outp), scale=scale)
    return "cairosvg"

def svg_playwright():
    from playwright.sync_api import sync_playwright
    txt = inp.read_text(encoding="utf-8", errors="ignore")
    w, h = 800, 600
    m = re.search(r'viewBox=["\']0 0 (\d+\.?\d*) (\d+\.?\d*)["\']', txt)
    if m: w, h = int(float(m.group(1))), int(float(m.group(2)))
    vw, vh = int(w*scale), int(h*scale)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width":vw,"height":vh}, device_scale_factor=scale)
        pg.goto(inp.resolve().as_uri())
        pg.screenshot(path=str(outp), full_page=False,
                      clip={"x":0,"y":0,"width":vw,"height":vh})
        b.close()
    return "playwright"

def html_h2i():
    from html2image import Html2Image
    hti = Html2Image(output_path=str(outp.parent), size=(width, height))
    hti.screenshot(html_file=str(inp), save_as=outp.name)
    return "html2image"

def html_pw():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width":width,"height":height})
        pg.goto(inp.resolve().as_uri())
        pg.screenshot(path=str(outp), full_page=full_p)
        b.close()
    return "playwright"

errors = []
runners = ([svg_svglib, svg_cairosvg, svg_playwright] if mode == "svg"
           else [html_pw] if method == "playwright"
           else [html_h2i] if method == "html2image"
           else [html_h2i, html_pw])

for fn in runners:
    try:
        print("OK:" + fn()); sys.exit(0)
    except ImportError as e:
        errors.append(f"{fn.__name__}: non installato ({e})")
    except Exception as e:
        errors.append(f"{fn.__name__}: {e}")
print("FAIL:" + " | ".join(errors)); sys.exit(1)
"""


def _script_convert(inp: Path, outp: Path, scale: float,
                    width: int, height: int, method: str, full_page: bool) -> str:
    ext  = inp.suffix.lower()
    mode = "svg" if ext == ".svg" else "html"
    r = subprocess.run(
        [sys.executable, "-c", _WORKER,
         mode, str(inp), str(outp), str(scale),
         str(width), str(height), method,
         "1" if full_page else "0", str(DEPS_DIR)],
        capture_output=True, text=True)
    out = r.stdout.strip()
    err = r.stderr.strip()
    if r.returncode == 0 and out.startswith("OK:"):
        return "OK:" + out[3:]
    detail = out[5:] if out.startswith("FAIL:") else (" | ".join(err.splitlines()[-2:]) or out)
    return "FAIL:" + detail


# ── Dispatcher ──────────────────────────────────────────────────────────────

def convert_file(inp: Path, out_dir, scale, width, height, method, full_page) -> str:
    if not inp.exists():
        return f"⚠️  File non trovato: {inp}"
    dest = (out_dir or inp.parent)
    dest.mkdir(parents=True, exist_ok=True)
    outp = dest / (inp.stem + ".png")
    ext  = inp.suffix.lower()
    if ext not in (".svg", ".html", ".htm"):
        return f"⚠️  Formato non supportato: {ext}"

    if IS_FROZEN:
        result = (_frozen_svg(inp, outp, scale) if ext == ".svg"
                  else _frozen_html(inp, outp, width, height, method, full_page))
    else:
        result = _script_convert(inp, outp, scale, width, height, method, full_page)

    if result.startswith("OK:"):
        return f"OK:{inp.name} -> {outp.name} ({result[3:]})"
    return f"FAIL:{inp.name}: {result[5:]}\n    -> Premi Installa dipendenze se necessario."


# ── Widget ──────────────────────────────────────────────────────────────────

class HoverButton(tk.Label):
    def __init__(self, master, text, command=None,
                 bg=ACCENT, fg=BG, hover_bg=ACCENT2,
                 font=FONT_BOLD, padx=18, pady=8, **kw):
        super().__init__(master, text=text, bg=bg, fg=fg, font=font,
                         padx=padx, pady=pady, cursor="hand2", **kw)
        self._cmd = command; self._bg = bg; self._hbg = hover_bg
        self.bind("<Enter>",    lambda e: self.config(bg=self._hbg))
        self.bind("<Leave>",    lambda e: self.config(bg=self._bg))
        self.bind("<Button-1>", lambda e: self._cmd() if self._cmd else None)

    def set_state(self, enabled):
        if enabled:
            self.config(cursor="hand2", bg=self._bg)
            self.bind("<Button-1>", lambda e: self._cmd() if self._cmd else None)
        else:
            self.config(cursor="", bg=FG_DIM); self.unbind("<Button-1>")


class FileListBox(tk.Frame):
    def __init__(self, master, **kw):
        super().__init__(master, bg=CARD, **kw); self._build()

    def _build(self):
        h = tk.Frame(self, bg=CARD); h.pack(fill="x", padx=10, pady=(10, 4))
        tk.Label(h, text="FILE DA CONVERTIRE", bg=CARD, fg=ACCENT,
                 font=FONT_BOLD).pack(side="left")
        bf = tk.Frame(h, bg=CARD); bf.pack(side="right")
        for lbl, cmd in [("+ Aggiungi", self._add), ("x Rimuovi", self._remove)]:
            b = tk.Label(bf, text=lbl, bg=BG3, fg=FG, font=FONT_SMALL,
                         padx=8, pady=3, cursor="hand2")
            b.pack(side="left", padx=2)
            b.bind("<Button-1>", lambda e, c=cmd: c())
            b.bind("<Enter>", lambda e, w=b: w.config(bg=ACCENT, fg=BG))
            b.bind("<Leave>", lambda e, w=b: w.config(bg=BG3, fg=FG))
        frame = tk.Frame(self, bg=CARD); frame.pack(fill="both", expand=True, padx=10, pady=(0,10))
        sb = tk.Scrollbar(frame, bg=BG3, troughcolor=BG2,
                          activebackground=ACCENT, width=10, bd=0)
        sb.pack(side="right", fill="y")
        self.listbox = tk.Listbox(frame, bg=BG2, fg=FG, font=FONT_MONO,
                                  selectbackground=ACCENT, selectforeground=BG,
                                  bd=0, highlightthickness=0, activestyle="none",
                                  yscrollcommand=sb.set)
        self.listbox.pack(fill="both", expand=True)
        sb.config(command=self.listbox.yview)
        self._hint = tk.Label(self, text="Nessun file. Premi + per aggiungere SVG/HTML.",
                              bg=CARD, fg=FG_DIM, font=FONT_SMALL)
        self._hint.place(relx=0.5, rely=0.58, anchor="center")

    def _add(self):
        files = filedialog.askopenfilenames(
            title="Seleziona SVG o HTML",
            filetypes=[("Supportati","*.svg *.html *.htm"),("Tutti","*.*")])
        for f in files:
            if f not in self.listbox.get(0, tk.END):
                self.listbox.insert(tk.END, f)
        self._hint.lower() if self.listbox.size() else self._hint.lift()

    def _remove(self):
        for i in reversed(self.listbox.curselection()):
            self.listbox.delete(i)
        self._hint.lower() if self.listbox.size() else self._hint.lift()

    def get_files(self):
        return [Path(f) for f in self.listbox.get(0, tk.END)]


# ── App principale ───────────────────────────────────────────────────────────

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("NobuClaudepngConverter")
        self.geometry("820x680"); self.minsize(700, 560)
        self.configure(bg=BG)
        try:
            self.iconbitmap(_icon_path())
        except Exception:
            pass
        self._build()

    def _build(self):
        # Header
        hdr = tk.Frame(self, bg=BG2, height=72)
        hdr.pack(fill="x"); hdr.pack_propagate(False)
        inner = tk.Frame(hdr, bg=BG2)
        inner.pack(fill="both", expand=True, padx=20)
        tk.Label(inner, text="宝", bg=BG2, fg=ACCENT,
                 font=("Segoe UI",28,"bold")).pack(side="left", pady=12)
        tf = tk.Frame(inner, bg=BG2); tf.pack(side="left", padx=12, pady=10)
        tk.Label(tf, text="NobuClaudepngConverter",
                 bg=BG2, fg=FG, font=("Segoe UI",14,"bold")).pack(anchor="w")
        tag = "EXE bundlato" if IS_FROZEN else "script · usa _nbcdeps"
        tk.Label(tf, text=f"SVG & HTML -> PNG  |  {tag}",
                 bg=BG2, fg=FG_DIM, font=FONT_SMALL).pack(anchor="w")
        if not IS_FROZEN:
            ib = tk.Label(inner, text="Installa dipendenze", bg=BG3, fg=FG_DIM,
                          font=FONT_SMALL, padx=10, pady=5, cursor="hand2")
            ib.pack(side="right", pady=20)
            ib.bind("<Enter>",    lambda e: ib.config(bg=ACCENT, fg=BG))
            ib.bind("<Leave>",    lambda e: ib.config(bg=BG3, fg=FG_DIM))
            ib.bind("<Button-1>", lambda e: self._install_deps())

        # Body
        body = tk.Frame(self, bg=BG); body.pack(fill="both", expand=True, padx=16, pady=12)
        left = tk.Frame(body, bg=BG); left.pack(side="left", fill="both", expand=True, padx=(0,8))
        self.file_list = FileListBox(left); self.file_list.pack(fill="both", expand=True)
        right = tk.Frame(body, bg=BG, width=220); right.pack(side="right", fill="y")
        right.pack_propagate(False); self._build_settings(right)

        # Log
        lf = tk.Frame(self, bg=CARD); lf.pack(fill="x", padx=16, pady=(0,8))
        tk.Label(lf, text="LOG", bg=CARD, fg=ACCENT, font=FONT_BOLD).pack(anchor="w", padx=10, pady=(6,0))
        self.log = tk.Text(lf, bg=BG2, fg=FG, font=FONT_MONO, height=6,
                           bd=0, highlightthickness=0, state="disabled", wrap="word")
        self.log.pack(fill="x", padx=10, pady=(0,8))
        self.log.tag_config("ok", foreground=SUCCESS)
        self.log.tag_config("err", foreground=ERROR)
        self.log.tag_config("dim", foreground=FG_DIM)

        # Barra
        bar = tk.Frame(self, bg=BG2, height=56); bar.pack(fill="x"); bar.pack_propagate(False)
        bi = tk.Frame(bar, bg=BG2); bi.pack(fill="both", expand=True, padx=16)
        self.progress = ttk.Progressbar(bi, mode="determinate", length=300)
        s = ttk.Style(); s.theme_use("clam")
        s.configure("TProgressbar", troughcolor=BG3, background=ACCENT,
                    bordercolor=BG, lightcolor=ACCENT, darkcolor=ACCENT)
        self.progress.pack(side="left", pady=16)
        self.convert_btn = HoverButton(bi, text="CONVERTI  ->", command=self._start_conversion)
        self.convert_btn.pack(side="right", pady=10)
        self._log("Pronto. Aggiungi file SVG o HTML e premi CONVERTI.", "dim")

    def _build_settings(self, p):
        tk.Label(p, text="IMPOSTAZIONI", bg=BG, fg=ACCENT, font=FONT_BOLD).pack(anchor="w", pady=(0,8))
        # Output folder
        tk.Label(p, text="Cartella output", bg=BG, fg=FG_DIM, font=FONT_SMALL).pack(anchor="w")
        row = tk.Frame(p, bg=BG); row.pack(fill="x", pady=(2,0))
        self._out_dir_var = tk.StringVar(value="")
        tk.Entry(row, textvariable=self._out_dir_var, bg=BG3, fg=FG, font=FONT_SMALL,
                 bd=0, insertbackground=ACCENT, highlightthickness=1,
                 highlightcolor=ACCENT, highlightbackground=BG3
                 ).pack(side="left", fill="x", expand=True, ipady=4)
        btn = tk.Label(row, text="...", bg=BG3, fg=ACCENT, font=FONT_BOLD, padx=6, pady=4, cursor="hand2")
        btn.pack(side="right")
        btn.bind("<Button-1>", lambda e: self._browse())
        tk.Label(p, text="(vuoto = stessa cartella del file)", bg=BG, fg=FG_DIM,
                 font=("Segoe UI",8)).pack(anchor="w")
        tk.Frame(p, bg=BG3, height=1).pack(fill="x", pady=10)
        # Scale
        self._scale_var = tk.DoubleVar(value=2.0)
        tk.Label(p, text="Scala SVG", bg=BG, fg=FG_DIM, font=FONT_SMALL).pack(anchor="w")
        sr = tk.Frame(p, bg=BG); sr.pack(fill="x")
        vl = tk.Label(sr, text="2.0x", bg=BG, fg=ACCENT, font=FONT_SMALL, width=5); vl.pack(side="right")
        tk.Scale(sr, variable=self._scale_var, from_=1.0, to=5.0, resolution=0.5,
                 orient="horizontal", bg=BG, fg=FG, troughcolor=BG3, activebackground=ACCENT,
                 highlightthickness=0, bd=0, showvalue=False,
                 command=lambda v: vl.config(text=f"{float(v):.1f}x")).pack(fill="x", expand=True)
        tk.Frame(p, bg=BG3, height=1).pack(fill="x", pady=10)
        # Viewport
        self._width_var  = tk.IntVar(value=1280)
        self._height_var = tk.IntVar(value=900)
        for lbl, var in [("Larghezza HTML (px)", self._width_var),("Altezza HTML (px)", self._height_var)]:
            tk.Label(p, text=lbl, bg=BG, fg=FG_DIM, font=FONT_SMALL).pack(anchor="w")
            tk.Entry(p, textvariable=var, bg=BG3, fg=FG, font=FONT_SMALL, bd=0,
                     insertbackground=ACCENT, highlightthickness=1, highlightcolor=ACCENT,
                     highlightbackground=BG3, width=10).pack(anchor="w", ipady=4, pady=(0,4))
        tk.Frame(p, bg=BG3, height=1).pack(fill="x", pady=10)
        # Metodo
        tk.Label(p, text="Motore HTML", bg=BG, fg=FG_DIM, font=FONT_SMALL).pack(anchor="w")
        self._method_var = tk.StringVar(value="auto")
        for val, lbl in [("auto","Auto"),("html2image","html2image"),("playwright","Playwright")]:
            tk.Radiobutton(p, text=lbl, variable=self._method_var, value=val,
                           bg=BG, fg=FG, selectcolor=ACCENT, activebackground=BG,
                           activeforeground=FG, font=FONT_SMALL, bd=0,
                           highlightthickness=0).pack(anchor="w", padx=4)
        tk.Frame(p, bg=BG3, height=1).pack(fill="x", pady=10)
        self._full_page = tk.BooleanVar(value=True)
        tk.Checkbutton(p, text="Pagina intera (playwright)", variable=self._full_page,
                       bg=BG, fg=FG, selectcolor=ACCENT, activebackground=BG,
                       activeforeground=FG, font=FONT_SMALL, bd=0,
                       highlightthickness=0).pack(anchor="w", padx=4)

    def _browse(self):
        d = filedialog.askdirectory()
        if d: self._out_dir_var.set(d)

    def _log(self, msg, tag=""):
        def _do():
            self.log.config(state="normal")
            self.log.insert(tk.END, msg + "\n", tag)
            self.log.see(tk.END)
            self.log.config(state="disabled")
        self.after(0, _do)

    def _install_deps(self):
        if not messagebox.askyesno("Installa dipendenze",
            "Installa in _nbcdeps/:\n  svglib, reportlab, rlPyCairo, html2image, playwright + Chromium\nProcedere?"):
            return
        def run():
            self._log("Installazione in corso...", "dim")
            for pkg in ["svglib","reportlab","rlPyCairo","html2image","playwright"]:
                self._log(f"  pip install {pkg}...", "dim")
                r = subprocess.run(
                    [sys.executable,"-m","pip","install","--target",str(DEPS_DIR),pkg],
                    capture_output=True, text=True)
                self._log(f"  {'OK' if r.returncode==0 else 'ERRORE'} {pkg}",
                          "ok" if r.returncode==0 else "err")
            env = {**os.environ, "PYTHONPATH": str(DEPS_DIR)}
            r = subprocess.run([sys.executable,"-m","playwright","install","chromium"],
                               capture_output=True, text=True, env=env)
            self._log("  Chromium OK" if r.returncode==0 else f"  Chromium ERRORE",
                      "ok" if r.returncode==0 else "err")
            self._log("Installazione completata!", "ok")
        threading.Thread(target=run, daemon=True).start()

    def _start_conversion(self):
        files = self.file_list.get_files()
        if not files:
            messagebox.showwarning("Nessun file", "Aggiungi almeno un file."); return
        out_str = self._out_dir_var.get().strip()
        out_dir = Path(out_str) if out_str else None
        self.convert_btn.set_state(False)
        self.progress.config(value=0, maximum=len(files))
        threading.Thread(target=self._run_conversions,
            args=(files, out_dir, self._scale_var.get(),
                  self._width_var.get(), self._height_var.get(),
                  self._method_var.get(), self._full_page.get()),
            daemon=True).start()

    def _run_conversions(self, files, out_dir, scale, width, height, method, full_page):
        ok = err = 0
        for i, path in enumerate(files, 1):
            self._log(f"[{i}/{len(files)}]  {path.name}...", "dim")
            result = convert_file(path, out_dir, scale, width, height, method, full_page)
            if result.startswith("OK:"):
                self._log("OK  " + result[3:], "ok"); ok += 1
            else:
                self._log(result[5:] if result.startswith("FAIL:") else result, "err"); err += 1
            self.after(0, lambda v=i: self.progress.config(value=v))
        self._log("-"*40, "dim")
        self._log(f"Completato: {ok} convertiti, {err} errori.",
                  "ok" if err==0 else "err")
        self.after(0, lambda: self.convert_btn.set_state(True))


if __name__ == "__main__":
    App().mainloop()

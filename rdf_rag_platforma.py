import tkinter as tk
from tkinter import ttk, filedialog

ACTIVE_BTN  = {"bg": "#4a6fa5", "fg": "white", "relief": "raised"}
NORMAL_BTN  = {"bg": "#e0e0e0", "fg": "black", "relief": "raised"}
SIDEBAR_BG  = "#f0f0f0"
MAIN_BG     = "#ffffff"

# ═══════════════════════════════════════════════════════════════════════════
#  Pagrindinis langas
# ═══════════════════════════════════════════════════════════════════════════
root = tk.Tk()
root.title("RDF-RAG tyrimo platforma versija 1.0.0 by Paulius Mačiulis")
root.geometry("970x690")
root.resizable(True, True)

# ── Kairė šoninė juosta (bendra visiems puslapiams) ──────────────────────
sidebar = tk.Frame(root, width=230, bg=SIDEBAR_BG)
sidebar.pack(side="left", fill="y", padx=(8, 0), pady=8)
sidebar.pack_propagate(False)

tk.Label(sidebar, text="RDF-RAG tyrimo platforma",
         bg=SIDEBAR_BG, font=("Arial", 9, "bold"),
         wraplength=210, justify="left").pack(anchor="w", padx=8, pady=(8, 12))

# Scenarijus
scen_frame = tk.LabelFrame(sidebar, text="Scenarijus", bg=SIDEBAR_BG, padx=6, pady=4)
scen_frame.pack(fill="x", padx=6, pady=(0, 8))
var_llm  = tk.BooleanVar(value=False)
var_base = tk.BooleanVar(value=False)
var_rdf  = tk.BooleanVar(value=True)
tk.Checkbutton(scen_frame, text="Tiesioginiai LLM", variable=var_llm,  bg=SIDEBAR_BG).pack(anchor="w")
tk.Checkbutton(scen_frame, text="Bazinis RAG",       variable=var_base, bg=SIDEBAR_BG).pack(anchor="w")
tk.Checkbutton(scen_frame, text="RDF",               variable=var_rdf,  bg=SIDEBAR_BG).pack(anchor="w")

# Režimas
rez_frame = tk.LabelFrame(sidebar, text="Režimas", bg=SIDEBAR_BG, padx=6, pady=4)
rez_frame.pack(fill="x", padx=6, pady=(0, 8))
rezimas_var = tk.StringVar(value="Debesinis")
ttk.Combobox(rez_frame, textvariable=rezimas_var,
             values=["Debesinis", "Vietinis"],
             state="readonly", width=18).pack(anchor="w", pady=(0, 6))
tk.Label(rez_frame, text="API raktas", bg=SIDEBAR_BG).pack(anchor="w")
api_entry = tk.Entry(rez_frame, width=20)
api_entry.insert(0, "sk-...")
api_entry.pack(anchor="w", pady=(2, 4))
tk.Button(rez_frame, text="Tikrinti", width=10).pack(anchor="w")

# Navigacijos mygtukai (bus atnaujinti per show_page)
nav_frame = tk.Frame(sidebar, bg=SIDEBAR_BG)
nav_frame.pack(fill="x", padx=6, pady=(10, 0))

btn_pagrindinis  = tk.Button(nav_frame, text="Pagrindinis langas",   width=24)
btn_nustatymai   = tk.Button(nav_frame, text="Nustatymai",            width=24)
btn_eksper       = tk.Button(nav_frame, text="Eksperimentinė aplinka",width=24)
btn_pagrindinis.pack(pady=2)
btn_nustatymai.pack(pady=2)
btn_eksper.pack(pady=2)

# Apatinė etiketė
tk.Frame(sidebar, bg="#cccccc", height=1).pack(fill="x", padx=6, pady=(16, 4))
tk.Label(sidebar,
         text="Paulius Mačiulis   KTU 2026-2027\nMagistrininio darbo tikslams\nVersija 1.0.0",
         bg=SIDEBAR_BG, font=("Arial", 8), justify="left").pack(anchor="w", padx=8)

# ── Turinio konteineris (dešinė pusė) ────────────────────────────────────
content = tk.Frame(root, bg=MAIN_BG)
content.pack(side="left", fill="both", expand=True, padx=8, pady=8)

# ═══════════════════════════════════════════════════════════════════════════
#  Prisijungimo juosta (bendra, apačioje)
# ═══════════════════════════════════════════════════════════════════════════
def build_login(parent):
    lf = tk.LabelFrame(parent, text="Prisijungimo meniu", bg=MAIN_BG, padx=6, pady=4)
    tk.Label(lf, text="Prisijungimo vardas:", bg=MAIN_BG, font=("Arial", 8)).grid(row=0, column=0, sticky="w")
    tk.Entry(lf, width=18).grid(row=0, column=1, padx=(2, 16))
    tk.Label(lf, text="Slaptažodis:", bg=MAIN_BG, font=("Arial", 8)).grid(row=0, column=2, sticky="w")
    tk.Entry(lf, width=14, show="*").grid(row=0, column=3, padx=(2, 0))
    return lf

# ═══════════════════════════════════════════════════════════════════════════
#  PUSLAPIS 1 — Pagrindinis langas
# ═══════════════════════════════════════════════════════════════════════════
page_main = tk.Frame(content, bg=MAIN_BG)

# Užklausos langas
uzk_lf = tk.LabelFrame(page_main, text="Užklausos langas", bg=MAIN_BG, padx=6, pady=6)
uzk_lf.pack(fill="x", padx=4, pady=(0, 8))

uzk_text = tk.Text(uzk_lf, height=8, wrap="word", fg="#aaaaaa", font=("Arial", 10))
uzk_text.insert("1.0", "Įvesti užklausą...")
uzk_text.pack(fill="x")

def _fi(e):
    if uzk_text.get("1.0", "end-1c") == "Įvesti užklausą...":
        uzk_text.delete("1.0", "end"); uzk_text.config(fg="#000000")
def _fo(e):
    if uzk_text.get("1.0", "end-1c").strip() == "":
        uzk_text.insert("1.0", "Įvesti užklausą..."); uzk_text.config(fg="#aaaaaa")
uzk_text.bind("<FocusIn>", _fi); uzk_text.bind("<FocusOut>", _fo)

tk.Button(uzk_lf, text="Siųsti", width=10).pack(side="right", pady=4)

# Trys stulpeliai
cols_f = tk.Frame(page_main, bg=MAIN_BG)
cols_f.pack(fill="both", expand=True, padx=4)
for i, pav in enumerate(["Tiesioginiai LLM", "Bazinis RAG", "RDF-RAG"]):
    col = tk.Frame(cols_f, bg=MAIN_BG)
    col.grid(row=0, column=i, sticky="nsew", padx=4)
    cols_f.columnconfigure(i, weight=1); cols_f.rowconfigure(0, weight=1)
    tk.Label(col, text=pav, bg=MAIN_BG, font=("Arial", 9, "bold")).pack(anchor="w")
    t = tk.Text(col, wrap="word", fg="#aaaaaa", font=("Arial", 9))
    t.insert("1.0", "Atsakymas..."); t.pack(fill="both", expand=True)
    ttk.Progressbar(col, orient="horizontal", mode="determinate").pack(fill="x", pady=(4,2))
    m = tk.Frame(col, bg=MAIN_BG); m.pack(fill="x")
    tk.Label(m, text="Šaltinis:",       bg=MAIN_BG, font=("Arial", 8)).pack(anchor="w")
    tk.Label(m, text="Laikas: 00:00:00",bg=MAIN_BG, font=("Arial", 8)).pack(anchor="w")

build_login(page_main).pack(fill="x", padx=4, pady=(8, 0))

# ═══════════════════════════════════════════════════════════════════════════
#  PUSLAPIS 2 — Eksperimentinė aplinka
# ═══════════════════════════════════════════════════════════════════════════
page_eksper = tk.Frame(content, bg=MAIN_BG)

# Klausimų-atsakymų rinkinys
ka_lf = tk.LabelFrame(page_eksper, text="Klausimų-atsakymų rinkinys", bg=MAIN_BG, padx=6, pady=6)
ka_lf.pack(fill="x", padx=4, pady=(0, 8))

ka_path = tk.StringVar(value=r"C:\docs\atsakymai.csv")
tk.Entry(ka_lf, textvariable=ka_path, width=55).grid(row=0, column=0, padx=(0,6), pady=4, sticky="ew")
ka_lf.columnconfigure(0, weight=1)

def narsy_ka():
    p = filedialog.askopenfilename(filetypes=[("CSV/Excel", "*.csv *.xlsx")])
    if p: ka_path.set(p)

tk.Button(ka_lf, text="Naršyti",   width=9, command=narsy_ka).grid(row=0, column=1, padx=2)
tk.Button(ka_lf, text="Pasirinkti",width=9).grid(row=0, column=2, padx=2)
tk.Label(ka_lf, text="Palaikomi formatai: .xlsx, .csv",
         bg=MAIN_BG, font=("Arial", 8), fg="#555555").grid(row=1, column=0, sticky="w")

# Vertinimo tipas
vert_lf = tk.LabelFrame(page_eksper, text="Vertinimo tipas", bg=MAIN_BG, padx=6, pady=6)
vert_lf.pack(fill="x", padx=4, pady=(0, 8))

vert_var = tk.StringVar(value="auto")
tk.Radiobutton(vert_lf, text="Automatinis", variable=vert_var, value="auto",
               bg=MAIN_BG).grid(row=0, column=0, padx=(0,30), sticky="w")
tk.Radiobutton(vert_lf, text="Rankinis",    variable=vert_var, value="rankinis",
               bg=MAIN_BG).grid(row=0, column=1, sticky="w")

tk.Label(vert_lf, text="Metrikos", bg=MAIN_BG, font=("Arial", 9)).grid(row=1, column=0, sticky="w", pady=(4,0))
m_frame = tk.Frame(vert_lf, bg=MAIN_BG)
m_frame.grid(row=2, column=0, columnspan=4, sticky="w")
for txt in ["ROUGE", "BERTScore", "F1", "Kiti (Custom)"]:
    v = tk.BooleanVar(value=(txt == "ROUGE"))
    tk.Checkbutton(m_frame, text=txt, variable=v, bg=MAIN_BG).pack(side="left", padx=(0, 16))

# Rezultatų lentelė
rez_lf = tk.LabelFrame(page_eksper, text="Rezultatų lentelė", bg=MAIN_BG, padx=6, pady=6)
rez_lf.pack(fill="both", expand=True, padx=4, pady=(0, 8))

tk.Button(rez_lf, text="Eksportuoti", width=12).pack(side="right", anchor="ne", pady=(0,4))

cols = ("ID", "Klausimas", "LLM", "Bazinis RAG", "RDF-RAG", "Metrika")
tree = ttk.Treeview(rez_lf, columns=cols, show="headings", height=8)
for c in cols:
    tree.heading(c, text=c)
    tree.column(c, width=90 if c not in ("ID",) else 40, anchor="center")

sample = [
    (52, "Koks pir...", 0.81, 0.77, 0.88, "ROUGE"),
    (53, "BVPZ kodas...", 0.77, 0.81, 0.99, "BERTScore"),
    (54, "Ar galima...", 0.60, 0.26, 0.55, "F1"),
]
for row in sample:
    tree.insert("", "end", values=row)

sb = ttk.Scrollbar(rez_lf, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=sb.set)
tree.pack(side="left", fill="both", expand=True)
sb.pack(side="right", fill="y")

build_login(page_eksper).pack(fill="x", padx=4, pady=(0, 0))

# ═══════════════════════════════════════════════════════════════════════════
#  PUSLAPIS 3 — Nustatymai
# ═══════════════════════════════════════════════════════════════════════════
page_nust = tk.Frame(content, bg=MAIN_BG)

# RDF konfigūracija
rdf_lf = tk.LabelFrame(page_nust, text="RDF konfigūracija", bg=MAIN_BG, padx=6, pady=6)
rdf_lf.pack(fill="x", padx=4, pady=(0, 8))
rdf_lf.columnconfigure(1, weight=1)

tk.Label(rdf_lf, text="Saugyklos arba DB URL:", bg=MAIN_BG).grid(row=0, column=0, sticky="w", pady=4)
db_url_var = tk.StringVar(value="http://localhost:7200")
tk.Entry(rdf_lf, textvariable=db_url_var, width=40).grid(row=0, column=1, padx=6, sticky="ew")
tk.Button(rdf_lf, text="Tikrinti", width=9).grid(row=0, column=2, padx=4)

tk.Label(rdf_lf, text="Repozitorija:", bg=MAIN_BG).grid(row=1, column=0, sticky="w", pady=4)
repo_var = tk.StringVar(value="viešiejiPirkimai")
tk.Entry(rdf_lf, textvariable=repo_var, width=40).grid(row=1, column=1, padx=6, sticky="ew")

# Nestruktūrizuotų duomenų konfigūracija
nsd_lf = tk.LabelFrame(page_nust, text="Nestruktūrizuotų duomenų konfigūracija",
                        bg=MAIN_BG, padx=6, pady=6)
nsd_lf.pack(fill="x", padx=4, pady=(0, 8))
nsd_lf.columnconfigure(0, weight=1)

tipas_var = tk.StringVar(value="aplankas")
tip_row = tk.Frame(nsd_lf, bg=MAIN_BG); tip_row.grid(row=0, column=0, columnspan=3, sticky="w")
tk.Radiobutton(tip_row, text="Aplankas",  variable=tipas_var, value="aplankas",  bg=MAIN_BG).pack(side="left", padx=(0,20))
tk.Radiobutton(tip_row, text="Dokumentas",variable=tipas_var, value="dokumentas",bg=MAIN_BG).pack(side="left", padx=(0,20))
tk.Radiobutton(tip_row, text="Nuoroda",   variable=tipas_var, value="nuoroda",   bg=MAIN_BG).pack(side="left")

nsd_path = tk.StringVar(value="...")
tk.Entry(nsd_lf, textvariable=nsd_path, width=45).grid(row=1, column=0, padx=(0,6), pady=4, sticky="ew")

def narsy_nsd():
    p = filedialog.askdirectory()
    if p: nsd_path.set(p)

tk.Button(nsd_lf, text="Naršyti", width=9, command=narsy_nsd).grid(row=1, column=1, padx=2)
tk.Button(nsd_lf, text="Pridėti", width=9).grid(row=1, column=2, padx=2)

# Šaltiniai baziniam RAG
salt_lf = tk.LabelFrame(page_nust, text="Šaltiniai baziniam RAG (nestruktūrizuoti duomenys)",
                         bg=MAIN_BG, padx=6, pady=6)
salt_lf.pack(fill="both", expand=True, padx=4, pady=(0, 8))

tk.Button(salt_lf, text="Ištrinti", width=10).pack(side="right", anchor="ne", pady=(0,4))

s_cols = ("Pavadinimas", "Tipas", "Kelias / nuoroda")
s_tree = ttk.Treeview(salt_lf, columns=s_cols, show="headings", height=7)
for c in s_cols:
    s_tree.heading(c, text=c)
    s_tree.column(c, width=180, anchor="w")

s_sample = [
    ("pirkimai 2024.xlsx", "Dokumentas", r"C:\docs\pirkimai.2024.xl..."),
    ("cvpis.lt",           "URL",        "https://cvpis.lt/..."),
    ("Mano Dokumen...",    "Aplankas",   r"C:\Users\Paulius\OneD..."),
]
for row in s_sample:
    s_tree.insert("", "end", values=row)

s_sb = ttk.Scrollbar(salt_lf, orient="vertical", command=s_tree.yview)
s_tree.configure(yscrollcommand=s_sb.set)
s_tree.pack(side="left", fill="both", expand=True)
s_sb.pack(side="right", fill="y")

build_login(page_nust).pack(fill="x", padx=4, pady=(0, 0))

# ═══════════════════════════════════════════════════════════════════════════
#  Puslapių perjungimo logika
# ═══════════════════════════════════════════════════════════════════════════
pages = {
    "pagrindinis": (page_main,  btn_pagrindinis),
    "eksper":      (page_eksper, btn_eksper),
    "nustatymai":  (page_nust,  btn_nustatymai),
}

def show_page(name):
    for key, (frame, btn) in pages.items():
        frame.pack_forget()
        btn.config(**NORMAL_BTN)
    frame, btn = pages[name]
    frame.pack(fill="both", expand=True)
    btn.config(**ACTIVE_BTN)

btn_pagrindinis.config(command=lambda: show_page("pagrindinis"))
btn_nustatymai.config( command=lambda: show_page("nustatymai"))
btn_eksper.config(     command=lambda: show_page("eksper"))

# Pradėti nuo pagrindinio lango
show_page("pagrindinis")

root.mainloop()

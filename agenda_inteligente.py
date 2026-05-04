"""
Agenda Inteligente — Interface Grafica
Rode com: python agenda_inteligente.py
"""

import json
import os
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date, timedelta
from collections import Counter

# ── Banco de dados ─────────────────────────────────────────────────────────
ARQUIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados", "agenda.json")

def _carregar():
    os.makedirs(os.path.dirname(ARQUIVO), exist_ok=True)
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def _salvar(agenda):
    os.makedirs(os.path.dirname(ARQUIVO), exist_ok=True)
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(agenda, f, ensure_ascii=False, indent=2)

def _prox_id(agenda):
    return max((i["id"] for i in agenda), default=0) + 1

# ── Paleta de cores ────────────────────────────────────────────────────────
C = {
    "fundo":      "#0F1923",
    "painel":     "#162030",
    "card":       "#1E2D3D",
    "borda":      "#2A3F54",
    "primaria":   "#00C9A7",
    "secundaria": "#0096C7",
    "acento":     "#FF6B6B",
    "amarelo":    "#FFD166",
    "texto":      "#E8F0F7",
    "subtexto":   "#7A9BBF",
    "alta":       "#FF6B6B",
    "media":      "#FFD166",
    "baixa":      "#00C9A7",
    "pendente":   "#FFD166",
    "concluido":  "#00C9A7",
    "cancelado":  "#7A9BBF",
}

# ── Janela de formulario reutilizavel ──────────────────────────────────────
class JanelaForm(tk.Toplevel):
    def __init__(self, parent, titulo, item=None, ao_salvar=None):
        super().__init__(parent)
        self.title(titulo)
        self.configure(bg=C["fundo"])
        self.resizable(False, False)
        self.ao_salvar = ao_salvar
        self.item = item

        # Centralizar
        self.update_idletasks()
        w, h = 480, 560
        x = (self.winfo_screenwidth()  - w) // 2
        y = (self.winfo_screenheight() - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")

        self._build(item)
        self.grab_set()

    def _campo(self, parent, label, row):
        tk.Label(parent, text=label, font=("Segoe UI", 9),
                 bg=C["painel"], fg=C["subtexto"]).grid(
            row=row*2, column=0, sticky="w", padx=16, pady=(10,2))
        var = tk.StringVar()
        e = tk.Entry(parent, textvariable=var,
                     font=("Segoe UI", 11),
                     bg=C["card"], fg=C["texto"],
                     insertbackground=C["primaria"],
                     relief="flat", bd=0)
        e.grid(row=row*2+1, column=0, sticky="ew", padx=16, pady=(0,2), ipady=7)
        return var

    def _build(self, item):
        # Cabecalho
        hdr = tk.Frame(self, bg=C["primaria"], height=6)
        hdr.pack(fill="x")

        tk.Label(self, text="Novo Compromisso" if not item else "Editar Compromisso",
                 font=("Segoe UI", 14, "bold"),
                 bg=C["fundo"], fg=C["texto"]).pack(pady=(16,4))

        painel = tk.Frame(self, bg=C["painel"])
        painel.pack(fill="both", expand=True, padx=20, pady=8)
        painel.columnconfigure(0, weight=1)

        self.v_titulo    = self._campo(painel, "Titulo *", 0)
        self.v_data      = self._campo(painel, "Data e Hora  (DD/MM/AAAA HH:MM) *", 1)
        self.v_local     = self._campo(painel, "Local", 2)
        self.v_obs       = self._campo(painel, "Observacoes", 3)

        # Prioridade
        tk.Label(painel, text="Prioridade",
                 font=("Segoe UI", 9), bg=C["painel"], fg=C["subtexto"]).grid(
            row=8, column=0, sticky="w", padx=16, pady=(10,2))
        self.v_prior = tk.StringVar(value="Media")
        pf = tk.Frame(painel, bg=C["painel"])
        pf.grid(row=9, column=0, sticky="w", padx=12)
        for txt, cor in [("Alta", C["alta"]), ("Media", C["media"]), ("Baixa", C["baixa"])]:
            tk.Radiobutton(pf, text=txt, variable=self.v_prior, value=txt,
                           bg=C["painel"], fg=cor,
                           selectcolor=C["card"],
                           activebackground=C["painel"],
                           font=("Segoe UI", 10, "bold")).pack(side="left", padx=8)

        # Categoria
        tk.Label(painel, text="Categoria",
                 font=("Segoe UI", 9), bg=C["painel"], fg=C["subtexto"]).grid(
            row=10, column=0, sticky="w", padx=16, pady=(10,2))
        self.v_cat = tk.StringVar(value="Outro")
        cats = ["Consulta", "Exame", "Reuniao", "Pessoal", "Outro"]
        cb = ttk.Combobox(painel, textvariable=self.v_cat,
                          values=cats, state="readonly",
                          font=("Segoe UI", 10))
        cb.grid(row=11, column=0, sticky="ew", padx=16, pady=(0,4), ipady=4)

        # Preencher se edicao
        if item:
            self.v_titulo.set(item.get("titulo", ""))
            try:
                dt = datetime.fromisoformat(item["data_hora"])
                self.v_data.set(dt.strftime("%d/%m/%Y %H:%M"))
            except Exception:
                pass
            self.v_local.set(item.get("local", ""))
            self.v_obs.set(item.get("observacoes", ""))
            self.v_prior.set(item.get("prioridade", "Media"))
            self.v_cat.set(item.get("categoria", "Outro"))

        # Botao salvar
        tk.Button(self, text="  SALVAR  ",
                  command=self._salvar,
                  font=("Segoe UI", 11, "bold"),
                  bg=C["primaria"], fg=C["fundo"],
                  activebackground=C["secundaria"],
                  relief="flat", cursor="hand2",
                  padx=20, pady=10).pack(pady=14)

    def _salvar(self):
        titulo = self.v_titulo.get().strip()
        data   = self.v_data.get().strip()
        if not titulo:
            messagebox.showerror("Campo obrigatorio", "O titulo e obrigatorio.", parent=self)
            return
        try:
            dt_iso = datetime.strptime(data, "%d/%m/%Y %H:%M").isoformat()
        except ValueError:
            messagebox.showerror("Data invalida",
                                 "Use o formato DD/MM/AAAA HH:MM\nExemplo: 25/12/2025 14:30",
                                 parent=self)
            return
        dados = {
            "titulo":      titulo,
            "data_hora":   dt_iso,
            "local":       self.v_local.get().strip(),
            "observacoes": self.v_obs.get().strip(),
            "prioridade":  self.v_prior.get(),
            "categoria":   self.v_cat.get(),
        }
        if self.ao_salvar:
            self.ao_salvar(dados)
        self.destroy()


# ── Aplicacao principal ────────────────────────────────────────────────────
class AgendaApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Agenda Inteligente")
        self.configure(bg=C["fundo"])
        self.geometry("950x620")
        self.minsize(800, 500)

        # Centralizar
        self.update_idletasks()
        x = (self.winfo_screenwidth()  - 950) // 2
        y = (self.winfo_screenheight() - 620) // 2
        self.geometry(f"950x620+{x}+{y}")

        self._filtro_status = ""
        self._filtro_prior  = ""
        self._build()
        self._carregar_lista()

    # ── Layout ──────────────────────────────────────────────────────────────
    def _build(self):
        # Barra lateral
        self.sidebar = tk.Frame(self, bg=C["painel"], width=200)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)
        self._build_sidebar()

        # Area principal
        self.area = tk.Frame(self, bg=C["fundo"])
        self.area.pack(side="right", fill="both", expand=True)
        self._build_area()

    def _build_sidebar(self):
        # Logo
        logo = tk.Frame(self.sidebar, bg=C["primaria"], pady=18)
        logo.pack(fill="x")
        tk.Label(logo, text="AGENDA",
                 font=("Segoe UI", 16, "bold"),
                 bg=C["primaria"], fg=C["fundo"]).pack()
        tk.Label(logo, text="INTELIGENTE",
                 font=("Segoe UI", 8),
                 bg=C["primaria"], fg=C["fundo"]).pack()

        # Filtros de status
        tk.Label(self.sidebar, text="FILTRAR POR STATUS",
                 font=("Segoe UI", 8),
                 bg=C["painel"], fg=C["subtexto"]).pack(pady=(18,4))

        filtros = [
            ("Todos",     "",          C["texto"]),
            ("Pendente",  "Pendente",  C["pendente"]),
            ("Concluido", "Concluido", C["concluido"]),
            ("Cancelado", "Cancelado", C["cancelado"]),
        ]
        for txt, val, cor in filtros:
            tk.Button(self.sidebar, text=txt,
                      font=("Segoe UI", 10),
                      bg=C["card"], fg=cor,
                      activebackground=C["borda"],
                      relief="flat", cursor="hand2",
                      pady=8,
                      command=lambda v=val: self._filtrar(v)
                      ).pack(fill="x", padx=12, pady=2)

        # Filtros de prioridade
        tk.Label(self.sidebar, text="FILTRAR POR PRIORIDADE",
                 font=("Segoe UI", 8),
                 bg=C["painel"], fg=C["subtexto"]).pack(pady=(18,4))

        for txt, val, cor in [
            ("Todas",  "",      C["texto"]),
            ("Alta",   "Alta",  C["alta"]),
            ("Media",  "Media", C["media"]),
            ("Baixa",  "Baixa", C["baixa"]),
        ]:
            tk.Button(self.sidebar, text=txt,
                      font=("Segoe UI", 10),
                      bg=C["card"], fg=cor,
                      activebackground=C["borda"],
                      relief="flat", cursor="hand2",
                      pady=8,
                      command=lambda v=val: self._filtrar_prior(v)
                      ).pack(fill="x", padx=12, pady=2)

        # Versao
        tk.Label(self.sidebar, text="v2.0.0",
                 font=("Segoe UI", 8),
                 bg=C["painel"], fg=C["borda"]).pack(side="bottom", pady=8)

    def _build_area(self):
        # Barra superior
        top = tk.Frame(self.area, bg=C["painel"], pady=12)
        top.pack(fill="x")

        tk.Label(top, text="Meus Compromissos",
                 font=("Segoe UI", 15, "bold"),
                 bg=C["painel"], fg=C["texto"]).pack(side="left", padx=20)

        # Busca
        self.v_busca = tk.StringVar()
        self.v_busca.trace("w", lambda *a: self._carregar_lista())
        busca = tk.Entry(top, textvariable=self.v_busca,
                         font=("Segoe UI", 10),
                         bg=C["card"], fg=C["texto"],
                         insertbackground=C["primaria"],
                         relief="flat", bd=0, width=22)
        busca.pack(side="right", padx=(0,8), ipady=6)
        tk.Label(top, text="Buscar:",
                 font=("Segoe UI", 10),
                 bg=C["painel"], fg=C["subtexto"]).pack(side="right", padx=(12,4))

        # Botao novo
        tk.Button(top, text="  + NOVO  ",
                  command=self._novo,
                  font=("Segoe UI", 10, "bold"),
                  bg=C["primaria"], fg=C["fundo"],
                  activebackground=C["secundaria"],
                  relief="flat", cursor="hand2",
                  padx=8, pady=6).pack(side="right", padx=8)

        # Cards dos compromissos (com scroll)
        container = tk.Frame(self.area, bg=C["fundo"])
        container.pack(fill="both", expand=True)

        canvas = tk.Canvas(container, bg=C["fundo"],
                           highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical",
                                  command=canvas.yview)
        self.lista_frame = tk.Frame(canvas, bg=C["fundo"])

        self.lista_frame.bind("<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=self.lista_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Scroll com mouse
        canvas.bind_all("<MouseWheel>",
            lambda e: canvas.yview_scroll(-1*(e.delta//120), "units"))

        self.canvas = canvas

        # Rodape com estatisticas
        self.rodape = tk.Frame(self.area, bg=C["painel"], pady=8)
        self.rodape.pack(fill="x", side="bottom")
        self.v_stats = tk.StringVar()
        tk.Label(self.rodape, textvariable=self.v_stats,
                 font=("Segoe UI", 9),
                 bg=C["painel"], fg=C["subtexto"]).pack()

    # ── Carrega e exibe os cards ─────────────────────────────────────────────
    def _carregar_lista(self, *_):
        for w in self.lista_frame.winfo_children():
            w.destroy()

        agenda   = _carregar()
        busca    = self.v_busca.get().lower()
        hoje     = date.today()
        exibidos = []

        for item in sorted(agenda, key=lambda x: x.get("data_hora", "")):
            # Filtros
            if self._filtro_status and item.get("status") != self._filtro_status:
                continue
            if self._filtro_prior and item.get("prioridade") != self._filtro_prior:
                continue
            if busca:
                texto = (item.get("titulo","") + item.get("local","") +
                         item.get("observacoes","") + item.get("categoria","")).lower()
                if busca not in texto:
                    continue
            exibidos.append(item)

        if not exibidos:
            tk.Label(self.lista_frame,
                     text="\n\nNenhum compromisso encontrado.",
                     font=("Segoe UI", 13),
                     bg=C["fundo"], fg=C["subtexto"]).pack(pady=40)
        else:
            for item in exibidos:
                self._card(item, hoje)

        # Estatisticas no rodape
        total     = len(agenda)
        pendentes = sum(1 for i in agenda if i.get("status") == "Pendente")
        hoje_qt   = sum(1 for i in agenda
                        if i.get("status") == "Pendente" and self._e_hoje(i))
        self.v_stats.set(
            f"Total: {total}   |   Pendentes: {pendentes}"
            f"   |   Hoje: {hoje_qt}   |   Exibindo: {len(exibidos)}"
        )

    def _e_hoje(self, item):
        try:
            return datetime.fromisoformat(item["data_hora"]).date() == date.today()
        except Exception:
            return False

    def _card(self, item, hoje):
        cor_prior = {
            "Alta": C["alta"], "Media": C["media"], "Baixa": C["baixa"]
        }.get(item.get("prioridade",""), C["subtexto"])

        cor_status = {
            "Pendente":  C["pendente"],
            "Concluido": C["concluido"],
            "Cancelado": C["cancelado"],
        }.get(item.get("status",""), C["subtexto"])

        # Data formatada
        try:
            dt    = datetime.fromisoformat(item["data_hora"])
            ds    = dt.strftime("%d/%m/%Y  %H:%M")
            delta = (dt.date() - hoje).days
            if delta == 0:
                ds += "   << HOJE >>"
            elif delta == 1:
                ds += "   (Amanha)"
            elif delta < 0:
                ds += f"   (ha {-delta} dias)"
            elif delta <= 7:
                ds += f"   (em {delta} dias)"
        except Exception:
            ds = item.get("data_hora", "?")

        # Card
        card = tk.Frame(self.lista_frame, bg=C["card"],
                        highlightbackground=C["borda"],
                        highlightthickness=1)
        card.pack(fill="x", padx=16, pady=6)

        # Barra colorida lateral (prioridade)
        barra = tk.Frame(card, bg=cor_prior, width=5)
        barra.pack(side="left", fill="y")

        corpo = tk.Frame(card, bg=C["card"], pady=10, padx=14)
        corpo.pack(side="left", fill="both", expand=True)

        # Linha 1: titulo + status
        linha1 = tk.Frame(corpo, bg=C["card"])
        linha1.pack(fill="x")
        tk.Label(linha1,
                 text=item.get("titulo", "Sem titulo"),
                 font=("Segoe UI", 12, "bold"),
                 bg=C["card"], fg=C["texto"],
                 anchor="w").pack(side="left")
        tk.Label(linha1,
                 text=item.get("status",""),
                 font=("Segoe UI", 8, "bold"),
                 bg=cor_status, fg=C["fundo"],
                 padx=8, pady=2).pack(side="right", padx=(0,4))

        # Linha 2: data
        tk.Label(corpo, text=ds,
                 font=("Segoe UI", 9),
                 bg=C["card"], fg=C["subtexto"],
                 anchor="w").pack(fill="x")

        # Linha 3: local e categoria
        detalhes = []
        if item.get("local"):
            detalhes.append("Local: " + item["local"])
        if item.get("categoria"):
            detalhes.append("Cat: " + item["categoria"])
        if detalhes:
            tk.Label(corpo, text="   ".join(detalhes),
                     font=("Segoe UI", 9),
                     bg=C["card"], fg=C["subtexto"],
                     anchor="w").pack(fill="x")

        if item.get("observacoes"):
            tk.Label(corpo, text="Obs: " + item["observacoes"],
                     font=("Segoe UI", 9, "italic"),
                     bg=C["card"], fg=C["subtexto"],
                     anchor="w").pack(fill="x")

        # Botoes de acao
        btn_area = tk.Frame(card, bg=C["card"], padx=8)
        btn_area.pack(side="right", fill="y")

        botoes = [
            ("Editar",    C["secundaria"], lambda i=item: self._editar(i)),
            ("Concluir",  C["concluido"],  lambda i=item: self._mudar_status(i, "Concluido")),
            ("Cancelar",  C["cancelado"],  lambda i=item: self._mudar_status(i, "Cancelado")),
            ("Excluir",   C["alta"],       lambda i=item: self._excluir(i)),
        ]
        for txt, cor, cmd in botoes:
            tk.Button(btn_area, text=txt,
                      command=cmd,
                      font=("Segoe UI", 8),
                      bg=C["painel"], fg=cor,
                      activebackground=C["borda"],
                      relief="flat", cursor="hand2",
                      padx=8, pady=3).pack(fill="x", pady=2)

    # ── Acoes ───────────────────────────────────────────────────────────────
    def _filtrar(self, status):
        self._filtro_status = status
        self._carregar_lista()

    def _filtrar_prior(self, prior):
        self._filtro_prior = prior
        self._carregar_lista()

    def _novo(self):
        def salvar(dados):
            agenda = _carregar()
            dados["id"]        = _prox_id(agenda)
            dados["status"]    = "Pendente"
            dados["criado_em"] = datetime.now().isoformat()
            agenda.append(dados)
            _salvar(agenda)
            self._carregar_lista()
        JanelaForm(self, "Novo Compromisso", ao_salvar=salvar)

    def _editar(self, item):
        def salvar(dados):
            agenda = _carregar()
            for i, it in enumerate(agenda):
                if it["id"] == item["id"]:
                    agenda[i].update(dados)
                    break
            _salvar(agenda)
            self._carregar_lista()
        JanelaForm(self, "Editar Compromisso", item=item, ao_salvar=salvar)

    def _mudar_status(self, item, novo):
        agenda = _carregar()
        for it in agenda:
            if it["id"] == item["id"]:
                it["status"] = novo
                break
        _salvar(agenda)
        self._carregar_lista()

    def _excluir(self, item):
        confirmar = messagebox.askyesno(
            "Confirmar exclusao",
            f"Excluir '{item['titulo']}'?"
        )
        if confirmar:
            agenda = _carregar()
            _salvar([i for i in agenda if i["id"] != item["id"]])
            self._carregar_lista()


# ── Ponto de entrada ────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = AgendaApp()
    app.mainloop()
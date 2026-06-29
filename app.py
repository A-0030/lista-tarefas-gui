"""
Gerador de Senhas - Interface Gráfica
----------------------------------------
Gera senhas aleatórias e seguras com opções configuráveis
(maiúsculas, minúsculas, números e símbolos), além de um
indicador simples de força da senha.

Construído com Tkinter + módulo `secrets` (mais seguro que `random`
para geração de senhas, pois usa uma fonte de aleatoriedade
criptograficamente segura).
"""

import secrets
import string
import tkinter as tk
from tkinter import font as tkfont

# --------------------------------------------------------------------------- #
# Lógica de negócio
# --------------------------------------------------------------------------- #


def gerar_senha(
    comprimento: int,
    usar_maiusculas: bool = True,
    usar_minusculas: bool = True,
    usar_numeros: bool = True,
    usar_simbolos: bool = True,
) -> str:
    """Gera uma senha aleatória segura com base nas opções escolhidas.

    Garante que pelo menos um caractere de cada categoria selecionada
    apareça na senha (quando o comprimento permitir).
    """
    if comprimento < 1:
        raise ValueError("O comprimento deve ser maior que zero.")

    categorias = []
    if usar_maiusculas:
        categorias.append(string.ascii_uppercase)
    if usar_minusculas:
        categorias.append(string.ascii_lowercase)
    if usar_numeros:
        categorias.append(string.digits)
    if usar_simbolos:
        categorias.append(string.punctuation)

    if not categorias:
        raise ValueError("Selecione ao menos um tipo de caractere.")

    alfabeto = "".join(categorias)

    # Garante representação de cada categoria selecionada (até o limite do comprimento)
    senha = [secrets.choice(categoria) for categoria in categorias[:comprimento]]
    while len(senha) < comprimento:
        senha.append(secrets.choice(alfabeto))

    secrets.SystemRandom().shuffle(senha)
    return "".join(senha)


def avaliar_forca(senha: str) -> str:
    """Retorna uma avaliação simples da força da senha: Fraca, Média ou Forte."""
    pontos = 0
    if len(senha) >= 8:
        pontos += 1
    if len(senha) >= 12:
        pontos += 1
    if any(c.isupper() for c in senha) and any(c.islower() for c in senha):
        pontos += 1
    if any(c.isdigit() for c in senha):
        pontos += 1
    if any(c in string.punctuation for c in senha):
        pontos += 1

    if pontos <= 2:
        return "Fraca"
    if pontos <= 4:
        return "Média"
    return "Forte"


# --------------------------------------------------------------------------- #
# Interface gráfica
# --------------------------------------------------------------------------- #


class GeradorSenhasApp(tk.Tk):
    COR_FUNDO = "#101820"
    COR_CARTAO = "#1c2733"
    COR_TEXTO = "#f4f4f6"
    COR_DESTAQUE = "#00c9a7"

    CORES_FORCA = {"Fraca": "#ff6b6b", "Média": "#ffb84d", "Forte": "#00c9a7"}

    def __init__(self):
        super().__init__()
        self.title("Gerador de Senhas")
        self.resizable(False, False)
        self.configure(bg=self.COR_FUNDO, padx=24, pady=24)

        self.fonte_senha = tkfont.Font(family="Consolas", size=14, weight="bold")

        self.var_comprimento = tk.IntVar(value=16)
        self.var_maiusculas = tk.BooleanVar(value=True)
        self.var_minusculas = tk.BooleanVar(value=True)
        self.var_numeros = tk.BooleanVar(value=True)
        self.var_simbolos = tk.BooleanVar(value=True)

        self._montar_interface()
        self._ao_gerar()  # já mostra uma senha ao abrir

    def _montar_interface(self):
        tk.Label(
            self,
            text="🔐 Gerador de Senhas",
            font=("Segoe UI", 16, "bold"),
            bg=self.COR_FUNDO,
            fg=self.COR_TEXTO,
        ).grid(row=0, column=0, columnspan=2, pady=(0, 16))

        # Campo de senha gerada
        self.campo_senha = tk.Entry(
            self,
            font=self.fonte_senha,
            width=28,
            justify="center",
            state="readonly",
            readonlybackground=self.COR_CARTAO,
            fg=self.COR_DESTAQUE,
            relief="flat",
        )
        self.campo_senha.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 8))

        self.label_forca = tk.Label(
            self, text="", bg=self.COR_FUNDO, font=("Segoe UI", 10, "bold")
        )
        self.label_forca.grid(row=2, column=0, columnspan=2, pady=(0, 16))

        # Comprimento
        tk.Label(
            self, text="Comprimento:", bg=self.COR_FUNDO, fg=self.COR_TEXTO
        ).grid(row=3, column=0, sticky="w")
        self.label_comprimento = tk.Label(
            self, text=str(self.var_comprimento.get()), bg=self.COR_FUNDO, fg=self.COR_TEXTO
        )
        self.label_comprimento.grid(row=3, column=1, sticky="e")

        slider_comprimento = tk.Scale(
            self,
            from_=4,
            to=64,
            orient="horizontal",
            variable=self.var_comprimento,
            showvalue=False,
            bg=self.COR_FUNDO,
            fg=self.COR_TEXTO,
            highlightthickness=0,
            troughcolor=self.COR_CARTAO,
            command=lambda v: self.label_comprimento.config(text=str(v)),
        )
        slider_comprimento.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(0, 12))

        # Checkboxes de opções
        opcoes = [
            ("Letras maiúsculas (A-Z)", self.var_maiusculas),
            ("Letras minúsculas (a-z)", self.var_minusculas),
            ("Números (0-9)", self.var_numeros),
            ("Símbolos (!@#$...)", self.var_simbolos),
        ]
        for i, (texto, variavel) in enumerate(opcoes):
            tk.Checkbutton(
                self,
                text=texto,
                variable=variavel,
                bg=self.COR_FUNDO,
                fg=self.COR_TEXTO,
                selectcolor=self.COR_CARTAO,
                activebackground=self.COR_FUNDO,
                activeforeground=self.COR_TEXTO,
                anchor="w",
            ).grid(row=5 + i, column=0, columnspan=2, sticky="w")

        # Botões
        tk.Button(
            self,
            text="Gerar nova senha",
            command=self._ao_gerar,
            relief="flat",
            bg=self.COR_DESTAQUE,
            fg="#0a0a0a",
            font=("Segoe UI", 11, "bold"),
        ).grid(row=10, column=0, columnspan=2, sticky="ew", pady=(16, 8))

        tk.Button(
            self,
            text="Copiar para a área de transferência",
            command=self._ao_copiar,
            relief="flat",
            bg=self.COR_CARTAO,
            fg=self.COR_TEXTO,
        ).grid(row=11, column=0, columnspan=2, sticky="ew")

        self.label_status = tk.Label(self, text="", bg=self.COR_FUNDO, fg=self.COR_DESTAQUE)
        self.label_status.grid(row=12, column=0, columnspan=2, pady=(8, 0))

    def _ao_gerar(self):
        try:
            senha = gerar_senha(
                comprimento=self.var_comprimento.get(),
                usar_maiusculas=self.var_maiusculas.get(),
                usar_minusculas=self.var_minusculas.get(),
                usar_numeros=self.var_numeros.get(),
                usar_simbolos=self.var_simbolos.get(),
            )
        except ValueError as erro:
            self.label_status.config(text=f"⚠️ {erro}", fg="#ff6b6b")
            return

        self.campo_senha.config(state="normal")
        self.campo_senha.delete(0, tk.END)
        self.campo_senha.insert(0, senha)
        self.campo_senha.config(state="readonly")

        forca = avaliar_forca(senha)
        self.label_forca.config(text=f"Força: {forca}", fg=self.CORES_FORCA[forca])
        self.label_status.config(text="")

    def _ao_copiar(self):
        senha = self.campo_senha.get()
        if not senha:
            return
        self.clipboard_clear()
        self.clipboard_append(senha)
        self.label_status.config(text="✅ Senha copiada!", fg=self.COR_DESTAQUE)


if __name__ == "__main__":
    app = GeradorSenhasApp()
    app.mainloop()

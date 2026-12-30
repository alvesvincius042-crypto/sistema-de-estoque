"""Interface gráfica do Sistema de Estoque."""

import tkinter as tk
from tkinter import messagebox, ttk

import mysql.connector

import banco
from validacao import (
    formatar_preco,
    validar_nome,
    validar_preco,
    validar_quantidade,
)


class SistemaEstoque(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Estoque")
        self.geometry("760x560")
        self.minsize(680, 480)

        self.produtos = {}  # id -> (nome, quantidade, preço)
        self.id_selecionado = None

        self.criar_formulario()
        self.criar_busca()
        self.criar_tabela()
        self.carregar_produtos()

    # ---------- Montagem da tela ----------

    def criar_formulario(self):
        tk.Label(
            self, text="CONTROLE DE ESTOQUE", font=("Arial", 20, "bold")
        ).pack(pady=(20, 10))

        quadro = tk.Frame(self)
        quadro.pack(fill="x", padx=20)
        quadro.columnconfigure(0, weight=3)
        quadro.columnconfigure((1, 2), weight=1)

        self.campo_nome = self.criar_campo(quadro, "Nome do produto", 0)
        self.campo_quantidade = self.criar_campo(quadro, "Quantidade", 1)
        self.campo_preco = self.criar_campo(quadro, "Preço (R$)", 2)

        botoes = tk.Frame(self)
        botoes.pack(pady=12)
        self.criar_botao(botoes, "Cadastrar", self.cadastrar, "#198754")
        self.criar_botao(botoes, "Salvar edição", self.atualizar, "#0d6efd")
        self.criar_botao(botoes, "Excluir", self.excluir, "#dc3545")
        self.criar_botao(botoes, "Limpar", self.limpar_formulario, "#6c757d")

    def criar_campo(self, quadro, texto, coluna):
        tk.Label(quadro, text=texto).grid(row=0, column=coluna, sticky="w", padx=4)
        campo = tk.Entry(quadro)
        campo.grid(row=1, column=coluna, sticky="ew", padx=4, ipady=3)
        return campo

    def criar_botao(self, quadro, texto, comando, cor):
        tk.Button(
            quadro, text=texto, command=comando, width=14, bg=cor, fg="white"
        ).pack(side="left", padx=5)

    def criar_busca(self):
        quadro = tk.Frame(self)
        quadro.pack(fill="x", padx=24)
        tk.Label(quadro, text="Buscar por nome:").pack(side="left")
        self.campo_busca = tk.Entry(quadro)
        self.campo_busca.pack(side="left", fill="x", expand=True, padx=8, ipady=2)
        self.campo_busca.bind("<Return>", lambda evento: self.carregar_produtos())
        tk.Button(
            quadro, text="Buscar", command=self.carregar_produtos, width=10
        ).pack(side="left")

    def criar_tabela(self):
        quadro = tk.Frame(self)
        quadro.pack(fill="both", expand=True, padx=24, pady=(12, 20))

        self.tabela = ttk.Treeview(
            quadro,
            columns=("nome", "quantidade", "preco"),
            show="headings",
            selectmode="browse",
        )
        self.tabela.heading("nome", text="Produto")
        self.tabela.heading("quantidade", text="Quantidade")
        self.tabela.heading("preco", text="Preço")
        self.tabela.column("nome", width=360)
        self.tabela.column("quantidade", width=110, anchor="center")
        self.tabela.column("preco", width=140, anchor="e")

        barra = ttk.Scrollbar(quadro, command=self.tabela.yview)
        self.tabela.configure(yscrollcommand=barra.set)
        barra.pack(side="right", fill="y")
        self.tabela.pack(side="left", fill="both", expand=True)
        self.tabela.bind("<<TreeviewSelect>>", self.preencher_formulario)

    # ---------- Ações ----------

    def executar(self, acao, *dados):
        """Executa uma ação no banco. Devolve True se ela deu certo."""
        try:
            acao(*dados)
            return True
        except (mysql.connector.Error, FileNotFoundError) as erro:
            messagebox.showerror("Erro no banco", str(erro))
            return False

    def ler_formulario(self):
        """Devolve os dados validados ou None se houver algum erro."""
        try:
            return (
                validar_nome(self.campo_nome.get()),
                validar_quantidade(self.campo_quantidade.get()),
                validar_preco(self.campo_preco.get()),
            )
        except ValueError as erro:
            messagebox.showwarning("Atenção", str(erro))
            return None

    def cadastrar(self):
        dados = self.ler_formulario()
        if dados and self.executar(banco.cadastrar, *dados):
            self.limpar_formulario()
            self.carregar_produtos()
            messagebox.showinfo("Sucesso", "Produto cadastrado!")

    def atualizar(self):
        if self.id_selecionado is None:
            messagebox.showwarning("Atenção", "Selecione um produto na tabela.")
            return
        dados = self.ler_formulario()
        if dados and self.executar(banco.atualizar, self.id_selecionado, *dados):
            self.limpar_formulario()
            self.carregar_produtos()
            messagebox.showinfo("Sucesso", "Produto atualizado!")

    def excluir(self):
        if self.id_selecionado is None:
            messagebox.showwarning("Atenção", "Selecione um produto na tabela.")
            return
        nome = self.produtos[self.id_selecionado][0]
        if not messagebox.askyesno("Confirmar", f"Excluir o produto '{nome}'?"):
            return
        if self.executar(banco.excluir, self.id_selecionado):
            self.limpar_formulario()
            self.carregar_produtos()

    def carregar_produtos(self):
        self.executar(self.preencher_tabela)

    def preencher_tabela(self):
        produtos = banco.listar(self.campo_busca.get().strip())
        self.limpar_formulario()
        self.tabela.delete(*self.tabela.get_children())
        self.produtos = {}
        for id_produto, nome, quantidade, preco in produtos:
            self.produtos[id_produto] = (nome, quantidade, preco)
            self.tabela.insert(
                "", "end", iid=str(id_produto),
                values=(nome, quantidade, formatar_preco(preco)),
            )

    def preencher_formulario(self, evento=None):
        selecao = self.tabela.selection()
        if not selecao:
            return
        self.apagar_campos()
        self.id_selecionado = int(selecao[0])
        nome, quantidade, preco = self.produtos[self.id_selecionado]
        self.campo_nome.insert(0, nome)
        self.campo_quantidade.insert(0, quantidade)
        self.campo_preco.insert(0, f"{preco:.2f}".replace(".", ","))

    def limpar_formulario(self):
        self.tabela.selection_set(())
        self.apagar_campos()

    def apagar_campos(self):
        self.id_selecionado = None
        for campo in (self.campo_nome, self.campo_quantidade, self.campo_preco):
            campo.delete(0, tk.END)


if __name__ == "__main__":
    SistemaEstoque().mainloop()

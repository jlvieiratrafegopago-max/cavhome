import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import pandas as pd
import os
from datetime import datetime

BASE_DIR = r'C:\Users\User\Desktop\cav_home'
DB_PATH = os.path.join(BASE_DIR, 'estoque_loja.db')
CSV_PATH = os.path.join(BASE_DIR, 'Tabela_Produtos_V2.csv')

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Estoque Profissional - CavHome")
        self.geometry("1200x800")

        if not os.path.exists(DB_PATH):
            self.inicializar_banco()

        self.lbl_lucro_total = ctk.CTkLabel(self, text="Lucro Total Acumulado: R$ 0.00", font=("Arial", 22, "bold"), text_color="#2CC985")
        self.lbl_lucro_total.pack(pady=15)

        self.frame_input = ctk.CTkFrame(self)
        self.frame_input.pack(pady=10, padx=20, fill="x")

        self.entry_cod = ctk.CTkEntry(self.frame_input, placeholder_text="Código")
        self.entry_cod.grid(row=0, column=0, padx=10, pady=10)
        self.entry_qtd = ctk.CTkEntry(self.frame_input, placeholder_text="Qtd")
        self.entry_qtd.grid(row=0, column=1, padx=10, pady=10)
        self.entry_revenda = ctk.CTkEntry(self.frame_input, placeholder_text="Vlr Revenda")
        self.entry_revenda.grid(row=0, column=2, padx=10, pady=10)
        
        self.btn_venda = ctk.CTkButton(self.frame_input, text="Confirmar Venda", command=self.registrar_venda)
        self.btn_venda.grid(row=0, column=3, padx=10, pady=10)
        
        self.btn_historico = ctk.CTkButton(self.frame_input, text="Ver Histórico", command=self.abrir_historico, fg_color="gray")
        self.btn_historico.grid(row=0, column=4, padx=10, pady=10)

        self.btn_import = ctk.CTkButton(self.frame_input, text="Importar CSV", command=self.importar_csv, fg_color="green")
        self.btn_import.grid(row=0, column=5, padx=10, pady=10)

        self.tree = ttk.Treeview(self, columns=("Cod", "Desc", "Qtd", "V.Unit", "V.Total", "Revenda", "Lucro"), show="headings")
        for col in ("Cod", "Desc", "Qtd", "V.Unit", "V.Total", "Revenda", "Lucro"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.pack(pady=10, padx=20, fill="both", expand=True)
        
        self.atualizar_tabela()

    def inicializar_banco(self):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE produtos (id TEXT PRIMARY KEY, descricao TEXT, quantidade INTEGER, v_unit REAL, v_total REAL, revenda REAL, lucro REAL)''')
        cursor.execute('''CREATE TABLE historico_vendas (id INTEGER PRIMARY KEY AUTOINCREMENT, cod_prod TEXT, qtd INTEGER, valor_unit REAL, data TEXT)''')
        conn.commit()
        conn.close()

    def importar_csv(self):
        caminho = filedialog.askopenfilename(filetypes=[("Arquivos CSV", "*.csv")])
        if not caminho: return
        try:
            df = pd.read_csv(caminho, sep=';')
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            for _, row in df.iterrows():
                cursor.execute('INSERT OR REPLACE INTO produtos VALUES (?, ?, ?, ?, ?, 0, 0)', 
                               (str(row['cod.prod']), str(row['descrição']), int(row['qtde']), float(row['v-unitario']), float(row['v-total'])))
            conn.commit()
            conn.close()
            self.atualizar_tabela()
            messagebox.showinfo("Sucesso", "Dados importados!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro na importação: {e}")

    def registrar_venda(self):
        cod = self.entry_cod.get()
        try:
            qtd = int(self.entry_qtd.get())
            revenda = float(self.entry_revenda.get())
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute('SELECT quantidade, v_unit FROM produtos WHERE id = ?', (cod,))
            resultado = cursor.fetchone()
            if not resultado:
                messagebox.showerror("Erro", "Produto não encontrado!"); conn.close(); return
            estoque_atual, custo_unit = resultado
            if qtd > estoque_atual:
                messagebox.showwarning("Aviso", "Estoque insuficiente!"); conn.close(); return
            novo_estoque = estoque_atual - qtd
            lucro_venda = (qtd * revenda) - (qtd * custo_unit)
            cursor.execute('UPDATE produtos SET quantidade = ?, revenda = ?, lucro = lucro + ? WHERE id = ?', 
                           (novo_estoque, revenda, lucro_venda, cod))
            cursor.execute('INSERT INTO historico_vendas (cod_prod, qtd, valor_unit, data) VALUES (?, ?, ?, ?)', 
                           (cod, qtd, revenda, datetime.now().strftime("%d/%m/%Y %H:%M:%S")))
            conn.commit(); conn.close()
            self.atualizar_tabela()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {e}")

    def abrir_historico(self):
        janela_hist = ctk.CTkToplevel(self)
        janela_hist.title("Histórico de Vendas"); janela_hist.geometry("600x400")
        tree_hist = ttk.Treeview(janela_hist, columns=("ID", "Cod", "Qtd", "Valor", "Data"), show="headings")
        for col in ("ID", "Cod", "Qtd", "Valor", "Data"):
            tree_hist.heading(col, text=col); tree_hist.column(col, width=100)
        tree_hist.pack(pady=20, padx=20, fill="both", expand=True)
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM historico_vendas ORDER BY id DESC')
        for row in cursor.fetchall(): tree_hist.insert("", "end", values=row)
        conn.close()

    def atualizar_tabela(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT id, descricao, quantidade, v_unit, v_total, revenda, lucro FROM produtos')
        lucro_geral = 0
        for row in cursor.fetchall():
            dados = (row[0], row[1], row[2], round(row[3], 2), round(row[4], 2), round(row[5], 2), round(row[6], 2))
            self.tree.insert("", "end", values=dados); lucro_geral += row[6]
        self.lbl_lucro_total.configure(text=f"Lucro Total Acumulado: R$ {lucro_geral:.2f}")
        conn.close()

if __name__ == "__main__":
    app = App()
    app.mainloop()
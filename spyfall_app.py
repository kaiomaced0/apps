import tkinter as tk
from tkinter import messagebox
import random

class SpyfallApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Spyfall Game")
        self.root.geometry("500x400")
        self.root.configure(bg="#2c3e50")
        
        # Lista de lugares
        self.lugares = [
            "Avião", "Banco", "Praia", "Cassino", "Catedral",
            "Circo", "Corporação", "Cruzeiro", "Embaixada", "Estação de Trem",
            "Escola", "Fábrica", "Hospital", "Hotel", "Base Militar",
            "Estação Espacial", "Navio Pirata", "Delegacia de Polícia",
            "Restaurante", "Universidade", "Supermercado", "Teatro",
            "Parque de Diversões", "Submarino", "Cinema", "Zoológico", "Biblioteca", "Museu de Arte", "Canteiro de Obras", "Estúdio de TV",
      "Posto de Gasolina", "Casamento", "Academia", "Laboratório Científico", "Cemitério",
      "Parque Aquático", "Estação de Esqui", "Vulcão", "Convenção de Quadrinhos", "Fazenda",
      "Mina de Carvão", "Tribunal", "Castelo Medieval", "Boate", "Oficina Mecânica",
      "Vinícola", "Parque Nacional", "Ilha Deserta", "Feira Livre", "Estufa",
      "Shopping Center", "Asilo", "Acampamento na Floresta", "Salão de Beleza", "Pet Shop",
      "Pântano", "Festa de Aniversário Infantil", "Garagem", "Estádio de Futebol", "Metrô",
      "Caverna", "Observatório Astronômico", "Loja de Doces", "Jardim Botânico", "Palácio Presidencial",
      "Galeria de Esgoto", "Mercado de Pulgas", "Pista de Corrida", "Boliche", "Centro de Reciclagem",
      "Loja de Brinquedos", "Navio de Carga", "Torre de Controle de Voo", "Haras", "Santuário de Vida Selvagem"
        ]
        
        self.jogadores_total = 0
        self.spyfalls_total = 0
        self.jogador_atual = 0
        self.lugar_escolhido = ""
        self.papeis = []
        self.partida_gerada = False
        
        self.criar_tela_inicial()
    
    def criar_tela_inicial(self):
        # Limpar janela
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Título
        titulo = tk.Label(
            self.root,
            text="🕵️ SPYFALL 🕵️",
            font=("Arial", 32, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        titulo.pack(pady=30)
        
        # Frame para inputs
        frame_inputs = tk.Frame(self.root, bg="#2c3e50")
        frame_inputs.pack(pady=20)
        
        # Número de jogadores
        label_jogadores = tk.Label(
            frame_inputs,
            text="Número de Jogadores:",
            font=("Arial", 14),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        label_jogadores.grid(row=0, column=0, padx=10, pady=10, sticky="e")
        
        self.entry_jogadores = tk.Entry(frame_inputs, font=("Arial", 14), width=10)
        self.entry_jogadores.grid(row=0, column=1, padx=10, pady=10)
        self.entry_jogadores.insert(0, "5")
        
        # Número de Spyfalls
        label_spyfalls = tk.Label(
            frame_inputs,
            text="Número de Spyfalls:",
            font=("Arial", 14),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        label_spyfalls.grid(row=1, column=0, padx=10, pady=10, sticky="e")
        
        self.entry_spyfalls = tk.Entry(frame_inputs, font=("Arial", 14), width=10)
        self.entry_spyfalls.grid(row=1, column=1, padx=10, pady=10)
        self.entry_spyfalls.insert(0, "1")
        
        # Botão gerar partida
        btn_gerar = tk.Button(
            self.root,
            text="🎮 GERAR PARTIDA",
            font=("Arial", 16, "bold"),
            bg="#27ae60",
            fg="white",
            command=self.gerar_partida,
            cursor="hand2",
            padx=20,
            pady=10
        )
        btn_gerar.pack(pady=30)
    
    def gerar_partida(self):
        try:
            self.jogadores_total = int(self.entry_jogadores.get())
            self.spyfalls_total = int(self.entry_spyfalls.get())
            
            if self.jogadores_total < 3:
                messagebox.showerror("Erro", "Precisa de pelo menos 3 jogadores!")
                return
            
            if self.spyfalls_total >= self.jogadores_total:
                messagebox.showerror("Erro", "Número de Spyfalls deve ser menor que o total de jogadores!")
                return
            
            if self.spyfalls_total < 1:
                messagebox.showerror("Erro", "Precisa de pelo menos 1 Spyfall!")
                return
            
            # Escolher lugar aleatório
            self.lugar_escolhido = random.choice(self.lugares)
            
            # Criar lista de papéis
            self.papeis = ["Spyfall"] * self.spyfalls_total + [self.lugar_escolhido] * (self.jogadores_total - self.spyfalls_total)
            random.shuffle(self.papeis)
            
            self.jogador_atual = 0
            self.partida_gerada = True
            
            self.mostrar_tela_jogador()
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira números válidos!")
    
    def mostrar_tela_jogador(self):
        # Limpar janela
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Título
        titulo = tk.Label(
            self.root,
            text="🕵️ SPYFALL 🕵️",
            font=("Arial", 24, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        titulo.pack(pady=20)
        
        # Info da partida
        info = tk.Label(
            self.root,
            text=f"Jogadores: {self.jogadores_total} | Spyfalls: {self.spyfalls_total}",
            font=("Arial", 12),
            bg="#2c3e50",
            fg="#95a5a6"
        )
        info.pack(pady=5)
        
        # Botão visualizar jogador
        btn_visualizar = tk.Button(
            self.root,
            text=f"👁️ VISUALIZAR JOGADOR {self.jogador_atual + 1}",
            font=("Arial", 16, "bold"),
            bg="#3498db",
            fg="white",
            command=self.revelar_papel,
            cursor="hand2",
            padx=20,
            pady=15
        )
        btn_visualizar.pack(pady=50)
        
        # Botão nova partida
        btn_nova = tk.Button(
            self.root,
            text="🔄 Nova Partida",
            font=("Arial", 12),
            bg="#e74c3c",
            fg="white",
            command=self.criar_tela_inicial,
            cursor="hand2",
            padx=15,
            pady=8
        )
        btn_nova.pack(pady=10)
    
    def revelar_papel(self):
        # Limpar janela
        for widget in self.root.winfo_children():
            widget.destroy()
        
        papel = self.papeis[self.jogador_atual]
        
        # Título
        titulo = tk.Label(
            self.root,
            text=f"JOGADOR {self.jogador_atual + 1}",
            font=("Arial", 24, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        titulo.pack(pady=30)
        
        # Mostrar papel
        cor_fundo = "#e74c3c" if papel == "Spyfall" else "#27ae60"
        emoji = "🕵️" if papel == "Spyfall" else "📍"
        
        label_papel = tk.Label(
            self.root,
            text=f"{emoji}\n\n{papel}",
            font=("Arial", 28, "bold"),
            bg=cor_fundo,
            fg="white",
            padx=40,
            pady=40,
            relief="raised",
            borderwidth=5
        )
        label_papel.pack(pady=30)
        
        # Mensagem adicional
        if papel == "Spyfall":
            msg = "Você é o Spyfall!\nDescubra o lugar sem ser descoberto!"
        else:
            msg = "Este é o seu lugar!\nDescubra quem é o Spyfall!"
        
        label_msg = tk.Label(
            self.root,
            text=msg,
            font=("Arial", 12, "italic"),
            bg="#2c3e50",
            fg="#bdc3c7"
        )
        label_msg.pack(pady=10)
        
        # Botão próximo
        if self.jogador_atual < self.jogadores_total - 1:
            btn_proximo = tk.Button(
                self.root,
                text="▶️ PRÓXIMO",
                font=("Arial", 16, "bold"),
                bg="#f39c12",
                fg="white",
                command=self.proximo_jogador,
                cursor="hand2",
                padx=30,
                pady=12
            )
            btn_proximo.pack(pady=20)
        else:
            btn_finalizar = tk.Button(
                self.root,
                text="✅ INICIAR JOGO",
                font=("Arial", 16, "bold"),
                bg="#27ae60",
                fg="white",
                command=self.finalizar_distribuicao,
                cursor="hand2",
                padx=30,
                pady=12
            )
            btn_finalizar.pack(pady=20)
    
    def proximo_jogador(self):
        self.jogador_atual += 1
        self.mostrar_tela_jogador()
    
    def finalizar_distribuicao(self):
        # Limpar janela
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Tela final
        titulo = tk.Label(
            self.root,
            text="🎮 JOGO INICIADO! 🎮",
            font=("Arial", 28, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        titulo.pack(pady=40)
        
        instrucoes = tk.Label(
            self.root,
            text="Todos os jogadores já conhecem seus papéis!\n\n"
                 "Agora comecem a fazer perguntas uns aos outros\n"
                 "para descobrir quem é o Spyfall!\n\n"
                 "Boa sorte! 🍀",
            font=("Arial", 14),
            bg="#2c3e50",
            fg="#ecf0f1",
            justify="center"
        )
        instrucoes.pack(pady=30)
        
        btn_nova = tk.Button(
            self.root,
            text="🔄 NOVA PARTIDA",
            font=("Arial", 16, "bold"),
            bg="#3498db",
            fg="white",
            command=self.criar_tela_inicial,
            cursor="hand2",
            padx=30,
            pady=12
        )
        btn_nova.pack(pady=30)

if __name__ == "__main__":
    root = tk.Tk()
    app = SpyfallApp(root)
    root.mainloop()

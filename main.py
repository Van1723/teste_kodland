import tkinter as tk
import random

jogo_ativo = True
pontuacao = 0
tempo_restante = 15
# Lista de cores
cores = ["red", "blue", "green", "yellow"]
nomes_cores = {
    "red": "VERMELHO",
    "blue": "AZUL",
    "green": "VERDE",
    "yellow": "AMARELO"
}

# Var global
cor_correta = ""
#Temporizador
def atualizar_tempo():
   global tempo_restante, jogo_ativo
   if not jogo_ativo:
        return

   if tempo_restante > 0:
        tempo_restante -= 1
        label_tempo.config(text=f"Tempo: {tempo_restante}")
        root.after(1000, atualizar_tempo)
   else:
        jogo_ativo = False
        mostrar_mensagem("Tempo esgotado! ⏰", "red")
        feedback("red")
# Função para gerar novo desafio
def gerar_desafio():
    global cor_correta, tempo_restante, jogo_ativo
    jogo_ativo = True

    tempo_restante = 15
    label_tempo.config(text=f"Tempo: {tempo_restante}")

    cor_correta = random.choice(cores)

    texto = nomes_cores[cor_correta]
    cor_texto = random.choice(cores)

    label.config(text=texto, fg=cor_texto)

    atualizar_tempo()  # inicia contagem

def mostrar_mensagem(texto, cor):
    label_resultado.config(text=texto, fg=cor)
    root.after(1500, lambda: label_resultado.config(text=""))
# Verifica a resposta
def verificar_resposta(cor_clicada):
    global pontuacao, jogo_ativo

    if not jogo_ativo:
        return

    jogo_ativo = False

    if cor_clicada == cor_correta:
        pontuacao += 1
        label_pontos.config(text=f"Pontos: {pontuacao}")
        mostrar_mensagem("Acertou! 🎉", "green")
        feedback("green")
    else:
        mostrar_mensagem("Errou! 😅", "red")
        feedback("red")

# Feedback visual
def feedback(cor):
    root.config(bg=cor)
    root.after(300, lambda: root.config(bg="white"))
    gerar_desafio()

# Interface
root = tk.Tk()
root.title("Acerte a Cor 🎨")
root.geometry("400x500")
label_tempo = tk.Label(root, text="Tempo: 15", font=("Arial", 12))
label_tempo.pack()

label = tk.Label(root, text="", font=("Arial", 24))
label.pack(pady=20)

label_pontos = tk.Label(root, text="Pontos: 0", font=("Arial", 12))
label_pontos.pack()

label_resultado = tk.Label(root, text="", font=("Arial", 12))
label_resultado.pack(pady=10)


# Cria botões
frame = tk.Frame(root)
frame.pack()

for cor in cores:
    btn = tk.Button(
        frame,
        bg=cor,
        width=10,
        height=2,
        command=lambda c=cor: verificar_resposta(c)
    )
    btn.pack(pady=5)

# Inicia o jogo
gerar_desafio()

root.mainloop()
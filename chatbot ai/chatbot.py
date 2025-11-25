import customtkinter as ctk
import ia_chat

def iniciar(imagem, descricao, nome):  # imagem é PIL.Image.Image
    descri = descricao
    janela = ctk.CTk()
    janela.geometry("800x800")
    janela.title("Chatbot")
    janela.config(bg="#1a1818")

    # Nome do personagem no topo, centralizado
    nome_label = ctk.CTkLabel(janela, text=nome, font=("Arial", 25, "bold"))
    nome_label.place(relx=0.5, y=20, anchor="n")

    # Imagem do personagem centralizada
    ctk_img = ctk.CTkImage(light_image=imagem, size=(250, 250))
    img_label = ctk.CTkLabel(janela, image=ctk_img, text="")
    img_label.place(relx=0.5, y=160, anchor="n")
    img_label.image = ctk_img

    # Resposta do chatbot
    resposta_text = ctk.CTkTextbox(janela, height=200, width=750, font=("Arial", 18))
    resposta_text.pack(side="bottom", fill="x", padx=10, pady=10)

    # Entrada sempre no final da tela
    entrada = ctk.CTkEntry(janela, placeholder_text="Digite sua mensagem")
    entrada.pack(side="bottom", fill="x", padx=10, pady=5)

    # Função de enviar pergunta
    def perguntar():
        pergunta = entrada.get()  # pega o texto da Entry
        resposta = ia_chat.pedir_dicas(pergunta, descri, nome)
        resposta_text.delete("0.0", "end")  # limpa a Textbox
        resposta_text.insert("0.0", resposta)  # insere a resposta

    # Botão de enviar
    botao = ctk.CTkButton(janela, text="Enviar", command=perguntar)
    botao.pack(side="bottom", padx=10, pady=(0,10))

    janela.mainloop()

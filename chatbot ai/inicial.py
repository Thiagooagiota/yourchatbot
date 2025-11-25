import customtkinter as ctk
from tkinter import filedialog
from PIL import Image
import io
import chatbot

content = None
img_label = None

def procurar_imagem():
    global content, img_label, pil_img

    caminho = filedialog.askopenfilename(
        title="Selecione um arquivo",
        filetypes=[
            ("Todas as imagens", "*.jpg *.png *.jfif"),
            ("Imagens JPG", "*.jpg"),
            ("Imagens PNG", "*.png"),
            ("Imagens JFIF", "*.jfif")
        ]
    )

    if not caminho:
        return
    
    with open(caminho, 'rb') as f:
        content = f.read()

    pil_img = Image.open(io.BytesIO(content))
    ctk_img = ctk.CTkImage(light_image=pil_img, size=(300, 300))

    if img_label:
        img_label.configure(image=ctk_img)
        img_label.image = ctk_img

    else:
        img_label = ctk.CTkLabel(frame_img, image=ctk_img, text="")
        img_label.pack()
        img_label.image = ctk_img

def iniciar(image, descricao, nome):
    global ctk_img
    janela.destroy()
    chatbot.iniciar(image, descricao,nome)


# --- JANELA ---
janela = ctk.CTk()
janela.geometry("800x800")
janela.title("teste ia")
janela.config(bg="#1a1818")

texto1_label = ctk.CTkLabel(janela, text="Escolha uma imagem para seu personagem")
texto1_label.pack(pady=10)

btn = ctk.CTkButton(janela, text="Selecionar imagem", fg_color="transparent", command=procurar_imagem)
btn.pack(pady=10)

# FRAME ONDE A IMAGEM VAI FICAR
frame_img = ctk.CTkFrame(janela, fg_color="transparent")
frame_img.pack(pady=10)

entrada2 = ctk.CTkEntry(janela, width=300, height=50, font=("Arial", 14),
                       placeholder_text="Nome Dele")
entrada2.pack(pady=20)

entrada = ctk.CTkEntry(janela, width=300, height=50, font=("Arial", 14),
                       placeholder_text="descreva seu personagem")
entrada.pack(pady=20)


init_chatbot = ctk.CTkButton(janela, text="iniciar chat", fg_color="transparent", command=lambda: iniciar(pil_img, entrada.get(), entrada2.get()))
init_chatbot.pack()

janela.mainloop()

import sqlite3
from openai import OpenAI
import pyttsx3

# Configura banco e IA só uma vez, no módulo
conn = sqlite3.connect("conversa.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS mensagens (
    mensagem_id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario varchar(300),
    resposta varchar(300)
)
""")

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('rate', 250)
engine.setProperty('voice', voices[0].id)

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key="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"
)

def pedir_dicas(pergunta: str, personagem: str, descrição: str):

    if not pergunta.strip():
        return "Por favor, faça uma pergunta válida."
    


    cursor.execute("SELECT usuario, resposta FROM mensagens")
    historico = cursor.fetchall()
    historico = historico[-6:]



    mensagens_modelo = []
    for usuario_msg, resposta_msg in historico:
        mensagens_modelo.append({"role": "user", "content": usuario_msg})
        mensagens_modelo.append({"role": "assistant", "content": resposta_msg})



    # Combinar todas as informações em uma única mensagem
    conteudo_usuario = f"Pergunta: {pergunta}"
    mensagens_modelo.append({"role": "user", "content": conteudo_usuario})


    mensagens_modelo.insert(0, {
        "role": "system",
        "content": f"Você é {personagem}, e é {descrição}(nao confiar na descrição de personagens famosos sempre, use informações online como base tambem)"
    })






    completion = client.chat.completions.create(
        model="moonshotai/Kimi-K2-Instruct-0905",
        messages=mensagens_modelo
    )


    resposta = completion.choices[0].message.content


    cursor.execute("INSERT INTO mensagens (usuario, resposta) VALUES (?, ?)", (pergunta, resposta))
    conn.commit()


    return resposta
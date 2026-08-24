import requests
from openai import OpenAI

# ---- ESCREVA SEUS DADOS AQUI DENTRO DAS ASPAS ----
OPENAI_API_KEY = "fCaQUHJ_wUU" 
WORDPRESS_URL = "https://tastewp.com"
WP_USER = "admin" 
WP_PASSWORD = "D#GUZGgsLQ*WxMUGiaU$!4Ad"
# -------------------------------------------------

PALAVRA_CHAVE = "Como cuidar de plantas suculentas em apartamentos pequenos"

client = OpenAI(api_key=OPENAI_API_KEY)

def gerar_artigo():
    prompt = f"Escreva um artigo de blog focado em SEO sobre: '{PALAVRA_CHAVE}'. Use tags HTML como <h2> e <p>."
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Você é um redator de blog."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices.message.content

def postar(conteudo):
    payload = {"title": PALAVRA_CHAVE, "content": conteudo, "status": "publish"}
    r = requests.post(WORDPRESS_URL, auth=(WP_USER, WP_PASSWORD), json=payload)
    if r.status_code == 201:
        print("Artigo publicado com sucesso!")
    else:
        print("Erro:", r.text)

if __name__ == "__main__":
    texto = gerar_artigo()
    postar(texto)

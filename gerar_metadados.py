import json


def gerar_metadados_youtube(tema, arquivo_saida="metadados.json"):
    """
    Gera Título Otimizado, Descrição e Tags com base no tema fornecido para o
    canal Entendendo a Mente, exibe no terminal e salva em JSON para o upload.
    """
    tema_limpo = tema.strip()
    tema_capitalizado = tema_limpo.title()
    hashtag_tema = "".join(ch for ch in tema_capitalizado if ch.isalnum())

    # 1. Título Otimizado para retenção e cliques (limite de 100 chars no YouTube)
    titulo = f"{tema_capitalizado} | Entendendo a Mente"[:100]

    # 2. Descrição Estruturada
    linhas_hashtags = ["#DesenvolvimentoPessoal", "#SaúdeMental", "#Hábitos", "#EntendendoAMente"]
    if hashtag_tema:
        linhas_hashtags.append(f"#{hashtag_tema}")

    descricao = (
        f"Neste vídeo, exploramos a fundo sobre: {tema_capitalizado}. "
        f"Entenda como os padrões mentais e comportamentais impactam o seu dia a dia "
        f"e descubra estratégias práticas para o desenvolvimento pessoal.\n\n"
        f"💡 Inscreva-se no canal para mais conteúdos sobre saúde mental, hábitos e desenvolvimento pessoal:\n"
        f"👉 Deixe seu like e compartilhe com quem precisa ouvir isso!\n\n"
        + " ".join(linhas_hashtags)
        + "\n"
    )

    # 3. Tags focadas em SEO (lista para a API + string para visualização)
    tags_lista = [
        "desenvolvimento pessoal",
        "saúde mental",
        "psicologia",
        "hábitos",
        "autoconhecimento",
        "inteligência emocional",
        tema_limpo.lower(),
        "entendendo a mente",
    ]
    # Remove duplicadas mantendo a ordem
    tags_lista = list(dict.fromkeys(t.strip() for t in tags_lista if t.strip()))
    tags_texto = ", ".join(tags_lista)

    # Exibição do bloco formatado pronto para conferir
    print("=" * 60)
    print("📋 BLOCO PRONTO PARA O YOUTUBE STUDIO")
    print("=" * 60)

    print("\n📌 TÍTULO:")
    print(titulo)

    print("\n📝 DESCRIÇÃO:")
    print(descricao)

    print("\n🏷️ TAGS:")
    print(tags_texto)
    print("=" * 60)

    # Salva os dados estruturados para o upload_youtube.py consumir
    payload = {
        "tema": tema_limpo,
        "titulo": titulo,
        "descricao": descricao,
        "tags": tags_lista,
    }
    with open(arquivo_saida, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print(f"\n💾 Metadados salvos em '{arquivo_saida}' prontos para o upload_youtube.py!")


if __name__ == "__main__":
    print("--- GERADOR DE METADADOS AUTOMÁTICO ---")
    tema_usuario = input("Digite o tema principal ou assunto do vídeo: ")

    if tema_usuario.strip():
        gerar_metadados_youtube(tema_usuario)
    else:
        print("Você precisa digitar um tema válido!")
import json
import os
import pickle
from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

# Escopo necessário para gerenciar e enviar vídeos para o YouTube
SCOPES = ['https://www.googleapis.com/auth/youtube.upload']
CLIENT_SECRETS_FILE = 'client_secret.json'
TOKEN_FILE = 'token.pickle'


def _novo_login_oauth():
    flow = InstalledAppFlow.from_client_secrets_file(
        CLIENT_SECRETS_FILE, SCOPES)
    return flow.run_local_server(port=0)


def autenticar_youtube():
    credentials = None

    # Se já fizemos login antes, o token fica salvo aqui para não pedir toda vez
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, 'rb') as token:
            credentials = pickle.load(token)

    # Se não tem credenciais válidas, tenta atualizar ou faz o login via navegador
    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            try:
                credentials.refresh(Request())
            except RefreshError:
                print("⚠️ Token expirado ou revogado. Gerando um novo login...")
                if os.path.exists(TOKEN_FILE):
                    os.remove(TOKEN_FILE)
                credentials = _novo_login_oauth()
        else:
            credentials = _novo_login_oauth()

        # Salva o token para os próximos uploads
        with open(TOKEN_FILE, 'wb') as token:
            pickle.dump(credentials, token)

    return build('youtube', 'v3', credentials=credentials)


def fazer_upload(arquivo_video, titulo, descricao, tags_lista):
    print("Conectando ao YouTube...")
    youtube = autenticar_youtube()

    print(f"Iniciando o upload do vídeo: {arquivo_video}...")

    body = {
        'snippet': {
            'title': titulo,
            'description': descricao,
            'tags': tags_lista,
            'categoryId': '22'  # Categoria 22 = Pessoas e Blogs / Educação
        },
        'status': {
            'privacyStatus': 'public',  # Pode alterar para 'private' ou 'unlisted' se preferir testar
            'selfDeclaredMadeForKids': False
        }
    }

    media = MediaFileUpload(arquivo_video, chunksize=-1, resumable=True)

    request = youtube.videos().insert(
        part='snippet,status',
        body=body,
        media_body=media
    )

    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"Progresso do upload: {int(status.progress() * 100)}%")

    print("\n✅ Upload concluído com sucesso!")
    print(f"🔗 ID do vídeo no YouTube: {response.get('id')}")


if __name__ == "__main__":
    video_path = "video_final_canal.mp4"
    metadados_path = "metadados.json"

    if os.path.exists(video_path):
        titulo_video = "Automação de Tarefas com IA | Entendendo a Mente"
        descricao_video = "Neste vídeo, exploramos a fundo sobre automação e produtividade.\n\n#DesenvolvimentoPessoal #SaúdeMental"
        tags_video = ["desenvolvimento pessoal", "saúde mental", "inteligência artificial"]

        if os.path.exists(metadados_path):
            with open(metadados_path, "r", encoding="utf-8") as f:
                dados = json.load(f)
            titulo_video = dados.get("titulo", titulo_video)
            descricao_video = dados.get("descricao", descricao_video)
            tags_brutas = dados.get("tags", tags_video)
            if isinstance(tags_brutas, str):
                tags_video = [t.strip() for t in tags_brutas.split(",") if t.strip()]
            elif isinstance(tags_brutas, list):
                tags_video = tags_brutas

        fazer_upload(video_path, titulo_video, descricao_video, tags_video)
    else:
        print(f"⚠️ O arquivo '{video_path}' não foi encontrado na pasta. Certifique-se de processar o vídeo antes!")
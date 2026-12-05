import subprocess
import os

# Nome do seu vídeo bruto original que está na pasta
video_entrada = "Resiliência_Cognitiva.mp4"
# Nome do arquivo final gerado para o canal
video_saida = "video_final_canal.mp4"

def processar_video():
    if not os.path.exists(video_entrada):
        print(f"⚠️ Erro: O arquivo '{video_entrada}' não foi encontrado na pasta!")
        return

    print(f"Iniciando o processamento do vídeo '{video_entrada}' com FFmpeg...")
    
    comando = [
        "ffmpeg", "-i", video_entrada,
        "-c:v", "libx264", "-crf", "23", "-preset", "medium",
        "-c:a", "aac", "-b:a", "192k",
        "-y", video_saida
    ]
    
    try:
        subprocess.run(comando, check=True)
        print(f"\n✅ Vídeo processado com sucesso! Salvo como: '{video_saida}'")
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao processar o vídeo com FFmpeg: {e}")

if __name__ == "__main__":
    processar_video()
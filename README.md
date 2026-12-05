# YouTube Automation Pipeline — Entendendo a Mente

Automated Python workflow to generate video metadata, process raw videos via FFmpeg, and upload content to YouTube using the YouTube Data API v3.

## Project Structure
- `gerar_metadados.py`: Generates structured video metadata (`metadados.json`) for the upload script.
- `processar_video.py`: Processes raw input video files using FFmpeg to produce `video_final_canal.mp4`.
- `upload_youtube.py`: Authenticates via OAuth 2.0 (`client_secret.json` / `token.pickle`) and uploads the processed video to YouTube.
- `requirements.txt`: Python dependencies for the project.

## Security & Ignored Files
Sensitive credentials, local tokens, and media files are excluded via `.gitignore`:
- `client_secret.json` (and `*.json` except `metadados_exemplo.json`)
- `token.pickle`
- `*.mp4`, `*.mov`, `*.mp3`, `*.wav`

## Setup & Usage
1. Create and activate a virtual environment, then install dependencies:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
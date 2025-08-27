# 🎵 Video → Audio Converter

Convert video files into audio instantly with a sleek web UI.  
Upload a video, pick your format (MP3, M4A, or WAV), and download your audio in seconds.

![screenshot](docs/screenshot.png) <!-- replace with an actual screenshot -->

---

## ✨ Features
- 🎬 **Upload videos** (MP4, MOV, MKV, AVI, WEBM, M4V)
- 🎧 **Choose output format** (MP3, M4A/AAC, WAV)
- ⚡ Powered by **FFmpeg** for high-quality extraction
- 💻 Modern, responsive **drag-and-drop UI**
- 🛡️ 1GB upload limit by default (configurable)
- 🚀 Deployable on **AWS EC2** with Gunicorn + Nginx

---

## 🛠 Tech Stack
- [Python 3](https://www.python.org/) + [Flask](https://flask.palletsprojects.com/)
- [Gunicorn](https://gunicorn.org/) (WSGI server)
- [Nginx](https://nginx.org/) (reverse proxy)
- [FFmpeg](https://ffmpeg.org/) (audio extraction)

---

## 📦 Installation

### 1. Clone repository
```bash
git clone https://github.com/yourusername/video2audio.git
cd video2audio

2. Install dependencies

Create and activate a virtual environment:
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

3. Install FFmpeg

On Ubuntu:

sudo apt update
sudo apt install -y ffmpeg

4. Run locally
python app.py
🖼 UI Preview

Drag & Drop Upload

Format Selection (MP3 / M4A / WAV)

Progress Indicator

<!-- replace with screenshot -->

⚙️ Configuration

Max file size: Edit app.py → MAX_CONTENT_LENGTH

Supported formats: Edit ALLOWED_EXTS

Output formats: MP3, M4A, WAV (easily extendable)

📜 License

MIT License © 2025 Your Name

🙌 Acknowledgements

Flask
 for backend

FFmpeg
 for media processing

AWS EC2
 for hosting

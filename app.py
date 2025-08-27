import os, uuid, subprocess, mimetypes
from flask import Flask, request, render_template, send_file, redirect, url_for, flash
from werkzeug.utils import secure_filename

UPLOAD_DIR = "uploads"
OUTPUT_DIR = "outputs"
ALLOWED_EXTS = {"mp4","mov","mkv","avi","webm","m4v"}

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY","super-secret")  # change in prod
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024 * 1024  # 1GB – tune as needed

def allowed(filename: str) -> bool:
    return "." in filename and filename.rsplit(".",1)[1].lower() in ALLOWED_EXTS

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/convert", methods=["POST"])
def convert():
    if "file" not in request.files:
        flash("No file part")
        return redirect(url_for("index"))

    f = request.files["file"]
    if f.filename == "":
        flash("No selected file")
        return redirect(url_for("index"))

    if not allowed(f.filename):
        flash("Unsupported file type")
        return redirect(url_for("index"))

    # Save input
    in_name = secure_filename(f.filename)
    in_id = f"{uuid.uuid4().hex}_{in_name}"
    in_path = os.path.join(UPLOAD_DIR, in_id)
    f.save(in_path)

    # Determine output format
    fmt = request.form.get("format","mp3").lower()
    if fmt not in {"mp3","m4a","wav"}:
        fmt = "mp3"

    out_name = f"{uuid.uuid4().hex}.{fmt}"
    out_path = os.path.join(OUTPUT_DIR, out_name)

    # FFmpeg command
    if fmt == "mp3":
        cmd = ["ffmpeg","-y","-i", in_path, "-vn","-acodec","libmp3lame","-b:a","192k", out_path]
    elif fmt == "m4a":
        cmd = ["ffmpeg","-y","-i", in_path, "-vn","-c:a","aac","-b:a","192k", out_path]
    else:  # wav
        cmd = ["ffmpeg","-y","-i", in_path, "-vn","-c:a","pcm_s16le", out_path]

    try:
        subprocess.check_call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    except subprocess.CalledProcessError:
        flash("Conversion failed.")
        return redirect(url_for("index"))
    finally:
        # optional: cleanup input to save space
        try: os.remove(in_path)
        except: pass

    # Serve file
    mime, _ = mimetypes.guess_type(out_path)
    return send_file(out_path, mimetype=mime or "application/octet-stream", as_attachment=True, download_name=os.path.basename(out_path))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)


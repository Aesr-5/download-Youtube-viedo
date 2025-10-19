from flask import Flask, render_template, request, send_file
from pytube import YouTube
import os
from tempfile import NamedTemporaryFile

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        video_url = request.form.get("url")
        download_type = request.form.get("type")

        if not video_url:
            return "Please enter a YouTube link."

        try:
            yt = YouTube(video_url)

            if download_type == "audio":
                stream = yt.streams.filter(only_audio=True).first()
                ext = ".mp3"
            else:
                stream = yt.streams.filter(progressive=True, file_extension="mp4").get_highest_resolution()
                ext = ".mp4"

            tmp_file = NamedTemporaryFile(delete=False, suffix=ext)
            stream.download(output_path=os.path.dirname(tmp_file.name), filename=os.path.basename(tmp_file.name))

            return send_file(tmp_file.name, as_attachment=True)

        except Exception as e:
            return f"Error: {e}"

    # تغيير اسم الملف هنا
    return render_template("ytd.html")

if __name__ == "__main__":
    app.run(debug=True)

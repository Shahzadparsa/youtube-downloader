from flask import Flask, request, render_template_string, send_file
import yt_dlp
import os

app = Flask(__name__)
os.makedirs("downloads", exist_ok=True)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>YouTube Downloader</title>
<style>
body { font-family: Arial; text-align: center; background: #f0f0f0; padding-top: 80px; }
.box { background: white; width: 500px; margin: auto; padding: 30px; border-radius: 15px; box-shadow: 0 0 15px #ccc; }
input { width: 90%; padding: 12px; margin: 10px 0; border-radius: 8px; border: 1px solid #ccc; }
select { width: 95%; padding: 12px; margin: 10px 0; border-radius: 8px; }
button { background: red; color: white; padding: 13px 30px; border: none; border-radius: 8px; font-size: 16px; cursor: pointer; }
button:hover { background: darkred; }
</style>
</head>
<body>
<div class="box">
<h1 style="color:red;">▶️ YouTube Downloader</h1>
<p>Paste Link, Select Quality, Download!</p>
<form method="POST" action="/download">
<input type="text" name="url" placeholder="YouTube Link Yahan Paste Karo..." required>
<br>
<select name="quality">
<option value="720">Video 720p - Fast</option>
<option value="1080">Video 1080p - HD</option>
<option value="mp3">MP3 Audio Only</option>
</select>
<br><br>
<button type="submit">DOWNLOAD NOW</button>
</form>
</div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/download', methods=['POST'])
def download():
    url = request.form.get('url')
    quality = request.form.get('quality')

    if quality == "mp3":
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': 'downloads/%(title)s.%(ext)s',
            'noplaylist': True,
            'postprocessors': [{'key': 'FFmpegExtractAudio','preferredcodec': 'mp3','preferredquality': '192'}],
        }
    elif quality == "1080":
        ydl_opts = {
            'format': 'bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'outtmpl': 'downloads/%(title)s_1080p.%(ext)s',
            'noplaylist': True,
            'merge_output_format': 'mp4',
        }
    else:
        ydl_opts = {
            'format': 'bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'outtmpl': 'downloads/%(title)s_720p.%(ext)s',
            'noplaylist': True,
            'merge_output_format': 'mp4',
        }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)
        if quality == "mp3":
            filename = filename.rsplit('.', 1)[0] + '.mp3'
        else:
            # Agar .webm aaya to .mp4 kar do
            if not filename.endswith('.mp4'):
                filename = filename.rsplit('.', 1)[0] + '.mp4'

    return send_file(filename, as_attachment=True)

if __name__ == '__main__':
    
import os
port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)
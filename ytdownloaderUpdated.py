import yt_dlp
import os

os.makedirs("downloads", exist_ok=True)

url = input("YouTube Link Paste Karo: ")

print("\nKya Download Karna Hai?")
print("1 = Video 720p (Fast - Mobile ke liye)")
print("2 = Video 1080p (HD - Best Quality)")
print("3 = Sirf MP3 Audio (Gaane ke liye)")

choice = input("Apna Number Likho (1/2/3): ")

if choice == "1":
    ydl_opts = {
        'format': 'bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': 'downloads/%(title)s_720p.%(ext)s',
        'noplaylist': True,
        'merge_output_format': 'mp4',
    }
    print("720p Video Download Ho Rahi Hai...")

elif choice == "2":
    ydl_opts = {
        'format': 'bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': 'downloads/%(title)s_1080p.%(ext)s',
        'noplaylist': True,
        'merge_output_format': 'mp4',
    }
    print("1080p HD Video Download Ho Rahi Hai...")

elif choice == "3":
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'downloads/%(title)s.%(ext)s',
        'noplaylist': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    print("MP3 Download Ho Raha Hai...")
    print("NOTE: MP3 ke liye FFmpeg chahiye hota hai, agar error aaye to mujhe batana.")

else:
    print("Galat Number! Dobara Chalao.")
    exit()

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("\nHO GAYA! File downloads folder me hai.")
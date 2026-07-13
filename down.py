import os
import threading
import tkinter as tk
from tkinter import messagebox
from yt_dlp import YoutubeDL

down_fold = "Downloads"

os.makedirs(down_fold, exist_ok=True)

# functions
def download_worker(url):
    options = {
        "format": "bestaudio/best",
        "outtmpl": "Downloads/%(title)s.%(ext)s",
        "noplaylist": True,

        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
    }

    try:
        with YoutubeDL(options) as ydl:
            ydl.download([url])

        messagebox.showinfo(
            "Success",
            "Download completed!"
        )

    except Exception as e:
        messagebox.showerror(
            "Download Error",
            str(e)
        )

def down_aud():
    url = url_entry.get().strip()

    if not url:
        messagebox.showwarning(
            "Missing URL",
            "Please enter a URL first."
        )
        return

    thread = threading.Thread(
        target=download_worker,
        args=(url,)
    )

    thread.start()

root =tk.Tk()

root.title("AVfetch!")
root.geometry("500x250")
root.resizable(False, False)

label = tk.Label(root, text="Paste URL here:")
label.pack()

url_entry = tk.Entry(root)
url_entry.pack()

down_btn = tk.Button(
    root, 
    text="Down!", 
    command=down_aud
)
down_btn.pack(pady=10)

root.mainloop()
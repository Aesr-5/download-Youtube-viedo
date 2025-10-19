from pytube import YouTube  
import tkinter as tk
from tkinter import filedialog

# دالة تحميل الصوت فقط
def download_audio(url, save_path):
    try:
        yt = YouTube(url)
        audio_stream = yt.streams.filter(only_audio=True).first()  
        audio_stream.download(output_path=save_path)
        print("Audio downloaded successfully!")
    except Exception as e:
        print("Error:", e)

# دالة لاختيار مجلد الحفظ
def open_file_dialog():
    folder = filedialog.askdirectory()  
    if folder:
        print(f"Selected folder: {folder}")
    return folder

# دالة تحميل الفيديو كامل
def download_video(url, save_path):
    try:
        yt = YouTube(url)
        streams = yt.streams.filter(progressive=True, file_extension="mp4")
        fullHD = streams.get_highest_resolution()
        fullHD.download(output_path=save_path)
        print("Video downloaded successfully!")
    except Exception as e:
        print("Error:", e)

# الكود الرئيسي
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    # إدخال رابط الفيديو
    video_url = input("Enter the YouTube link: ")

    # اختيار مجلد الحفظ
    save_place = open_file_dialog()

     #التحقق من صحة المجلد#
    if save_place:
        print("Started download...")
        select = input("Select the type (audio/video): ").lower()  
        if select == "audio":
            download_audio(video_url, save_place)
        else:
            download_video(video_url, save_place)
    else:
        print("Invalid save location.")

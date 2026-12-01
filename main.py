from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import yt_dlp

app = FastAPI()

# ڕێگەدان بە وێبسایتەکە کە پەیوەندی بە باکەندەوە بکات
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class VideoRequest(BaseModel):
    url: str

@app.post("/process-video")
def process_video(data: VideoRequest):
    try:
        # بەکارهێنانی yt-dlp بۆ خوێندنەوەی زانیاری یوتوب
        ydl_opts = {'format': 'bestaudio'}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(data.url, download=False)
            video_title = info.get('title', 'Unknown Title')
            video_duration = info.get('duration', 0)
            
        # لێرەدا دەتوانیت Whisper و وەرگێڕان کارپێبکەیت
        return {
            "status": "success",
            "title": video_title,
            "duration": video_duration,
            "message": "لینکەکە بە سەرکەوتوویی خوێنرایەوە! ئێستا دەتوانرێت ژێرنوسی بۆ دروست بکرێت."
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
from fastapi import FastAPI
import instaloader

app = FastAPI()
L = instaloader.Instaloader()

@app.get("/")
def home():
    return {"status": "API is running"}

@app.get("/download")
def download(url: str):
    try:
        shortcode = url.split("/")[-2]
        post = instaloader.Post.from_shortcode(L.context, shortcode)

        if post.is_video:
            return {
                "type": "video",
                "media_url": post.video_url
            }
        else:
            return {
                "type": "image",
                "media_url": post.url
            }
    except Exception:
        return {"error": "invalid link or private account"}
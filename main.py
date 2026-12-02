# baixador
import subprocess, os
from fastapi import FastAPI, HTTPException

app = FastAPI()
KEY = os.getenv("API_KEY")

@app.get("/media")
def media(url: str, key: str = ""):
    if key != KEY:
        raise HTTPException(401)
    r = subprocess.run(["gallery-dl", "-g", url],
                       capture_output=True, text=True, timeout=60)
    urls = [l for l in r.stdout.splitlines() if l.startswith("http")]
    if not urls:
        raise HTTPException(404, r.stderr[-200:])
    return urls

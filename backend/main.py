from fastapi import FastAPI
app = FastAPI(title="BriefReady starter")

@app.get("/health")
def health():
    return {"status": "ok", "mode": "starter-only"}

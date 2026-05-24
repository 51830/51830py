from fastapi import FastAPI

app = FastAPI(title="51830py")


@app.get("/health")
def health():
    return {"status": "ok"}
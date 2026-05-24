from fastapi import FastAPI

app = FastAPI(title="test1")


@app.get("/health")
def health():
    return {"status": "ok"}
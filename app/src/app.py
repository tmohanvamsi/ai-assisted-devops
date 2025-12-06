from fastapi import FastAPI

app = FastAPI(title="AI-Assisted DevOps Example")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/predict")
def predict(text: str):
    """
    Placeholder inference endpoint; replace with model call.
    """
    return {"input": text, "prediction": "todo"}

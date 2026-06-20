from fastapi import FastAPI

app = FastAPI(
    title="IAM Simulator"
)


@app.get("/health")
def health():

    return {
        "status": "ok"
    }

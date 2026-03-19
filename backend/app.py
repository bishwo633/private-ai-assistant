from fastapi import FastAPI
import subprocess

app = FastAPI()

@app.get("/query")
def query_ollama(prompt: str):
    result = subprocess.run(
        ["ollama", "run", "llama2", prompt],
        capture_output=True, text=True
    )
    return {"response": result.stdout}

@app.get("/workflow/summarize")
def summarize():
    # Example workflow
    text = "Daily tasks: review code, check emails, update docs."
    result = subprocess.run(
        ["ollama", "run", "llama2", f"Summarize: {text}"],
        capture_output=True, text=True
    )
    return {"summary": result.stdout}

import subprocess

def summarize_tasks():
    text = "Daily tasks: review code, check emails, update docs."
    result = subprocess.run(
        ["ollama", "run", "llama2", f"Summarize: {text}"],
        capture_output=True, text=True
    )
    return result.stdout
 

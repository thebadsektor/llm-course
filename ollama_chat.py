import subprocess

def ask_ollama(prompt: str, model: str = "llama3.2") -> str:
    """Send a prompt to a locally running Ollama model."""
    try:
        result = subprocess.run(
            ["ollama", "run", model],
            input=prompt.encode(),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=300
        )
        if result.returncode != 0:
            return f"Error: {result.stderr.decode()}"
        return result.stdout.decode()
    except Exception as e:
        return f"Exception: {str(e)}"

def unload_model(model: str = "llama3.2"):
    """Free resources by unloading the model from memory."""
    try:
        subprocess.run(["ollama", "stop", model])
    except Exception as e:
        print(f"⚠️ Could not stop model: {e}")

if __name__ == "__main__":
    print("💬 Running local Mistral via Ollama. Type 'exit' to quit.")

    # Ensure the model is available locally
    print("Checking if model is pulled...")
    subprocess.run(["ollama", "pull", "mistral"])

    try:
        while True:
            prompt = input("You: ")
            if prompt.lower() in ["exit", "quit"]:
                break
            response = ask_ollama(prompt)
            print("🧠 Bot:", response.strip())
    finally:
        print("🔻 Unloading model to free resources...")
        unload_model("llama3.2")

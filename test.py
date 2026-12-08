
import requests

url = "http://localhost:11434/api/generate"

payload = {
    "model": "qwen3.5:4b",
    "prompt": "Write a Python function that adds two numbers.",
    "stream": False
}

try:
    response = requests.post(url, json=payload, timeout=1200)
    response.raise_for_status()

    result = response.json()

    print("Model:", result.get("model"))
    print("Generated response:")
    print(result.get("response"))
    print("Finished:", result.get("done"))

    print("\nPerformance information:")
    print("Total duration:", result.get("total_duration"))
    print("Input tokens:", result.get("prompt_eval_count"))
    print("Output tokens:", result.get("eval_count"))

except requests.exceptions.RequestException as e:
    print("Connection error:", e)

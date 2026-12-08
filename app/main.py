
import gradio as gr
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen3.5:4b"


def generate_code(prompt):
    if not prompt or not prompt.strip():
        return "# Please enter a prompt first."

    try:
        payload = {
            "model": MODEL_NAME,
            "prompt": (
                "You are a Python coding assistant. "
                "Generate correct, readable Python code. "
                "Explain the solution briefly after the code.\n\n"
                + prompt
            ),
            "stream": False,
            "options": {
                "temperature": 0.2,
                "num_predict": 2048
            }
        }

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=1200
        )

        response.raise_for_status()
        result = response.json()

        return result.get("response", "# No response generated.")

    except requests.exceptions.RequestException as e:
        return f"# Error communicating with Ollama: {str(e)}"


with gr.Blocks(title="Local Code Assistant") as gui:

    gr.Markdown(
        """
        # 💻 Local Code Assistant
        ### Powered by Qwen 3.5 4B and Ollama

        A coding assistant that generates Python solutions
        using a locally running language model.
        """
    )

    prompt = gr.Textbox(
        lines=4,
        label="Describe the code you want",
        placeholder="Example: Write a Python function that checks whether a number is prime."
    )

    generate_btn = gr.Button("Generate Code", variant="primary")

    output = gr.Textbox(
        lines=18,
        label="Generated Code and Explanation",
        show_copy_button=True
    )

    generate_btn.click(
        fn=generate_code,
        inputs=prompt,
        outputs=output
    )

    gr.ClearButton(
        [prompt, output],
        value="Clear"
    )


if __name__ == "__main__":
    gui.launch()

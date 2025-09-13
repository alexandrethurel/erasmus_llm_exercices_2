import os
import time
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY
)

DEFAULT_PROMPT = (
    "Extract the navigation structure from the following command. "
    "Return the result as structured JSON with keys 'position' and 'object'.\n\n"
    "Example:\n"
    "Input: Go behind the red door\n"
    "Output: [{\"position\": \"behind\", \"object\": \"red door\"}]"
)


def run_benchmark(model_name: str, text: str, prompt_text: str = None) -> dict:

    prompt = prompt_text if prompt_text else DEFAULT_PROMPT

    full_prompt = f"{prompt}\n\nCommand: \"{text}\""

    start_time = time.time()

    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": full_prompt}],
        )

        latency = time.time() - start_time
        content = response.choices[0].message.content.strip()

        return {
            "model": model_name,
            "latency": f"{latency:.2f}s",
            "output": content,
        }

    except Exception as e:
        latency = time.time() - start_time
        return {
            "model": model_name,
            "latency": f"{latency:.2f}s",
            "output": f"⚠️ Error while calling model: {str(e)}",
        }

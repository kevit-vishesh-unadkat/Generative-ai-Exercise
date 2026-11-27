
import os
import time

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)



MODEL_PRICES = {
    "openai/gpt-oss-20b": {
        "input": 0.075,
        "output": 0.30
    },

    "openai/gpt-oss-120b": {
        "input": 0.15,
        "output": 0.60
    },

    "qwen/qwen3.8-27b": {
        "input": 0.80,
        "output": 4.00
    }
}


def compare_models(prompt):

    results = []

    for model_name, prices in MODEL_PRICES.items():

        print(f"\nTesting model: {model_name}")

        try:

            # Start timer
            start_time = time.perf_counter()

            # Send request to Groq
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_completion_tokens=200
            )

            # Stop timer
            end_time = time.perf_counter()

            # Calculate latency
            latency = end_time - start_time

            # Extract response
            answer = response.choices[0].message.content

            # Actual API token usage
            input_tokens = response.usage.prompt_tokens
            output_tokens = response.usage.completion_tokens

            # Calculate reference cost
            input_cost = (
                input_tokens * prices["input"] / 1_000_000
            )

            output_cost = (
                output_tokens * prices["output"] / 1_000_000
            )

            total_cost = input_cost + output_cost

            results.append({
                "model": model_name,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "latency": round(latency, 2),
                "cost": total_cost,
                "answer": answer
            })

        except Exception as error:

            print(f"Error with {model_name}: {error}")

    return results

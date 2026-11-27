
from tokenizer import analyze_tokens
from model_comparison import compare_models
from tabulate import tabulate


# Sample paragraph for the experiment
paragraph = """
Artificial intelligence is transforming many industries.
Large language models can understand text, generate answers,
summarize documents, and help developers solve problems.
However, different models have different costs, response
times, and reasoning capabilities.
"""

# Same prompt will be sent to all models
prompt = f"""
Read the following paragraph and explain it in simple language.
Give three important points and one practical example.

Paragraph:
{paragraph}
"""

# STEP 1: Tokenization
local_token_count = analyze_tokens(prompt)

# STEP 2: Compare models
results = compare_models(prompt)

# STEP 3: Display comparison table
table_data = []

for result in results:

    table_data.append([
        result["model"],
        result["input_tokens"],
        result["output_tokens"],
        result["latency"],
        f"${result['cost']:.8f}"
    ])

print("\n========== MODEL COMPARISON ==========")

print(tabulate(
    table_data,
    headers=[
        "Model",
        "Input Tokens",
        "Output Tokens",
        "Latency (sec)",
        "Cost (USD)"
    ],
    tablefmt="grid"
))

# STEP 4: Display generated answers
for result in results:

    print(f"\n========== {result['model']} ==========")
    print(result["answer"])

print("\nLocal tokenizer count:", local_token_count)

from openai import OpenAI
from dotenv import load_dotenv
import os
import time

load_dotenv()

client = OpenAI(
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
)

QUESTION = "What is the capital of France? Answer in one sentence."

MODELS = [
    "meta-llama/llama-3.1-8b-instruct",
    "qwen/qwen-2.5-7b-instruct",
    "qwen/qwen-2.5-72b-instruct",
    "google/gemini-2.5-flash-lite",
]

PRICES = {
    "meta-llama/llama-3.1-8b-instruct": {"in": 0.06,  "out": 0.06},
    "qwen/qwen-2.5-7b-instruct":         {"in": 0.10,  "out": 0.10},
    "qwen/qwen-2.5-72b-instruct":         {"in": 0.35,  "out": 0.40},
    "google/gemini-2.5-flash-lite":       {"in": 0.075, "out": 0.30},
}


TIMEOUT = 30  # seconds


def ask(question, model):
    start = time.perf_counter()
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": question}],
        timeout=TIMEOUT,
    )
    latency = time.perf_counter() - start

    answer = response.choices[0].message.content
    in_tok = response.usage.prompt_tokens
    out_tok = response.usage.completion_tokens
    price = PRICES[model]
    cost = (in_tok * price["in"] + out_tok * price["out"]) / 1_000_000

    return {
        "answer": answer,
        "latency": latency,
        "in_tokens": in_tok,
        "out_tokens": out_tok,
        "cost": cost,
    }


PREVIEW_LEN = 60


if __name__ == "__main__":
    results = []
    for model in MODELS:
        try:
            r = ask(QUESTION, model)
            results.append({
                "model": model,
                "preview": r["answer"].strip().replace("\n", " "),
                "latency": f"{r['latency']:.2f}s",
                "cost": f"${r['cost']:.6f}",
            })
        except Exception as e:
            results.append({
                "model": model,
                "preview": f"ERROR: {e}",
                "latency": "-",
                "cost": "-",
            })

    col_model   = max(len(r["model"])   for r in results)
    col_preview = PREVIEW_LEN
    col_latency = max(len(r["latency"]) for r in results)
    col_cost    = max(len(r["cost"])    for r in results)

    header = (
        f"{'MODEL':<{col_model}}  "
        f"{'ANSWER':<{col_preview}}  "
        f"{'LATENCY':>{col_latency}}  "
        f"{'COST':>{col_cost}}"
    )
    divider = "-" * len(header)

    print(f"\nQuestion: {QUESTION}\n")
    print(header)
    print(divider)
    for r in results:
        preview = r["preview"]
        if len(preview) > col_preview:
            preview = preview[:col_preview - 1] + "…"
        print(
            f"{r['model']:<{col_model}}  "
            f"{preview:<{col_preview}}  "
            f"{r['latency']:>{col_latency}}  "
            f"{r['cost']:>{col_cost}}"
        )

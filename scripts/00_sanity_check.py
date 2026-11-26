import time
import ollama

MODEL = "qwen3.5:9b"
PROMPT = "In one sentence, what is Goss texture in electrical steel?"


def main():
    start = time.time()
    response = ollama.generate(
        model=MODEL,
        prompt=PROMPT,
        think=False,  # Qwen3.5 is a hybrid reasoning model; thinking mode can burn
                      # the entire token budget on internal reasoning and return an
                      # empty final answer. Off by default here for direct QA.
        options={"num_ctx": 2048},  # smaller context keeps the model fully on GPU
                                     # (100% GPU) instead of Ollama auto-offloading a
                                     # few layers to CPU when it doesn't fit in 8GB.
    )
    elapsed = time.time() - start

    text = response["response"]
    tokens = response.get("eval_count", 0)
    eval_seconds = response.get("eval_duration", 0) / 1e9
    tok_per_sec = tokens / eval_seconds if eval_seconds > 0 else 0

    print(f"Model:        {MODEL}")
    print(f"Elapsed:      {elapsed:.2f}s")
    print(f"Tokens:       {tokens}")
    print(f"Speed:        {tok_per_sec:.1f} tok/s (generation only, excludes load/prompt-eval)")
    print(f"Response:\n{text}")


if __name__ == "__main__":
    main()

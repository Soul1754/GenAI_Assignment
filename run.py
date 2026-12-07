"""Compare prompting strategies on the three fixed abstract pairs."""
import argparse
import json
import os
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
STRATEGIES = ("direct", "evidence_comparison")
CONFLICT_TYPES = [
    "contradictory_results", "methodological_disagreement", "replication_failure",
    "definition_scope_mismatch", "effect_size_disagreement", "outdated_information",
]
SCHEMA = {
    "type": "object",
    "properties": {
        "conflicting_claim": {"type": "string"},
        "conflict_type": {"type": "string", "enum": CONFLICT_TYPES},
        "explanation": {"type": "string"},
    },
    "required": ["conflicting_claim", "conflict_type", "explanation"],
    "additionalProperties": False,
}


def generate(api_key, model, prompt):
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0,
        "seed": 42,
        "max_completion_tokens": 2048,
        "response_format": {
            "type": "json_schema",
            "json_schema": {"name": "scientific_conflict", "strict": True, "schema": SCHEMA},
        },
    }
    request = Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "curl/8.7.1",
        },
    )
    for attempt in range(3):
        try:
            with urlopen(request, timeout=90) as response:
                choice = json.load(response)["choices"][0]
            break
        except HTTPError as error:
            if error.code == 429 and attempt < 2:
                try:
                    delay = float(error.headers.get("Retry-After", "60"))
                except ValueError:
                    delay = 60
                if 0 <= delay <= 60:
                    error.close()
                    print(f"Groq rate limit reached. Retrying in {delay:g}s.", flush=True)
                    time.sleep(delay)
                    continue
            detail = error.read().decode("utf-8", errors="replace").strip()
            raise ValueError(f"Groq returned HTTP {error.code} ({error.reason}): {detail}") from None
    if choice["finish_reason"] != "stop":
        raise ValueError(f"Groq stopped generation with {choice['finish_reason']!r}")
    content = choice["message"]["content"]
    if not isinstance(content, str):
        raise ValueError("Groq returned no JSON content")
    answer = json.loads(content)
    if (
        not isinstance(answer, dict)
        or answer.keys() != SCHEMA["properties"].keys()
        or any(not isinstance(value, str) or not value.strip() for value in answer.values())
        or answer["conflict_type"] not in CONFLICT_TYPES
    ):
        raise ValueError("the model response did not match the output schema")
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="openai/gpt-oss-20b", help="Groq model supporting strict JSON schema")
    parser.add_argument("--output", type=Path, default=ROOT / "results.json")
    parser.add_argument("--strategy", choices=STRATEGIES,
                        help="run one strategy (default: both report strategies)")
    args = parser.parse_args()
    strategies = (args.strategy,) if args.strategy else STRATEGIES
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        parser.error("set the GROQ_API_KEY environment variable")
    shared = (ROOT / "prompts/shared.txt").read_text(encoding="utf-8").strip()
    results = []
    for number in range(1, 4):
        pair = ROOT / "data" / f"pair{number}"
        pair_id = json.loads((pair / "gold.json").read_text(encoding="utf-8"))["pair_id"]
        paper_a = (pair / "abstract_a.txt").read_text(encoding="utf-8").strip()
        paper_b = (pair / "abstract_b.txt").read_text(encoding="utf-8").strip()
        inputs = f"Paper A abstract:\n{paper_a}\n\nPaper B abstract:\n{paper_b}"
        for strategy in strategies:
            instruction = (ROOT / "prompts" / f"{strategy}.txt").read_text(
                encoding="utf-8"
            ).strip()
            prompt = f"{instruction}\n\n{shared}\n\n{inputs}"
            print(f"Pair {number}, {strategy}", flush=True)
            try:
                prediction = generate(api_key, args.model, prompt)
            except (URLError, TimeoutError, ValueError, KeyError, IndexError, TypeError) as error:
                parser.exit(1, f"Pair {number}, {strategy}: {error}\n")
            results.append({
                "pair_id": pair_id,
                "strategy": strategy,
                "prediction": prediction,
            })
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps({"provider": "groq", "model": args.model, "results": results}, ensure_ascii=False, indent=2)
        + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(results)} predictions to {args.output}")


if __name__ == "__main__":
    main()

# Detecting scientific conflicts with prompting

Assignment 1 for Engineering with Generative AI (Winter Semester 2026/27). The experiment compares direct prompting with a structured evidence-comparison prompt on three paper pairs.

## Local inputs

Copy your local assignment's `data/` directory into the checkout. The runner expects three directories named `data/pair1`, `data/pair2`, and `data/pair3`, each with `abstract_a.txt`, `abstract_b.txt`, and a `gold.json` containing the pair ID.

## Run the experiment

Use Python 3 and a [Groq API key](https://console.groq.com/keys). From the repository root, create a local `.env` with `GROQ_API_KEY=your_key_here`, then run:

```sh
set -a
. ./.env
set +a
python3 run.py
```

The script uses Python's standard library. It sends the six requests to Groq with `openai/gpt-oss-20b`, temperature 0, seed 42, and [strict structured output](https://console.groq.com/docs/structured-outputs). Use `--model` to select another Groq model that supports strict structured output, or `--output reproduced.json` to keep an existing results file. Backend or model updates can affect predictions.

`results.json` contains one prediction per pair and strategy, each with a claim, conflict category, and explanation. Both strategies use identical A/B abstracts, output instructions, and generation settings. The prompt texts are in `prompts/`. Each pair's `data/pair*/gold.json` gives bibliographic details, source links, and reference evidence. The two adjacent text files are the abstracts supplied to the model. The gold judgments and evidence are used only for evaluation.

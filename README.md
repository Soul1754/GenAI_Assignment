# Detecting scientific conflicts with prompting

This experiment compares the two strategies in the Assignment 1 report. The direct prompt asks for the main disagreement. The revised evidence-comparison prompt asks what each study tested, whether its results held under retesting, and which conflict category fits the evidence. Both use the same abstracts and the same JSON instructions in `prompts/shared.txt`.

## Run the experiment

Use Python 3 and a [Groq API key](https://console.groq.com/keys). Copy the assignment’s local `data/` folder into the checkout. Each of `data/pair1/`, `data/pair2/`, and `data/pair3/` must contain `abstract_a.txt`, `abstract_b.txt`, and a `gold.json` with a `pair_id`. Only the two abstracts are included as paper evidence in the prompts.

Create a local `.env` containing `GROQ_API_KEY=your_key_here`. From the repository root, run:

```sh
set -a
. ./.env
set +a
python3 run.py --output reproduced.json
```

The runner makes six Groq requests using `openai/gpt-oss-20b`, temperature 0, and seed 42. Each result includes the pair ID, strategy, disputed claim, conflict category, and explanation. The default output path is `results.json`. The command above writes to a separate file so you can compare a fresh run with the recorded predictions. Wording and classifications can vary between runs.

## Results used in the report

Under `ASSIGNMENT_1/`, `outputs/openai_gpt-oss-20b/` holds one prediction per paper pair and strategy. For example, `pair1_direct.json` contains the direct answer for the first pair. In `results/openai_gpt-oss-20b/`, `results.md` compares the six answers and `scores.csv` records the gold labels, predicted labels, claim agreement, and explanation scores.

To create the same per-prediction layout for a fresh run in a separate directory, run `python3 run.py --output reproduced.json --outputs-dir reproduced/outputs`. Grade the new answers before comparing scores.

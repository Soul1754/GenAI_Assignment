# Detecting scientific conflicts with prompting

This experiment compares the two strategies in the Assignment 1 report. The direct prompt asks for the main disagreement. The revised evidence-comparison prompt asks what each study tested, whether its results held under retesting, and which conflict category fits the evidence. Both use the same abstracts and the same JSON instructions in `prompts/shared.txt`.

## Run the experiment

These steps use Terminal on macOS or Linux. You need Python 3 and a Groq API key. The runner uses the Python standard library.

### 1. Open the project

If you already have the assignment folder, open a terminal in the directory containing `run.py`. For a fresh checkout, run:

```sh
git clone https://github.com/Soul1754/GenAI_Assignment.git
cd GenAI_Assignment
```

Check that Python can start the runner:

```sh
python3 run.py --help
```

The [data/](data/) folder includes all three paper pairs. Each pair contains two abstracts and a gold label with the paper references. The runner reads the pair ID from the gold file and uses the two abstracts as evidence.

### 2. Set your Groq API key

Create a key in the [Groq Console](https://console.groq.com/keys). In the project directory, open or create `.env`:

```sh
nano .env
```

Enter the line below, replacing the placeholder with your own key. In nano, press Ctrl+O, Enter, then Ctrl+X to save and exit.

```dotenv
GROQ_API_KEY=your_key_here
```

Load the key into the current terminal. Repeat this command when starting a new terminal session:

```sh
set -a
. ./.env
set +a
```

### 3. Run both prompts and inspect the output

```sh
python3 run.py --output reproduced.json --outputs-dir reproduced/outputs
```

The runner sends six requests to Groq: one direct prompt and one revised evidence-comparison prompt for each of the three pairs. It uses `openai/gpt-oss-20b`, temperature 0, and seed 42. A successful run prints `Wrote 6 predictions to reproduced.json`.

```sh
python3 -m json.tool reproduced.json
ls reproduced/outputs/openai_gpt-oss-20b/
```

The first command displays all six predictions. The second lists the individual JSON files, such as `pair1_direct.json`. Compare your new predictions with the recorded results below. Wording and classifications can vary between runs.

## Results used in the report

Under `ASSIGNMENT_1/`, `outputs/openai_gpt-oss-20b/` holds one prediction per paper pair and strategy. For example, `pair1_direct.json` contains the direct answer for the first pair. In `results/openai_gpt-oss-20b/`, `results.md` compares the six answers and `scores.csv` records the gold labels, predicted labels, claim agreement, and explanation scores.

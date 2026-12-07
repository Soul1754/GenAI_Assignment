# Detecting scientific conflicts with prompting

This experiment compares the two strategies in the Assignment 1 report. The direct prompt asks for the main disagreement. The revised evidence-comparison prompt asks what each study tested, whether its results held under retesting, and which conflict category fits the evidence. Both use the same abstracts and the same JSON instructions in `prompts/shared.txt`.

## Run the experiment

These steps use Terminal on macOS or Linux. You need Python 3, a Groq API key, and the assignment’s `data/` folder. The runner uses the Python standard library.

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

### 2. Add the three paper pairs

The input files are supplied separately from the GitHub code. If your project already contains `data/pair1/`, `data/pair2/`, and `data/pair3/`, continue to step 3. Otherwise, copy the supplied `data` folder next to `run.py`. For example, if you placed it in Downloads:

```sh
cp -R "$HOME/Downloads/data" ./data
```

Each pair directory needs `abstract_a.txt`, `abstract_b.txt`, and `gold.json`. The runner reads the pair ID from the JSON and sends the two abstracts to the model.

### 3. Set your Groq API key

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

### 4. Run both prompts and inspect the output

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

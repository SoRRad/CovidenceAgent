# Covidence Screening Agent

Python and Playwright assistant for Covidence title and abstract screening using Microsoft Edge on Windows.

## Requirements

- Windows
- Python 3.10 or newer
- Microsoft Edge
- A Covidence account with saved login access
- Optional: an OpenAI API key for GPT recommendations

## Installation

Open PowerShell in this project folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install playwright
python -m playwright install chromium
```

The Playwright Chromium package is used as the automation protocol. The browser launched by the scripts is Microsoft Edge through `executable_path`.

Set the optional API key for the current PowerShell session:

```powershell
$env:OPENAI_API_KEY = "your-key-here"
```

For a persistent user setting:

```powershell
[Environment]::SetEnvironmentVariable("OPENAI_API_KEY", "your-key-here", "User")
```

## Project structure

```text
CovidenceAgent/
  01_launch_covidence.py
  02_detect_study_cards.py
  03_extract_study.py
  04_test_click.py
  05_gpt_recommendation.py
  06_screen_with_confirmation.py
  utils/
    browser.py
    selectors.py
    extraction.py
    recommendation.py
  edge_profile/
  archive/
  README.md
```

## Run the scripts

Run commands from the project folder.

```powershell
python 01_launch_covidence.py
python 02_detect_study_cards.py
python 03_extract_study.py
python 04_test_click.py
python 05_gpt_recommendation.py
python 06_screen_with_confirmation.py
```

For scripts 02 through 04 and 06:

1. Edge opens Covidence automatically.
2. Log in if prompted.
3. Open the project `Nerve Study Disruption Index`.
4. Navigate to title/abstract screening.
5. When the prompt appears in PowerShell, press Enter.

## Script explanation

- `01_launch_covidence.py` verifies the shared Edge launcher.
- `02_detect_study_cards.py` detects visible study containers and writes `study_cards.json`.
- `03_extract_study.py` extracts only the first visible study card.
- `04_test_click.py` highlights No, Maybe, and Yes inside the first card without clicking.
- `05_gpt_recommendation.py` asks GPT to classify pasted title and abstract text.
- `06_screen_with_confirmation.py` recommends a decision, waits for approval, clicks once, and logs the result.
- `utils/browser.py` owns Edge launch and persistent profile lifecycle.
- `utils/selectors.py` finds decision controls inside a card.
- `utils/extraction.py` discovers cards and extracts card-local fields.
- `utils/recommendation.py` contains the OpenAI API call and screening protocol.

## Output files

- `study_cards.json`: visible card records from the diagnostic script.
- `screening_log.csv`: approved decisions with timestamp, study ID, title, decision, and reason.

## Microsoft Edge notes

The browser executable is configured as:

```text
C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe
```

If Edge is installed elsewhere, change `EDGE_PATH` in `utils/browser.py`.

The profile is stored in `edge_profile` beside the scripts. Do not delete it unless you intend to log in again. Close other Edge windows using this profile before launching the agent; persistent profile directories are not meant to be opened by two browser processes at once.

## Troubleshooting

### No study cards detected

Navigate to the actual title/abstract screening view, wait for cards to load, and rerun `02_detect_study_cards.py`. The script only considers visible containers containing a `#` study ID and at least two of No, Maybe, or Yes.

### Edge executable not found

Check this command in PowerShell:

```powershell
Test-Path "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
```

Update `EDGE_PATH` in `utils/browser.py` if the result is `False`.

### Playwright import error

Activate the virtual environment, then reinstall:

```powershell
python -m pip install playwright
```

### Playwright browser error

For this project, Edge is the executable, while Playwright supplies Chromium-compatible automation. If Playwright is missing its driver files, run:

```powershell
python -m playwright install
```

### OpenAI key error

Verify the variable exists:

```powershell
$env:OPENAI_API_KEY
```

Restart VS Code or open a new terminal after setting a persistent user variable.

### Covidence login changes

Keep `edge_profile` in the project. Do not copy browser data into source control. If login fails, open Covidence and complete login manually, then rerun the script.

## Next development steps

1. Tune card detection using `study_cards.json` and Covidence DOM diagnostics.
2. Replace heuristic title, author, journal, and abstract field rules with stable card-specific selectors.
3. Add pagination and repeated-screening loop support.
4. Add duplicate-study and already-screened protections.
5. Add unit tests with saved sanitized HTML fixtures.
6. Add a review queue before a batch screening run.

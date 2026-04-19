# How to launch the app

You do **not** need to type install commands yourself. Use the launcher script for your computer.

## One-time setup: install Python

1. Download **Python 3.10 or newer** from [https://www.python.org/downloads/](https://www.python.org/downloads/).
2. Run the installer.
3. **Windows:** On the first installer screen, check **“Add python.exe to PATH”**, then continue with the default options.

If Python is missing, the launcher will show a short message with the same download link.

---

## Windows: run the app

1. Open the project folder (the same folder that contains `run_app.bat` and `app.py`).
2. **Double-click** `run_app.bat`.

The first run may take a minute while it creates a `.venv` folder and installs packages. Your browser should open to the app (usually [http://localhost:8501](http://localhost:8501)).

---

## Mac or Linux: run the app

1. Open **Terminal**.
2. Go to the project folder, for example:

   ```bash
   cd /path/to/this/folder
   ```

   Replace `/path/to/this/folder` with the real path where `run_app.sh` lives.

3. **Only the first time**, allow the script to run:

   ```bash
   chmod +x run_app.sh
   ```

4. Start the app:

   ```bash
   ./run_app.sh
   ```

The first run may take a minute while it creates `.venv` and installs packages. Your browser should open to the app (usually [http://localhost:8501](http://localhost:8501)).

---

## Stop the app

Close the terminal window (Windows) or press **Ctrl+C** in Terminal (Mac/Linux).

---

## If something goes wrong

- **“Could not find Python”** (Windows) or **“Could not find python3”** (Mac/Linux): install Python using the link above, then try the launcher again. On Windows, reinstall with **“Add python.exe to PATH”** checked, or use a Python install that includes the **py** launcher.
- **Browser does not open:** open a browser yourself and go to [http://localhost:8501](http://localhost:8501).
- **Page does not load:** security or firewall software may be blocking local connections; allow Python or Terminal for **localhost** if prompted.

---

## What the script does (for the curious)

It creates a local virtual environment in `.venv`, installs everything listed in `requirements.txt`, then starts the Streamlit app in `app.py`. You only need to run `run_app.bat` or `run_app.sh` each time.

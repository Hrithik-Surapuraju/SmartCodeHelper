# Smart Code Helper Help Guide

This guide explains how to download, install, run, and use **Smart Code Helper** on Windows.

## What This App Does

Smart Code Helper is a Python + Streamlit application that helps developers:

- Explain code
- Debug bugs
- Refactor code
- Generate test cases
- Convert code from one language to another
- Ask custom questions about code

## Screenshots

### App Overview

![App overview](screenshots/overview.png)

### Loaded Demo Code

![Loaded demo](screenshots/demo-loaded.png)

### Language Conversion Workflow

![Language conversion](screenshots/conversion-section.png)

### Release Header

![Release header](screenshots/hero.png)

### Control Panel

![Control panel](screenshots/sidebar.png)

Screenshots are saved in the [`screenshots`](screenshots) folder.

## Prerequisites

Before installing the app, make sure you have these:

### 1. Windows PC

This project was prepared and tested on Windows with PowerShell.

### 2. Python 3.14 or compatible Python 3.x

You need Python installed before running the app.

To check if Python is installed:

```powershell
python --version
```

If that does not work, try:

```powershell
py --version
```

### 3. pip

`pip` is Python's package installer.

Check it with:

```powershell
pip --version
```

### 4. OpenAI API Key

The app can open and show the interface without an API key, but the assistant features require:

- `OPENAI_API_KEY`

## How To Install Prerequisites

### Install Python

1. Open [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Download the Windows installer
3. Run the installer
4. Make sure **Add Python to PATH** is checked
5. Click **Install Now**
6. If asked about long paths, choose **Yes**
7. Restart PowerShell after installation

After installation, verify:

```powershell
python --version
pip --version
```

## How To Download The App

### Option 1. Download ZIP from GitHub

1. Open the repository on GitHub
2. Click **Code**
3. Click **Download ZIP**
4. Extract the ZIP to a folder such as:

```text
C:\SmartCodeHelper
```

### Option 2. Clone with Git

If Git is installed:

```powershell
git clone <your-github-repo-url>
cd SmartCodeHelper
```

## Project Files

Main files in this project:

- `app.py` - Streamlit user interface
- `ai_client.py` - OpenAI integration and prompt building
- `requirements.txt` - Python dependencies
- `sample_complex_code.py` - Built-in demo code
- `screenshots/` - Saved screenshots for documentation

## How To Install The App

Open PowerShell in the project folder:

```powershell
cd C:\SmartCodeHelper
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

If `python` is not available on PATH but Python is installed locally, you can use the full interpreter path. Example:

```powershell
& 'C:\Users\Surap\AppData\Local\Python\pythoncore-3.14-64\python.exe' -m pip install -r requirements.txt
```

## How To Set The API Key

In PowerShell:

```powershell
$env:OPENAI_API_KEY="your_openai_api_key_here"
```

This sets the key for the current PowerShell session.

## How To Run The App

From the project folder:

```powershell
python -m streamlit run app.py
```

If `python` is not recognized, use the installed interpreter path:

```powershell
& 'C:\Users\Surap\AppData\Local\Python\pythoncore-3.14-64\python.exe' -m streamlit run app.py
```

After starting, open the local URL shown in PowerShell. It usually looks like:

```text
http://localhost:8501
```

## How To Use The App

### 1. Open the app in your browser

When Streamlit starts, it gives you a local URL.

### 2. Load demo code or paste your own code

You can:

- Click **Load June 2025 demo** to test quickly
- Paste your own source code into the editor area

### 3. Choose a task

The app supports tasks such as:

- Explain this code
- Fix this bug
- Optimize this function
- Generate test cases
- Refactor this code
- Convert code between languages
- Ask a custom question

### 4. For language conversion

If you choose **Convert code between languages**, enter:

- Source language
- Target language

Examples:

- Python -> JavaScript
- Java -> Python
- C# -> TypeScript
- C++ -> Go

### 5. Review Prompt Preview

The right side of the app shows **Prompt preview** so you can see what is being sent to the model.

### 6. Click Run assistant

The app will return the explanation, fix, refactor, tests, or converted code.

## Quick Demo Flow

Use this when showing the app to someone else:

1. Start the app
2. Click **Load June 2025 demo**
3. Select **Explain this code**
4. Review **Prompt preview**
5. Click **Run assistant**

## Troubleshooting

### Python is not recognized

Try:

```powershell
py --version
```

or use the full interpreter path:

```powershell
& 'C:\Users\Surap\AppData\Local\Python\pythoncore-3.14-64\python.exe' -m streamlit run app.py
```

### pip is not recognized

Use:

```powershell
python -m pip install -r requirements.txt
```

### Streamlit is not recognized

Use:

```powershell
python -m streamlit run app.py
```

### API key is missing

The UI will open, but assistant requests will not run until this is set:

```powershell
$env:OPENAI_API_KEY="your_openai_api_key_here"
```

### Port already in use

Run Streamlit on another port:

```powershell
python -m streamlit run app.py --server.port 8507
```

## Recommended GitHub Repo Additions

If you publish this on GitHub, it helps to include:

- `README.md` for the main project overview
- `GITHUB_HELP.md` for detailed installation and usage help
- `screenshots/` for UI images
- A short demo video later if you want stronger presentation

## Files Added For This Guide

- `GITHUB_HELP.md`
- `screenshots/overview.png`
- `screenshots/demo-loaded.png`
- `screenshots/conversion-section.png`
- `screenshots/hero.png`
- `screenshots/sidebar.png`
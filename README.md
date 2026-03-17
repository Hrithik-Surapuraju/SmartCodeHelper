# Smart Code Helper

A Python + Streamlit code assistant for explaining code, debugging issues, generating tests, refactoring logic, and converting code between languages.

![Release](https://img.shields.io/badge/release-June%202025-1f7a5c)
![Version](https://img.shields.io/badge/version-v2025.6-c96a2b)
![Python](https://img.shields.io/badge/python-3.x-blue)
![Streamlit](https://img.shields.io/badge/streamlit-1.46.1-red)
![OpenAI SDK](https://img.shields.io/badge/openai-1.86.0-black)

## Overview

Smart Code Helper gives developers a simple workspace to:

- Explain code step by step
- Debug likely issues
- Refactor and improve readability
- Generate unit test cases
- Convert code between languages
- Ask custom questions about code

It includes a built-in demo, prompt preview, and configurable source-to-target language conversion.

## Screenshots

### App Overview

![App overview](screenshots/overview.png)

### Loaded Demo

![Loaded demo](screenshots/demo-loaded.png)

### Language Conversion

![Language conversion](screenshots/conversion-section.png)

### Release Header

![Release header](screenshots/hero.png)

### Control Panel

![Control panel](screenshots/sidebar.png)

## Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [How To Use](#how-to-use)
- [Built-In Demo](#built-in-demo)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Detailed Help](#detailed-help)

## Features

- Code explanation
- Bug detection and debugging help
- Refactoring support
- Test case generation
- Source language -> target language conversion
- Prompt preview before execution
- Built-in demo code sample

## Prerequisites

Before running the app, install:

- Windows with PowerShell
- Python 3.x
- pip
- An OpenAI API key for assistant features

Check your environment:

```powershell
python --version
pip --version
```

If `python` is not available, try:

```powershell
py --version
```

## Quick Start

### 1. Download the project

Clone the repository:

```powershell
git clone <your-github-repo-url>
cd SmartCodeHelper
```

Or download the ZIP from GitHub and extract it to:

```text
C:\SmartCodeHelper
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

If Python is installed locally but not on PATH, use:

```powershell
& 'C:\Users\Surap\AppData\Local\Python\pythoncore-3.14-64\python.exe' -m pip install -r requirements.txt
```

### 3. Set your API key

```powershell
$env:OPENAI_API_KEY="your_openai_api_key_here"
```

### 4. Run the app

```powershell
python -m streamlit run app.py
```

If needed, use the full Python path:

```powershell
& 'C:\Users\Surap\AppData\Local\Python\pythoncore-3.14-64\python.exe' -m streamlit run app.py
```

Then open the local URL shown in PowerShell, usually:

```text
http://localhost:8501
```

## How To Use

1. Open the app in your browser.
2. Click **Load June 2025 demo** or paste your own code.
3. Choose a task such as:
   - Explain this code
   - Fix this bug
   - Optimize this function
   - Generate test cases
   - Refactor this code
   - Convert code between languages
   - Ask a custom question
4. Review **Prompt preview**.
5. Click **Run assistant**.

### Language Conversion

If you choose **Convert code between languages**, enter:

- Source language
- Target language

Examples:

- Python -> JavaScript
- Java -> Python
- C# -> TypeScript
- C++ -> Go

## Built-In Demo

The app includes a demo file, [sample_complex_code.py](sample_complex_code.py), containing a session-analysis example with:

- dataclasses
- sorting and grouping
- session splitting by timeout
- summary statistics

Quick demo flow:

1. Start the app
2. Click **Load June 2025 demo**
3. Select **Explain this code**
4. Review **Prompt preview**
5. Click **Run assistant**

## Project Structure

- [app.py](app.py): Streamlit user interface
- [ai_client.py](ai_client.py): OpenAI integration and prompt building
- [sample_complex_code.py](sample_complex_code.py): Built-in demo code
- [requirements.txt](requirements.txt): Dependency pins
- [screenshots](screenshots): Saved app screenshots
- [GITHUB_HELP.md](GITHUB_HELP.md): Full help and installation guide

## Troubleshooting

### Python is not recognized

```powershell
py --version
```

Or use the full interpreter path:

```powershell
& 'C:\Users\Surap\AppData\Local\Python\pythoncore-3.14-64\python.exe' -m streamlit run app.py
```

### pip is not recognized

```powershell
python -m pip install -r requirements.txt
```

### Streamlit is not recognized

```powershell
python -m streamlit run app.py
```

### API key is missing

The UI opens, but assistant requests will not run until:

```powershell
$env:OPENAI_API_KEY="your_openai_api_key_here"
```

### Port already in use

Run on another port:

```powershell
python -m streamlit run app.py --server.port 8507
```

## Detailed Help

For full setup, installation, and usage instructions, see [GITHUB_HELP.md](GITHUB_HELP.md).
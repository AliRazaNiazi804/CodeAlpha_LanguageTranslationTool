# Language Translation Tool

A Python desktop application with a Tkinter graphical interface. The project integrates a translation library and text-to-speech functionality.

## Features

- Enter text and request translation through the configured translation service.
- Choose a target language (the available languages depend on the translation service).
- Copy translated text using the clipboard integration.
- Read text aloud using text-to-speech.

## Technology

- Python
- Tkinter (standard-library GUI)
- `translate` (translation service wrapper)
- `pyttsx3` (text-to-speech)
- `pyperclip` (clipboard)

## Run locally

1. Install Python 3.8 or later.
2. Clone this repository and open its directory.
3. Install the third-party packages:

```bash
pip install translate pyttsx3 pyperclip
```

4. Run the application:

```bash
python "import tkinter as tk.py"
```

Tkinter is included with many standard Python installations. It is not normally installed with pip. Translation requests require an internet connection and depend on the external translation service.

## Repository contents

- `import tkinter as tk.py` — application source
- `requirements.txt` — dependency list
- `QUICK_START.md` — additional setup notes

## Notes

This is an educational internship project. Translation quality, language availability, and service uptime are controlled by the external provider.

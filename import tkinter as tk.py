import tkinter as tk
from tkinter import ttk, messagebox
from translate import Translator
import pyperclip
import pyttsx3

# Initialize translator & TTS engine
translator = Translator(from_lang="en", to_lang="es")
engine = pyttsx3.init()
# Set male voice
voices = engine.getProperty('voices')
if len(voices) > 0:
    engine.setProperty('voice', voices[0].id)  # Use male voice (typically first voice)
engine.setProperty('rate', 150)  # Set speech rate

# Available languages (common ones)
lang_dict = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Chinese": "zh",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Hindi": "hi",
    "Dutch": "nl",
    "Turkish": "tr",
    "Polish": "pl"
}
lang_names = list(lang_dict.keys())

def translate_text():
    src_lang = lang_dict[src_combo.get()]
    dest_lang = lang_dict[dest_combo.get()]
    text = input_text.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Warning", "Please enter some text.")
        return
    try:
        translator = Translator(from_lang=src_lang, to_lang=dest_lang)
        translated = translator.translate(text)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
    except Exception as e:
        messagebox.showerror("Error", f"Translation failed: {e}")

def copy_output():
    text = output_text.get("1.0", tk.END).strip()
    if text:
        pyperclip.copy(text)
        messagebox.showinfo("Copied", "Translated text copied to clipboard!")

def speak_output():
    text = output_text.get("1.0", tk.END).strip()
    if text:
        engine.say(text)
        engine.runAndWait()

# GUI setup
root = tk.Tk()
root.title("🌍 Advanced Language Translation Tool")
root.geometry("850x650")
root.configure(bg="#f0f0f0")

# Title
title_label = tk.Label(root, text="🌍 Advanced Language Translation Tool", font=("Arial", 18, "bold"), bg="#2c3e50", fg="white", pady=15)
title_label.pack(fill=tk.X)

# Main frame with padding
main_frame = tk.Frame(root, bg="#f0f0f0")
main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

# Language selection frame
lang_frame = tk.Frame(main_frame, bg="#ecf0f1", relief=tk.RAISED, bd=1)
lang_frame.pack(fill=tk.X, pady=10)

# Source language
src_label = tk.Label(lang_frame, text="📍 Source Language:", font=("Arial", 11, "bold"), bg="#ecf0f1")
src_label.pack(anchor=tk.W, padx=10, pady=8)
src_combo = ttk.Combobox(lang_frame, values=lang_names, state="readonly", font=("Arial", 10), width=40)
src_combo.set("English")
src_combo.pack(anchor=tk.W, padx=10, pady=(0, 10))

# Target language
dest_label = tk.Label(lang_frame, text="🎯 Target Language:", font=("Arial", 11, "bold"), bg="#ecf0f1")
dest_label.pack(anchor=tk.W, padx=10, pady=8)
dest_combo = ttk.Combobox(lang_frame, values=lang_names, state="readonly", font=("Arial", 10), width=40)
dest_combo.set("Spanish")
dest_combo.pack(anchor=tk.W, padx=10, pady=(0, 10))

# Input text section
input_label = tk.Label(main_frame, text="✍️  Enter text to translate:", font=("Arial", 11, "bold"), bg="#f0f0f0")
input_label.pack(anchor=tk.W, pady=(10, 5))
input_text = tk.Text(main_frame, height=6, width=100, font=("Arial", 10), bg="white", relief=tk.SUNKEN, bd=2)
input_text.pack(pady=(0, 10), fill=tk.BOTH, expand=True)

# Translate button
translate_btn = tk.Button(main_frame, text="🔄 TRANSLATE", command=translate_text, bg="#3498db", fg="white", font=("Arial", 12, "bold"), padx=20, pady=10, relief=tk.RAISED, bd=2)
translate_btn.pack(pady=10)

# Output text section
output_label = tk.Label(main_frame, text="📄 Translated text:", font=("Arial", 11, "bold"), bg="#f0f0f0")
output_label.pack(anchor=tk.W, pady=(10, 5))
output_text = tk.Text(main_frame, height=6, width=100, font=("Arial", 10), bg="#e8f8f5", relief=tk.SUNKEN, bd=2)
output_text.pack(pady=(0, 10), fill=tk.BOTH, expand=True)

# Buttons: Copy & TTS
btn_frame = tk.Frame(main_frame, bg="#f0f0f0")
btn_frame.pack(pady=15, fill=tk.X)

copy_btn = tk.Button(btn_frame, text="📋 Copy to Clipboard", command=copy_output, bg="#2ecc71", fg="white", font=("Arial", 11, "bold"), padx=15, pady=8, relief=tk.RAISED, bd=2)
copy_btn.pack(side=tk.LEFT, padx=5)

speak_btn = tk.Button(btn_frame, text="🔊 Speak (Male Voice)", command=speak_output, bg="#e74c3c", fg="white", font=("Arial", 11, "bold"), padx=15, pady=8, relief=tk.RAISED, bd=2)
speak_btn.pack(side=tk.LEFT, padx=5)

root.mainloop()
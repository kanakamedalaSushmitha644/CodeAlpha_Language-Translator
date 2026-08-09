import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyttsx3
import pyperclip

# Initialize Text-to-Speech Engine
engine = pyttsx3.init()

def speak_text(text):
    if text.strip():
        engine.say(text)
        engine.runAndWait()

def translate_text():
    source_lang = src_lang_cb.get().lower()
    target_lang = tgt_lang_cb.get().lower()
    text = input_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter some text to translate!")
        return

    try:
        translated = GoogleTranslator(source=source_lang, target=target_lang).translate(text)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
    except Exception as e:
        messagebox.showerror("Error", f"Translation failed: {str(e)}")

def copy_to_clipboard():
    text = output_text.get("1.0", tk.END).strip()
    if text:
        pyperclip.copy(text)
        messagebox.showinfo("Success", "Translated text copied to clipboard!")

# Setup UI Window
root = tk.Tk()
root.title("Magic Language Translator")
root.geometry("600x500")
root.configure(bg="#f0f4f8")

# Title Header
title_label = tk.Label(root, text="🌐 AI Language Translator", font=("Helvetica", 18, "bold"), bg="#f0f4f8", fg="#333")
title_label.pack(pady=10)

# Language Options
languages = ["auto", "english", "spanish", "french", "german", "chinese (simplified)", "japanese", "hindi", "arabic", "russian"]

lang_frame = tk.Frame(root, bg="#f0f4f8")
lang_frame.pack(pady=5)

tk.Label(lang_frame, text="From:", font=("Helvetica", 10, "bold"), bg="#f0f4f8").grid(row=0, column=0, padx=5)
src_lang_cb = ttk.Combobox(lang_frame, values=languages, state="readonly", width=15)
src_lang_cb.set("auto")
src_lang_cb.grid(row=0, column=1, padx=5)

tk.Label(lang_frame, text="To:", font=("Helvetica", 10, "bold"), bg="#f0f4f8").grid(row=0, column=2, padx=5)
tgt_lang_cb = ttk.Combobox(lang_frame, values=languages[1:], state="readonly", width=15)
tgt_lang_cb.set("spanish")
tgt_lang_cb.grid(row=0, column=3, padx=5)

# Input Box
tk.Label(root, text="Enter Text Below:", font=("Helvetica", 10), bg="#f0f4f8").pack(anchor="w", padx=20)
input_text = tk.Text(root, height=5, width=65, font=("Helvetica", 11))
input_text.pack(padx=20, pady=5)

# Translate Button
translate_btn = tk.Button(root, text="Translate ✨", font=("Helvetica", 12, "bold"), bg="#4CAF50", fg="white", command=translate_text)
translate_btn.pack(pady=10)

# Output Box
tk.Label(root, text="Translated Text:", font=("Helvetica", 10), bg="#f0f4f8").pack(anchor="w", padx=20)
output_text = tk.Text(root, height=5, width=65, font=("Helvetica", 11))
output_text.pack(padx=20, pady=5)

# Extra Features (Copy & Speak Buttons)
btn_frame = tk.Frame(root, bg="#f0f4f8")
btn_frame.pack(pady=10)

copy_btn = tk.Button(btn_frame, text="📋 Copy", font=("Helvetica", 10), bg="#2196F3", fg="white", command=copy_to_clipboard)
copy_btn.grid(row=0, column=0, padx=10)

speak_btn = tk.Button(btn_frame, text="🔊 Listen", font=("Helvetica", 10), bg="#FF9800", fg="white", command=lambda: speak_text(output_text.get("1.0", tk.END)))
speak_btn.grid(row=0, column=1, padx=10)

root.mainloop()
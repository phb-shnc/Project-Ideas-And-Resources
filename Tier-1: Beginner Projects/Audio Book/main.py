# TODO: Understand each line of code
# TODO: Improve audio (better voice and fix choppy-ness)
# TODO: Export to Audio Files

import re
import shutil
import subprocess
from tkinter import Tk
from tkinter.filedialog import askopenfilename
import pyttsx3
from PyPDF2 import PdfReader

def pick_pdf() -> str:
    root = Tk()
    root.withdraw()
    path = askopenfilename(
        title="Select a PDF",
        filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
    )
    root.destroy()
    return path

def speak_text(text: str, engine=None) -> None:
    cleaned = " ".join(text.split())
    if not cleaned:
        return

    if shutil.which("espeak-ng"):
        chunks = [c.strip() for c in re.split(r"(?<=[.!?])\s+", cleaned) if c.strip()]
        for chunk in chunks:
            subprocess.run(["espeak-ng", chunk], check=True)
    else:
        engine.say(cleaned)
        engine.runAndWait()

def main() -> None:
    book = pick_pdf()
    if not book:
        print("No file selected.")
        return

    reader = PdfReader(book)
    total_pages = len(reader.pages)
    engine = None if shutil.which("espeak-ng") else pyttsx3.init()

    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        print(f"Reading page {i}/{total_pages}...")
        speak_text(text, engine=engine)

if __name__ == "__main__":
    main()
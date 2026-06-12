"""
Basic Encryption & Decryption Tool - GUI Version
Project 2 - DecodeLabs Industrial Training Kit
Author: Lohitaksh Raj
Batch: 2026
"""

import tkinter as tk
from tkinter import ttk, messagebox


def caesar_cipher(text: str, shift: int, mode: str = "encrypt") -> str:
    if mode == "decrypt":
        shift = -shift
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result


def vigenere_cipher(text: str, key: str, mode: str = "encrypt") -> str:
    if not key.isalpha():
        raise ValueError("Vigenère key must contain only letters.")
    result = ""
    key = key.lower()
    key_index = 0
    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 97
            if mode == "decrypt":
                shift = -shift
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
            key_index += 1
        else:
            result += char
    return result


class CipherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lohitaksh_Raj - Encryption & Decryption 🔐")
        self.root.geometry("620x680")
        self.root.configure(bg="#1e1e2e")
        self.root.resizable(False, False)

        self.cipher_type = tk.StringVar(value="caesar")
        self.build_ui()

    def build_ui(self):
        # Title
        tk.Label(
            self.root,
            text="🔐  Lohitaksh_Raj Encryption & Decryption Tool",
            font=("Helvetica", 20, "bold"),
            bg="#1e1e2e",
            fg="#ffffff"
        ).pack(pady=(25, 5))

        tk.Label(
            self.root,
            text="Lohitaksh_Raj • Project 2 • Batch 25May-25June,2026",
            font=("Helvetica", 11),
            bg="#1e1e2e",
            fg="#a0a0b0"
        ).pack(pady=(0, 15))

        # Cipher selector
        selector_frame = tk.Frame(self.root, bg="#1e1e2e")
        selector_frame.pack(pady=5)

        tk.Label(
            selector_frame,
            text="Cipher Type:",
            font=("Helvetica", 11),
            bg="#1e1e2e",
            fg="#ffffff"
        ).pack(side="left", padx=5)

        tk.Radiobutton(
            selector_frame, text="Caesar", variable=self.cipher_type,
            value="caesar", bg="#1e1e2e", fg="#ffffff",
            selectcolor="#2d2d44", activebackground="#1e1e2e",
            activeforeground="#ffffff", font=("Helvetica", 11),
            command=self.on_cipher_change
        ).pack(side="left", padx=5)

        tk.Radiobutton(
            selector_frame, text="Vigenère", variable=self.cipher_type,
            value="vigenere", bg="#1e1e2e", fg="#ffffff",
            selectcolor="#2d2d44", activebackground="#1e1e2e",
            activeforeground="#ffffff", font=("Helvetica", 11),
            command=self.on_cipher_change
        ).pack(side="left", padx=5)

        # Input text
        tk.Label(
            self.root, text="Enter your text:",
            font=("Helvetica", 12), bg="#1e1e2e", fg="#ffffff"
        ).pack(anchor="w", padx=40, pady=(15, 3))

        self.input_text = tk.Text(
            self.root, height=4, width=60, font=("Courier", 12),
            bg="#2d2d44", fg="#ffffff", insertbackground="#ffffff",
            relief="flat", bd=8, wrap="word"
        )
        self.input_text.pack(padx=40, pady=5)

        # Key entry
        key_frame = tk.Frame(self.root, bg="#1e1e2e")
        key_frame.pack(pady=10)

        self.key_label = tk.Label(
            key_frame, text="Shift Key (1-25):",
            font=("Helvetica", 11), bg="#1e1e2e", fg="#ffffff"
        )
        self.key_label.pack(side="left", padx=5)

        self.key_entry = tk.Entry(
            key_frame, font=("Courier", 12), width=15,
            bg="#2d2d44", fg="#ffffff", insertbackground="#ffffff",
            relief="flat", bd=6
        )
        self.key_entry.pack(side="left", padx=5)
        self.key_entry.insert(0, "3")

        # Buttons
        button_frame = tk.Frame(self.root, bg="#1e1e2e")
        button_frame.pack(pady=15)

        tk.Button(
            button_frame, text="🔒  Encrypt",
            font=("Helvetica", 12, "bold"), bg="#27ae60", fg="#ffffff",
            relief="flat", width=12, cursor="hand2",
            command=lambda: self.process("encrypt")
        ).pack(side="left", padx=8)

        tk.Button(
            button_frame, text="🔓  Decrypt",
            font=("Helvetica", 12, "bold"), bg="#3498db", fg="#ffffff",
            relief="flat", width=12, cursor="hand2",
            command=lambda: self.process("decrypt")
        ).pack(side="left", padx=8)

        tk.Button(
            button_frame, text="🗑  Clear",
            font=("Helvetica", 12, "bold"), bg="#e74c3c", fg="#ffffff",
            relief="flat", width=10, cursor="hand2",
            command=self.clear_all
        ).pack(side="left", padx=8)

        # Output text
        tk.Label(
            self.root, text="Result:",
            font=("Helvetica", 12), bg="#1e1e2e", fg="#ffffff"
        ).pack(anchor="w", padx=40, pady=(10, 3))

        self.output_text = tk.Text(
            self.root, height=4, width=60, font=("Courier", 12),
            bg="#27273d", fg="#27ae60", relief="flat", bd=8, wrap="word"
        )
        self.output_text.pack(padx=40, pady=5)

        # Copy button
        tk.Button(
            self.root, text="📋  Copy Result",
            font=("Helvetica", 10), bg="#3d3d5c", fg="#ffffff",
            relief="flat", cursor="hand2", command=self.copy_result
        ).pack(pady=5)

        # Status
        self.status_label = tk.Label(
            self.root, text="",
            font=("Helvetica", 10, "italic"),
            bg="#1e1e2e", fg="#a0a0b0"
        )
        self.status_label.pack(pady=5)

        # Footer
        tk.Label(
            self.root, text="Powered by Lohitaksh_Raj",
            font=("Helvetica", 9), bg="#1e1e2e", fg="#606075"
        ).pack(side="bottom", pady=10)

    def on_cipher_change(self):
        if self.cipher_type.get() == "caesar":
            self.key_label.config(text="Shift Key (1-25):")
            self.key_entry.delete(0, tk.END)
            self.key_entry.insert(0, "3")
        else:
            self.key_label.config(text="Keyword (letters):")
            self.key_entry.delete(0, tk.END)
            self.key_entry.insert(0, "SECRET")

    def process(self, mode):
        text = self.input_text.get("1.0", tk.END).strip()
        key = self.key_entry.get().strip()

        if not text:
            messagebox.showwarning("Empty Input", "Please enter some text.")
            return

        try:
            if self.cipher_type.get() == "caesar":
                shift = int(key)
                if not 1 <= shift <= 25:
                    messagebox.showerror("Invalid Key", "Shift must be 1-25.")
                    return
                result = caesar_cipher(text, shift, mode)
                info = f"Caesar Cipher • Shift = {shift} • Mode = {mode.capitalize()}"
            else:
                if not key.isalpha():
                    messagebox.showerror("Invalid Key", "Keyword must contain only letters.")
                    return
                result = vigenere_cipher(text, key, mode)
                info = f"Vigenère Cipher • Key = '{key}' • Mode = {mode.capitalize()}"

            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", result)
            self.status_label.config(text=f"✅ {info}", fg="#27ae60")

        except ValueError:
            messagebox.showerror("Invalid Input", "Please check your key value.")

    def copy_result(self):
        result = self.output_text.get("1.0", tk.END).strip()
        if result:
            self.root.clipboard_clear()
            self.root.clipboard_append(result)
            self.status_label.config(text="📋 Copied to clipboard!", fg="#3498db")

    def clear_all(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)
        self.status_label.config(text="")


def main():
    root = tk.Tk()
    app = CipherApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

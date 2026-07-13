import tkinter as tk
from tkinter import messagebox

class FlashcardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Flashcard Quiz App")
        self.root.geometry("500x400")

        self.flashcards = [
            {"question": "What is Python?", "answer": "A programming language"},
            {"question": "Capital of India?", "answer": "New Delhi"},
            {"question": "2 + 2 =", "answer": "4"}
        ]

        self.current = 0
        self.showing_answer = False

        self.card = tk.Label(root, text="", font=("Arial", 18),
                             wraplength=450, height=5)
        self.card.pack(pady=20)

        self.show_btn = tk.Button(root, text="Show Answer",
                                  command=self.show_answer)
        self.show_btn.pack()

        nav = tk.Frame(root)
        nav.pack(pady=10)

        tk.Button(nav, text="Previous",
                  command=self.previous_card).grid(row=0, column=0, padx=10)

        tk.Button(nav, text="Next",
                  command=self.next_card).grid(row=0, column=1, padx=10)

        edit = tk.Frame(root)
        edit.pack(pady=10)

        tk.Button(edit, text="Add",
                  command=self.add_card).grid(row=0, column=0, padx=5)

        tk.Button(edit, text="Edit",
                  command=self.edit_card).grid(row=0, column=1, padx=5)

        tk.Button(edit, text="Delete",
                  command=self.delete_card).grid(row=0, column=2, padx=5)

        self.display_card()

    def display_card(self):
        self.showing_answer = False
        self.card.config(
            text=self.flashcards[self.current]["question"])
        self.show_btn.config(text="Show Answer")

    def show_answer(self):
        if not self.showing_answer:
            self.card.config(
                text=self.flashcards[self.current]["answer"])
            self.show_btn.config(text="Show Question")
            self.showing_answer = True
        else:
            self.display_card()

    def next_card(self):
        if self.current < len(self.flashcards) - 1:
            self.current += 1
            self.display_card()

    def previous_card(self):
        if self.current > 0:
            self.current -= 1
            self.display_card()

    def add_card(self):
        win = tk.Toplevel(self.root)
        win.title("Add Flashcard")

        tk.Label(win, text="Question").pack()
        q = tk.Entry(win, width=40)
        q.pack()

        tk.Label(win, text="Answer").pack()
        a = tk.Entry(win, width=40)
        a.pack()

        def save():
            self.flashcards.append(
                {"question": q.get(), "answer": a.get()})
            win.destroy()

        tk.Button(win, text="Save", command=save).pack()

    def edit_card(self):
        win = tk.Toplevel(self.root)
        win.title("Edit Flashcard")

        tk.Label(win, text="Question").pack()
        q = tk.Entry(win, width=40)
        q.insert(0, self.flashcards[self.current]["question"])
        q.pack()

        tk.Label(win, text="Answer").pack()
        a = tk.Entry(win, width=40)
        a.insert(0, self.flashcards[self.current]["answer"])
        a.pack()

        def update():
            self.flashcards[self.current]["question"] = q.get()
            self.flashcards[self.current]["answer"] = a.get()
            self.display_card()
            win.destroy()

        tk.Button(win, text="Update", command=update).pack()

    def delete_card(self):
        if len(self.flashcards) == 1:
            messagebox.showinfo("Info", "Cannot delete last flashcard.")
            return

        del self.flashcards[self.current]

        if self.current >= len(self.flashcards):
            self.current = len(self.flashcards) - 1

        self.display_card()

root = tk.Tk()
app = FlashcardApp(root)
root.mainloop()
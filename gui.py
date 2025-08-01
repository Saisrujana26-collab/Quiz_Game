import tkinter as tk
from tkinter import messagebox
from quiz_logic import QuizBrain

quiz = QuizBrain()

def start_quiz():
    window = tk.Tk()
    window.title("Quiz Game")
    window.geometry("500x400")

    question_label = tk.Label(window, text="", wraplength=400, font=("Arial", 14))
    question_label.pack(pady=20)

    selected_option = tk.StringVar()
    radio_buttons = []
    for i in range(4):
        btn = tk.Radiobutton(window, text="", variable=selected_option, value="", font=("Arial", 12))
        btn.pack(anchor="w")
        radio_buttons.append(btn)

    def load_question():
        selected_option.set(None)
        question = quiz.get_question()
        if question:
            question_label.config(text=question['question'])
            for i, opt in enumerate(question['options']):
                radio_buttons[i].config(text=opt, value=opt)
        else:
            messagebox.showinfo("Quiz Completed", f"Your score: {quiz.score}/{len(quiz.questions)}")
            window.quit()

    def submit_answer():
        answer = selected_option.get()
        if not answer:
            messagebox.showwarning("No selection", "Please select an answer.")
            return
        correct = quiz.check_answer(answer)
        if correct:
            messagebox.showinfo("Result", "Correct!")
        else:
            correct_answer = quiz.get_question()['answer']
            messagebox.showinfo("Result", f"Wrong! Correct answer: {correct_answer}")
        quiz.next_question()
        load_question()

    submit_button = tk.Button(window, text="Submit", command=submit_answer)
    submit_button.pack(pady=10)

    load_question()
    window.mainloop()

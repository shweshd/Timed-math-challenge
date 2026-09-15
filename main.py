import random
import time
import tkinter as tk


OPERATORS = ["+", "-", "/", "*"]
MIN_OPERAND = 3
MAX_OPERAND = 12
TOTAL_PROBLEMS = 10


def generate_problem():
    left = random.randint(MIN_OPERAND, MAX_OPERAND)
    right = random.randint(MIN_OPERAND, MAX_OPERAND)
    operator = random.choice(OPERATORS)

    expr = f"{left} {operator} {right}"
    answer = eval(expr)
    answer = round(answer, 2)

    return expr, answer


# ---------------- GAME VARIABLES ----------------

wrong = 0
current_problem = 0
start_time = 0
expr = ""
answer = 0


# ---------------- GAME FUNCTIONS ----------------

def start_game():
    global wrong, current_problem, start_time

    wrong = 0
    current_problem = 0
    start_time = time.time()

    start_button.config(state="disabled")
    answer_entry.config(state="normal")
    submit_button.config(state="normal")

    result_label.config(text="")

    answer_entry.delete(0, tk.END)
    answer_entry.focus()

    show_problem()


def show_problem():
    global expr, answer

    expr, answer = generate_problem()

    # Clear previous question
    problem_text.config(state="normal")
    problem_text.delete("1.0", tk.END)

    # Problem number - WHITE
    problem_text.insert(
        tk.END,
        f"Problem #{current_problem + 1}: ",
        "problem_number"
    )

    # Math question - BLUE
    problem_text.insert(
        tk.END,
        f"{expr} =",
        "question"
    )

    problem_text.config(state="disabled")

    answer_entry.delete(0, tk.END)
    answer_entry.focus()


def check_answer(event=None):
    global wrong, current_problem

    guess = answer_entry.get().strip()

    if guess == "":
        result_label.config(text="Enter your answer first.")
        return

    try:
        guess = float(guess)

        if guess == answer:
            current_problem += 1
            result_label.config(text="Correct!")

            if current_problem == TOTAL_PROBLEMS:
                finish_game()
            else:
                show_problem()

        else:
            wrong += 1
            result_label.config(
                text="Wrong answer! Try again."
            )

            answer_entry.select_range(0, tk.END)
            answer_entry.focus()

    except ValueError:
        result_label.config(
            text="Please enter a valid number."
        )

        answer_entry.select_range(0, tk.END)
        answer_entry.focus()


def finish_game():
    end_time = time.time()
    total_time = round(end_time - start_time, 2)

    problem_text.config(state="normal")
    problem_text.delete("1.0", tk.END)

    problem_text.insert(
        tk.END,
        "Game Finished!",
        "problem_number"
    )

    problem_text.config(state="disabled")

    result_label.config(
        text=f"Nice work!\n\n"
             f"You finished in {total_time} seconds!\n"
             f"Wrong answers: {wrong}"
    )

    answer_entry.config(state="disabled")
    submit_button.config(state="disabled")
    start_button.config(state="normal")


# ---------------- GUI ----------------

window = tk.Tk()

window.title("Timed Math Challenge")
window.geometry("500x400")
window.resizable(False, False)

# Black background
window.config(bg="black")


# ---------------- TITLE ----------------

title_label = tk.Label(
    window,
    text="TIMED MATH CHALLENGE",
    font=("Arial", 24, "bold"),
    bg="black",
    fg="white"
)

title_label.pack(pady=30)


# ---------------- QUESTION ----------------

problem_text = tk.Text(
    window,
    height=1,
    width=30,
    font=("Arial", 20, "bold"),
    bg="black",
    fg="white",
    bd=0,
    highlightthickness=0,
    wrap="none"
)

problem_text.pack(pady=20)


# Problem number = WHITE
problem_text.tag_config(
    "problem_number",
    foreground="white"
)


# Math question = BLUE
problem_text.tag_config(
    "question",
    foreground="#00BFFF"
)


problem_text.config(state="disabled")


# ---------------- ANSWER BOX ----------------

answer_entry = tk.Entry(
    window,
    font=("Arial", 20, "bold"),
    justify="center",
    width=12,
    bg="#222222",
    fg="#FFD700",
    insertbackground="#FFD700",
    disabledbackground="#111111",
    disabledforeground="#555555",
    state="disabled"
)

answer_entry.pack(pady=10)


# ---------------- SUBMIT BUTTON ----------------

submit_button = tk.Button(
    window,
    text="SUBMIT",
    font=("Arial", 14, "bold"),
    width=12,
    bg="#333333",
    fg="white",
    activebackground="#555555",
    activeforeground="white",
    command=check_answer,
    state="disabled"
)

submit_button.pack(pady=10)


# ---------------- RESULT ----------------

result_label = tk.Label(
    window,
    text="",
    font=("Arial", 14),
    bg="black",
    fg="white"
)

result_label.pack(pady=10)


# ---------------- START BUTTON ----------------

start_button = tk.Button(
    window,
    text="START GAME",
    font=("Arial", 14, "bold"),
    width=12,
    bg="#333333",
    fg="white",
    activebackground="#555555",
    activeforeground="white",
    command=start_game
)

start_button.pack(pady=10)


# Press Enter to submit
window.bind("<Return>", check_answer)


# Start GUI
window.mainloop()
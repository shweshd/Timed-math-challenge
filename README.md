# ⏱️ Timed Math Challenge

A simple **Python GUI math game** built with Tkinter that generates random math problems and challenges you to solve them as quickly as possible.

The game supports addition, subtraction, multiplication, and division. Division answers are rounded to a maximum of two decimal places.

## Features

* 🎲 Randomly generated math problems
* ➕ Addition
* ➖ Subtraction
* ✖️ Multiplication
* ➗ Division
* 🖥️ Simple dark-themed GUI
* 🔵 Questions displayed in blue
* 🟡 Answer input displayed in yellow
* 🔢 10 problems per round
* ❌ Tracks incorrect attempts
* ⏱️ Measures total completion time
* 🧮 Division answers rounded to 2 decimal places
* 🔢 Accepts numeric answers such as `1`, `1.0`, and `1.00`
* ⚠️ Handles invalid input without crashing
* ⌨️ Press Enter to submit answers
* 🔄 Allows incorrect answers to be attempted again

## Technologies Used

* Python
* Tkinter
* `random` module
* `time` module

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/shweshd/Timed-math-challenge.git
```

### 2. Open the project folder

```bash
cd Timed-math-challenge
```

### 3. Run the program

```bash
python main.py
```

> Tkinter is included with most standard Python installations. If you are using a custom Python installation and Tkinter is missing, install the appropriate Tk package for your operating system.

## How to Play

1. Run the program.
2. Click **START GAME**.
3. A random math problem will appear.
4. Enter your answer in the yellow input box.
5. Press **Enter** or click **SUBMIT**.
6. If the answer is incorrect, try the same problem again.
7. Continue until all 10 problems are completed.
8. Your total completion time and number of wrong attempts will be displayed.

### Example

```text
        TIMED MATH CHALLENGE

        Problem #1: 7 + 5 =

              [ 12 ]

              SUBMIT

              Correct!

        Problem #2: 9 * 4 =

              [ 36 ]
```

After completing all problems:

```text
        Game Finished!

        Nice work!

        You finished in 18.42 seconds!
        Wrong answers: 1
```

## Project Structure

```text
Timed-Math-Challenge/
│
├── main.py
└── README.md
```

## Concepts Practiced

This project helped practice:

* Variables
* Functions
* Loops
* Conditional statements
* User input
* Exception handling
* Random number generation
* Mathematical operations
* Floating-point numbers
* Rounding numbers
* Time measurement
* String formatting
* Python modules
* GUI development with Tkinter
* Event handling
* Button and input widgets
* GUI state management

## Future Improvements

Possible improvements include:

* Add difficulty levels
* Allow the user to choose the number of problems
* Add a score system
* Add a high-score leaderboard
* Add different time limits
* Add percentage-based accuracy
* Add a visible live timer
* Add sound effects
* Add keyboard shortcuts
* Add more advanced mathematical operations
* Add a restart button
* Add a results/history screen

## Author

**Shwesh Dubey**

This project was created as part of my Python programming practice and project-building journey.

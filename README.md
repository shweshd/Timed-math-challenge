# Timed Math Challenge

A simple Python command-line game that generates random math problems and challenges you to solve them as quickly as possible.

The game supports addition, subtraction, multiplication, and division. Division answers are rounded to a maximum of two decimal places.

## Features

* Randomly generated math problems
* Addition, subtraction, multiplication, and division
* 10 problems per round
* Tracks incorrect attempts
* Measures total completion time
* Division answers rounded to 2 decimal places
* Accepts numeric answers such as `1`, `1.0`, and `1.00`
* Handles invalid input without crashing

## Technologies Used

* Python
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

## How to Play

1. Run the program.
2. Press **Enter** to start.
3. Solve each math problem.
4. Enter your answer and press **Enter**.
5. Incorrect answers can be attempted again.
6. After completing all 10 problems, your total time and wrong answers are displayed.

### Example

```text
Press enter to start!
----------------------
Problem #1: 7 + 5 = 12
Problem #2: 9 * 4 = 36
Problem #3: 5 / 9 = 0.56
Problem #4: 10 - 6 = 4
...
-----------------------
Nice work! You finished in 18.42 seconds!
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

## Future Improvements

Possible improvements include:

* Add difficulty levels
* Allow the user to choose the number of problems
* Add a score system
* Add a high-score leaderboard
* Add different time limits
* Add percentage-based accuracy
* Add more advanced mathematical operations

## Author

**Shwesh Dubey**

This project was created as part of my Python programming practice and project-building journey.

# 🎮 Stone Paper Scissors Game (Python)

A simple **command-line Stone–Paper–Scissors game** built using Python with a **modular structure**, where each function is implemented in a separate file for better organization and scalability.

---

## 📁 Project Structure

```
stone_paper_scissors/
│
├── main.py
│
├── game/
│   ├── __init__.py
│   ├── user_input.py
│   ├── computer_choice.py
│   ├── winner.py
│   ├── display.py
│
└── utils/
    ├── __init__.py
    └── validate.py
```

---

## 🚀 Features

* 🎯 User vs Computer gameplay
* 🔄 Replay option (play multiple rounds)
* ✅ Input validation
* 🧠 Clean modular design (each function in separate file)
* 📦 Easy to extend and maintain

---

## 🛠️ Technologies Used

* Python 3.x
* Standard Library (`random` module)

---

## ▶️ How to Run

1. Clone or download the project:

```
git clone <your-repo-link>
```

2. Navigate to the project folder:

```
cd stone_paper_scissors
```

3. Run the game:

```
python main.py
```

---

## 🎮 How to Play

* Enter one of the following choices:

  * `stone`
  * `paper`
  * `scissors`
* The computer will randomly choose its move.
* The winner will be displayed based on standard rules:

  * Stone beats Scissors
  * Paper beats Stone
  * Scissors beats Paper

---

## 📌 Example Output

```
=== Stone Paper Scissors Game ===

Enter stone, paper, or scissors: stone

You chose: stone
Computer chose: scissors
Winner: User

Play again? (y/n): y
```

---

## 📈 Future Improvements

* 🧮 Score tracking system
* 🏆 Best of 3 / Best of 5 mode
* 🖥️ GUI using Tkinter
* 💾 Save game history to file
* 🔊 Add sound effects

---

## 👨‍💻 Author

* Manu

---

## 📜 License

This project is open-source and free to use for learning purposes.

---

# 🎮 WordQuest – Number Guessing Game & Text Analyzer

**WordQuest** is an interactive Python desktop application that combines an engaging number guessing game with a powerful text analysis tool. Designed with a modern interface, it provides an enjoyable gaming experience while offering useful insights into text files.

Whether you want to challenge your guessing skills or explore word patterns in a document, WordQuest brings both experiences together in one application.

---

## ✨ Features

### 🎯 1. Guess Master – Number Guessing Game

An interactive number guessing game with three difficulty levels:

- **Easy:** Guess a number between 1 and 100.
- **Medium:** Guess a number between 1 and 500.
- **Hard:** Guess a number between 1 and 1000.

Additional features:
- Random number generation.
- Seven attempts per round.
- Instant hints (Too High / Too Low).
- Dynamic attempt tracking.
- Remaining chances indicator.
- Score calculation based on performance.
- Best score tracking for each difficulty.
- New Game functionality.

### 📊 2. Text Intelligence – Word Analyzer

Analyze `.txt` files and discover useful information about their content.

**Analysis includes:**
- Total word count.
- Unique word count.
- Paragraph count.
- Average words per line.
- Question count.
- Top 10 most frequently used words.
- Word frequency table.
- Word length distribution chart.

Additional capabilities:
- Upload text files directly from your computer.
- Case-insensitive word analysis.
- Automatic punctuation handling.
- Visual representation of word statistics.
- Error handling for missing or unreadable files.

---

## 🖥️ Application Interface

WordQuest features a modern dark-themed desktop interface with vibrant cyan and purple accents.

- Interactive dashboard layout.
- Clean navigation between application modules.
- Dynamic statistics cards.
- Visual progress indicators.
- Easy-to-use buttons and input fields.
- Organized data tables and charts.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core programming language |
| Tkinter | Desktop GUI development |
| Random | Random number generation |
| Collections.Counter | Word frequency analysis |
| String | Text and punctuation processing |
| Unittest | Automated testing |

**Dependencies:** No third-party Python packages are required.

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.10 or newer.
- Tkinter support.
- Windows, macOS, or Linux.

### Run the Desktop Application

**Step 1:** Download the project files and extract the folder.

**Step 2:** Open the project directory in a terminal.

**Step 3:** Run the following command:

```bash
python app.py
```

Windows users can alternatively double-click:

```text
run_app.bat
```

### Run the Command-Line Application

WordQuest also includes a menu-driven terminal version.

```bash
python cli.py
```

Or use:

```text
run_cli.bat
```

---

## 🧪 Automated Testing

WordQuest includes automated unit tests to verify its core functionality.

Run the test suite using:

```bash
python -m unittest discover -s tests -v
```

The tests cover:

- Number guessing game logic.
- Higher and lower hints.
- Winning conditions.
- Attempt limits.
- Invalid input handling.
- Score calculation.
- Word counting and frequency analysis.
- Empty and missing text files.

---

## 📁 Project Structure

```text
WordQuest/
│
├── app.py                  # Desktop graphical interface
├── cli.py                  # Command-line application
├── game.py                 # Number guessing game logic
├── word_counter.py         # Text analysis functionality
│
├── samples/
│   └── sample.txt          # Sample text for analysis
│
├── tests/
│   └── test_project.py     # Automated unit tests
│
├── README.md               # Project documentation
├── requirements.txt        # Dependency information
├── run_app.bat             # Launch desktop application
├── run_cli.bat             # Launch CLI application
└── .gitignore              # Git ignored files
```

---

## 💡 Key Programming Concepts

This project demonstrates practical implementation of:

- Functions and modular programming.
- Conditional statements and loops.
- Exception handling and input validation.
- File handling and text processing.
- Dictionaries and data structures.
- Random number generation.
- GUI development using Tkinter.
- Automated testing using Unittest.
- Data visualization using Tkinter Canvas.

---

## 🚀 Future Enhancements

Potential improvements for future versions include:

- Persistent game statistics and leaderboards.
- Additional text file formats such as PDF and DOCX.
- Advanced text analytics and keyword insights.
- Exportable analysis reports.
- Customizable game settings.
- Enhanced charts and data visualization.

---

## 👩‍💻 Developer

**Muskan Joshi**

GitHub: [@muskanjoshi190](https://github.com/muskanjoshi190)

---

<p align="center">

**WordQuest – Play Smart. Analyze Better. Discover More.**

</p>

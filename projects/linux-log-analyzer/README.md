# Linux Log Analyzer

## 📌 About the Project

Linux Log Analyzer is a simple Python-based project that reads a log file and provides a summary of the log entries.

It counts different log levels such as INFO, WARNING, and ERROR, and displays the total number of log entries.

I built this project as part of my Linux and DevOps learning journey to practice Python programming, file handling, and log analysis.

## 🚀 Features

- Reads log files line by line
- Identifies log levels such as INFO, WARNING, and ERROR
- Counts the number of entries for each log level
- Calculates the total number of log entries
- Handles missing files
- Handles file permission errors
- Accepts a log filename through command-line arguments
- Displays a simple log analysis report in the terminal

## 🛠️ Technologies Used

- Python 3
- Linux
- File Handling
- Dictionaries
- Git & GitHub

## 📂 Project Structure

```text
linux-log-analyzer/
├── log_analyzer.py
├── sample.log
└── README.md
```

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/varshini0452/devops-learning.git
```

### 2. Navigate to the project directory

```bash
cd devops-learning/projects/linux-log-analyzer
```

### 3. Run the program

```bash
python3 log_analyzer.py sample.log
```

## 📊 Sample Output

```text
========== LOG ANALYSIS REPORT ==========

INFO: 4
WARNING: 2
ERROR: 4

-----------------------------------------
Total log entries: 10
=========================================
```

*Note: The output depends on the contents of the log file.*

## 📚 What I Learned

Through this project, I practiced:

- Reading files using Python
- Processing files line by line
- Splitting strings using `split()`
- Working with Python dictionaries
- Counting values using `.get()`
- Using `sum()` to calculate totals
- Creating and calling Python functions
- Handling file-related errors
- Accepting command-line arguments

## 🔮 Future Improvements

- Analyze different Linux log formats
- Count and display the most common errors
- Generate reports in a text file
- Add date and time-based log filtering
- Add color-coded output
- Support more log levels and formats

## 👩‍💻 Author

Built as part of my Linux and DevOps learning journey.

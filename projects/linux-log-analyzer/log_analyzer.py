
#!/usr/bin/env python3

"""
Linux Log Analyzer
A beginner-friendly Python tool to analyze log files.
"""

import sys
def count_log_levels(filename):
    log_counts = {}
    
    with open(filename, "r") as file:
        for line in file:
            parts = line.split()
            if not parts:
                continue
            level = parts[0].upper()
            log_counts[level] = log_counts.get(level, 0) + 1
    return log_counts

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 log_analyzer.py <log_file>")
        sys.exit(1)
    filename = sys.argv[1]
    try:
        counts = count_log_levels(filename)
        print("\n========== LOG ANALYSIS REPORT ==========\n")

        for level, count in counts.items():
            print(f"{level}: {count}")
        total = sum(counts.values())

        print("\n-----------------------------------------")
        print(f"Total log entries: {total}")
        print("=========================================\n")

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    except PermissionError:
        print(f"Error: Permission denied while reading '{filename}'.")
        sys.exit(1)

if __name__ == "__main__":
    main()

# Day 3 – Linux Viewing and Searching

**Date:** 04/11/2026

**Goal:** Learn how to view file contents, search for information, and combine commands using pipes and redirection.

## 1. Linux Commands Learned Today

Today, I learned and practised commands used for viewing files, searching information, connecting commands, and redirecting output.

| Command | Purpose |
|---|---|
| `less` | Views large files page by page |
| `head` | Displays the first 10 lines of a file by default |
| `tail` | Displays the last 10 lines of a file by default |
| `grep` | Searches for matching text in files |
| `find` | Searches for files and directories |
| `\|` (Pipe) | Sends the output of one command as input to another command |
| `>` | Redirects output to a file, overwriting its existing contents |
| `>>` | Redirects output to a file, appending it to existing contents |

## 2. Practical Commands

### Viewing files
```bash
less application.log
head application.log
tail application.log
```

### Searching files
```bash
grep "ERROR" application.log
find . -name "*.log"
```

### Pipes
```bash
grep "ERROR" application.log | wc -l
grep "INFO" application.log | sort
```

### Redirection
```bash
grep "ERROR" application.log > errors.txt
echo "INFO New test entry" >> application.log
```

## 3. Key Learnings

- `less` helps view large files without displaying everything at once.
- `grep` searches for specific text inside files.
- `find` searches for files and directories.
- Pipes allow multiple commands to work together.
- `>` overwrites existing file contents.
- `>>` appends output without removing existing contents.

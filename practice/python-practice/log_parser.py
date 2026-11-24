def count_log_levels(filename):

    log_counts = {}

    with open(filename, "r") as file:

        for line in file:

            parts = line.split()

            if len(parts) < 3:
                continue

            level = parts[2]

            log_counts[level] = log_counts.get(level, 0) + 1

    return log_counts


counts = count_log_levels("application.log")

print("Log Summary:")

for level, count in counts.items():
    print(f"{level}: {count}")


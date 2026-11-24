with open("application.log", "r") as file:
    for line in file:
        parts = line.split()

        print(parts)

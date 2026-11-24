with open("application.log", "r") as file:
    for line in file:
 #print(line)   //prints each line   
        parts = line.split()

        level = parts[0]  #prints only words of index 0 in level

        print(level)
#Splits the line wherver white spaces are there

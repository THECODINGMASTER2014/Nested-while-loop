string = str(input("Enter your string :"))
char = str(input("Please Enter your  Character :"))
i = 0
count = 0

while(i <len(string)) :
    if(string[i] == char):
        count = count + 1        
    i = i + 1
print("The total number of times", char, " has occured =", count)
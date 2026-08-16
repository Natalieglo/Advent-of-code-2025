with open("Day-1-puzzle-input.txt", "r") as inputfile:
    lines = inputfile.readlines()


dial = 50
answer = 0


for line in lines:
    direction = line[0]
    distance = int(line[1:])

    if direction == "L":
        dial -= distance
    elif direction == "R":
        dial += distance

    
    dial=dial%100 # -10 mod 100 = 90 somehow??
    

    if dial == 0:
        answer += 1

print("The code to the secret entrance is:", answer)
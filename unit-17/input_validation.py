score = -1

while score < 0 or score > 100:
    score = float(input("Enter a score between 0 and 100: "))
    
    if score < 0 or score > 100:
        print("Invalid score. Please try again.")
    
print(f"You entered a valid score: {score}")
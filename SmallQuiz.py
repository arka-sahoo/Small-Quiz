print("Welcome to the Small Quiz!")
score = 0

print("\nQuestion 1: What is the capital of Nebraska?")
answer = input("Your answer: ")
if answer == "Lincoln":
    print("Correct!")
    score += 1
else:
    print("Incorrect! The answer is Lincoln")

print("\nQuestion 2: What is the capital of Iowa?")
answer = input("Your answer: ")
if answer == "Des Moines":
    print("Correct!")
    score += 1
else:
    print("Incorrect! The answer is Des Moines")

print("\nQuestion 3: What is the capital of Massachusetts?")
answer = input("Your answer: ")
if answer == "Boston":
    print("Correct!")
    score += 1
else:
    print("Incorrect! The answer is Boston")

print("\nQuestion 4: What is the capital of Colorado?")
answer = input("Your answer: ")
if answer == "Denver":
    print("Correct!")
    score += 1
else:
    print("Incorrect! The answer is Denver")

print("\nQuestion 5: What is the capital of Texas?")
answer = input("Your answer: ")
if answer == "Austin":
    print("Correct!")
    score += 1
else:
    print("Incorrect! The answer is Austin")

print(f"Congratulations! You scored {score} out of 5.")
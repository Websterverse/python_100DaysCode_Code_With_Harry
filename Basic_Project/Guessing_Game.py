import random

easy_words = ["cat", "dog", "sun", "book", "tree", "car", "house", "ball", "fish", "bird"]
medium_words = ["elephant", "giraffe", "computer", "mountain", "ocean", "bicycle", "airplane", "camera", "pencil", "flower"]
hard_words = ["hippopotamus", "rhinoceros", "astronomy", "philosophy", "psychology", "architecture", "mathematics", "literature", "engineering", "medicine"]

print("Welcome to the Guessing Game!")
print("Choose a difficulty level: easy, medium, or hard.")

difficulty = input("Enter difficulty level: ").strip().lower()

if difficulty == "easy":
    secert = random.choice(easy_words)
elif difficulty == "medium":
    secert = random.choice(medium_words)
elif difficulty == "hard":
    secert = random.choice(hard_words)
else:
    print("Invalid difficulty level. Defaulting to easy.")
    secert = random.choice(easy_words)
    

attempts = 0 

while True:
    guess = input("Guess the word: ").strip().lower()
    attempts +=1
    if guess == secert:
        print(f"Congratulations! You guessed the word '{secert}' in {attempts} attempts.")
        break
    
    hint = ""
    for i in range(len(secert)):
        if i < len(guess) and guess[i] == secert[i]:
            hint += guess[i]

        else:
            hint += "_"

    print(f"Hint: {hint}")

print("Thanks for playing!")


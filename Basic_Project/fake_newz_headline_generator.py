import random

subjects = ["The cat", "A dog", "The president", "An alien", "A robot" , "A scientist", "A teacher", "A student", "A celebrity", "A politician"]

actions = ["eats", "jumps over", "runs away from", "dances with", "sings to", "fights with", "hugs", "ignores", "teaches", "learns from"]
places_or_things = ["a mouse", "a fence", "a monster", "a spaceship", "a microphone", "a rival", "a friend", "a book", "a crowd", "a problem"]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)
    headline = f"{subject} {action} {place_or_thing}"
    print("Breaking News:" , headline)

    user_input  = input("\n Do you want to Generate another headline? (yes/no): ").strip().lower()
    if user_input != "yes" :
        break


print("Thanks for using the Fake News Headline Generator!")


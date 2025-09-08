# Import random module to use random choice function
import random

# Store list of jokes
jokes = ["I was told that after a vasectomy I wouldn't have kids anymore, my shock when I got home and they were still there.",
         "Why did the computer show up late at work? Becaause it had a 'hard-drive'.",
         "I was about to crack a joke on Ubuntu's text editor, but you might not 'gedit'."]

# Print out one randon joke from our list of jokes
print(random.choice(jokes))
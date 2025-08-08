import random
print("Welcome to Hangman Game")
choose_word = ["putku", "mamma", "putki", "baba"]

#randomly choose the word from the upper given list

word = random.choice(choose_word)
print(word)

placeholder = ""
word_length = len(word)

# print "_" based on the word_length

for i in range(word_length):
    placeholder += " - "
print(placeholder)
   
# Taking the input of guess letter from the user: 
game_over = 
while word_length <=0 :
    guess = input("Enter your guess: ").lower()
    print(guess)
    

# Here I replce the "_" when user guess the right word:

display=""
for letter in word:
    if letter == guess:
        display += letter
    
    else:
        display += " _ "
        
print(display)
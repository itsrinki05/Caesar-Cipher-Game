#  Hangman Challenge

import random


from hangman_words import word_list
from hangman_art import stages ,logo

import hangman_words
lives=6

print(logo)

chosen_word = random.choice(word_list)
print(chosen_word)

placeholder = "" 
word_len=len(chosen_word)
for position in range(word_len):
    placeholder += "_"
print(placeholder)

game_over = False
correct_letters=[]

while not game_over:
    print(f"*****************************{lives}/6 LIVES LEFT *****************************")
    user_guess=input("Guess a letter:").lower()

    if user_guess in correct_letters:
        print(f"you have guess already {user_guess}")

    display = ""

    for letter in chosen_word:
        if letter == user_guess:
            display += letter
            correct_letters.append(user_guess)
        elif letter in correct_letters:
            display += letter
        else:
            display +="_"

    print("word to guess:" + display) 

    if user_guess not in chosen_word:
        lives -=1
        print(f"you guessed { user_guess}, thats mot in the word. you lose a life.")


        if lives ==0:
            game_over = True

            print(f"*****************************it was {chosen_word} YOU LOSE*****************************")
            


    if  "_" not in display:
        game_over = True
        print("***************************** YOU WIN *****************************")

    print(stages[lives])    
    
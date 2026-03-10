#  Hangman Challenge

import random

stages=['''
_____________*
|/      |
|       O
|      /|\
|      / \
|      
-------------
    ''','''
_____________*
|/      |
|       O
|      /|\
|      /
|      
-------------''','''
_____________*
|/      |
|       O 
|      /|\
|       
|      
-------------''','''
_____________*
|/      |
|       O
|      \|
|       
|      
-------------''','''
_____________*
|/      |
|       O 
|       |
|       
|
-------------''','''
_____________*
|/      |
|       O
|      
|       
|      
-------------''','''
_____________*
|/      |
|       
|      
|       
|
--------------      
''']

word_list=["mouse", "keyboard", "memory"]

lives=6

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
    user_guess=input("Guess a letter:").lower()

    display = ""

    for letter in chosen_word:
        if letter == user_guess:
            display += letter
            correct_letters.append(user_guess)
        elif letter in correct_letters:
            display += letter
        else:
            display +="_"

    print(display) 

    if user_guess not in chosen_word:
        lives -=1
        if lives ==0:
            game_over = True
            print("you loose")

    if  "_" not in display:
        game_over = True
        print("you win")

    print(stages[lives])    
    
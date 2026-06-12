import random


word=[]

for i in range(0,5):
    word.append(input("Enter a word: "))
    chosen_word=random.choice(word)


display=[]
for i in range(len(chosen_word)):
    display.append("_")
print(" ".join(display))

lives=3
while lives>0:
    guess=input("Guess a letter:")
    for i in range(len(chosen_word)):
        if guess==chosen_word[i]:
            display[i]=guess
            print(display)
        
    if guess not in chosen_word:
        lives=lives-1    
        print("you have only",lives,"lives left")
        
            
        if lives==0:
            print("you lose")
            break

lives=lives-1


if "_" not in display:
    print("you win","the word is",chosen_word)








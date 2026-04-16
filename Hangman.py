import random

with open("Movie_List.txt","r") as file:
    movies=file.readlines()


word=random.choice(movies).strip().lower()
guesses=[]
allowed_guesses=7
done=False

while not done :
    for letter in word :
        if letter.lower() in guesses or letter ==" " :
            print(letter,end=" ")
        else:
            print("_",end=" ")
    print("")
    guess=input(f"Enter your guess ,incorrect attempts left : {allowed_guesses} " )
    guesses.append(guess.lower())
    if guess.lower() not in word :
        allowed_guesses -= 1
        if allowed_guesses == 0:
            break
    done=True
    for letter in word :
        if letter.lower() not in guesses :
            done=False

    
if done :
    print(f"You found the word it was : {word}!!!")
else:
    print(f"Game over T_T the word was : {word}!!!")






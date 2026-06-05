import random
words=["python","icecream","hot","nisha","play"]
word = random.choice(words)
guessedword=["_"]*len(word)
wrongguesses=0
totalwrongguesses=6
guessedletters=[]
print("=== Welcome to Hangman Game ===")
while wrongguesses<totalwrongguesses:
    print("guessedword:"," ".join(guessedword))
    print("incorrect guess left:",totalwrongguesses-wrongguesses)
    guess=input("enter a letter: ").lower()
    guessedletters.append(guess)
    if guess in word:
        print("correct guess")
        for i in range(len(word)):
            if word[i]==guess:
                guessedword[i]=guess
    else:
        print("wrong guess")
        wrongguesses+=1
if wrongguesses==totalwrongguesses:
    print("Game over!the word was:",word)





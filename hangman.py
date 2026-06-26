import random

words = ["shivam", "harsh", "baljeet", "nitin", "kapil"]

word = random.choice(words)
lives = 6

ans = ["-"] * len(word)

while lives > 0:

    guess = input("Enter a letter: ")

    if guess in word:
        for i in range(len(word)):
            if guess == word[i]:
                ans[i] = guess

        print(ans)

        if "-" not in ans:
            print("You won!")
            break

    else:
        print("Wrong guess")
        lives -= 1

if lives == 0:
    print("You lost!")
    print("Word was:", word)
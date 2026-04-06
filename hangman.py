word = "hello"
guessed = ["_"] * len(word)
attempts = 6
used = []

while attempts > 0:
    print(" ".join(guessed))
    guess = input("Enter letter: ")

    if guess in used:
        continue

    used.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        attempts -= 1

    if "_" not in guessed:
        print("You win:", word)
        break
else:
    print("You lose:", word)

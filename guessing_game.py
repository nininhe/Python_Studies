secret_word = "planice"
guess = " "
guess_count = 5
out_of_guesses = False

while guess != secret_word and out_of_guesses == True:  
	if guess_count > 0:
		guess = input("Guess the hidden word.\nHint: praires are this, the word is in portuguese. \nYou have " + str(guess_count) + " left.\n")
	if guess != "secret_word":
		print("Dang! You got it wrong! Gotta try again.\n")
		guess_count = guess_count - 1
	if guess_count <= 0:
		out_of_guesses = True

if guess == secret_word:
	print("Congrats! You've guessed the word!")
if out_of_guesses == True:
	print("Youre out of guesses.")

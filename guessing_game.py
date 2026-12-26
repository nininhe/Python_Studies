secret_word = " "

while secret_word != "planice":
	secret_word = input("Guess the hidden word.\nHint: praires are this, the word is in portuguese. \n")
	if secret_word != "planice":
		print("Dang! You got it wrong! Gotta try again.\n")
	
print("Congrats! You've guessed the word!")

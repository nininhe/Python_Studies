secret_word = "Karina"
guess = " "
guess_count = 0
guess_limit = 3
out_of_guesses = False

while guess != secret_word and not(out_of_guesses): # the user shall continue if theyre not out of guesses. (out_of_guesses == False)
	if guess_count < guess_limit:
		guess = input("Guess nininhe's ultimate from kpop: ")
		guess_count += 1
	else:
		out_of_guesses = True

if out_of_guesses == True:
	print("Youre out of guesses.")
else:
	print("You've won!") 

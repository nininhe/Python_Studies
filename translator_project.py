def translate(word):
	translation = "" # the final form of our word 
	for letter in word: # go thru every letter in the word we choose
		if letter in "AEIOUaeiou":
			translation = translation + "g" # the letter value cant be modified.
		else: 
			translation = translation + letter 
# if a have a vowel, itll put a g into my translation (not replacement, the for loop constructs the word letter by letter). if not, the letter will be added normally.
	return translation

# we can use input tho
phrase = input("Write a perfect and immaculate sentence or word. I'm gonna make it look fabulous: ")
print(translate(phrase))
# print(translate("I love my kyute potatoes"))


sentence = input("Enter a sentence: ")
words = sentence.split()
words.sort()
print("Sorted sentence:", ' '.join(words))
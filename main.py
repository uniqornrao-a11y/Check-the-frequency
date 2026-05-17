#Write a program to check the frequency of a value in a dictionary - {'Codingal' : 2, 'is' : 2, 'best' : 2, 'for' : 2, 'Coding' : 1}
sentence = input("Enter a sentence to find the frequency of a word in: ")
word_frequencies = {}
split_sentence = sentence.split()
for i in split_sentence:
    if i in word_frequencies.keys():
        word_frequencies[i] = word_frequencies[i]+1
    else:
        word_frequencies[i] = 1

print(word_frequencies)
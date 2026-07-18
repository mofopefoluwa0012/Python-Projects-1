#Vowel counter: count the number of vowels in a sentence
st = "There is a lot of vowels in this sentence but the vowel counter wll set us the exact number"
def vowel_counter(sentence):
    counter = 0
    for word in sentence:
        if word.lower() in ['a','e','i','o','u']:
            counter += 1
        else:
            pass
    return counter

print(vowel_counter(st))


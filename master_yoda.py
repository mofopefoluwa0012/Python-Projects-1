#Given a sentence, return the sentence with the words reversed
def master_yoda(sentence):
    words = sentence.split()
    first_word = words[0]
    reversed_words = []
    reversed_sentence = ''
    for word in words:
        previous = words.pop()
        reversed_words.append(previous)
    for every in reversed_words:
        reversed_sentence += every + ' '
    return reversed_sentence + first_word

it = master_yoda('we are ready')
print(it)

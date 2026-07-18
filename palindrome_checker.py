#Palindrome checker: Check if a word reads the same backward and forward

def reverse_input(raw_input):
    raw_list = list(raw_input)
    reversed_list = []
    count = 0
    for i in raw_list:
        reversed_list.append(raw_list[-1-count])
        count += 1
    return reversed_list

word = input("Enter a word: ").lower().replace(' ','')
reversed_word_list = reverse_input(word)
reversed_word = ''
for i in reversed_word_list:
    reversed_word += i
if word == reversed_word:
    print("Palindrome Status: True")
else:
    print("Palindrome Status: False")

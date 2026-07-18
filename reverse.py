#Write a program to reverse an input e.g  1234 -> 4321
def reverse_input(raw_input):
    raw_list = list(raw_input)
    reversed_list = []
    count = 0
    for i in raw_list:
        reversed_list.append(raw_list[-1-count])
        count += 1
    return reversed_list

#print(reverse_input('True'))
        

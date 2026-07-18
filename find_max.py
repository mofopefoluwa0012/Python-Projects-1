#Taking an infinite number of numbers, find the largest, therefore show the degree of largeness in the form of a>b>c>...>n
just_some_list = [1,2,3,4,6,7,5]
def find_max(numbers):
    max_num = 0
    for num in numbers:
        if num > max_num:
            max_num = num
        else:
            pass
    return max_num

def show_degree_of_size(numbers):
    arranged_string = ''
    for _ in range(len(numbers)):
        max_number = find_max(numbers)
        arranged_string += f'{max_number}>'
        numbers.remove(max_number)
    return arranged_string[0:-1]
    
maximum = find_max(just_some_list)
print(maximum)
arrangement = show_degree_of_size(just_some_list)
print(arrangement)

#Find the second largest number in a list without sorting the list
def second_max(numbers):
    max_number = 0
    for num in numbers:
        if num > max_number:
            max_number = num
        else:
            pass
    numbers.remove(max_number)
    second_max_number = 0
    for n in numbers:
        if n > second_max_number:
            second_max_number = n
        else:
            pass
    return second_max_number

mylist = [1,2,3,4,5,6,7,8,9,10]
second_max_number = second_max(mylist)
print(f'Second largest number: {second_max_number}')
            

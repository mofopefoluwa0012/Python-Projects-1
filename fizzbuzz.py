#FizzBuzz Program
mylist = []

for num in range(1,101):
    if num%3 == 0 and num%5 == 0:
        mylist.append('FizzBuzz')
    elif num%3 == 0:
        mylist.append('Buzz')
    elif num%5 == 0:
        mylist.append('Fizz')
    else:
        mylist.append(num)
print(mylist)

        

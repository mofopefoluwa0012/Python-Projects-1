#Check if a number is a prime number or not by returning status as prime number or composite
def prime_checker(num):
    factors = ''
    for i in range(2,11):
        if num%i == 0 and num != i:
            factors += f'{i},'
        else:
            pass
    if len(factors) == 0:
        print(f"{num} is a prime number")
    else:
        print(f"{num} is a composite number")
    return ''

for i in range(2,101):
    print(prime_checker(i))

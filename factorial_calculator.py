#Factorial calculator 5! = 5*4*3*2*1
def factorial(n):
    factorial = 1
    for all in range(1,n+1):
        factorial *= all
    return factorial

print(factorial(4))

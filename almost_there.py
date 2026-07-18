# given an integer n, return True if n is within 10 of  either 100 or 200
def almost_there(n):
    if (n-100) =< 10:
        return True
    else:
        return False

print(almost_there(90)) #--> True
print(almost_there(104)) # --> True
print(almost_there(150)) # --> False
print(almost_there(209)) # --> True

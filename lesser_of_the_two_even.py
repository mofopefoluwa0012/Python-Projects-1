#Return lesser of two given numbers if both are even but the greater number if one or both is odd:
def lesser_of_two_even(num1,num2):
    if num1%2 == 0 and num2%2 == 0:
        if num1<num2:
            return num1
        else:
            return num2
    else:
        if num1>num2:
            return num1
        else:
            return num2

print(lesser_of_two_even(2,4))
print(lesser_of_two_even(5,4))
print(lesser_of_two_even(9,10))
print(lesser_of_two_even(12,16))

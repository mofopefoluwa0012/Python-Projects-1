# Generate multiplication table for a number up to n by specifying the number, limit
def multiplication_table(n,l): #n= number of mulitplication, l = limit of multiplication
    table_dict = {}
    increment = 1
    print("="*25 + f"\nMULTIPLICATION TABLE {n}\n" + "="*25)
    for num in range(1, l+1):
        table_dict[f'{n}*{increment}'] = n * num
        increment += 1
    for a,b in table_dict.items():
        print(a,'=',b)
    return ''
    
print(multiplication_table(30,12))

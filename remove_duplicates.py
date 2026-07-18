#Remove duplicates from a list e.g [1,1,2,2,3,3,4,4,5,5] -> [1,2,3,4,5]
def filter(array):
    filtered_array = []
    for each in array:
        if each not in filtered_array:
            filtered_array.append(each)
        else:
            pass
    return filtered_array

print(filter([1,1,2,3,2,4,4,5,6,5,7,7]))

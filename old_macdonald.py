# Write a function that capitalzes the first and fouth letter of a name
def old_macdonald(name):
    name_list = []
    capitalized_name = ''
    for letter in name:
        name_list.append(letter)
    name_list[0] = name_list[0].capitalize()
    name_list[3] = name_list[3].capitalize()
    for letter in name_list:
        capitalized_name += letter
    return capitalized_name

print(old_macdonald('macdonald))

#write a function that takes a two-word string and returns trueif both words begin with the same letter
def animal_crackers(text):
    text_list = text.split()
    if text_list[0][0].lower() == text_list[1][0].lower():
        return True
    else:
        return False

print(animal_crackers('Levelheaded Llama'))
print(animal_crackers('Crazy Kangaroo'))

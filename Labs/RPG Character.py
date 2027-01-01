full_dot = '●'
empty_dot = '○'
def create_character(name,strength,intelligence,charisma):
    stats=(strength,intelligence,charisma)
    if not isinstance(name,str):
        return "The character name should be a string"
    if name=='':
        return "The character should have a name"
    if len (name)>10:
        return("The character name is too long")
    if ' ' in name:
        return("The character name should not contain spaces")
    if any(not isinstance(value,int)for value in stats):
        return "All stats should be integers"
    if any(value<1 for value in stats):
        return 'All stats should be no less than 1'
    if any(value>4 for value in stats):
        return "All stats should be no more than 4"
    if not sum(stats)==7:
        return 'The character should start with 7 points'
    str_line='STR '+full_dot*strength+empty_dot*(10- strength)
    int_line='INT '+full_dot*intelligence+empty_dot*(10-intelligence)
    cha_line="CHA "+full_dot*charisma+empty_dot*(10-charisma)
    result = name + '\n' + str_line + '\n' + int_line + '\n' + cha_line
    return result
print(create_character('ren',4,2,1))



    

    




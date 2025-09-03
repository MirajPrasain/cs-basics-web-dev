def print_colored(text, color_code):
    print(f"\033[{color_code}m{text}\033[0m")

print_colored("Boom!!", 33)

def goodbye(): 
    print('goodbye') #prints goodbye

print(goodbye())   #prints none as there is no return value


def mult(x, y = 0): 
    product = x * y 
    return product


print(mult(5,4))



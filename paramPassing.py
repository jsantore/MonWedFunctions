

def do_weird_stuff(number, name):
    number = number +6
    name = name.upper()
    print(f"{number} is {name}")

def make_smoothie(ingredient1, ingrediant2):
    smoothie = ingredient1 + 'and' +ingrediant2 + 'smoothie'
    return smoothie


def main():
    value = 10
    do_weird_stuff(value, "comp151")
    print(f"aFTER CALL TO ODD FUNCTION{value} is {value}")
    smoothie_name = make_smoothie('apple', "strawberry")
    print(smoothie_name)

main()
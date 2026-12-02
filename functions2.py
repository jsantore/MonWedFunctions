def add_two_numbers(first, second):
    result = first + second
    return result

def calc_momentum(mass, vel):
    momentum = mass * vel
    return momentum

def main():
    mass = float(input("Enter the  mass of the test object:"))
    velocity = float(input("Enter the  velocity of the test object:"))
    a_variable = add_two_numbers(mass, velocity)
    print(f"First result of add is {a_variable}")
    another_variable = calc_momentum(mass, velocity)

main()
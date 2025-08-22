def make_card(name=None, age=None, message="Have a good day."):
    if name is None:
        name = input("Enter your name: ")
    if age is None:
        age = int(input("Enter your age: "))
                        
    greeting = f"Hello {name} ({age} years old)!\n{message}"
    return greeting

print(make_card())
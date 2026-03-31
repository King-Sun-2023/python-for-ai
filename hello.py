class Greeter:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return (f"Hello, {self.name}!")
    
if __name__ == "__main__":
    greeter = Greeter("World")
    print(greeter.greet())  


class Farewell:
    def __init__(self, name):
        self.name = name

    def say_goodbye(self):
        return f"Goodbye, {self.name}!"

if __name__ == "__main__":
    farewell = Farewell("World")
    print(farewell.say_goodbye())   

def add_print(a, b):
    result = a + b
    print(f"The sum of {a} and {b} is: {result}")   
    return result







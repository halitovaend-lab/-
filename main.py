from calculator import add, subtract

def hello():
    print("Hello, World!")

def greet(name):
    print(f"Hello, {name}!")

if __name__ == "__main__":
    hello()
    print(f"2 + 3 = {add(2, 3)}")
    print(f"10 - 4 = {subtract(10, 4)}")

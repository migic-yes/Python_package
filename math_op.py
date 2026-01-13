def add(a, b):
    print(f"Adding {a} and {b} = {a + b}")
def subtract(a, b):
    print(f"Subtracting {b} from {a} = {a - b}")
def divide(a, b):
    if b != 0:
        print(f"Dividing {a} by {b} = {a / b}")
    else:
        print("Error: Division by zero")
print("math_op module loaded")

if __name__ == "__main__":
    add(10, 15)
    subtract(20, 10)
    divide(5, 10)
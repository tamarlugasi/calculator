import sys


def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b

def mul(a, b):
    return a * b

def substract(a,b):
    return a-b

def main():
    if (len(sys.argv)-1!=3):
     print("Usage: python calculator.py <operation> <a> <b>")
     return
    operation=sys.argv[1]
    a=float(sys.argv[2])
    b=float(sys.argv[3])
    if operation=="add":
        print(add(a,b))
    elif operation=="divide":
        print(divide(a,b))
    elif operation=="mul":
        print(mul(a,b))
    elif operation=="substract":
            print(substract(a,b))
    else:
        print("the action is not recognized")

if __name__ == "__main__":
     main()

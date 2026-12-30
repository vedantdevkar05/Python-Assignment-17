import arithmetic
def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))

    ret = arithmetic.Add(value1, value2)
    print("Addition is :", ret)

    ret = arithmetic.Sub(value1, value2)
    print("Subtraction is :", ret)

    ret = arithmetic.Mult(value1, value2)
    print("Multiplication is :", ret)

    ret = arithmetic.Div(value1, value2)
    print("Division is :", ret)

if __name__ == "__main__":
    main()

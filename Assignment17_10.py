def SumDigits(no):
    sum = 0
    digit = 0

    if(no < 0):
        no = -no

    while(no > 0):
        digit = no % 10
        sum = sum + digit
        no = no // 10

    return sum

def main():
    value = int(input("Enter number : "))

    ret = SumDigits(value)
    print("Addition of digits :", ret)

if __name__ == "__main__":
    main()

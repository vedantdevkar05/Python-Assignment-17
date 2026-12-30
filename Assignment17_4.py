def SumFactors(no):
    sum = 0
    for i in range(1, (no // 2) + 1):
        if(no % i == 0):
            sum = sum + i
    return sum

def main():
    value = int(input("Enter number : "))

    ret = SumFactors(value)
    print("Addition of factors is :", ret)

if __name__ == "__main__":
    main()

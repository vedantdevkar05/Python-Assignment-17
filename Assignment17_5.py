def CheckPrime(no):
    if(no <= 1):
        return False

    for i in range(2, (no // 2) + 1):
        if(no % i == 0):
            return False

    return True

def main():
    value = int(input("Enter number : "))

    ret = CheckPrime(value)

    if(ret == True):
        print("It is Prime Number")
    else:
        print("It is Not Prime Number")

if __name__ == "__main__":
    main()

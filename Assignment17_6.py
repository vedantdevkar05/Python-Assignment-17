def DisplayPattern(no):
    for i in range(no, 0, -1):
        for j in range(i):
            print("*", end="\t")
        print()

def main():
    value = int(input("Enter number : "))

    DisplayPattern(value)

if __name__ == "__main__":
    main()

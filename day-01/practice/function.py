def sum_num():
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))

    print("Total =", num1 + num2)


while True:
    sum_num()

    stop = input("Stop? yes/no: ")

    if stop == "yes":
        break
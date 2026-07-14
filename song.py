def number(num):
    if num%2 == 0:
        return "EVEN"
    else:
        return "ODD"
print(number(int(input("Enter a number:"))))
try:
    x = int(input("Whats x? "))
except ValueError:
    print("Enter integer value")
print(f"value of x is {x}")
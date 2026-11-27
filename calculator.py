x = float(input("First Number "))
y = float(input("Second Number "))
op = (int)(input("\nChoose options: \n1. add\n2. subtract\n3. Multiply\n4. divide\n"))
if(op==1):
    z = round(x+y)
    print(f"{z:,}")
elif op == 2:
    print(x-y)
elif op == 3:
    print(x*y)
elif op == 4:
    z = round(x/y,2)
    print(z)



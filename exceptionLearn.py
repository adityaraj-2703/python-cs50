def getint():
    while(True):
        try:
            x = int(input("Whats x? "))
            return x
        except ValueError:
            pass
    

def main():
    x = getint()
    print(f"value of x is {x}")


main()
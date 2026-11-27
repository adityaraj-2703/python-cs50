


def main():
    x = int(input("Whats value of x? "));
    val = is_even(x)
    if val:
        print("X is even")
    else:
        print("X is odd")



def is_even(x):
    return x%2==0

main()
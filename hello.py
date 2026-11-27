#hello World

"""
fljnle
fjksl
sdlf

name = input("Whats your name? ")
print("hello,", name)
print(name)
print(f"hello2, {name}")

print("hello , \"friend\"" )



name = input("Whats your name, Sir? ").strip().title()
first, last = name.split(" ")
print(f"Hello, {first}")

"""

def main():
    name = input("Whats your name? ")
    hello(name)
    hello()

def hello(name="World"):
    print(f"Hello, {name}")

main()

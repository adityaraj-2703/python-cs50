i = 3
while i>0:
    print("Hi")
    i-=1

for i in range(3):
    print("meow")

print("meow\n" * 3, end="")

print("run function")

def main():
    number = get_Number()
    meow(3)

def meow(n):
    for _ in range(n):
        print("meow")

def get_Number():
    while(True):
        n = int(input("Whats n? "))
        if(n>0):
            return n
        else:
            continue
    

main()
# Function 1
def myfunction1(n):
    if n <= 0:
        return
    for i in range(0, n+1):
        print("Codingal")
    myfunction1(n//2)
    myfunction1(n//3)


# Function 2
def myfunction2(n):
    if n <= 1:
        return
    print("Codingal")
    myfunction2(n-1)


# Main program
print("Recurrence Relations for the given functions:\n")

print("Function 1:")
print("T(n) = T(n/2) + T(n/3) + n\n")

print("Function 2:")
print("T(n) = T(n-1) + 1")


# Optional: run the functions
n = int(input("\nEnter a value of n to run the functions: "))

print("\nRunning myfunction1:")
myfunction1(n)

print("\nRunning myfunction2:")
myfunction2(n)

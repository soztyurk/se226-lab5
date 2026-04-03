#1)

def factorial(x):
    if x == 0 or x==1 :
        return 1
    return x * factorial(x-1)


#2)

abs_term = lambda x, i: (x ** (2 * i)) / factorial(2 * i)


def exp_x(x, n):
    total = 0
    i = 0
    while i < n:
        term = abs_term(x, i)
        if i % 2 == 0:
            total = total + term
        else:
            total = total - term
        i = i + 1
    return total


result = 0

#3)

def geometric(n, r):

    global result
    if n < 0:
        return
    result = result + (r ** n)
    geometric(n - 1, r)


num = int(input("Enter a number to find its factorial: "))
print("Factorial is calculating...")
print("Factorial of", num, "=", factorial(num))

print()

x = float(input("Enter x: "))
n = int(input("Enter number of terms (n): "))
print("Series is calculating...")
print("Result of the series =", exp_x(x, n))

print()

n = int(input("Enter number of terms (n): "))
r = float(input("Enter common ratio (r): "))
result = 0
print("Geometric series is calculating...")
geometric(n, r)
print("Geometric series result =", result)

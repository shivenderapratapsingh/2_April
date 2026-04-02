import time

# factorial recursion
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

# fibonacci recursion
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

square = lambda x: x*x
cube = lambda x: x*x*x

start = time.time()
print("Factorial:", factorial(5))
print("Fibonacci:", fibonacci(6))
end = time.time()

print("Square:", square(4))
print("Cube:", cube(4))
print("Execution time:", end-start)
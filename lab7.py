# decorator
def logger(func):
    def wrapper():
        print("Function started")
        func()
        print("Function ended")
    return wrapper

@logger
def say_hello():
    print("Hello")

say_hello()

# generator
def numbers(n):
    for i in range(n):
        yield i

for num in numbers(5):
    print(num)
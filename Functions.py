def squrr (num):
    return num*num

print(squrr(int(input())))

def is_even(number):
    return number% 2  ==0

print(is_even(int(input())))


def count_vowels(text):
    suma = 0
    for i in text:
        suma += 1
    return suma

print(count_vowels((input())))


def multiply_all(*args):
    multiplication =1
    for num in args:
        multiplication *=num
    return multiplication
print(multiply_all(1,2,3,4,5))


def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b

while True:
    x = float(input('Enter 1st number: '))
    y = float(input('Enter 2nd number: '))
    op = input('Choose operation (+ - * /): ')

    if op == '+':
        print(add(x, y))
    elif op == '-':
        print(sub(x, y))
    elif op == '*':
        print(mul(x, y))
    elif op == '/':
        print(div(x, y))
    else:
        print('Wrong operation')

    print('great')
    again = input('Again? (y/n): ')
    if again == 'n':
        break

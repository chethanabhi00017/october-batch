# print('Secure Connection Has been established to bank account')
# try:
#     p=int(input('Enter your principal amount : '))
#     t=int(input('Enter the duration : '))
#     r=10
#     si=(p*t*r)/100
#     print('simple interset = ',si)
# except:
#     print('Please provide a numerical value')
# print('Secure connection has been closed to the bank server')#####exception handling

# print('Secure Connection Has been established to bank account')
# try:
#     p=int(input('Enter your principal amount : '))
#     t=int(input('Enter the duration : '))
#     r=10
# except:
#     print('Please provide a numerical value')
# else:
#     si=(p*t*r)/100
#     print('simple interset = ',si)
     
    
# print('Secure connection has been closed to the bank server')#####exception else


# print('Execution started normally')

# lst = [10, 20, 0, 40, 50]
# d = {1: 'C', 2: 'Java', 3: 'Python', 4: 'C++'}

# try:
#     r = int(input('Enter the rank of the language: '))
#     print(d[r])

#     num = int(input('Enter the index of numerator: '))
#     den = int(input('Enter the index of denominator: '))

#     print(lst[num] / lst[den])

# except KeyError:
#     print('Key does not exist')

# except IndexError:
#     print('Index out of bounds')

# except ZeroDivisionError:
#     print('Division by zero')

# except:
#     print('Key some issue occurred')

# print('Execution terminated normally')######catches the value error

def validate(mob):
    if len(mob)==10:
        print('Valid Mobile Number')
    else:
        raise ValueError
def main():
    mob=input()
    validate(mob)
main()
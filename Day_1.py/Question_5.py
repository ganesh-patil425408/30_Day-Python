'''take a number from user 
find 
smallest number 
largest number 
sun of all numbers
Average of all numbers
'''

def largest():
    a,b=map(int,input("Enter First Number : ").split())
    if a<b:
        print(f"largest number f is {b}")
    elif a==b:
        print(f"Number is equal {a,b}")
    else:
        print(f"Largest Number s is {a}")
largest()
def smallest():
    a,b=map(int,input("Enter Two Numbers : ").split())
    if a>b:
        print(F"number smallest is {b} ")
    elif a==b:
        print(f"both Number is same your number's is {a}")
    else:
        print(f"Smallest Number is {a} ")
smallest()
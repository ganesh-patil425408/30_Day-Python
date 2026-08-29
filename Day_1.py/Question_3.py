'''Take number from user 
    Check if it is prime or not'''

i=0
number=int(input("Enter a number : "))
is_prime=True
for i in range(2,number):
 if number%i==0:
    is_prime=False
    break
 
if is_prime:
 print(f"{number} is  Prime")
else:
 print(f"{number} is Not Prime")
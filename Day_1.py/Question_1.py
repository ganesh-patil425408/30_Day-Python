'''Take a Number from user 
   Print all number from 1 to that number 
   but If number is divisible by 3 print "Fizz" 
     If number is divisible by 5 print "Buzz"
     If diviible 3 and  5 print "FizzBuzz"
    otherwise print the number '''
# comment


number = int (input("Enter A Number : "))
for i in range(1,number+1):
    if i % 3==0 and i%5==0:
        print("FizzBuzz")
    elif i%3==0:
        print("Fizz")
    elif i%5==0:
        print("Buzz")
    else:
        print(i)
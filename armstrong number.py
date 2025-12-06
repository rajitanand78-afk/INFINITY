number=int(input("ENTER THE NUMBER YOU WANT TO CHECK AS A ARMSTRONG NUMBER: "))
temp=number
sum=0

while temp > 0:
    digit=temp%10
    sum +=digit**3
    temp //=10
if sum == number:
    print(number,"IS A ARMSTRONG NUMNER.") 
else:
    print(number,"IS NOT A ARMSTRONG NUMNER.")         

num1=int(input("enter the num1:"))
num2=int(input("enter the num2:"))
operator=input("give operator:")
if(operator=="+"):
    print(f"addition:{num1+num2}")
elif(operator=="-"):
    print(f"substraction:{num1-num2}")
elif(operator=="*"):
    print(f"multiplication:{num1*num2}")
elif(operator=="/"):
    print(f"division:{num1/num2}")
elif(operator=="/"):
    print(f"module:{num1%num2}")
elif(operator=="**"):
    print(f"squaring:{num1**num2}")
elif(operator=="square"):    
    print(f"square:{num1**2}")
elif(operator=="cube"):    
    print(f"cube:{num1**3}")
else:
    print("invalid operator")    
    

       




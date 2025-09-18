'''def name(a,b):
    
    print(a+b)
name(4,5)    
name(66,69)'''
#num=int(input("num: "))
def calculator(a,b):
 operator=int(input("operator: "))
 if operator =="+":
    print(a+b)
 elif operator =="-": 
    print(a-b)
 elif operator =="*":
    print(a*b)
 elif operator =="/":
    print(a/b) 

calculator(100,100)

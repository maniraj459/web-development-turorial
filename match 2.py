x=int(input("Enter the value of x:"))
match x:
  case 1:
    print("the value is one")
  case _ if x!=20:
    print("the value is not zero")
  case _ if x!=10:
    print("the value is not 10")
  
  case _:
    print("the value is:",x)      
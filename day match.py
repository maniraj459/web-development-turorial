x=int(input("Choose the number from [1-7] \nTo display the corresponding day: "))
match x:
  case 1:
    print("It's Sunday")
  case 2:
    print("It's Monday")
  case 3:
    print("It's Tuesday")
  case 4:
    print("It's Wednesday") 
  case 5:
    print("It's Thrusday")
  case 6:
    print("It's Friday")
  case 7:
    print("It's Saturday")
  case _:
    print("OPPSSSS INVALID DAY!!!")             
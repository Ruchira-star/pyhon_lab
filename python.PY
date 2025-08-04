start=int(input("Enter the starting number(e.g.,1):"))

end= int(input("Enter the ending number (e.g.,100):"))


for num in range (start, end+1):
    if num % 3==0 and num % 5==0:
          print ("ABCD EFGH")
    elif num %3==0:
         print ("ABCD")
    elif num %5 ==0:
        print ("EFGH")
    else:
        print("start value must be less than or equal to end value")
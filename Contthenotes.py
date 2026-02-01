Amount=int(input("Enter amount:"))
           
note1=Amount//100
note2=(Amount%100)//50
note3=((Amount%100)%50)//10 

print("100:",note1)
print("50:",note2)
print("10:",note3)
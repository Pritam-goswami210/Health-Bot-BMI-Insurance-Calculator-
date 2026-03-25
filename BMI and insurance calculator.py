#BMI (body mass index)
Name = input("Entre your name:- ")
weigth = float(input("Entre your weight in Kg :- "))
height = float(input("Entre your height in metre:- "))
age = int(input("Entre your age in years :- "))
smoke = input("Do you smoke 'yes/no' :- ").lower()
#PartA(BMI calculator)
bmi = weigth/(height*height) 
if(bmi<18.5):
    print("Status under weight")
elif(18.5<= bmi <25):
    print("Status Healthy Weight")
else:
    print(" Stauts Overweight")
#partB(The Insurance Price)
price =5000
if(18.5<= bmi <25):
    price =price
if(age>45):
    price = price+2000
if(bmi>=25):
    price=price+1000
if(smoke =="yes"):
    price=price+3000
if(bmi < 18.5):
    price =price-500
    discount =(f"Hi {Name}, your final Insurance Premium is ₹{price} with special discount")
    print(discount)
else:
    print(f"Hi {Name}, your final Insurance Premium is ₹{price}")
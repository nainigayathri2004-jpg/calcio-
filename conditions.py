# 1   #Write a program that: 
# #Asks the user to enter a temperature 
# #Asks the user to specify if it's in Celsius or Fahrenheit 
# #Converts the temperature to the other unit 
# #Uses appropriate conditionals to handle the conversion logic 
a = input("enter the temparature:") 

b = input("specify units:") 

if b == "celsius": 

  print(f"converted to {a}fahrenheit") 

elif b== "fahrenheit": 

  print(f"converted to {a}celsius") 

   

   

# 2     #Create a simple login system that: 

  

# #Has predefined username and password 

  

# #Asks the user to enter their username and password 

  

# #Uses nested conditionals to check first the username, then the password 

  

# #Displays appropriate messages based on whether login was successful 

  

details = { 

    "username" :"sweety", 

    "password" :"pass1234" 

} 

a = input("enter your username:") 

b = input("enter your password:") 

if a == "username" and b == "password": 

       print("login successfull") 

else: 

      print("login unsuccessfull") 

 

 

 

# 3    #Develop a simple number guessing game that: 

  

# #Has a preset "secret" number 

  

# #Asks the user to guess the number 

  

# #Uses conditionals to tell the user if their guess was too high, too low, or correct 

  

  

number = 68 

a = int(input("guess the number:")) 

if a == 68: 

  print(" your guess was right") 

elif a > 68: 

  print("your guess was high") 

elif a < 68: 

  print("your guess was low")   

 

# 4    #Asks for the total purchase amount 

  

# #Applies different discount levels based on the amount: 

  

# #Over $100: 10% discount 

  

# #Over $50: 5% discount 

  

# #Under $50: no discount 

  

# #Displays the final amount after discount 

  

a = int(input("enter the total purchase amount:")) 

if a == 100: 

   b = a*(10/100)  

   c = a-b 

   print(c) 

elif a == 50: 

     b = a*(5/100) 

     c = a-b 

     print(c) 

elif a < 50: 

  print("no discount") 

 

# 5    #Create a program that: 

  

# #Asks the user to enter a number from 1 to 7 

  

# #Uses conditionals to display the corresponding day of the week 
# #Handles invalid inputs with an appropriate message 

a = int(input("enter a number from 1 to 7:")) 
if a == 1: 
    print("monday") 
elif a == 2: 
  print("tuesday") 

elif a == 3: 

  print("wednesday") 

elif a == 4: 

  print("thursday") 

elif a == 5: 

  print("friday") 

elif a == 6: 

  print("saturday") 

elif a == 7: 

  print("sunday")

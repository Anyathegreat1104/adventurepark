import turtle
print("WELCOME TO ADVENTURE PARK")
name=(input("Whats your name: "))

while True:
     print("MAIN MENU")
     print("1. Book Ticket")
     print("2. check ride eligibility")
     print("3. number guessing game")
     print("4. total bill")
     print("5. download ticket")
     print("6. Exit")
     total=0
     choice=int(input("Enter your choice:"))
     
     if choice==1:
          number_of_visitors=int(input("Enter number of visitors: "))
          if number_of_visitors<=0:
                         print("Invalid number of visitors.")
          for i in range(number_of_visitors):
               age=int(input("Enter your age: "))
               if age<=5:
                    category="baby"
                    price=10
               elif age<=18:
                    category="child"
                    price=50
               else:
                    category="adult"
                    price=100
               print("your category is:", category)
               print("your ticket price is:", price)
               total += price

          print("your ticket has been booked successfully")
          

     if choice==2:
          print("AVAILABLE RIDES")
          print("1. roller coaster")
          print("2. ferris wheel")
          print("3. giant wheel")
          print("4. toy train")
          print("5. water ride")

          ride_choice=int(input("Enter your choice of ride: "))
          age=int(input("Enter your age : "))
          if age>=18:
               print("you are eligible for all the rides")
          elif age>=3 and age<=5:
               print("you are eligible for toy train")
          elif age>=6 and age<=12:
               print("you are eligible for ferris wheel and water ride")
          elif age>=13 and age<=17:
               print("you are eligible for roller coaster and giant wheel")

     if choice==3:
          max_attempt=3
          attempt=0
          won=False
          print("WELCOME TO NUMBER GUESSING GAME")
          secret_number=7
          print("You have 3 attempts to guess the correct number between 1 and 10:")
          while attempt<max_attempt:
               guess=int(input("Guess a number between 1 and 10 :"))
               if guess==secret_number:
                    print("Congratulations! You guessed the correct number.")
                    won=True
                    break
               else:
                    if guess<secret_number:
                         print("your guess is too low pls try again") 
                         attempt=attempt+1
                    else:
                         print("your guess is too high pls try again")
                         attempt=attempt+1
     if choice==4:
          total_bill=total
          print("your total bill is:", total_bill)

     if choice==5:
           print("downloading ticket")
           
      

          

    



     
     
    
     
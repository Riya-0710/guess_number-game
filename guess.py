import random
n=random.randint(1,10)
while True:
    try:
     ch=int(input("choose a number between 1 and 10a:"))
     if ch<n:
       print("too low!")
     elif ch>n:
       print("too high!")
     else:
       print("correct guess!")
       break
    except ValueError:
     print("enter a valid number!")

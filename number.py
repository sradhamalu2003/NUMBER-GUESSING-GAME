import random

print("welcome to the number guessing game")
lowest_num=1
highest_num=100
answer=random.randint(lowest_num,highest_num)
guesses=0
print("Start Number Guessing Game")
print(f"select a number between {lowest_num}and{highest_num}")
while True:
   guess=int(input("enter your guess:"))
   guesses+=1
   if guess<lowest_num or guess>highest_num:
      print("That is out of range")
      print(f"select a number between {lowest_num} and {highest_num}")
   elif guess<answer:
      print("Too low!Try again")
   elif guess>answer:
      print("Too high!Try again")
   else:
       print(f"Congratulations!\n You found the number in {guesses} tries.")
       break
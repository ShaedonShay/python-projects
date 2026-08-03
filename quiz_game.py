score = 0
answer = "kingston"

question1 = input("What is the capital of Jamaica? ")
  
if question1.lower() == answer:
    print("Correct!")
    score += 1

else:
    print("Wrong, the correct answer is: " + answer.upper())

answer2 = "london"

question2 = input("What is the capital of England? ")

if question2.lower() == answer2:
  print("Correct!")
  score += 1
  
else:
  print("Wrong, the correct answer is: " + answer2.upper())

answer3 = "paris"

question3 = input("What is the capital of France? ")

if question3.lower() == answer3:
  print("Correct!")
  score += 1
  print("Your on a roll!")
  

else:
 print("Wrong, the correct answer is: " + answer3.upper())
  
print("score =", score)

  
if score == 3:
  print("Perfect Score!")

elif score == 2:
  print("Great job!")

elif score == 1:
  print("Keep practicing!")

else:
  print("Try again!")
  
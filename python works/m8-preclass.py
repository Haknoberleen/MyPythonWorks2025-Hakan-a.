import random
import os

DATA_FILE_PATH = 'AddingGameData.txt'

def fileExists(path):
    return os.path.exists(path)

def readFile(path):
    with open(path, 'r') as f:
        return f.read()

def writeFile(path, text):
    with open(path, 'w') as f:
        f.write(text)

if not fileExists(DATA_FILE_PATH):
    userName = input('You must be new here, please enter your name:  ')
    score = 0
    nProblems = 0
    nCorrect = 0

    print('To quit the game, press RETURN/ENTER and your info will be saved.')
    print('OK', userName, "let's get started ...")
    print()

else:
    savedDataString = readFile(DATA_FILE_PATH)
    savedDataList = savedDataString.split(',')

    userName = savedDataList[0]
    score = int(savedDataList[1])
    nProblems = int(savedDataList[2])
    nCorrect = int(savedDataList[3])

    print('Welcome back,', userName, 'nice to see you again!')
    print('Your current score is:', score)
    print()

while True:
    firstNumber = random.randrange(0, 11)
    secondNumber = random.randrange(0, 11)
    correctAnswer = firstNumber + secondNumber

    question = f'What is {firstNumber} + {secondNumber}?  '
    userAnswer = input(question)

    if userAnswer == "":
        break

    userAnswer = int(userAnswer)
    nProblems += 1

    if userAnswer == correctAnswer:
        print('Yes, you got it!')
        score += 2
        nCorrect += 1
    else:
        print('No, sorry, the correct answer was:', correctAnswer)
        score -= 1

    print('Your current score is:', score)
    print()

print('Thanks for playing!')
print()
print('You have tried', nProblems, 'problems and correctly answered', nCorrect)

dataList = [userName, str(score), str(nProblems), str(nCorrect)]
outputText = ",".join(dataList)
writeFile(DATA_FILE_PATH, outputText)
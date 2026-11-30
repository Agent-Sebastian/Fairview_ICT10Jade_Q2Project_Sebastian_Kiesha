from pyscript import display, document

def guess(e):
    document.getElementById("output1").innerHTML = "" #Refreshes output

    inputting = document.getElementById("guessinggame").value.title() #Gets inputted value by user
    correctanswer = "The Way We Were" #The correct answer

    checking = inputting in [correctanswer] #checks is inputted value matches the correct answer

    message = ("Wrong!", "Correct! The free Jollibee will be arriving soon!") #Display messages depending if the answer is correct

    document.getElementById("output1").innerHTML = message[checking]

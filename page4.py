from pyscript import display, document

def guess(e):
    document.getElementById("output1").innerHTML = ""

    input = document.getElementById("guessinggame").value.title()
    correctanswer = "The Way We Were"

    checking = input in [correctanswer]

    message = ("Wrong!", "Correct! The free Jollibee will be arriving soon!")

    document.getElementById("output1").innerHTML = message[checking]

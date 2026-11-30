from pyscript import document

def checknam(e): 
    document.getElementById("output1").innerHTML = "" # Refreshes the output
    cmembers = ["russell adler", "vladimir makarov", "phillip graves", "john mactavish", "frank woods"]

    namef = document.getElementById("fnam").value.title() # Both make sure the names are title case so they won't appear in all lowercase or uppercase
    namel = document.getElementById("lnam").value.title()
    fullname = namef + " " + namel


    checkingnam = fullname.lower() in cmembers  # Uses lowercase because the names in cmembers are also lowercase


    message = (f'<b>Sorry {fullname}, your name is not on the list.</b>' , f'<b>Congratulations {fullname}! You are now part of the ICT club.</b>') #The messages displayed depending if the name is found



    document.getElementById("output1").innerHTML = message[checkingnam]
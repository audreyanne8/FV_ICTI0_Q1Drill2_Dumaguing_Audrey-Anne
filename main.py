from pyscript import document, display


def generate_message(event): #using event helps prevent errors and also helps so that the function can receive information when the button is clicked 



    #this helps find the output box and clears it when the button is clicked again 
    # when you equate it to ="" it helps clear it and helps the message not duplicate
    document.querySelector("#output").innerHTML = ""
    
    # we have id=age in our HTML and document.querySelector and .value gets whatever is inside the input box 
    # having these variables helps us in the f-string in the code below
    name = document.querySelector("#name").value
    age = document.querySelector("#age").value
    school = document.querySelector("#school").value
    
    # this helps check if all the fields are filled or not so that the person doesn't get an incomplete profile
    if not name or not age or not school:
        display("Please fill in all fields!", target="output")
        return
    

# I used \n for new lines inside the f string 
# I used \' to add a single quotation mark 


    profile = f""" ⋆. 𐙚 ˚ Student Profile⋆. 𐙚 ˚

Details .ᐟ \n 
Name: {name} \n Age: {age} years old\n School: {school} 

About Me .ᐟ \n Hello! My name is {name} and I am {age} years old.\n I study at {school}. It\'s very nice to meet you!

Notes .ᐟ \n This was generated with Python strings & PyScript. 
"""
    
    # this displays the profile 
    display(profile, target="output")


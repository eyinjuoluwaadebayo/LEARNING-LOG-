Personnel_information = [
    {"name": "Wisdom", "House": "Oguniyi", "Phone_number": "09160941964"},
    {"name": "Samuel", "House": "oguniyi", "Phone_number": "09045850630"},
    {"name": "Funmi", "House": "Oguniyi ", "Phone_number": "08054522430"},
]

# Asking the user if they would like to search for someone
while True:
    try:
        option = input("Would you like to search for someone? Yes or No: ").strip().title()
        if option != "Yes" and option != "No":
            raise ValueError
        break
    except ValueError:
        print("Please input Yes/No")

# Preparation for a Yes answer (Search)
if option == "Yes":
    name = input("What is the name of the person? ").strip().title() 
    found = False
    
    for person in Personnel_information:
        if person["name"].strip().title() == name:
            print("House:", person["House"])
            print("Phone_number:", person["Phone_number"])
            found = True
            
    if not found:
        print("Sorry, that person was not found.")

# Preparation for a No answer (Add Information)
elif option == "No":
    question = input("Would You Like To Input Your Own Information? Yes or No: ").strip().title()
    
    if question == "Yes":
        name = input("Kindly provide your name: ").strip().title()
        house = input("Kindly provide your house: ").strip()
        phone = input("Kindly provide your phone number: ").strip()
        
        new_person = {
            "name": name,
            "House": house,
            "Phone_number": phone
        }
        
        Personnel_information.append(new_person)
        print("Information successfully added!")
        print("Updated List:", Personnel_information)
    else:
        print("Search cancelled.")

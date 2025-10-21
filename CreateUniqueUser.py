#   Username Creator
#   Zak Littler
#   21/10/25
#   OCR AS Computer Science

#

#   - Imports -




#   - Constants -




#   - Global Variables -

register = ["BanksR1","SmithC1","LittlerZ1"]


#   - Sub-Programs -

def existingUsers(existing, new):       # Finds if the username exists.
    exists = False
    
    for user in existing:
        if new.upper() == user.upper():
            exists = True

            print("Username Exists Already:", new)
            print()

            break
        
    return exists


def formUser(pname, psname, inc):      # Forms a username from an inputted name, surname, and incrementation.
    return (psname + pname[0] + str(inc + 1))
        

def main(plist):    # Takes inputted name, and surname
    firstName = input("Enter employees first name: ")
    surname = input("Enter employees surname: ")
    print()

    inc = 0

    while (existingUsers(plist, formUser(firstName,surname,inc))):      # Loops while username is not unique.
        inc += 1

        
    print("Username is Unique:", formUser(firstName,surname,inc))
    print()
    
    return formUser(firstName,surname,inc)


#   - Main Program -

try:
    while True:
        register.append(main(register))

except Exception as e:
    print("Error Occured", e)

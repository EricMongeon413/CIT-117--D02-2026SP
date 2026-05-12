# Name: Eric Mongeon
# Assignment: Numerology Classes
# Reflection:
#   I liked how this assigment made a complex sounding issue into a simple looking and easy to follow program.
#   I struggled with deciding which methods should be private vs public. 
#   I think we can use what we learned on this assignment to rewrite the realestate assignment.
#   Two things I learned are that creating a class makes it easy to resuse logic without repeating code, as well the use of private and public methods.

from Numerology import Numerology

# gets date of birth in mm-dd-yyyy or mm/dd/yyyy
def getValidDOB():
    while True:
        sDOB = input("Enter DOB (mm-dd-yyyy or mm/dd/yyyy): ").strip()
        sNorm = sDOB.replace('/', '-')
        sParts = sNorm.split('-')
        if len(sParts) != 3:
            print(" ERROR: use mm-dd-yyyy format")
            continue
        sM, sD, sY = sParts
        if not (sM.isdigit() and sD.isdigit() and sY.isdigit()):
            print(" ERROR: digits only")
            continue
        if len(sM + sD + sY) != 8:
            print(" ERROR: must be a full 8 digit date")
            continue
        return sDOB
    
# gets name from user
def getValidName():
    while True:
        sName = input("Enter full birth name: ").strip()
        if sName:
            return sName
        print(" ERROR: name cannot be empty")

# prints results
def displayResults(oNumerology):
    print()
    print(f"Client Name: {oNumerology.getName().upper()}")
    print(f"Client DOB: {oNumerology.getBirthdate()}")
    print(f"Life Path: {oNumerology.getLifePath()}")
    print(f"Attitude: {oNumerology.getAttitude()}")
    print(f"Birthday: {oNumerology.getBirthDay()}")
    print(f"Personality: {oNumerology.getPersonality()}")
    print(f"Power Name: {oNumerology.getPowerName()}")
    print(f"Soul: {oNumerology.getSoul()}")
    print()

def main():
    sName   = getValidName()
    sDOB    = getValidDOB()
    oClient = Numerology(sName, sDOB)
    displayResults(oClient)


if __name__ == "__main__":
    main()

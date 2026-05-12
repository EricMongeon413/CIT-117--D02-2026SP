# Name: Eric Mongeon
# Assignment: Numerology Inheritance
# Reflection:
#   I liked how this assignment showed how inheritance lets you extend a class without changing the original.
#   I struggled with understanding how @property decorators replace getter methods while keeping the same logic.
#   Decoration works by wrapping a function with extra behavior. It helps coders write better code because @property lets you access methods like attributes making the code more efficent.
#   Two things I learned are 1. how to use @property to turn a method into an attribute-style access without breaking encapsulation. 2. how inheritance lets a child class reuse all the parent's logic and only add whats new.

from NumerologyLifePathDetails import NumerologyLifePathDetails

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
    print(f"Client Name: {oNumerology.Name.upper()}")
    print(f"Client DOB: {oNumerology.Birthdate}")
    print(f"Life Path: {oNumerology.LifePath}")
    print(f"Life Path Description: {oNumerology.LifePathDescription}")
    print(f"Attitude: {oNumerology.Attitude}")
    print(f"Birthday: {oNumerology.BirthDay}")
    print(f"Personality: {oNumerology.Personality}")
    print(f"Power Name: {oNumerology.PowerName}")
    print(f"Soul: {oNumerology.Soul}")
    print()


def main():
    sName   = getValidName()
    sDOB    = getValidDOB()
    oClient = NumerologyLifePathDetails(sName, sDOB)
    displayResults(oClient)


if __name__ == "__main__":
    main()
# Name: Eric Mongeon
# Planetary Weights Dictionaries
# Reflection:  What I liked about this assignment was that it was a throwback into old code that we did at the very start and got to rethink about it and how far we have come. 
#              I struggled with understanding the Picklefile and the history. I could not get the picklefile to be created in the folder but then I realized I had to run the script from the cmd, and not by clicking on it. I am on windows. It was a struggle
#              Once I understood it, I really enjoyed it. Its cool what you can do with such a small python script.
#              2 things I learned on this assignment:
#              1. Pickling Concepts and using them to have history in a program.
#              2. How to add items to a dictionary

import pickle

#weights
dictPlanetaryWeights = {
    "Mercury":  0.38,
    "Venus":    0.91,
    "our Moon": 0.165,
    "Mars":     0.38,
    "Jupiter":  2.34,
    "Saturn":   0.93,
    "Uranus":   0.92,
    "Neptune":  1.12,
    "Pluto":    0.066
}

#picklefile
sPickleFile = "ewmPlanetaryWeights.db"


def printWeights(sPersonName, dictPersonWeights):
    print(f"{sPersonName}, here are your weights on our Solar System's planets.")
    for sPlanet, fWeight in dictPersonWeights.items():
        sLabel = f"Weight on {sPlanet}:"
        print(f"{sLabel:<22}{fWeight:>10.2f}")


def main():
    #openpicklefile
    try:
        with open(sPickleFile, "rb") as fileIn:
            dictPlanetHistory = pickle.load(fileIn)
    except FileNotFoundError:
        dictPlanetHistory = {}

    #history
    sShowHistory = input("Would you like to see the history y/n: ").strip().lower()
    if sShowHistory == "y":
        if dictPlanetHistory:
            for sPersonName, dictPersonWeights in dictPlanetHistory.items():
                printWeights(sPersonName, dictPersonWeights)
        else:
            print("No history found.")

    while True:
        sName = ""
        fWeightEnteredYN = 0.0

        #name
        while True:
            sName = input("What is your name (enter key to quit): ").strip()
            if sName == "":
                break
            bNameExists = any(
                sExisting.lower() == sName.lower()
                for sExisting in dictPlanetHistory.keys()
            )
            if bNameExists:
                print(f"The name '{sName}' already exists.")
            else:
                break

        if sName == "":
            break

        sNameDisplay = sName.title()

        #earth weight
        while True:
            sEarthWeightEntered = input("What is your weight: ").strip()
            try:
                fWeightEnteredYN = float(sEarthWeightEntered)
                break
            except ValueError:
                print("Invalid input. Please enter a number")

        dictPersonWeights = {}
        for sPlanet, fGravity in dictPlanetaryWeights.items():
            fPlanetWeight = fWeightEnteredYN * fGravity
            dictPersonWeights[sPlanet] = fPlanetWeight

        #results
        printWeights(sNameDisplay, dictPersonWeights)

        dictPlanetHistory[sNameDisplay] = dictPersonWeights

    with open(sPickleFile, "wb") as fileOut:
        pickle.dump(dictPlanetHistory, fileOut)


main()
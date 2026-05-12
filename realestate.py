# Name: Eric Mongeon
# Assignment: Real Estate Analyzer
# Reflection:
# What I liked about this assignment:
#   I liked working with real data from an actual CSV file. It made the program feel useful
# What I struggled with:
#   I struggled the most with calculating the median without using built-in functions.
# Which approach did I use to import the data and why:
#   I used the csv module with csv.reader() because it automatically splits each row by commas
# How many dictionaries did I use:
#   I used 3 dictionaries: one to track total prices by city, one for total prices by zip code, and one for total prices by property type.
# 2 things I learned on this assignment:
#   1. How to use dictionaries to accumulate running totals
#   2. how to calculate a median manually by sorting a list and finding the middle index without using any built-in functions.


import csv

#reads the data from the file and returns a list of records
def getDataInput():

    listRecordsEWM = []

    #opens the file
    with open("RealEstateData.csv", "r") as file:
        readerEWM = csv.reader(file)

        next(readerEWM)

        for rowEWM in readerEWM:
            listRecordsEWM.append(rowEWM)

    return listRecordsEWM

#gets list of prices and returns the median
def getMedian(listPricesEWM):
    listPricesEWM.sort()

    iCountEWM = len(listPricesEWM)

    iMidEWM = iCountEWM // 2

    #odd
    if iCountEWM % 2 != 0:
        fMedianEWM = listPricesEWM[iMidEWM]
    #even
    else:
        fMedianEWM = (listPricesEWM[iMidEWM] + listPricesEWM[iMidEWM - 1]) / 2

    return fMedianEWM

def main():

    #loads all records into a list
    listRecordsEWM = getDataInput()

    listPricesEWM       = []
    dictCityTotalsEWM   = {}
    dictZipTotalsEWM    = {}
    dictTypeTotalsEWM   = {}

    #loops through each record and calculates totals
    for rowEWM in listRecordsEWM:
        sCityEWM         = rowEWM[1]
        sZipEWM          = rowEWM[2]
        sPropertyTypeEWM = rowEWM[7]
        fPriceEWM        = float(rowEWM[8])

        listPricesEWM.append(fPriceEWM)

        #updates totals by city, zip, and property type
        if sCityEWM in dictCityTotalsEWM:
            dictCityTotalsEWM[sCityEWM] += fPriceEWM
        else:
            dictCityTotalsEWM[sCityEWM] = fPriceEWM

        if sZipEWM in dictZipTotalsEWM:
            dictZipTotalsEWM[sZipEWM] += fPriceEWM
        else:
            dictZipTotalsEWM[sZipEWM] = fPriceEWM

        if sPropertyTypeEWM in dictTypeTotalsEWM:
            dictTypeTotalsEWM[sPropertyTypeEWM] += fPriceEWM
        else:
            dictTypeTotalsEWM[sPropertyTypeEWM] = fPriceEWM

    #calculates summary
    fMinEWM     = min(listPricesEWM)
    fMaxEWM     = max(listPricesEWM)
    fTotalEWM   = sum(listPricesEWM)
    fAvgEWM     = fTotalEWM / len(listPricesEWM)
    fMedianEWM  = getMedian(listPricesEWM)

    #prints summary
    print(f"{'Minimum':<15} {fMinEWM:>15,.2f}")
    print(f"{'Maximum':<15} {fMaxEWM:>15,.2f}")
    print(f"{'Sum':<15} {fTotalEWM:>15,.2f}")
    print(f"{'Average':<15} {fAvgEWM:>15,.2f}")
    print(f"{'Median':<15} {fMedianEWM:>15,.2f}")

    print("\nSummary by Property Type:")
    for sPropertyTypeEWM, fTotalEWM in dictTypeTotalsEWM.items():
        print(f"{sPropertyTypeEWM:<15} {fTotalEWM:>15,.2f}")

    print("\nSummary by City:")
    for sCityEWM, fTotalEWM in dictCityTotalsEWM.items():
        print(f"{sCityEWM:<15} {fTotalEWM:>15,.2f}")

    print("\nSummary by Zip:")
    for sZipEWM, fTotalEWM in dictZipTotalsEWM.items():
        print(f"{sZipEWM:<15} {fTotalEWM:>15,.2f}")


main()
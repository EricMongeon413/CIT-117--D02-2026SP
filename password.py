# Name: Eric Mongeon
# Assignment: Password Validator
# Reflection: I liked the challange this assigment gave me
# I struggled overall on the whole assigement, have been rusty since python 1 was in my first semester
# to be efficent i used a single loop for the character checks, and to collect everything before printing
# 2 things i learned doing this assigment were
#  1. using the prefixes in front of the variables
#  2. how all the loops work together and how to funnel it all into printing at once


def main():
    sNameEWM = input("Enter full name including first and last: ")
    sPasswordEWM = ""
    sValidEWM = "no"

    while sValidEWM == "no":
        sPasswordEWM = input("Enter new password: ")
        sValidEWM = "yes"
        sErrorsEWM = ""

        sPartsEWM = sNameEWM.split()
        sInitialsEWM = sPartsEWM[0][0].upper() + sPartsEWM[-1][0].upper()

        if len(sPasswordEWM) < 8 or len(sPasswordEWM) > 12:
            sErrorsEWM += "Password must be between 8 and 12 characters\n"
            sValidEWM = "no"

        #can not start with Pass or pass
        if sPasswordEWM.lower().startswith("pass"):
            sErrorsEWM += "Password can't start with Pass.\n"
            sValidEWM = "no"

        #1 uppercase letter
        sHasUpperEWM = "no"
        for sCharEWM in sPasswordEWM:
            if sCharEWM.isupper():
                sHasUpperEWM = "yes"
        if sHasUpperEWM == "no":
            sErrorsEWM += "Password must contain at least 1 uppercase letter\n"
            sValidEWM = "no"

        #1 lowercase letter
        sHasLowerEWM = "no"
        for sCharEWM in sPasswordEWM:
            if sCharEWM.islower():
                sHasLowerEWM = "yes"
        if sHasLowerEWM == "no":
            sErrorsEWM += "Password must contain at least 1 lowercase letter\n"
            sValidEWM = "no"

        #least 1 number 0-9
        sHasDigitEWM = "no"
        for sCharEWM in sPasswordEWM:
            if sCharEWM.isdigit():
                sHasDigitEWM = "yes"
        if sHasDigitEWM == "no":
            sErrorsEWM += "Password must contain at least 1 number\n"
            sValidEWM = "no"

        #least 1 special character
        sSpecialEWM = "!@#$%^"
        sHasSpecialEWM = "no"
        for sCharEWM in sPasswordEWM:
            if sCharEWM in sSpecialEWM:
                sHasSpecialEWM = "yes"
        if sHasSpecialEWM == "no":
            sErrorsEWM += "Password must contain at least 1 of these special characters: ! @ # $ % ^\n"
            sValidEWM = "no"

        #do not contain initals 
        if sInitialsEWM.lower() in sPasswordEWM.lower():
            sErrorsEWM += "Password must not contain user initials.\n"
            sValidEWM = "no"

        #can not contain characters more then once
        sDuplicatesEWM = ""
        for sCharEWM in sPasswordEWM:
            iCountEWM = 0
            for sChar2EWM in sPasswordEWM:
                if sCharEWM.lower() == sChar2EWM.lower():
                    iCountEWM += 1
            if iCountEWM > 1:
                if sCharEWM.lower() not in sDuplicatesEWM:
                    sDuplicatesEWM += sCharEWM.lower() + ": " + str(iCountEWM) + " times\n"
                    sValidEWM = "no"

        if sDuplicatesEWM != "":
            sErrorsEWM += "These characters appear more than once:\n" + sDuplicatesEWM

        if sValidEWM == "no":
            print(sErrorsEWM)

    print("Password is valid and OK to use.")

main()
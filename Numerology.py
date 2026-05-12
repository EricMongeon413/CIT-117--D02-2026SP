# Name: Eric Mongeon
# Assignment: Numerology Classes
# Reflection:
#   I liked how this assigment made a complex sounding issue into a simple looking and easy to follow program.
#   I struggled with deciding which methods should be private vs public. 
#   I think we can use what we learned on this assignment to rewrite the realestate assignment.
#   Two things I learned are that creating a class makes it easy to resuse logic without repeating code, as well the use of private and public methods. 


class Numerology:


    __LETTER_MAP = {
        'a':1,'j':1,'s':1,
        'b':2,'k':2,'t':2,
        'c':3,'l':3,'u':3,
        'd':4,'m':4,'v':4,
        'e':5,'n':5,'w':5,
        'f':6,'o':6,'x':6,
        'g':7,'p':7,'y':7,
        'h':8,'q':8,'z':8,
        'i':9,'r':9
    }


    __VOWELS = set('aeiou')

    def __init__(self, sName, sDOB):
        self.__sName = sName
        self.__sDOB  = sDOB

    def __getParts(self):
        if '-' in self.__sDOB:
            return self.__sDOB.split('-')
        return self.__sDOB.split('/')

    def __sumDigits(self, sValue):
        iTotal = 0
        for sCh in sValue:
            if sCh.isdigit():
                iTotal += int(sCh)
        return iTotal

    def __reduce(self, iNum):
        while iNum > 9:
            iNum = self.__sumDigits(str(iNum))
        return iNum

    # returns the subjects name
    def getName(self):
        return self.__sName
    
    # returns the subjects DOB
    def getBirthdate(self):
        return self.__sDOB
    
    # returns the computed life path number
    def getLifePath(self):
        sDigits = self.__sDOB.replace('-','').replace('/','')
        return self.__reduce(self.__sumDigits(sDigits))
    
    # returns the computed birthday number 
    def getBirthDay(self):
        sDay = self.__getParts()[1]
        return self.__reduce(self.__sumDigits(sDay))

    # returns the computed attitude number
    def getAttitude(self):
        sParts = self.__getParts()
        iSum = self.__sumDigits(sParts[0]) + self.__sumDigits(sParts[1])
        return self.__reduce(iSum)
    
    # returns the computed soul number
    def getSoul(self):
        iSum = 0
        for sCh in self.__sName.lower():
            if sCh in self.__VOWELS:
                iSum += self.__LETTER_MAP.get(sCh, 0)
        return self.__reduce(iSum)
    
    # returns the computed personality number
    def getPersonality(self):
        iSum = 0
        for sCh in self.__sName.lower():
            if sCh.isalpha() and sCh not in self.__VOWELS:
                iSum += self.__LETTER_MAP.get(sCh, 0)
        return self.__reduce(iSum)

    # returns the computed power name number
    def getPowerName(self):
        return self.__reduce(self.getSoul() + self.getPersonality())


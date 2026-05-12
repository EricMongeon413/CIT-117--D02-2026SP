# Name: Eric Mongeon
# Assignment: Numerology Inheritance
# Reflection:
#   I liked how this assignment showed how inheritance lets you extend a class without changing the original.
#   I struggled with understanding how @property decorators replace getter methods while keeping the same logic.
#   Decoration works by wrapping a function with extra behavior. It helps coders write better code because @property lets you access methods like attributes making the code more efficent.
#   Two things I learned are 1. how to use @property to turn a method into an attribute-style access without breaking encapsulation. 2. how inheritance lets a child class reuse all the parent's logic and only add whats new.

from Numerology import Numerology

class NumerologyLifePathDetails(Numerology):

    # life path descriptions
    __LIFE_PATH_DESCRIPTIONS = {
        1: "The Independent: Wants to work/think for themselves",
        2: "The Mediator: Avoids conflict and wants love and harmony",
        3: "The Performer: Likes music, art and to perform or get attention",
        4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful",
        5: "The Adventurer: Likes to travel and meet others, often a extrovert",
        6: "The Inner Child: Is meant to be a parent and/or one that is young at heart",
        7: "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality",
        8: "The Executive: Gravitates to money and power",
        9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way",
    }

    def __init__(self, sName, sDOB):
        super().__init__(sName, sDOB)

    # properties

    @property
    def Name(self):
        return self.getName()
    
    @property
    def Birthdate(self):
        return self.getBirthdate()
    
    @property
    def Attitude(self):
        return self.getAttitude()
    
    @property
    def BirthDay(self):
        return self.getBirthDay()
    
    @property
    def LifePath(self):
        return self.getLifePath()
    
    @property
    def Personality(self):
        return self.getPersonality()
    
    @property
    def PowerName(self):
        return self.getPowerName()
    
    @property
    def Soul(self):
        return self.getSoul()
    
    @property
    def LifePathDescription(self):
        return self.__LIFE_PATH_DESCRIPTIONS.get(self.getLifePath(), "Unknown Life Path")
    
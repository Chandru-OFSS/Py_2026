#This file contains a class with multiple functions
class multifunc:
    
    def SubFields():
        list=["M/C Learning", "Neural N/W", "Computer vision", "Robotics", "NLP", "Speech recognition"]
        print("Sub Fields in AI are: ")
        for i in list:
            print(i)
    
    def OddEven(a):
        if a%2==0:
            result="Even"
        else:
            result="Odd"
        return result

    def Eligible_for_marriage(gender, age):
        if gender == "Male":
            if age < 21:
                mess="Not Eligible"
            else:
                mess="Eligible"
        else:
            if age < 18:
               mess="Not Eligible"
            else:
               mess="Eligible"
        return mess

    def FindPercent(Marks):
        return sum(Marks)/len(Marks)

    def TriArea(h,b):
        return h*b/2

    def TriPeri(h1,h2,b):
        return h1+h2+b
class Student:
    def GetInfo(self):
        self.name = str(input("ENTER NAME: "))
        self.rollno = int(input("ENTER ROLL NO: "))
class Marks(Student):
    marks=[]
    sub = ["ENGLISH", "PHYSICS", "CHEMISTRY", "MATHS", "BIOLOGY"]
    def GetMarks(self):
        print("--------- ENTER MARKS ---------")
        for i in range(5):            
            self.marks.append(int(input(f"Enter marks obtained in {self.sub[i]} : ")))
class CutOff(Marks):
    def displayCutOff(self):
        print("---------")
        print("CUTOFF :",self.marks[3] + self.marks[1]/2 + self.marks[2]/2)
        print("---------")
class Result(CutOff):
    def displayResult(self):
        print("--------- --------- ---------")
        print("TOTAL: ",sum(self.marks))
        print("--------- --------- ---------")
class Display(Result):
    def display(self):
        print()
        print("@@@\t STUDENT DETAILS \t@@@")
        print()
        print("^^^^^^^^ ^^^^^^^^ ^^^^^^^^")
        print("NAME: ",self.name)
        print("ROLL NO: ",self.rollno)
        print("^^^^^^^^ ^^^^^^^^ ^^^^^^^^")
        print()
        print("##### MARKS #####")
        for i in range(5):
            print(self.sub[i], ":", self.marks[i])
        print("##################")
        print()
        self.displayCutOff()
        self.displayResult()

d1 = Display()
d1.GetInfo()
d1.GetMarks()
d1.display()     

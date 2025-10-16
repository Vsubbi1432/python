class student:
    def ___init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
        print('Hi',self.name)
        print('Your Marks are:',self.marks)
    def grade(self):
        if self.marks>=60:
            print('You got Frist Grade')
        elif self.marks>=50:
            print('you got Second Grade')
        elif self.marks>=35:
            print('You got Third Grade')
        else:
            print('You are Failde')
n=int(input('Enter Number of students:')
for i in range(n):
      name=input('Enter Name:')
      

class STUDENT:
    def _init_(self,name, roll_no):
        self.name = name
        self.roll_no = roll_no
        print("inside constructor")
        print("Student created:", self.name, self.roll_no) 
    def update_marks(self, marks):  
        self.marks = marks
        print("inside instance method")
        print("Marks updated for", self.name, ":", self.marks)
s1= STUDENT("Alice", 101)
s1.update_marks(85)
print("outside class")
print("name(after)",s1.name)
s1.name = "Bob"
print("name(after update)", s1.name)
s1.update_marks(90)
print("after update marks:", s1.marks)

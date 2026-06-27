class student:

    collage_name = "ABC Collage" # class varable 

    def __init__(self,name,age,rollNo,marks): # this a constructor
        self.userName = name  # instans varable
        self.userAge = age
        self.userRollNo = rollNo
        self.userMarks = marks

    def userData(self):
            print(self.userName)
    
    def print_clg(self):
        print(self.collage_name)


s1= student("Nkhil",22,27,90)
s1.userData()
s1.print_clg()
s2 = student("Ram",22,32,90)
s2.userData()
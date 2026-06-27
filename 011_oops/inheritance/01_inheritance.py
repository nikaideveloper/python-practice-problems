class parent:
    def show(self):
        print("it parent")
    
class child(parent):
    def dispay(self):
        print("it child")

obj = child()
obj.show()
obj.dispay()
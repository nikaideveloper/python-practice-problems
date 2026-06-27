class BankeAccount:

    def __init__(self,name,blance):
       self.userName = name
       self.__userBalnce = blance # Private Variable

    #getter
    def getBalanc(self):
        return self.__userBalnce

    #seter 
    def ste_new_blance(self,new_blance):
        if new_blance < 0 :
            print("Negatve Num")
        
        self.__userBalnce += new_blance


b1= BankeAccount("Nikhil",5000)
print(b1.getBalanc())
b1.ste_new_blance(500)
print(b1.getBalanc())



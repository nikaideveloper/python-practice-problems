from abc import ABC,abstractmethod

class BankeApp(ABC):
    
    def databacs(self):
        print("Data basc is Connect")

    @abstractmethod
    def security(self):
        pass

class MobileApp(BankeApp):
    def MobileLogin(self):
        print("Mobile Login")
    
    def security(self):
        print("security mobile")

m1=MobileApp()
m1.MobileLogin()
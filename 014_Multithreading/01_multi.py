import threading
import time

def task():
    for i in range(1,11):
        print("task runing task one", i)
        time.sleep(2)

    

def task2():
    for i in range(1,11):
        print("task runing task two ", i)
        time.sleep(2)



t1 = threading.Thread(target=task)
t1.start()
t2 = threading.Thread(target=task2)
t2.start()
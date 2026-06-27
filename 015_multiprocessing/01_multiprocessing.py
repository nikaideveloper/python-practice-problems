import multiprocessing
import time

def task1():
    for i in range(1,11):
        print("task runing ", i)
        time.sleep(2)

    
def task2():
    for i in range(1,11):
        print("task runing ", i)
        time.sleep(2)


if __name__ == "__main__":
    p1 = multiprocessing.Process(target=task1)
    p2 = multiprocessing.Process(target=task2)
    p1.start()
    p2.start()
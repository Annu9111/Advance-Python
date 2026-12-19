import time
import threading

def task(name):
    print(f"{name} this task is running")
    time.sleep(3)
    print(f"{name} this task is finished")
  
t1 = threading.Thread(target=task,args=("cooking",))  
t2 = threading.Thread(target=task,args=("dancing",))  
print("mamin program start")
t1.start()
t2.start() 
t1.join()
t2.join()
print("main program ends")
 
 
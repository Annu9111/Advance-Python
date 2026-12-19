import time
import threading

def task():
    print("this task is running")
    time.sleep(3)
    print("this task is finished")
  
t = threading.Thread(target=task)  
print("mamin program start")
t.start()
print("main program ends")
 
 
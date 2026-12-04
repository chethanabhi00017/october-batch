import threading
import time

def study():
    for i in range(3):
        print("studying...")
        time.sleep(1)

def music():
    for i in range(3):
        print("listening to music...")
        time.sleep(1)

def download():
    for i in range(3):
        print("downloading notes...")
        time.sleep(1)


# Creating threads
t1 = threading.Thread(target=study)
t2 = threading.Thread(target=music)
t3 = threading.Thread(target=download)

# Starting threads
t1.start()
t2.start()
t3.start()

# Waiting for threads to finish
t1.join()
t2.join()
t3.join()

print("All tasks completed")
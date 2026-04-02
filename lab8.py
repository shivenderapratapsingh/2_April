import threading
import time

def download(file):
    print(f"Downloading {file}")
    time.sleep(2)
    print(f"{file} downloaded")

files = ["file1", "file2", "file3"]

start = time.time()

threads = []
for f in files:
    t = threading.Thread(target=download, args=(f,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

end = time.time()
print("Time:", end-start)
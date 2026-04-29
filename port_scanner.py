import socket
import threading
from queue import Queue

# Target input
target = input("Enter target IP or domain: ")
start_port = int(input("Start port: "))
end_port = int(input("End port: "))

# Queue for ports
queue = Queue()

# Lock for thread-safe printing
print_lock = threading.Lock()

def scan_port(port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        
        if result == 0:
            with print_lock:
                print(f"[OPEN] Port {port}")
        sock.close()
    except:
        pass

def worker():
    while not queue.empty():
        port = queue.get()
        scan_port(port)
        queue.task_done()

# Fill queue
for port in range(start_port, end_port + 1):
    queue.put(port)

# Create threads
thread_count = 100
threads = []

print(f"\n🔍 Scanning {target}...\n")

for _ in range(thread_count):
    t = threading.Thread(target=worker)
    t.start()
    threads.append(t)

# Wait for completion
queue.join()

print("\n✅ Scan completed.")
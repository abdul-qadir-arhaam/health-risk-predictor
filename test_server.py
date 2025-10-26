import socket
import threading

def start_test_server(port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('0.0.0.0', port))
    server.listen(5)
    print(f"Test server listening on port {port}")
    
    while True:
        client, addr = server.accept()
        print(f"Connection from {addr}")
        response = f"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n<h1>Test Server on Port {port}</h1><p>Connected from: {addr}</p>"
        client.send(response.encode())
        client.close()

# Start test servers
threading.Thread(target=start_test_server, args=(8080,), daemon=True).start()
threading.Thread(target=start_test_server, args=(8081,), daemon=True).start()

print("Test servers started on ports 8080 and 8081")
print("Try accessing from mobile:")
print("http://192.168.68.109:8080")
print("http://192.168.68.109:8081")
print("Press Ctrl+C to stop")

try:
    while True:
        pass
except KeyboardInterrupt:
    print("Stopping test servers...")


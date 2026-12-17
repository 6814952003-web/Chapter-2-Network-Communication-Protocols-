import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.settimeout(2)  # รอคำตอบสูงสุด 2 วินาที
server_address = ("udp_server", 8080)  # ชื่อ service ใน docker-compose

try:
    for attempt in range(1, 6):
        print(f"Sending message to server... (ครั้งที่ {attempt})")
        try:
            client_socket.sendto("Hello from UDP client".encode(), server_address)
            response, server = client_socket.recvfrom(1024)
            print(f"Response from server: {response.decode()}")
            break
        except socket.timeout:
            print("No response, retrying...")
finally:
    client_socket.close()
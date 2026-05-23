import socket

format = "utf-8"
header_length = 64
port_num= 9030
server_name = socket.gethostname()
server_ip = socket.gethostbyname(server_name)
server_socket_addr = (server_ip, port_num)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(server_socket_addr)
server.listen()
print(f"Server is currently listening on {port_num}")

while True:
    server_socket, client_addr = server.accept()
    print("Connected to", client_addr)
    connected = True
    while connected:
        upcoming_msg_length = server_socket.recv(header_length).decode(format)
        print("Upcoming message length is ", upcoming_msg_length)
        if upcoming_msg_length: 
            msg_length = int(upcoming_msg_length.strip())
            message = server_socket.recv(int(upcoming_msg_length)).decode(format)
            if message == "Disconnect":
                print("Disconnected with", client_addr)
                connected = False
                
            print("Sent from Client ->", message)
            server_socket.send("Message Received".encode(format))

server_socket.close()

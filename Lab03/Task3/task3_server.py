import socket
import threading


format = "utf-8"
header_length = 64
server_port = 9030
server_name = socket.gethostname()
server_ip = socket.gethostbyname(server_name)
server_socket_addr = (server_ip, server_port)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(server_socket_addr)
server.listen()
print("Our Server is listening....")

def client_handle(server_socket, client_addr):
    print("Connected to", client_addr)
    connected = True

    while connected:
        upcoming_msg_length = server_socket.recv(header_length).decode(format)
        print("Upcoming message length is ", upcoming_msg_length)

        if upcoming_msg_length: 
            message = server_socket.recv(int(upcoming_msg_length)).decode(format)
            if message == "Disconnect":
                connected = False
                server_socket.send("Goodbye".encode(format))
                print("Disconnected with", client_addr)
            else:  
                print("Sent from Client ->", message)
                vowels = "aeiouAEIOU"
                count = 0
                vowel_count = sum(1 for char in message if char in vowels)
                if vowel_count == 0:
                    reply = "Not enough vowels"
                elif vowel_count <= 2:
                    reply = "Enough vowels I guess"
                else:
                    reply = "Too many vowels"
                server_socket.send(reply.encode(format))


    server_socket.close()



while True:
    server_socket, client_addr = server.accept()
    thread = threading.Thread(target=client_handle, args=(server_socket, client_addr))
    thread.start()

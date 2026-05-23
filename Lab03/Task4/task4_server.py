import socket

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

while True:
    server_socket, client_addr = server.accept()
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
                hours = int(message)
                if hours <= 40:
                    salary = hours * 200
                else:
                    extra_hours = hours - 40
                    salary = 8000 + (extra_hours * 300)

                reply = f"Salary is  {salary} tk"

                server_socket.send(reply.encode(format))

server_socket.close()

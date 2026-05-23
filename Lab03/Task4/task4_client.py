import socket

format = "utf-8"
header_length = 64
server_port = 9030
server_name = socket.gethostname()
server_ip = socket.gethostbyname(server_name)
client_ip = socket.gethostbyname(server_name)
server_socket_addr = (server_ip, server_port)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(server_socket_addr)

def send_message(message):
    message = message.encode(format)    
    msg_len = len(message)   
    msg_len_str = str(msg_len).encode(format)   
    msg_len_str += b" "*(header_length-len(msg_len_str))

    client.send(msg_len_str)
    client.send(message)

    sent_from_server = client.recv(128).decode(format)
    print("Sent from Server ->", sent_from_server)

while True:
    user_input = input("Enter hours worked: ")
    send_message(user_input)
    if user_input == "Disconnect":
        break

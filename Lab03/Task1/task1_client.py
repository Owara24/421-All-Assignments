import socket

format = "utf-8"
header_length= 64
port_number = 9030
server_name = socket.gethostname()
client_ip = socket.gethostbyname(server_name)
server_ip = socket.gethostbyname(server_name)
server_socket_addr = (server_ip, port_number)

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


send_message(f"My Device name is {server_name} and my IP is {client_ip}")
send_message("Disconnect")






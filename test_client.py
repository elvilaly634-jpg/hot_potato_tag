import socket,threading,json

IP="192.168.100.196"
PORT=8000
encryption="utf-8"
buffer=1024
client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect((IP,PORT))

def send(message:dict):
    new_dict=(json.dumps(message)+"\n").encode(encryption)
    message_length=len(new_dict)
    client.send(str(message_length).encode(encryption))
    client.sendall(new_dict)

def receive():
    message_length=client.recv(buffer).decode(encryption)
    message=json.loads(client.recv(int(message_length)).decode(encryption))
    return message

def handle():
    while True:
        message=receive()
        print(message)


handle()
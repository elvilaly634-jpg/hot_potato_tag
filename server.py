import socket,threading,json

IP="192.168.100.196"
PORT=8000
encryption="utf-8"
buffer=1024
server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind((IP,PORT))

def start():
    server.listen()
    while True:
        conn,addr=server.accept()
        threading.Thread(target=handle,args=(conn,addr)).start()
        print(f"btw someone just connected from [{addr}]")
def send(message:dict,conn):
    new_dict=(json.dumps(message)+"\n").encode(encryption)
    message_length=len(new_dict)
    conn.send(str(message_length).encode(encryption))
    conn.sendall(new_dict)

def receive(conn):
    message_length=conn.recv(buffer).decode(encryption)
    message=json.loads(conn.recv(int(message_length)).decode(encryption))
    return message

def handle(conn,addr):
    my_dict={
        "name":"el vilaly",
        "age":"20",
        "your ip":addr
    }
    send(my_dict,conn)

start()
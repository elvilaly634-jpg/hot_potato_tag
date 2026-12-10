import socket,threading,json
from enum import Enum
IP="192.168.100.196"
PORT=8000
encryption="utf-8"
buffer=1024
client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect((IP,PORT))
BUFFER=""
class Commands(Enum):
    create_session="/Create_session"
    join_session="/Join_session"
    leave_session="/Leave_session"
    get_sessions="/Get_sessions"

def send(message:dict):
    new_dict=(json.dumps(message)+"\n").encode(encryption)
    message_length=len(new_dict)
    client.send(str(message_length).encode(encryption))
    client.sendall(new_dict)

def start():
    threading.Thread(target=handle).start()
    threading.Thread(target=enter_message).start()
def receive():
    message_length=client.recv(buffer).decode(encryption)
    message=json.loads(client.recv(int(message_length)).decode(encryption))
    return message

def Send_message(message):
    message=(message+"\n").encode(encryption)
    
    
    client.sendall(message)

def Receive_message():
    global BUFFER
    chunk=client.recv(buffer).decode(encryption)
    BUFFER+=chunk
    print(BUFFER)
    
    message,BUFFER=BUFFER.split("\n",1)
    try:
        return json.loads(message)
        
    except:
        return message
def handle():
    
    while True:
        msg=Receive_message()
        print(msg)

def enter_message():
    while True:
        msg=input("")
        Send_message(msg)
start()
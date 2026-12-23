import socket,threading,json
from enum import Enum
IP="192.168.100.196"
PORT=8000
encryption="utf-8"
buffer=1024
client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect((IP,PORT))
BUFFER=""

class Requests(Enum):
    Request_user_name="/run"
class Info(Enum):
    Sending_new_users_list="/SNUL"
    Sending_user_name="/SUN"
    Succes="/Success"
class Commands(Enum):
    create_session="/Create_session"
    join_session="/Join_session"
    leave_session="/Leave_session"
    get_sessions="/Get_sessions"



def start():
    threading.Thread(target=handle).start()
    threading.Thread(target=enter_message).start()


def Send_message(message):
    message=(message+"\n").encode(encryption)
    
    
    client.sendall(message)

def Receive_message():
    global BUFFER
    chunk=client.recv(buffer).decode(encryption)
    BUFFER+=chunk
    
    
    message,BUFFER=BUFFER.split("\n",1)
    try:
        return json.loads(message)
        
    except:
        return message
def handle():
    
    while True:
        msg=Receive_message()
        if msg==Requests.Request_user_name.value:
            print("Enter your user name: ")
        elif msg==Info.Succes.value:print("Connected")
        else:print(msg)
        

def enter_message():
    while True:
        msg=input("")
        Send_message(msg)
start()
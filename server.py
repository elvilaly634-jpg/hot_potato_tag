
import socket,threading,json,random
from enum import Enum
IP="192.168.100.196"
PORT=8000
encryption="utf-8"
buffer=1024
server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind((IP,PORT))
session_code_length=5
BUFFER=""

ALPHABET="ABCDEFJHIGKLMNOPKRSTUVWXYZ1234567890"
sessions={} 
class Requests(Enum):
    Request_user_name="/run"
class Info(Enum):
    Sending_new_users_list="/SNUL"
    Sending_user_name="/SUN"
    Succes="/Success"
    Fail="/Fail"
class User_types(Enum):
    host="Host"
    client="Client"
    unasigned="Unasigned"

class Commands(Enum):
    create_session="/Create_session"
    join_session="/Join_session"
    leave_session="/Leave_session"
    get_sessions="/Get_sessions"
    get_members="/Get_members"
    quit_session="/Quit"
    disconnect="/Disconnect"

class Status(Enum):
    lobby=1
    playing=2
    finished=3

class Player_type(Enum):
    chasser=1
    runner=2

class User:
    x_axis=0
    y_axis=0
    conn=None
    user_name=None
    addr=None
    session_code=None
    state=Status.lobby
    user_type=User_types.unasigned
    speed=0
    player_type=None
    def __init__(self,conn,addr):
        self.conn=conn
        self.addr=addr

class Session:
    code=None
    Host=None
    members_conns=[]
    members_usernames=[]
    def __init__(self,code,Host:User):
        self.code=code
        self.Host=Host
        


        



def Generate_code():
    while True:
        code="".join(random.choices(ALPHABET,k=session_code_length))
        code=str(code)
        if code not in sessions:
            return code

def Create_new_session(host:User):
    code=Generate_code()
    session=Session(code,host)
    
    sessions[code]=session
    
    Join_session(code,host,User_types.host)

def Join_session(session_code,user:User,user_type:User_types):
    user.session_code=session_code
    user.user_type=user_type
    sessions[session_code].members_usernames.append(user.user_name)
    sessions[session_code].members_conns.append(user.conn)

def Leave_session(session_code,user:User,host:User):
    sessions[session_code].members_usernames.remove(user.user_name)
    sessions[session_code].members_conns.remove(user.conn)
    user.session_code=None
    user.user_type=User_types.unasigned
    Send_message(f"{user.user_name} just left your session",host.conn)
def Start():
    server.listen()
    while True:
        conn,addr=server.accept()
        threading.Thread(target=Handle,args=(conn,addr)).start()
        
def Send(message,conn):
    new_dict=(json.dumps(message)+"\n").encode(encryption)
    
    conn.sendall(new_dict)

def Send_message(message,conn):
    message=(message+"\n").encode(encryption)
    
    conn.sendall(message)

def Receive(conn):
    message_length=conn.recv(buffer).decode(encryption)
    message=json.loads(conn.recv(int(message_length)).decode(encryption))
    return message

def Receive_message(conn):
    global BUFFER
    chunk=conn.recv(buffer).decode(encryption)
    BUFFER+=chunk
    
    message,BUFFER=BUFFER.split("\n",1)
    
    try:
        return json.loads(message)
        
    except:
        return message
def Handle(conn,addr):
    
    got_user=False
    user=User(conn,addr)
    print(f"new connection from [{addr}]")
    
    while True:
        if got_user:
            msg=Receive_message(conn)
            print(msg)
            if msg==Commands.create_session.value:
                Create_new_session(user)
                session_code=user.session_code
                
                Send_message(f"your sessions code is:{session_code}",conn)
            
                
            elif msg==Commands.join_session.value:
                session_code=Receive_message(conn)
                Join_session(session_code,user,User_types.client)
                Send_message(f"[{user.addr}] just joined your session",sessions[session_code].Host.conn)
            elif msg==Commands.get_sessions.value:
                keys=list(sessions.keys())
                Send(keys,conn)
            elif msg==Commands.get_members.value:
                if user.user_type==User_types.host:
                    Send(sessions[user.session_code].members_usernames,user.conn)
            elif msg==Commands.leave_session.value:
                Leave_session(user.session_code,user,sessions[user.session_code].Host)

                

            else:
                if user.user_type!=User_types.unasigned:
                    for u in sessions[session_code].members_conns:
                        if u!=user.conn:
                            Send_message(msg,u)
        else:
            Send_message(Requests.Request_user_name.value,conn)
            user_name=Receive_message(conn)
            if len(user_name)>0 and not "/" in user_name:
                got_user=True
                Send_message(Info.Succes.value,conn)
                user.user_name=user_name
            
                
Start()

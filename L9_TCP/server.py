import socket
import threading

clients = []
names = []
def broadcast(conn,message):
    for client in clients:
        if client != conn:#diferit de cel care a trimis mesajul
            client.sendall(bytes(f'{message}', encoding="ascii"))

def comm_thread(conn, addr):
    
    while 1:
        data = conn.recv(1024)

        if not data:
            break
        
        data = data.decode("ascii")
        if(data.startswith('--NAME=')):
            name = data.split('=')[1]
            print(f'Clientul {addr} si-a setat numele la {name}')
            names.append(name)
            clients.append(conn)
        else:
            if data == '--EXIT':
                print(f'{name} a inchis conexiunea')
                break
            print(f'{name} a trimis: {data}')
        #conn.sendall(bytes(f'{name}' + ' a trimis ' + str(data),encoding="ascii"))
        broadcast(conn,bytes(f'{name} a trimis: {data}', encoding="ascii"))
    
    conn.close()

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('127.0.0.1', 5000))
s.listen(5)

print('Asteapta conexiuni (oprire server cu Ctrl-C)')
while 1:
    try:
        conn, addr = s.accept()
    except KeyboardInterrupt:
        break
    print('S-a conectat clientul', addr)
    try:
        threading.Thread(target=comm_thread, args=(conn, addr)).start()
    except:
        print("Eroare la pornirea thread-ului") 
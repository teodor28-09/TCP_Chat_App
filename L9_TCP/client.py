import socket, time
import threading

EVENT = 0

def send_mesage(s,name):
    while True:
        mesage = input("Mesage: ")
        s.sendall(bytes(f'{mesage}', encoding="ascii"))
        if mesage == "--EXIT":
            s.sendall(bytes(f'{name} a parasit chat-ul', encoding="ascii"))
            EVENT = 1
            break

def recv_mesage(s):
    while True:
        data = s.recv(1024)
        print(data)
        time.sleep(1)
        if EVENT == 1:
            break

def main():
    name = input("Name = ")

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(('127.0.0.1', 5000))
    s.sendall(bytes(f'--NAME={name}',encoding='ascii'))

    send = threading.Thread(target=send_mesage,args = (s,name))
    recv = threading.Thread(target=recv_mesage,args = (s,))

    send.start()
    recv.start()

    send.join()
    recv.join()



if __name__ == "__main__":
    main()


 




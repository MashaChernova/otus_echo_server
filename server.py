import datetime
import re
import socket
from http import HTTPStatus
import logging
import requests

http_response = (
    f'HTTP/1.0 200 OK\r\n'
    f"Responce Method: GET\r\n"
    f'Server: EchoServer\r\n'
    f"Data: 05-08-2025\r\n"
    f'Content-Type: text/html; charset = UTF-8\r\n'
    f'\r\n'
)
end_of_stream = '\r\n\r\n'

def handle_client(connection, address):
    client_data = ''
    with connection:
        while True:
            data = connection.recv(1024)
            if not data:
                print('данные не получены')
                break
            client_data += data.decode()
            print(client_data)
            if end_of_stream.encode() in data:
                break
        request_data = client_data
        request_method = request_data.split(' ')
        print(f"заголовоктип ", request_data.split('\r')[0])
        try:
            response_status = f'{HTTPStatus.OK} {HTTPStatus.OK.phrase}'
            #request_methods_and_status = [item for item in request_data[0].split()]
            request_status_search = re.search(r'(status=)(\d+)', request_data.split('\r')[0])
            request_status = request_status_search.group(2)
            print("Статус запроса: " + request_status)
            print(list(HTTPStatus))
            if len(request_status) == 3:
                for status in list(HTTPStatus):
                    if int(request_status) == status.value:
                       response_status = f'{status.value} {status.phrase}'
        except:
            response_status = f'{HTTPStatus.OK} {HTTPStatus.OK.phrase}'
        serverTimeNow = "%s" % datetime.datetime.now()
        response = (
            f'HTTP/1.0 {response_status}\r\n'
            f'Request Method: GET \r\n'
            f'Request Source: {address[0]}, {address[1]}\r\n'
            f'Server: EchoServer\r\n'
            f"Data: {serverTimeNow}\r\n"
            f'Content-Type: text/html; charset = UTF-8\r\n'
            f'\r\n'
            f'Request Method: {request_method[0]}\r\n'
            f'Request Source: {address}\r\n'
            f'Response Status: {response_status}\r\n'
            f'{client_data}'
            f'\r\n'

        )
        print(response)
        connection.send(response.encode() + serverTimeNow.encode() + f'\r\n'.encode())

with socket.socket() as serverSocket:
    serverSocket.bind(('127.0.0.1', 5793))
    serverSocket.listen()
    while True:
        (clientConnection, clientAddress) = serverSocket.accept()
        print(clientConnection)
        handle_client(clientConnection, clientAddress)
        print('Request Source:', clientAddress)






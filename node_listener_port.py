import socket
import sys

#This script opens the port on which the process is going to listen for the incoming traffic an the script logs the traffic in a seperate loging file packet.log
process = sys.argv[0]
port_open = sys.argv[1]

try : 
    #open the socket for listening purpose
    listening_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    #Now binding the socket to the port recieved from the command line argument
    listening_socket.bind(('localhost', int(port_open)))
    #Now listening start limit the listening to max 5 connections
    listening_socket.listen(5)
    print(f"Process {process} starts listening on port {port_open} for incoming traffic...")
    while True: 
        #Accepting recieved packets
        recieved_packet_socket, recieved_packet_address = listening_socket.accept()

        #Get the data from the recieved packet
        
        
        #Pass the data to the log_packet.txt file to save the loging of the packets which can be analyzed later on

        #Condition to close the listening port on the process recieved from the argument

except KeyboardInterrupt:
    print("\nServer shutting down...")
except Exception as e:
    print(f"Error: {e}")
finally:
    server_socket.close()
'''
Created on 25 Apr 2026

@author: User
'''
import os
from SourceCode.ClientConnection import BrokerConnection
from azure.servicebus import ServiceBusClient,ServiceBusMessage,TransportType
from test.test_socketserver import receive
from azure.servicebus import ServiceBusReceiver
from azure.servicebus import ServiceBusClient
import time
import sys
from pathlib import Path




def sampleMessageSending(msg:str):
    with ServiceBusClient.from_connection_string(conn_str=conn.senderQueueConnectionStr,transport_type=TransportType.AmqpOverWebsocket) as cli:
        sender=cli.get_queue_sender(queue_name=conn.senderQueue)
        sender.send_messages(ServiceBusMessage(msg))
        print("sending completed")

def sampleMessageConsuming():
    print("Consuming the message")
    with ServiceBusClient.from_connection_string(conn_str=conn.senderQueueConnectionStr,transport_type=TransportType.AmqpOverWebsocket) as cli:
        receiver=cli.get_queue_receiver(conn.senderQueue,max_wait_time=10)
        for msg in receiver:
            print(str(msg))
            print("processing the message  "+str(msg))
            receiver.complete_message(msg)
            print(f" Message read and deleted, Exiting now")
    

if __name__ == '__main__':
    print(f"Script name {sys.argv[0]}")
    print(f" value is  {os.environ.get('PYTHONPATH')}")
    if(len(sys.argv)==2):
        pathToCheck=sys.argv[1]
        print(str(sys.argv))
        dirpath=Path(sys.argv)
        if(dirpath.is_dir()):
            conn=BrokerConnection(pathToCheck)
        else:
            print(f" Directory passed doesn't exist and hence exiting {dirpath}")
            sys.exit(1)
    else:
        print(f"Trying to read the configuration from the default file path ")
        conn=BrokerConnection("P:\\GITPROJECTS\\eclipse_projects\\pythonProjects\\PythonAzureBus\\.env")
    count=0
    while(count < 4 ):
        sampleMessageSending("Sending some sample message for viewing the information "+str(count))
        count=count+1
    print(f" Now the consuming of the message starts")
    sampleMessageConsuming()
    
    
    '''
    with conn.getClient() as client:
        sender=client.get_queue_sender(queue_name=conn.senderQueue)
        sender.send_messages(conn.getSenderforMessage("Modularizing the code"))
        print("sending completed")
    '''
    
    
    
    '''
    abc=conn.getClient()
    sender=abc.get_queue_sender(queue_name=conn.senderQueue)
    sender.send_messages(conn.getSenderforMessage("Test your code well"))
    print("sending completed")
    abc.close()
    '''
    
    '''
    ## Below method reads the message and removes it from the senderQueue directly
    count=0
    with conn.getClient() as client:
        with client.get_queue_receiver(conn.senderQueue,max_wait_time=40) as receiver:
            for msg in receiver:
                count=count+1
                print("message received = "+str(msg))
                service=ServiceBusReceiver(fully_qualified_namespace=conn.namespace,credential=conn.primaryKey,queue_name=conn.senderQueue)
                receiver.complete_message(msg)
                '''
    
    
     
                
                
                
    
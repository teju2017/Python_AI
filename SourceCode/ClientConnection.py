'''
Created on 25 Apr 2026

@author: User
'''

import threading
from concurrent.futures import ThreadPoolExecutor
from azure.servicebus import ServiceBusClient, ServiceBusMessage
from azure.identity import DefaultAzureCredential
from azure.servicebus import TransportType
import os
from dotenv import load_dotenv





class BrokerConnection(object):
    '''
    classdocs
    '''

    def load_environmentFile(self,path):
        print("path = "+path)
        load_dotenv(dotenv_path=path)
        self.senderQueue=os.getenv("senderQueue")
        self.consumerQueue=os.getenv("consumerQueue")
        self.senderQueueConnectionStr=os.getenv("senderQueueConnStr")
        self.consumerQueueConnectionStr=os.getenv("consumerQueueConnStr")
        self.namespace=os.getenv("namespace")
        self.primaryKey=os.getenv("primaryKey")
        print(f" values populated are {self.senderQueue} {self.consumerQueue} {self.senderQueueConnectionStr} and {self.consumerQueueConnectionStr}")
        


    def __init__(self,path):
        '''
        Constructor
        '''
        
        print("Path passed is "+path)
        self.load_environmentFile(path)
        
        
        
        
    def getClient(self)->ServiceBusClient:
        client=ServiceBusClient.from_connection_string(conn_str=self.senderQueueConnectionStr)
        return client
    
    def getSenderforMessage(self,m:str)->ServiceBusMessage:
        serviceMessage=ServiceBusMessage(m)
        return serviceMessage
        
        
    
        
        
import requests 
import os
from dotenv import load_dotenv
load_dotenv()#loads my secrets env (Note: by default looks for something called .env) <-- headache on mac 

parameters={'access_key': os.getenv("API_KEY")}
response=requests.get('https://api.marketstack.com/v2/exchanges?', params=parameters)
exchanges=response.json()

def allExchanges():
    for item in exchanges['data']:
        print(f"Exchange: {item['name']} Symbol: {item['mic']}") #changed from the variable in the loop's name from exchange to item
def findExchangesByCity(city):
    for item in exchanges['data']: #maps exchanges key value pairs to the items dict
        if (item['city']==city.upper()): #checks if mapped dictionary's item is equal to the city variable (upper converts the input to all caps cus our dict only has cities in caps), if so pass it  
            print(f"\n{item['name']} | {item['mic']} | {item['city']}") #print out using double quotes cus it thinks the name and mic thing close the print quote
def findExchangeBySymb(symbol):
    for item in exchanges['data']: #maps exchanges key value pairs to the items dict
        if (item['mic']==symbol.upper()): #checks if mapped dictionary's item is equal to the city variable (upper converts the input to all caps cus our dict only has cities in caps), if so pass it  
            print(f"\n{item['name']} | {item['mic']} | {item['city']}")
#allExchanges()
#findExchangeBySymb("XTSE")
#findExchangesByCity("amsterdam")

#print(exchanges)
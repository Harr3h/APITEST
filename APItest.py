import requests 
import os
import json
from dotenv import load_dotenv
load_dotenv()#Note: by default python looks for something called .env, so ensure your env file is named just '.env'

def loadExchanges():
    parametersExchanges={'access_key': os.getenv("API_KEY")}
    response=requests.get('https://api.marketstack.com/v2/exchanges?', params=parametersExchanges)
    exchanges=response.json()
    if (response.status_code==200):  
        return exchanges 
    else: 
        return f"Error: {response.reason} Code: {response.status_code}"
#def loadExchangesMock():
    #with open("mockexchanges.json", "r") as mockexchange: #'open' opens the file (duh) and opens it as read only hence the "r" and stores it as temp variable mock
        #exchanges = json.load(mockexchange) #loads mock json
    #return exchanges
def allExchanges():
    #exchanges=loadExchangesMock()
    exchanges=loadExchanges()
    for item in exchanges['data']:
        print(f"Exchange: {item['name']} Symbol: {item['mic']}") 
def findExchangesByCity(city):
    #exchanges=loadExchangesMock()
    exchanges=loadExchanges()
    for item in exchanges['data']: #maps exchanges key value pairs to the items dict
        if (item['city']==city.upper()): #checks if mapped dictionary's item is equal to the city variable (upper converts the input to all caps cus our dict only has cities in caps), if so pass it  
            print(f"\n{item['name']} | {item['mic']} | {item['city']}") #print out using double quotes cus it thinks the name and mic thing close the print quote
def findExchangeBySymb(symbol):
    #exchanges=loadExchangesMock()
    exchanges=loadExchanges()
    for item in exchanges['data']: #maps exchanges key value pairs to the items dict
        if (item['mic']==symbol.upper()): #checks if mapped dictionary's item is equal to the city variable (upper converts the input to all caps cus our dict only has cities in caps), if so pass it  
            print(f"\n{item['name']} | {item['mic']} | {item['city']}")

def endOFDayLoad(symbol):
    parametersEoD={'access_key': os.getenv("API_key"), 'symbols': symbol}
    endofDayResponse = requests.get('https://api.marketstack.com/v2/eod?', params=parametersEoD)
    eod=endofDayResponse.json()
    if (endofDayResponse.status_code==200):  
        return eod 
    else: 
        return f"Error: {endofDayResponse.reason} Code: {endofDayResponse.status_code}"

#def loadEodMock():
        #with open("endofDayMock.json", "r") as mockEod:  
            #endOFday = json.load(mockEod)
        #return endOFday
def getEODbyDay(symbol,day):
    eod=endOFDayLoad('AAPL')#loads actual API dont use until evaluation
    #eod=loadEodMock()
    for item in eod['data']:
        if (item['symbol']==symbol and item['date'].startswith(day)):#tries to find the correct stock and time stamp starting with the user input of day. The reason why I use startswith here is due to the date being formatted as 2026-11-27T00:00:00+0000
            print(f" Symbol: {item['symbol']} | Open: {item['open']} | High: {item['high']} | Low: {item['low']} | Close: {item['close']} | Volume: {item['volume']} | Dividend: {item['dividend']}")#prints the full item 

def loadIntraday(exchangeMIC, symbol, interval, dateFrom, dateTo):
    parametersIntra={'access_key': os.getenv("API_key"), 'symbols': symbol, 'interval': interval, 'date_from':dateFrom, 'date_to' : dateTo} #note: query parameters (the order things are listed with & between them) does not matter for HTTP
    intraDayResponse = requests.get(f'https://api.marketstack.com/v2/exchanges/{exchangeMIC}/intraday?', params=parametersIntra)
    intraDay=intraDayResponse.json()
    if (intraDayResponse.status_code==200): #if successful call 
        for item in intraDay['data']: #maps exchanges key value pairs to the items dict
                print(item) #since the intraday list is comprised of exclusively data between the two intervals theres not reason to make a formatted print 
    else: #else unsuccessful, return error reason and error code 
        print(f"Error: {intraDayResponse.reason} Code: {intraDayResponse.status_code}")  

loadIntraday('IEXG', 'AAPL', '1h', '2026-11-22','2026-11-24') #MIC, symbol, interval, date_from, date_to
getEODbyDay('AAPL', '2026-11-20')#Note: If you are using endofDayMock, this mock only uses the AAPL data, so it will accept no other inputs unless it is AAPL. Also, date must be input as yyyy-mm-dd
allExchanges()
findExchangeBySymb("XTSE")
findExchangesByCity("amsterdam")
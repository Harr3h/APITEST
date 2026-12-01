# Description:
This program was made for the API unit of ICS4U. This project is meant for testing and experimenting with API calls to [Marketstack](https://marketstack.com/), a REST API that provides stock market data. The main script sends a request to the Marketstack API using your personal API key and displays the response.
# IMPORTANT
To successfully make an API call, the program requires a MarketStack API key. Without this key, all calls made will result in an error. To generate an API key:
1. Create an account on https://marketstack.com/
2. Access the dashboard after the account has been made and copy the generated API Key.
3. By default, the program will look for a file named ‘.env’. Inside this file, create a variable named API_KEY with the generated MarketStack API key as the variable’s value. 
>[!WARNING]
>Keep the generated API key private! Never share your API keys online! 

>[!NOTE]
>MarketStack provides a free API service, however it is limited to 100 calls a month. It is recommended to make a mock of the API response to use the response data without limit. 

# Functions Overview:
When calling the MarketStack API, the data is returned as standard JSON. The functions of this program exclusively return choice pieces of data from the JSON response to use throughout programming. All functions with a ‘day’ or ‘date’ argument will only accept a date format of yyyy-mm-dd.  

## Functions: 
### Exchange functions:
To make an exchanges API call inside another function or outside the function, run the function: 

```python
loadExchanges()
```
Output: mapped JSON key value pairs to python dict 

---
To list all exchanges, along with their exchange name and MIC, run the function:

```python
allExchanges()
```
Output: ```Exchange: ‘name’ Symbol: ‘mic’```

---
To find all exchanges within a given city, run the function: 
```python
findExchangesByCity(city)
```
Output: ``` ‘name’ | ‘mic’ | ‘city’ ```

---
To find an exchange by its MIC code, run:
```python
findExchangeBySymb(symbol)
```
Output: ``` ’name’ | ‘mic’ | ‘city’ ```

---
### End of day functions:
To make an API call for the end of day data of a specified company inside another function or outside a function, run:
```python
endOFDayLoad(symbol)
```
Output: mapped JSON key value pairs to python dict 

---
To find the end of day data of a specified company on a certain day, run the function:
```python
getEODbyDay(symbol, day)
```
Output: ```Symbol: 'symbol' | Open: 'open' | High: 'high' | Low: 'low' | Close: 'close' | Volume: 'volume' | Dividend: 'dividend' ```

---

### Intraday Functions:
To find the intraday performance of a specified stock in a particular exchange over an interval, run the function:

```python
loadIntraday(exchangeMIC, symbol, interval, dateFrom, dateTo)
```
Output: mapped JSON key value pairs to python dict of the specified stock over a specified interval. 

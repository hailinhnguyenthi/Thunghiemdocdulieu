from bs4 import BeautifulSoup

#Reading the dât inside the xml.file to a variable under the name data

with open("../dataset/SalesTransactions/SalesTransactions.xml", 'r') as f:
    data = f.read()

#Passing he stored dât inside the beautifulsoup parser
bs_data = BeautifulSoup(data, 'xml')

#Finding all instances of tag
UelSample = bs_data.find_all('UelSample')
print((UelSample))
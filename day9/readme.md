JSON:
------
JSON stands for JavaScript Object Notation.
JSON is a lightweight data-interchange format used to store and exchange data between applications.
It is commonly used when two different applications need to communicate with each other.
For example, consider an e-commerce application.
When a customer places an order, the application may need to exchange the following information with a payment gateway:
•	Customer ID
•	Order ID
•	Product name
•	Amount
•	Payment status
This information can be represented using JSON.

Example of JSON data
{
    "customer_id": 101,
    "customer_name": "Rahul",
    "product": "Laptop",
    "amount": 55000,
    "payment_status": "Success"
}
JSON organizes data using key-value pairs.

2. Why do we use JSON?
JSON is widely used in real-time applications because:
1.	It is lightweight and easy to understand.
2.	It is easy to read and write.
3.	It supports structured data.
4.	It is supported by multiple programming languages.
5.	It is commonly used in REST APIs.
6.	It is useful for storing configuration information.
7.	It allows applications to exchange data.

JSON supports six basic data types.
JSON data type	Example
String	"Rahul"
Number	25, 85.5
Boolean	true, false
Array	[10, 20, 30]
Object	{"name": "Rahul"}
Null	null

Important differences between Python and JSON:
Python	JSON
dict	Object
list	Array
str	    String
int	    Number
float	Number
True	true
False	false
None	null
Remember that JSON uses lowercase true, false and null.

Working with JSON in Python
---------------------------
Python provides a built-in module called json to work with JSON data.
We don't need to install any external library.
Import the module:
import json
The JSON module provides four important methods:
Method	Purpose
json.dump()	Writes Python data into a JSON file
json.load()	Reads JSON data from a file
json.dumps()	Converts Python data into a JSON string
json.loads()	Converts a JSON string into Python data


Exception handling:
-------------------

what is an exception:
An exeption is an error that occurs during the execution of a python
program and interrrupts the normal flow.

why do we need to handle the exceptions?
----------------------------------------
1.to prevent unexpected program termination
2.to handle runtime errors.
3.to display meaningful error messages.
4.to maintain the normal flow of executions.
5.to build reliable applications.

So,basically we have few types of errors:
1.syntax error->Mistakes in python syntax
2.logical error-->program executes but shows incorrect results.
3.runtime error-->errors that occures during program execution.

python provides try and except blocks to handle the exceptions.


try:
    code that may cause an exception
except:
    code to handle the exception
else:
    executes when try block runs
finally:
    executes when either of try or except runs

Raising exceptions using raise:
-------------------------------
python provides the raise keyword to manually generates an exception when a particular condition is not satisfied or any other exception occured.

raise("error message")

CSV file handling methods in python:
--------------------------------------
python provides a built-in csv module to read and write
CSV files.

import csv

csv.reader()--> reads csv data row by row as lists

csv.writer()-->creates a writer object to write csv data.

csv.DictReader()-->Reads csv records as dictionaries.

csv.DictWriter()-->writes dictinary records into csv files
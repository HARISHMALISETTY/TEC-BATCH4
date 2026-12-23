File Handling:
--------------
File handling is the process of creating,opening, reading,writing,updating and deleting files using a programming language.

Normally when we create variables in python, the data is stored in memory(RAM). once the program terminates,that temporary data is lost.

but sometimes we need to store data permenantly so that we can access it even after closing the program.

for example:
-----------
student management system
order management system
banking system
saving user information
maintaning transctions history.

Types of files:
---------------
1.Text files-->eg: .txt,.csv,.json,.xml
2.Binary filess--> .jpg,.png,.mp3,.pdf,.exe

opening a file:
--------------

open("file path","mode")


r-->read
w-->write; create or overwrite a file
a-->append
x-->create a new file,fails if it exists already
r+-->read and write
w+-->read and write;overwrites the existing content
a+-->read and append.

read mode:
---------
1.opens an existing file for reading.

syntax:  open('file','r')
-------

Writemode:
----------
writes data into a file.
*.creates a file if it doesn't exist.
*if the file exists, old content is completely removed.
*.writes new content from the begining

syntax:
-------
open("path","w")

appendmode:
-----------
appends data into existing data in the file
adds the data to the next line of existing data.

syntax:
--------
open("path","a")

creationmode:
------------
create a new file only if it doesn't already exists.

-->create a new file.
-->raises error if the file already exists(FileExistsError)
-->does not overwrite existing content.

"""
print("hello","world",sep="")             sep=""  or  ","   or   "-"
print("hello","world")  - hello world  (pyhton creates a space)


adjacent string literals - If two string literals are written next to each other, Python automatically joins them into one string.
                           Only string literals (text written directly inside quotes) can be placed next to each other.
  print("hello""world") 
  print("Python"" ""Programming")


  
A sequence of characters connected together.Like beads on a string.That's why it's called a string.
"HELLO"                      
+---+---+---+---+---+
| H | E | L | L | O |            Each box contains one character.Together they form a string
+---+---+---+---+---+

When Python joins two strings, it is called:Concatenation

| ------------ | ------------------------------- |
| `list`       | A collection of multiple items  |
| `[]`         | Square brackets indicate a list |
| `,`          | Separates items                 |
| Ordered      | Items keep their position       |
| One variable | Can store many values           |
| ------------ | ------------------------------- |
Python starts counting from 0, not 1.
This is called zero-based indexing.
Python also lets you count from the end.


LISTS
fruits = ["Apple", "Banana", "Orange"]
| Operation | Code                      | Result          |
| --------- | ------------------------- | --------------- |
| Read      | `fruits[1]`               | `"Banana"`      |
| Change    | `fruits[1] = "Mango"`     | Banana → Mango  |
| Add       | `fruits.append("Grapes")` | Adds at the end |
| Remove    | `fruits.remove("Apple")`  | Removes Apple   |
| Count     | `len(fruits)`             | Number of items |
To add an item to the end of the list, use the append() method:
Mutable means : The contents of the list can be changed after it is created.
Adding Items  : Python provides the append() method.
Removing Items: Use remove()


TUPLES
A list can be changed.
A tuple cannot.
This property is called immutability.
Immutable means:Once created, it cannot be changed.
Using a tuple tells Python:"This data is fixed. Don't allow anyone to modify it."

| Feature          | List  | Tuple |                                                     
| ---------------- | ----- | ----- |
| Brackets         | `[]`  | `()`  |
| Mutable          | ✅ Yes | ❌ No  |
| Can add items    | ✅     | ❌     |
| Can remove items | ✅     | ❌     |
| Can change items | ✅     | ❌     |

| Use a **List**             | Use a **Tuple**                      |
| -------------------------- | ------------------------------------ |
| Shopping cart              | Days of the week                     |
| Student names (can change) | Months of the year                   |
| Playlist                   | RGB color `(255, 0, 0)`              |
| To-do list                 | GPS coordinates `(17.3850, 78.4867)` |


Python dictionaries : 
Key
 ↓
Value

| List               | Dictionary          |
| ------------------ | ------------------- |
| `[]`               | `{}`                |
| Uses indexes       | Uses keys           |
| `fruits[0]`        | `student["name"]`   |
| Ordered collection | Key → Value mapping |

DICTIONARY = {"NAME" : "GJV", "AGE" : 17,"GENDER" : "MALE",}
DICTIONARY['NAME']="GVD"  #MODYFYING VALUE
DICTIONARY['CITY']="HYD"  #ADDING VALUE
DICTIONARY.pop("AGE")     #REMOVING VALUE

LIST = [1,2,3]
LIST.pop(1)    #INDEX 1 ELEMENT WILL BE GONE
print(LIST)

numbers = {1,2,2,3,3,3,4,4,4,4,5,5,5,5,5}        
print(numbers)             #set gives only unique values

Set items are unchangeable, but you can remove and/or add items whenever you like.
**As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.

| List              | Set             |
| ----------------- | --------------- |
| `[]`              | `{}`            |
| Allows duplicates | ❌ No duplicates |
| Ordered           | Unordered       |
| Supports indexing | ❌ No indexing   |

| Data Type | Mutable? |
| --------- | --------  |
| List      | ✅ Yes    |
| Tuple     | ❌ No     |
| Set       | ✅ Yes    |
| Frozenset | ❌ No     |


# list = frozenset([1,2,2,3,3])         NOTATION : ([       ])
# print(list)
# list.pop(0)   #frozen set it is not possible
# print(list)



Python provides range() to generate sequences of numbers automatically.
numbers=range(1,100,11)    #11 is the step list starts from 1 and move by 11 every time
print(list(numbers))


COMPLEX NUMBERS 
Why Does Python Use j Instead of i? - Engineers already use i to represent electric current.To avoid confusion,programming languages (including Python) use j.
.real gives you only the numerical value of the real part.
.imag gives you only the numerical value of the imaginary coefficient.



A Bit
Bit = Binary Digit
"Binary" means:Only two possible values.
A bit is:The smallest unit of information a computer can store.A bit has only two values: 0 or1
More bits together can represent more information.
Base 10 means : We have 10 symbols
Ambiguity means there are two different ways to represent the same value.
Engineers Needed a Rule - They asked:How can we assign values so that every number has exactly one representation?
Engineers Solved This - They said:"Let's create one worldwide standard."
This standard is called ASCII - American Standard Code for Information Interchange
       ASCII
         ↓
   UNICODE(BIG BROTHER)
Think of It Like Aadhaar Numbers - Suppose every person in India had no ID.Chaos.Government solves it.Everyone gets one unique Aadhaar number.Similarly,Unicode says:Every character on Earth gets one unique number.
Can one byte (8 bits) store 128522? - BECAUSE OF UNICODE THIS PROBLEM ARISED
Now they needed a way to store those numbers efficiently using bytes.That invention is called:UTF-8
     You type 😊
        │
        ▼
     Unicode
        │
        ▼
     128522
        │
        ▼
      UTF-8
        │
        ▼
   Several Bytes
        │
        ▼
      Binary
        │
        ▼
   Stored in RAM

A byte is simply a group of 8 bits.
A byte is just a named group of 8 bits.
The program (Python, your game, your browser, etc.) decides how to interpret the bytes.
So a data type tells Python how to interpret the bytes stored in memory.
Does the shelf know whether the book is:
A Mathematics book?
A Python book?
A Story book?
❌ No.
The shelf only stores the book.

RAM doesn't know whether it's:
A letter
A picture
Music
A program
It only stores bytes.

The number itself has no meaning.The context gives it meaning.Exactly the same happens inside computers.
The Internet sends bytes, not Python strings.So before sending, Python must convert the string into bytes.That conversion is called encoding.Encoding is like packing the string into a format that computers and networks can transport.
Everything in the computer world ultimately works with bits and bytes.
Don't think of encode() as a complicated function.Think of it as a translator.

x = bytes(5)	bytes	                   #NEED TO STUDY                              
x = bytearray(5)	bytearray	           #NEED TO STUDY        
x = memoryview(bytes(5))	memoryview   #NEED TO STUDY         

import random
print(random.randrange(1,100))

int() is a built-in Python function.Its job is to convert a value into an integer.An integer is a whole number with no decimal part.
Its job is just to give the integral part out of float . It doesnot roundoff the float

You can assign a multiline string to a variable by using three quotes

An array is simply : A collection of items stored one after another in memory.
An array is an ordered sequence of items.
Index:   0   1   2   3   4   5
          │   │   │   │   │   │
        +---+---+---+---+---+---+
        | P | y | t | h | o | n |
        +---+---+---+---+---+---+

Strings Behave Like Lists (Almost)
changing of character in string is not possible just like tuple.
strings are immutable.You already learned this word with tuples.
Immutable means:Once created, it cannot be changed.
'str' object does not support item assignment.


Imagine you're reading a book.
Every time you read the word:
Python
you expect it to stay the same.
If one part of the program suddenly changed it to:
Jython
other parts of the program could break.
By making strings immutable, Python makes programs:
Safer
More predictable
Easier to optimize internally


The word in means:Go through each item inside this collection.
The word for in Python means:Repeat something for every item in a collection.
To check if a certain phrase or character is present in a string, we can use the keyword in.


"expensive" not in txt - Read it in English.Is "expensive" NOT inside txt?

Get the characters from position 2 to position 5 (not included):
b = "Hello, World!"
print(b[2:5])

The strip() method removes any whitespace from the beginning or the end:

The split() method splits the string into substrings if it finds instances of the separator,The split() method returns a list .
a = "Hello, World!"
print(a.split(",")) # returns ['Hello', ' World!']

concatenate, or combine

we can combine strings and numbers by using f-strings or the format() method!
Python cannot join (+) a string and an integer directly.

The Idea Behind format() : Think of a fill-in-the-blanks exercise.

| Method       | Example                | Recommended?             |
| ------------ | ---------------------- | ------------------------ |
| `+`          | `"Age " + str(age)`    | ❌ Only for simple cases  |
| `format()`   | `"Age {}".format(age)` | ✅ Good to know           |
| **f-string** | `f"Age {age}"`         | ⭐ **Best and most used** |

A placeholder can include a modifier to format the value.A modifier is included by adding a colon : followed by a legal formatting type.
A placeholder can contain Python code, like math operations.
{price:.2f} - 2DECIMALS AFETR NUMBER

You will get an error if you use double quotes inside a string that is surrounded by double quotes
The escape character allows you to use double quotes when you normally would not be allowed
Think of the backslash as a signal.

Code	Result	
\'	Single Quote	
\\	Backslash	
\n	New Line	
\r	Carriage Return	
\t	Tab	
\b	Backspace	
\f	Form Feed	
\ooo	Octal value	
\xhh	Hex value	
USE TAB SPACE FOR INTENDATION CASES

10 == 9 implies 10=9

Almost any value is evaluated to True if it has some sort of content.
Any string is True, except empty strings.
Any number is True, except 0.
Any list, tuple, set, and dictionary are True, except empty ones.
Zero is always False.
print(bool


print(bool(""))
print(bool(" "))
BOTH ARE NOT SAME

The following will return False:
bool(False)
bool(None)
bool(0)
bool("")
bool(())
bool([])
bool({})

Python also has many built-in functions that return a boolean value, like the isinstance() function, which can be used to determine if an object is of a certain data type

Although the + operator is often used to add together two values, like in the example above, it can also be used to add together a variable and a value, or two variables

%	Modulus	x % y	 means remanider after division
**	Exponentiation	x ** y	
"//"	Floor division	x // y #the floor division // rounds the result down to the nearest whole number
//hello
/ - Division (returns a float)
"//" - Floor division (returns an integer)
Floor division always returns an integer.
It rounds DOWN to the nearest integer.

:= operator, known as the "walrus operator"

The ternary operator allows you to assign one value if a condition is true, and another if it is false
The ternary operator is not an actual operator, it is a conditional expression, or a shorthand if statement.

not	Reverse the result, returns False if the result is true

Identity operators are used to compare the objects, not if they are equal, but if they are actually the same object, with the same memory location

x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)
# returns True because z is the same object as x
print(x is y)
# returns False because x is not the same object as y, even if they have the same content
print(x == y)
# to demonstrate the difference betweeen "is" and "==": this comparison returns True because x is equal to y
print(x != y)
# to demonstrate the difference betweeen "is not" and "!=": this comparison returns False because x is equal to y

Are the values equal? (==)
Are they actually the same object? (is)

[1,2] is [1,2] returns false as both are stored in memory separately
[1,2] == [1,2] returns true as both has same value irrespective of their location

& 	AND	Sets each bit to 1 if both bits are 1	x & y	
|	OR	Sets each bit to 1 if one of two bits is 1	x | y	
^	XOR	Sets each bit to 1 if only one of two bits is 1	x ^ y	
The ^ operator compares each bit and set it to 1 if only one is 1, otherwise (if both are 1 or both are 0) it is set to 0:
~	NOT	Inverts all the bits	~x	
<<	Zero fill left shift	Shift left by pushing zeros in from the right and let the leftmost bits fall off	x << 2	
>>	Signed right shift	Shift right by pushing copies of the leftmost bit in from the left, and let the rightmost bits fall off	x >> 2

Addition + and subtraction - has the same precedence, and therefore we evaluate the expression from left to right:

If there are more than one item with the specified value, the remove() method removes the first occurrence:
The pop() method removes the specified index.
If you do not specify the index, the pop() method removes the last item.
The del keyword also removes the specified index.del can aslo remove the list from memory.

Python executes code from inside to out

a list comprehension is specifically designed to create a new list.

sort() permanently sorts the list and if used again it will show sorted list itself
sort() is like editing the original document.
sorted() is like making a photocopy.
Use sorted() when:
✅ You want a sorted version.
✅ You want to keep the original list unchanged.
Use sort() when:
✅ You don't need the original order anymore.
✅ You want to save memory by sorting the same list.

tuples don't have a sort() method.
but sorted() can sort tuples also into lists
sorted() can work on many iterable objects, not just lists.

The way we tell Python our sorting rule is with the key parameter.

By default the sort() method is case sensitive, resulting in all capital letters being sorted before lower case letters:

#A TUPLE
thistuple = ("apple",)
print(type(thistuple))
#NOT a tuple
thistuple = ("apple")
print(type(thistuple))

Using the tuple() method to make a tuple:
thistuple = tuple(("apple", "banana", "cherry")) # note the double round-brackets
print(thistuple)

| Feature                     | **List**            | **Tuple**                            | **Set**                             | **Dictionary**               |
| --------------------------- | ------------------- | ------------------------------------ | ----------------------------------- | ---------------------------- |
| Syntax                      | `[]`                | `()`                                 | `{}`                                | `{key: value}`               |
| Stores                      | Values              | Values                               | Unique Values                       | Key-Value pairs              |
| Ordered                     | ✅ Yes               | ✅ Yes                                | ❌ No                                | ✅ Yes (Python 3.7+)          |
| Mutable (Can Change)        | ✅ Yes               | ❌ No                                 | ✅ Yes                               | ✅ Yes                        |
| Allows Duplicates           | ✅ Yes               | ✅ Yes                                | ❌ No                                | ❌ Duplicate keys not allowed |
| Indexing                    | ✅ Yes               | ✅ Yes                                | ❌ No                                | Access by key                |
| Slicing                     | ✅ Yes               | ✅ Yes                                | ❌ No                                | ❌ No                         |
| Can Add Items               | ✅ Yes               | ❌ No                                 | ✅ Yes                               | ✅ Yes                        |
| Can Remove Items            | ✅ Yes               | ❌ No                                 | ✅ Yes                               | ✅ Yes                        |
| Can Modify Existing Items   | ✅ Yes               | ❌ No                                 | ❌ Not directly                      | ✅ Yes                        |
| Keeps Insertion Order       | ✅ Yes               | ✅ Yes                                | ❌ No                                | ✅ Yes                        |
| Search Speed                | Medium                | Medium                                  | Very Fast                            | Very Fast (by key)           |
| Stores Different Data Types | ✅ Yes               | ✅ Yes                                | ✅ Yes                               | ✅ Yes                        |
| Nested Collections          | ✅ Yes               | ✅ Yes                                | Limited (elements must be hashable) | ✅ Yes                        |
| Hashable                    | ❌ No                | ✅ Yes (if all elements are hashable) | ❌ No                                | ❌ No                         |
| Memory Usage                | Medium              | Lowest                               | Medium                              | Highest                      |
| Best For                    | Dynamic collections | Fixed data                           | Unique items                        | Mappings                     |

union() creates a NEW set.
update() modifies the EXISTING set.
Note: The  | operator only allows you to join sets with sets, and not with other data types like you can with the  union() method.
Note: The & operator only allows you to join sets with sets, and not with other data types like you can with the intersection() method.
Note: The - operator only allows you to join sets with sets, and not with other data types like you can with the difference() method.
Note: The ^ operator only allows you to join sets with sets, and not with other data types like you can with the symmetric_difference() method.
The values True and 1 are considered the same value. The same goes for False and 0.THIS IS IN A SET
The update() changes the original set, and does not return a new set.This is not in the cse of union()






















































































































































































































































































































































"""


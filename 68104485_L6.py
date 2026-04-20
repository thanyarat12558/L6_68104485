Python 3.9.5 (tags/v3.9.5:0a7dcbd, May  3 2021, 17:27:52) [MSC v.1928 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> age = 22
print("อายุของฉันคือ", age)
SyntaxError: multiple statements found while compiling a single statement
>>> age = 22
>>> print("อายุของฉันคือ", age)
อายุของฉันคือ 22
>>> name = "ธันญารัตน์ คำจุล"
>>> age = 22
>>> print(f"สวัสดี {ธันญารัตน์ คำจุล}, อายุ {age} ปี")
SyntaxError: f-string: invalid syntax
>>> print(f"สวัสดี {name}, อายุ {age} ปี")
สวัสดี ธันญารัตน์ คำจุล, อายุ 22 ปี
>>> print("Python", "Java", "C++", sep=" | ")
Python | Java | C++
>>> 
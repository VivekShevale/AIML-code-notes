"""
Topic: print() with sep and end
-------------------------------
Syntax:  print(*values, sep=' ', end='\n', file=sys.stdout)

- sep : string placed BETWEEN values   (default: a space ' ')
- end : string placed AFTER the last value (default: newline '\n')
"""

# 1. Default behaviour
print("Python", "is", "fun")            # Python is fun

# 2. sep parameter
print("Python", "is", "fun", sep="-")   # Python-is-fun
print("2026", "12", "04", sep="/")      # 2026/12/04
print("a", "b", "c", sep="")            # abc
print("Name", "Age", sep="\t")          # Name    Age   (tab-separated)

# 3. end parameter
print("Hello", end=" ")
print("World")                          # Hello World   (same line)

for i in range(1, 6):
    print(i, end=", ")                  # 1, 2, 3, 4, 5,
print()                                 # empty print() = just a newline

# 4. sep and end together
print("x", "y", "z", sep="|", end=" <-- end\n")   # x|y|z <-- end

# 5. Escape sequences
print("Line1\nLine2")                   # \n new line
print("Col1\tCol2")                     # \t tab
print("He said \"Hi\"")                 # \" double quote
print("C:\\Users\\Rajesh")               # \\ backslash
print(r"C:\new\folder")                 # raw string: backslashes are not escapes

# 6. Printing different types together
age = 21
print("Age:", age)                      # Age: 21   (print converts to str automatically)
# print("Age: " + age)                  # TypeError: can only concatenate str to str
print("Age: " + str(age))               # Age: 21

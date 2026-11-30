# Python3 program to show the
# working of upper() function
String = 'geeKs For geEkS'

# upper() function to convert
# string to upper case
print("\nUpper String:")
print(String.upper())

# upper() function to convert
# string to upper case
print("\nCapitalized String:")
print(String.capitalize())

# lower() function to convert
# string to lower case
print("\nLower String:")
print(String.lower())

# converts the first character to 
# upper case and rest to lower case 
print("\nTitle String:")
print(String.title())

# swaps the case of all characters in the string
# upper case character to lowercase and viceversa
print("\nSwapcase String:")
print(String.swapcase())

# convert the first character of a string to uppercase
print("\nCapitalized String:")
print(String.capitalize())

# original string never changes
print("\nOriginal String")
print(String)


st = "WsCubeTech"  #
print(st[::])      #WsCubeTech
print(st[0::])     #WsCubeTech
print(st[0::1])    #WsCubeTech
print(st[6::])     #Tech
print(st[0:6:])    #WsCube
print(st[::-1])    #hceTebuCsW
print(st[-3::-1])  #eTebuCsW
print(st[2:5:])    #Cub


st = "WsCubehgjTech"
n = len(st)
print(n)


st = "WsCubeTech"
rev_st = st[::-1]
print(rev_st)


for i in "WsCubeTech":
    print(i)




print("\nCenter String:")
print(String.center(30, "."))

a = '31.12.2020'
print("\nSplit String:")
print(a.split('.'))

var = 'geeks for geeks'
print("\nreplace String:")
print(var.replace("geeks", "Geeks"))
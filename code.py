'''
1,OPENING AND READ FUN
f = open("file1.txt")
print(f.read())
'''
'''
2,OPEN AND WRITE
f = open("file1.txt","w")
f.write("WELCOME BACK!!")
f.close()
'''
'''
3,OPEN AND APPEND FUN 
f = open("file1.txt","a")
f.write("LIKE,SHARE")
f.close()
'''
'''
4,OPEN AND APPEND IN FILE DOES NOT EXIST
f = open("file.txt","a")
f.write("*SUBSCRIBE*")
f.close()
'''
'''
5,CREATE FUN AS NEW FILE
f = open("file2.txt","x")
f.write("HELLO WORLD")
f.close()
'''
'''
6,WITH OPEN FUN
with open ("file1.txt") as f:
    print(f.read())
f.close()
'''
'''
7, WITH OPEN FUN DOES NOT HAVE CLOSE FUN
with open ("file1.txt") as f:
    print(f.read())
    '''
'''
8, READLINE FUN
f = open("file.txt","r")
print(f.readline())
f.close()
'''
'''
9,READLINE WITH 2
f = open("file.txt","r")
print(f.readline())
print(f.readline())
f.close()
'''
'''
10, USING LOOP
with open ("file.txt") as f:
    for x in f:
        print(x)
f.close()
'''
'''
11, DELETE FUN
import os
f = open("file2.txt")
f.close()
os.remove("file2.txt")
'''
'''
12, LENGTH FUN
f = open("file1.txt","r")
p = len(f.read())
print(p)
'''
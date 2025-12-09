file=open("file.txt")
content=file.read()
list1=content.split("\n")
counter=0
for i in list1:
    counter=counter+1
print(f"The file has {counter} lines")    
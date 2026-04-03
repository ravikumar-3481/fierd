def fileload(filename):
    with open(filename, "r") as f:
     content =  f.read()
     #content = content.split(" ")
     word = content.splitlines()
     length = len(word)
     print(content)
     print(length)
fileload("output.txt")

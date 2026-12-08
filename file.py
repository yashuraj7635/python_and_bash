f = open("file.txt", "w")
data = f.write("Hello yash\n")
print(f"File created and data written successfully. data written is {data}")

f.close()

with open("file.txt", "r") as f:
    data = f.read()
    print(f"Data read from file is: {data}")    

from pathlib import Path



def readFileandFolder():
    path=Path('')   # empty string means current directory
    items = list(path.rglob('*'))  # get all items in the current 
    for i, items in enumerate(items):
        print(f"{i+1}: {items}")

def createfile():
  try:
    readFileandFolder()
    name = input("Enter the name of the file you want to create: ")
    p = Path(name)
    if not p.exists():
        with open(p,'w') as fs:
            data=input("Enter the data you want to write in the file: ")
            fs.write(data)
        print(f"{name} file created successfully.")
    else:
        print(f"{name} file already exists.")
  except Exception as err:
    print(f"Error Occurred: {err}")
    
    
def readFile():
 try:
    readFileandFolder()
    name = input("Enter the name of the file you want to read: ")
    p = Path(name)
    if p.exists() and p.is_file():
        with open(p,'r') as fs:
            data = fs.read()
            print(f"Data in {name} file: \n{data}")
    else:
        print(f"{name} file does not exist.")
 except Exception as err:
    print(f"Error Occurred: {err}")
    

def updateFile():
 try:
    readFileandFolder()
    name=input("Enter the name of the file you want to update: ")
    p=Path(name)
    if p.exists() and p.is_file():
        print("press 1 for changing the name of the file")
        print("press 2 for changing the content of the file")
        print("press 3 for appending the content of the file")
        res=int(input("Enter your response: "))
        
        if(res==1):
            newName=input("Enter the new name of the file: ")
            pnew = Path(newName)
            p.rename(pnew)
        if(res==2):
            with open(p,'w') as fs:
                data=input("Enter the new data you want to write in the file: ")
                fs.write(data)
        if(res==3):
            with open(p,'a') as fs:
                data=input("Enter the new data you want to append in the file: ")
                fs.write(data)
 except Exception as err:
    print(f"Error Occurred: {err}") 
    

def deleteFile():
 try:
    readFileandFolder()
    name = input("Enter the name of the file you want to delete: ")
    p = Path(name)
    if p.exists() and p.is_file():
        p.unlink()
        print(f"{name} file deleted successfully.")
    else:
        print(f"{name} file does not exist.")
 except Exception as err:
    print(f"Error Occurred: {err}")     

print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deletion in a file")

check = int(input("Enter your choice: "))

if check == 1:
    createfile()

if check == 2:
    readFile()
    
if check == 3:
    updateFile() 
    
if check == 4:
    deleteFile()
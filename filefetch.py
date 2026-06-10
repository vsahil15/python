import json
with open("students.json","r") as file:
    collected=json.load(file)
print(collected)    

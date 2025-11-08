#Python script to test blocks of code
import json
x =[{1:2},{2:3}]
with open("new_movie.json","w") as w:
    json.dump(x,w,indent=2)
print("done")
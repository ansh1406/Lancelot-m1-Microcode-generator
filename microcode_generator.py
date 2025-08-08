import pandas as pd;
fileName = "INSTRUCTION_SET.xlsx"
df = pd.read_excel(fileName,usecols="A:H")
df = df.iloc[6:]
file_content = df
dict1,dict2,dict3 = {},{},{}
for r in file_content.values:
    if str(r[3])!="nan":
        dict1.update({r[3]:r[5]})
        dict2.update({r[3]:r[6]})
        dict3.update({r[3]:r[7]})

instructions = [dict1,dict2,dict3]
offsets = [0,1,2,4,8,9,10,12]
z = False
for x in range(len(offsets)) : offsets[x]*=256*86
def init(n):
    with open("microcode"+str(n), "r+") as f:
        for i in range(4095):
            f.seek(i * 86 + 6+25)
            f.write(f"{"0001 0006" if n==1 else "0002 0004" if n==2 else "0000 0000"}")

def generate(n):
    z=False
    with open("microcode"+str(n), "r+") as f:
        for key in dict1:
            row = int(key[:3], 16)
            column = int(key[3],16)
            offset = row * 86+6+25+column*5
            if z :
                f.seek(offset)
                f.write(f"{instructions[n-1][key]}")
            else :
                for x in offsets:
                    f.seek(offset+x)
                    f.write(f"{instructions[n-1][key]}")
            if key == "0FF2": z = True

for i in range (1,4):
    init(i)
    generate(i)
import os

LINE = "Sorry it's late: I spent three days polishing the easy parts so I could avoid the one part I didn't understand, then finally understood it at 2 a.m."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)

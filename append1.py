#append ( Opens the file to add content at the end without deleting existing data. If the file doesn’t exist, it creates a new one.)
with open("write1.txt", "a") as fp:
    fp.write("\nnow you've to go through dt, ds, loops, fun, decor")
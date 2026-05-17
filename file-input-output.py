with open("rr.txt","r")as f:
    m=f.read()                  # r mode use a file in all data can see
    print(m)
with open("ww.txt","w") as f:                # w mode use a file all previuse data dleate and when write its new data add
 f.write("hi my name is Zihad")
with open("aa.txt","a") as f:
    f.write("\ni have a youtube chanel")              # a mode use min append . its mine file no lost previuse data but  last add data new data
    f.write("\nmy Youtube chanel name is Code Logic")
with open("rpl.txt","r+") as f:                     #r+ mode use file 1st data add than previuse data get its also can read (r mode a only can read)
    f.write("aaaaaa")
with open("rpl.txt","a+") as f:
    f.write("\nmy name is zihad")             # a+ mode mine append file last data add and its read
    f.seek(0)
    m=f.read()
    print(m)
with open("wr.txt", "w+")as f:      # w+ its mine file all previuse data dleate than write its new data add (w mode type work ) than its read
    f.write("like and coment")
    f.seek(0)           # seek mine its fast come index
    y=f.read()
    print(y)









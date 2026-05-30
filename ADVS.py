# Phoenix, Advanced File Searching for Pavilly Version 7
# Search the files as fast as you can, Create auto indexes, and much more

import os, time, re

# REEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE .. ok. im sorry

drives = ["D:\\","E:\\","F:\\","G:\\"]
#drives = ["E:\\","G:\\"]
names  = ["MICHAEL_SERVER_1","MICHAEL_SERVER_2","MICHAEL_SERVER_3","MICHAEL_SERVER_4"]


def make_index():
    os.system("del ADVS.index")
    global drives
    global names
    print("Please wait... Creating Index")
    index = []
    for i in range(len(drives)):
        for root,dir,files in os.walk(drives[i]): # dir files are not used xd
            directory = os.fsencode(f"{root}")
            for folder in os.listdir(directory):
                filename = os.fsdecode(folder)
                #print(os.path.join(directory.decode("utf-8"), filename)) # show directory being indexed
                ae = os.fsdecode(directory)
                index.append(f"{os.path.join(ae, filename)}\n")
    os.system("cls")
    print("Index complete!")
    print(f"The Index has {len(index)} entries!")
    print("Writing out data to ADVS.index...")
    with open("ADVS.index","wb") as indexfile:
        print("encoding index...")
        for aeae in range(len(index)):
            index[aeae] = index[aeae].encode("utf-8")
        print("encoded index")
        indexfile.writelines(index)
        indexfile.close()
    print("ae indexing done")
    time.sleep(2)


def searchindex(query="ae"):
    results = []
    print("ready to search. Opening Index...")
    try:
        with open("ADVS.index",'rb') as index:
            for line in index:
                line = line.decode('utf-8')
                oldline = line
                line = line.lower()
                if line.find(query.lower()) != -1:
                    results.append(oldline)
                #if re.search(query,line,re.IGNORECASE) == True:
                #    results.append(line)    #           alternate
        os.system("cls")
        print(f"Done, ADVS Found {len(results)} Results:\n")
        for ae in range(len(results)):
            print(results[ae])
        index.close()

        with open("ADVSresults.txt","w") as res:
            res.writelines(results)
    except:
        print("No Indexes found, Indexing now.")
        make_index()
        print("ae")
        searchindex(query)
while True:
    ae = input("enter search query or do || to refresh indexes> ")
    if ae == "||":
        print("okie refresh index...")
        make_index()
        print("index done!")
        ae = input("enter query to search for files> ")
    print("searching for ",ae)
    searchindex(ae)
    os.system("start notepad ADVSresults.txt")
    ae = input("Results written to ADVSresults.txt\n[PRESS ANY KEY TO CONTINUE!]")
    
    time.sleep(1)
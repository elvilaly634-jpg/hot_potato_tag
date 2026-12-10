
chunk="6\n/leave\n10\n/join KAOU\n/connect\n/say hi\n"
buffer=""
a=0
while "\n"in chunk:
    letter,chunk=chunk.split("\n",1)
    a+=1
    print(letter," ",a  )
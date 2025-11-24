import nacl.bindings

# h = open('good.txt','w',encoding='utf-8')
# h.write('kutuy,16,IK')
# h.close()
#
# n =open('good.txt','r',encoding='utf-8')
# print(n.read())
# n.close()

with open('good.txt','w+',encoding='utf-8') as f:
    f.write('lddiuergiweu;erigieoihgeoi')
    f.seek(0)
    print(f.readline(5))

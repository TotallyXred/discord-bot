f = open('text.txt', 'r', encoding='utf-8')
text = f.read()
print(text)
f.close()

f = open('metinbelgesi.txt', 'w', encoding='utf-8')
text = 'Yeni Yazı'
f.write(text)
f.close()

f = open('metinbelgesi.txt', 'r', encoding='utf-8')
text = f.read()
print(text)
f.close()


a = open('metinbelgesi.txt','a', encoding="utf-8" )
yazi = "ikinci_metin"
a.write(yazi)
a.close()

a = open('metinbelgesi.txt', 'r', encoding="utf-8")
harf = a.read()
print(harf)
a.close()




with open('text.txt', 'r', encoding='utf-8') as f:
    print(f.read())
    


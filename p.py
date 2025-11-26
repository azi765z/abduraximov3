# oop
class book:
    def __init__(self,name,price):
        self.ism=name
        self.narxi=price
    def __str__(self):
        return f"Assalomu aleykom mening ismim {self.ism}, siz tanlagan kitobning narxi {self.narxi} siz tanlagan kitob uchun juda yaxwi narx"
book1=book(" Assalomu aleykom mening ismim Azizbek","siz tanlagan kitobning narxi 80 000 ming so'm siz tanlagan kitob uchun juda zor narx")
print(book1.ism)
print(book1.narxi)


class Oquvchi:
    def __init__(self,name,surename,age,xobbi):
        self.ism=name
        self.familya=surename
        self.yosh=age
        self.xobbi=xobbi
    def __str__(self):
        return f"Mening familyam{self.familya},ismim{self.ism},yoshm {self.yosh}da,mening xobiym{self.xobbi}oynash"
oquvchi1=Oquvchi('Azizbek','Abduraximov',14,"cs1.6")
print(oquvchi1.familya)
print(oquvchi1.ism)
print(oquvchi1.yosh)
print(oquvchi1.xobbi)

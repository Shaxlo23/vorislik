print('no1')
class Komputer:
    def __init__(self, model, price):
        self.model=model
        self.price=price
    def info(self):
        return f"Komputerning modeli {self.model} va narxi {self.price}"
komp=Komputer('Lenovo','1200000')
class Noutbuk(Komputer):
    def __init__(self,model,price):
        super().__init__(model,price)
    def info(self):
        return super().info()
noutbuk1=Noutbuk('Hp',1300000)
print(noutbuk1.info())
class Planshet(Komputer):
    def __init__(self, model, price):
        super().__init__(model, price)
    def info(self):
        return super().info()
planshet1=Planshet('Ipad',300000)
print(planshet1.info())

print('no2')
class Xodim:
    def __init__(self,ism,yosh, fan):
        self.ism=ism
        self.yosh=yosh
        self.fan=fan
    def malumot(self):
        return f"Sizning ismingiz {self.ism}, yoshingiz {self.yosh} va sohangiz {self.fan} "
xodim1=Xodim('Shahlo',12,'IT')
print(xodim1.malumot())
class Menejer(Xodim):
    def __init__(self, ism, yosh, fan):
        super().__init__(ism, yosh, fan)
    def malumot(self):
        return super().malumot()
menejer1=Menejer('Unknown',12,'English')
print(menejer1.malumot())
class Dasturchi(Xodim):
    def __init__(self, ism, yosh, fan):
        super().__init__(ism, yosh, fan)
    def malumot(self):
        return super().malumot()
daturlash=Dasturchi('Sora',12,'Koreys tili')
print(daturlash.malumot())

print('no3')
class Transport:
    def __init__(self, model, nomer):
        self.model=model
        self.nomer=nomer
    def izoh(self):
        return f"Transportning modeli {self.model} va raqami {self.nomer}"
avtomobil=Transport('BMW', 555)
class Avtobus(Transport):
    def __init__(self, model, nomer):
        super().__init__(model, nomer)
    def izoh(self):
        return super().izoh()
avtobus1=Avtobus('Mercedes', 234)
print(avtobus1.izoh())
class Samalyot(Transport):
    def __init__(self, model, nomer):
        super().__init__(model, nomer)
    def izoh(self):
        return super().izoh()
samalyot1=Samalyot('Airliner',00/3)
print(samalyot1.izoh())

print('no4')
class About_myself:
    def __init__(self,name,age,color,car):
        self.name=name
        self.age=age
        self.color=color
        self.car=car
    def myself(self):
        return f"My name is {self.name}, i am {self.age} years old, my favorite colors are {self.color} and my fav car is {self.car}"
me=About_myself('Shahlo',12,'blue, black','BMW')
print(me.myself())
class Student(About_myself):
    def __init__(self, name, age, color, car):
        super().__init__(name, age, color, car)
    def myself(self):
        return super().myself()
student1=Student('Solihabonu',15,'white','Mercedes')
print(student1.myself())
print('no5')
class Car:
    def __init__(self,model,number):
        self.model=model
        self.number=number
    def malumot(self):
        return f"Mashinaning modeli {self.model} va raqami {self.number}"
BMW=Car('BMW M5',555)
print(BMW.malumot)
class Mashina(Car):
    def __init__(self, model, number, year):
        super().__init__(model, number, )
        self.year=year
    def malumot(self):
        return super().malumot()
moshina=Mashina('GM',206,2024)
print(moshina.malumot())
import time
int(input("Введите первое число: "))
start = time.time()
int(input("Введите второе число: "))
end = time.time()
print("Время между вводом первого и второго числа: ", int(round(end - start, 0)))
a = round(end - start, 0)
a = int(a)
print("Примерное время в других величинах(для удобства)")
print(f"{a // 60} минут")
print(f"{a // 3600} часов")
print(f"{a} секунд")
print(f"{a * 100} миллисекунд")
def f(x):
    if x == 0:
        print("Время равно 0!")
    elif x % 2 == 0:
        print("Прошло четное количество секунд!")
    else:
        print("Прошло нечетное количество секунд!")
class Lov:
    def __init__(self, x):
        self.x = x
    def f1(self, x):
        if x > 10:
            raise TypeError
        else:
            return x
    def move(self, x1):
        self.x = self.x + x1
lov1 = Lov(a)
try:
    print(lov1.f1(a))
except TypeError:
    print("Вызвано исключение!!!")
f(a)

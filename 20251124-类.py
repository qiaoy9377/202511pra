#打印小猫爱吃鱼，小猫要喝水

class Cat():
    def __init__(self,fish,water):
        self.food = fish
        self.drinksome = water

    def eat(self):
        print(f'小猫爱吃{self.food}')

    def drink(self):
        print(f'小猫要喝{self.drinksome}')



class People():

    def __init__(self,weight,name):
        self.weight= weight
        self.name = name

    def run(self):
        self.weight -= 0.5
        print(f'{self.name}爱跑步，体重为{self.weight}')

    def eat(self):
        self.weight += 1
        print(f'{self.name}爱吃东西，体重为{self.weight}')


class Home():

    def __init__(self,huxing,area,furniturelist):
        self.huxing = huxing
        self.all_area = area
        self.area = area
        self.furniture = furniturelist

    def bed(self):
        self.area -= 4
        self.furniture.append('床')
        print(f'房子户型为{self.huxing},总面积为{self.all_area},剩余面积为{self.area},家具有{self.furniture}')

    def wardrobe(self):
        self.area -= 2
        self.furniture.append('衣柜')
        print(f'房子户型为{self.huxing},总面积为{self.all_area},剩余面积为{self.area},家具有{self.furniture}')

    def board(self):
        self.area -= 1.5
        self.furniture.append('餐桌')
        print(f'房子户型为{self.huxing},总面积为{self.all_area},剩余面积为{self.area},家具有{self.furniture}')

class Soldier():

    def __init__(self,name,gun,bullet):
        self.name = name
        self.gun = gun
        self.bullet = bullet

    def fire(self):
        if self.bullet > 0:
            print(f'{self.gun}中有{self.bullet}颗子弹，可以开火')
            self.bullet -= 1
            print(f'{self.gun}中还剩{self.bullet}颗子弹')
        else:
            print(f'{self.gun}中有{self.bullet}颗子弹，不可以开火，需要装填子弹')

    def filling(self):
        if self.bullet < 20:
            print(f'{self.gun}中有{self.bullet}颗子弹,可以装填{20-self.bullet}颗子弹')
            self.bullet += 1
            print(f'装填了1颗子弹，{self.gun}中有{self.bullet}颗子弹')
        else:
            print(f'{self.gun}中有{self.bullet}颗子弹，无法装填')


if __name__ == '__main__':
    cat1 = Cat('鱼','水')
    cat1.eat()
    cat1.drink()

    xiaoming = People(75,'小明')
    xiaoming.run()
    xiaomei = People(45,'小美')
    xiaomei.eat()

    h = Home('两居',80,[])
    h.bed()
    h.wardrobe()
    h.board()

    s = Soldier('瑞恩','AK47',0)
    s.fire()
    s.filling()
    s.fire()

    s = Soldier('瑞恩', 'AK47', 20)
    s.filling()
    s.fire()
    s.filling()
class Robot:
    def __init__(self,name):
        self.name=name
    def work(self):
        print(f"{self.name}正在工作")
    def __eq__(self,other):
        return self.name==other.name
class Cleaning_robot(Robot):
    def __init__(self,name,area):
        super().__init__(name)
        self.area=area
    def work(self):
        print(f"{self.name}正在清扫{self.area}平方米")
def start_work(robot):
    robot.work()
r1 = Robot("小机")
r2 = Cleaning_robot("小扫", 50)
r3 = Robot("小机")
start_work(r1)
start_work(r2)
print(r1 == r3)
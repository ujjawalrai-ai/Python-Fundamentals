# #use multiple inheritance in your codes in order to show the example for it
# class Camera:
#     def click(self):
#         print("Photo captured")
# class MusicPlayer:
#     def play_music(self):
#         print("Playing music")
# class SmartPhone(Camera,MusicPlayer):
#     def use_all_features(self):
#         self.click()
#         self.play_music()

# s1 = SmartPhone()
# s1.use_all_features()

'''Hybrid Employee probelm'''
# class Worker:
#     def work(self):
#         print("working hard")
# class Learner:
#     def study(self):
#         print("studying")
# class Intern(Worker,Learner):
#     def daily_routine(self):
#         self.work()
#         self.study()
# i =Intern()
# i.daily_routine()

'''method conflict'''
class A:
    def show(self):
        print("class A")
class B:
    def show(self):
        print("Class B")
class C(A,B):
    pass
obj =C()
obj.show() #print the show function of class A
print(C.__mro__)

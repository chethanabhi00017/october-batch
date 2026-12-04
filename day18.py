# class Car():
#     def __init__(self):
#         self.brand='Lamborghini Aventador'
#         self.cost=8.70 
#         self.color='yellow'
#     def start_engine(self):
#         print(self.brand,'Engine is starting..')
#     def start_gear(self):
#         print(self.brand,'shifting gear')
#     def accelerate(self):
#         print(self.brand,'car is accelerating')
# c1=Car()
# print(c1.brand)
# print(c1.cost)
# print(c1.color)

# c1.start_engine()
# c1.start_gear()
# c1.accelerate()


# class A:
#     def show(self):
#         print("this is for A")
# class B(A):
#     pass
# ref=B()
# ref.show()####single level inheritance

# class BasicPlayer:
#     def __init__(self,username):
#         self.username=username
#     def walk(self):
#         print(f"{self.username} is moving forward.")
# class Warrior(BasicPlayer):
#     def attack(self):
#         print(f"{self.username} swings a heavy sword!")
# class Paladin(Warrior):
#     def heal(self):
#         print(f"{self.username} uses divine light to heal the party!")
# hero=Paladin("suresh_Hero")
# hero.walk()
# hero.attack()
# hero.heal()#######multileval inheritance


# class imagecontent:
#     def apply_filter(self):
#         print("applying 'vintage' filter to the image...")
# class textcontent:
#     def check_grammer(self):
#         print("scanning text for spelling errors...")
# class socialmediapost(imagecontent,textcontent):
#     def upload(self):
#         print("post is now live on the feed!")
# my_post=socialmediapost()
# my_post.check_grammer()
# my_post.apply_filter()
# my_post.upload()######multiple inheritance

# class StarCookie:
#     def __init__(self,color,weight):
#         self.color = color
#         self.weight = weight


# star_cookie1 = StarCookie('red',16)
# print(star_cookie1.color)
# print(star_cookie1.weight)


# st_ck1 = StarCookie()
# st_ck1.weight = 15
# st_ck1.color = 'red'
# print(st_ck1.weight)

# my_cookie = StarCookie('red')
# print(my_cookie.color)

class Youtube:
    def __init__(self,username,subscrbs=0):
        self.username = username
        self.subscribers = subscrbs

user1 = Youtube('Elshad')
print(user1.username)
print(user1.subscribers)

user2 = Youtube('gleb',5)
print(user2.username)
print(user2.subscribers)
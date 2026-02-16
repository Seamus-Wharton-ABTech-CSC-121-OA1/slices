
class guest:
    def __init__(self, name:str, age:float):
        self.name = name
        self.age = age
guest_list_final =[]

g_list=[
    guest("Thelonius Monk", 64),
    guest("Oscar Peterson", 82),
    guest("Miles Davis", 65),
    guest("Carla Bley", 87),
    guest("Herbie Hancock", 85),
]
def sort_guest_list (g_list):
    sortby=""
    while not sortby.lower() in ["age", "alphabetical order"]:
        sortby=input("Would you like to sort the list by AGE or ALPHABETICAL ORDER?\n")
    reverse_order=""
    if sortby.lower()=="age":
        keywords = ["ascending order", "descending order"]
    else:
        keywords = ["alphabetical order", "reverse alphabetical order"]
    while not reverse_order.lower() in keywords:
        if keywords == ["ascending order", "descending order"]:
            text = "Would you like it sorted in ASCENDING ORDER or DESCENDING ORDER?\n"
        else:
            text = "Would you like it sorted in ALPHABETICAL ORDER or REVERSE ALPHABETICAL ORDER?\n"
        reverse_order = input (text)
    rev=(reverse_order.lower()==keywords[1])
    if sortby.lower()=="age":
        g_list_sorted = sorted(g_list, key=lambda x: x.age, reverse=rev)
    else:
        g_list_sorted = sorted(g_list, key=lambda x: x.name, reverse=rev)
    print("\n")
    return g_list_sorted

def format_list(intake:list):
    global guest_list_final
    for x in range(len(intake)):
        print (f"To guest {x+1}, {intake[x].name}, age {intake[x].age}: {intake[x].name.split()[0]}, you have been invited to a dinner party.")
    guest_list_final = intake

format_list(sort_guest_list(g_list))
print("\nA larger table was found to house more guests. Three more guests will be introduced.")
g_list.append(guest("Ella Fitzgerald", 79))
g_list.insert(0, guest("Louis Armstrong", 69))
g_list.insert(0, guest("John Coltrane", 40))
print ("A new guest has been added to the list: Ella Fitzgerald, age 79.")
print ("A new guest has been added to the list: Louis Armstong, age 69.")
print ("A new guest has been added to the list: John Coltrane, age 40.\n")
format_list(sort_guest_list(g_list))
new_list=[]
for item in guest_list_final:
    new_list.append(item.name)
guest_list_final=new_list
print (f"\nThe first three guests on the list are {guest_list_final[0:3]}")
print (f"Three guests in the middle of the list are {guest_list_final[3:6]}")
print (f"The last three guests on the list are {guest_list_final[5:8]}")




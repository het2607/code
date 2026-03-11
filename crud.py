users=[]

def create_user():
    name=input("Enter your name :")
    age=int(input("Enter your age :"))
    id=int(input("Enter your id number :"))

    user={
        "name":name,
        "age":age,
        "id":id
    }

    users.append(user)
    print("user added successfully")

def read_users():
    for user in users:
        print(users)

def update_users():
    id=int(input("Enter id to be updated :"))
    for user in users:
        if user["id"]==id:
            user["name"]=input("Enter the new name:")
            user["age"]=input("Enter the Age :")
            return
    print("User Not found")

def delete_user():
    id=int(input("enter the id :"))
    for user in users:
        if user["id"]==id:
            users.remove(user)
            print("User Deleted Successfully")
            return
    print("USer not found")


while True:
    print("1. Create User")
    print("2. View Users")
    print("3. Update User")
    print("4. Delete User")
    print("5. Exit")

    choice = int(input("Enter your choice:"))

    if choice == 1:
        create_user()
    elif choice == 2:
        read_users()
    elif choice == 3:
        update_users()
    elif choice == 4:
        delete_user()
    elif choice == 5:
        break
    else:
        print("Please enter the correct choice")



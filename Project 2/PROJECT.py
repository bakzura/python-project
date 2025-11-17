def check_user(name):
    age = int(input("How old are you:"))
    name = input("Enter your name:")
    for i in range(3):
        print(name)
    if age >=18:
        print(f"Hello", name ,"you are allowed to vote")
    else:
        print(f"Hello", name ,"you are not allowed to vote")
        
check_user("")        
    
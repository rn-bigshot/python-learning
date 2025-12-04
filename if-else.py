username = input("enter your username : ")
password = input("enter your password :")

if username == 'admin' and password == 'pass':
    print("LOGIN SUCCESSFULLY")
else:
    if username != 'admin':
        print("wrong username ")
    else:
        print("wrong password")
# add further statements here
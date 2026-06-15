import os
from time import sleep

# Global lists holding client and administrator account data.
# Each list item is [username, password, balance].
users = []
admins = []


# Client class managing basic account operations.
class client:
    def __init__(self, data: list):
        self.data = data

    def information(self):
        # Display the account name, password, and balance.
        print(
            f"le nom de client est : {self.data[0]}\nle mot de pass est : {self.data[1]}\nle montant générale : {self.data[2]}")

    def suprime(self):
        # Delete the current account from the users list and rewrite the files.
        del (users[users.index(self.data)])
        reinit()
        init()

    def add(self, add):
        # Add an amount to the current account balance.
        print("vous ajouté ", add, " dh ")
        users[users.index(self.data)][2] = float(users[users.index(self.data)][2]) + add
        print("le montant total est : ", users[users.index(self.data)][2], " dh ")
        reinit()
        init()

    def take(self, take):
        # Withdraw an amount from the account with balance checking.
        if float(users[users.index(self.data)][2]) - take < 0:
            print("votre compte est moins de votre demandes")
            cont = "è_çè_"
            while cont != "1" and cont != "2":
                cont = input("Enrer 1 pour passer\nEnrer 2 pour ajouter le reste de votre compte\n")
            if cont == "2":
                print("vous ajouté ", float(users[users.index(self.data)][2]), " dh ")
                users[users.index(self.data)][2] = 0
        else:
            print("vous ajouté ", take, " dh ")
            users[users.index(self.data)][2] = float(users[users.index(self.data)][2]) - take

            print("le montant total est : ", users[users.index(self.data)][2], " dh ")
        reinit()
        init()


# Admin class extends client with additional privileges.
class admin(client):

    def search(self, name):
        # Recherche un compte utilisateur ou administrateur par nom et affiche ses informations.
        exist = False
        for searched in users:
            if name in searched:
                searched = client(searched)
                searched.information()
                exist = True
        for searched in admins:
            if name in searched:
                searched = client(searched)
                searched.information()
                exist = True

        if not exist:
            print(name, "does not existed !!")

    def suprime(self):
        del (admins[admins.index(self.data)])
        reinit()
        init()

    def add(self, add):
        print("vous ajouté ", add, " dh ")
        users[admins.index(self.data)][2] = float(admins[admins.index(self.data)][2]) + add
        print("le montant total est : ", admins[admins.index(self.data)][2], " dh ")
        reinit()
        init()

    def take(self, take):
        if float(admins[admins.index(self.data)][2]) - take < 0:
            print("votre compte est moins de votre demandes")
            cont = "è_çè_"
            while cont != "1" and cont != "2":
                cont = input("Enrer 1 pour passer\nEnrer 2 pour ajouter le reste de votre compte\n")
            if cont == "2":
                print("vous ajouté ", float(admins[admins.index(self.data)][2]), " dh ")
                admins[admins.index(self.data)][2] = 0
        else:
            print("vous ajouté ", take, " dh ")
            admins[admins.index(self.data)][2] = float(admins[admins.index(self.data)][2]) - take
            print("le montant total est : ", admins[admins.index(self.data)][2], " dh ")
        reinit()
        init()

    def deleteothers(self, name):
        # Allow an administrator to delete another account by name.
        exist = False
        for deleted in users:
            if name in deleted:
                del (users[users.index(deleted)])
                print("deleted")
                exist = True
                reinit()
                init()
        for deleted in admins:
            if name in deleted:
                '''
                redefinition of the information method for admins
                   
                '''
                del (admins[admins.index(deleted)])
                print("deleted")
                exist = True
                reinit()
                init()
        if name == self.data[0]:
            global existed
            existed = False

        if exist == False:
            print(name, "does not existed !!")
        else:
            reinit()
            init()
        reinit()
        init()


# Load account data from users.txt and admins.txt into memory.
def init():
    users.clear()
    admins.clear()
    with open("users.txt", "r") as fileU:
        swap = fileU.readlines()
        for ele in range(0, len(swap)):
            users.append(swap[ele].split())
    with open("admins.txt", "r") as fileU:
        wap = fileU.readlines()
        for ele in range(0, len(wap)):
            admins.append(wap[ele].split())



def reinit():
    # Rewrite the current account data to the storage files.
    with open("users.txt", "w") as fileU:
        for ele in users:
            fileU.write(str(ele[0]) + "  " + str(ele[1]) + " " + str(ele[2]) + " \n")
    with open("admins.txt", "w") as fileA:
        for ele in admins:
            fileA.write(str(ele[0]) + " " + str(ele[1]) + " " + str(ele[2]) + " \n")


def addclient(name, passw, acount=0):
    users.append([])
    users[len(users) - 1].append(name)
    users[len(users) - 1].append(passw)
    users[len(users) - 1].append(acount)
    reinit()
    init()


def addadmin(name, passw, acount=0):
    # Create a new administrator account and save immediately.
    admins.append([])
    admins[len(admins) - 1].append(name)
    admins[len(admins) - 1].append(passw)
    admins[len(admins) - 1].append(0)
    reinit()
    init()


# ----------------------------------------
# main program
# Main program loop that handles login, registration, and the menu.

init()

while True:
    log = "fff"
    while log != "1" and log != "2":
        print("hello in our servise !! type :\nto sign in entre '1'\nto creat account '2'")
        log = input()
    exist = True
    notexist = "0"
    while exist and notexist == "0":
        if log == "1":
            name = input("entre user name : ")
            passwo = input("entre password : ")
            for i in admins:
                if name in i and passwo in i:
                    userstate = admin(i)
                    exist = False
                    break
            for i in users:
                if name in i and passwo in i and exist:
                    userstate = client(i)
                    exist = False
                    break
            if exist:
                notexist = "455"
                while notexist != "1" and notexist != "0":
                    print("the accountent is not existed type  '0'for repeat or print '1' for out : ", end="")

                    notexist = input()
            os.system('cls')

        else:
            newname = ""
            newpass = "aaa"
            while (len(newpass) < 4 or len(newname) < 2) and notexist == "0":
                newname = input("Entre your name ('2'): ")
                newpass = input("entre pass word('4') : ")
                if len(newname) < 2 or len(newpass) < 4:
                    notexist = "455"
                    while notexist != "1" and notexist != "0":
                        print("the name or the pass word  is rong type '1' for out or '0' to repeat : ", end="")
                        notexist = input()
            if notexist == "0":
                addclient(newname, newpass, 0)
                notexist = "1"
                print("created\nrestart")
            sleep(2)
            os.system('cls')

    # to be repeated again
    if notexist == "1":
        print("restart the program")
        continue
    sleep(1)
    os.system('cls')

    print(f"list des clients{users}")
    print(f"list des admins {admins}")
    existed = True
    if isinstance(userstate, client) or isinstance(userstate, admin):
        while True and existed:
            code = "aaa"
            while code != "1" and code != "2" and code != "3" and code != "4" and code != "5" and code != "6" and code != "7" and code != "*" and code != "8":
                print("['1'] for add money  \n['2'] for take money \n['3'] for to see account information ")
                print("['4'] for delete account")
                if isinstance(userstate, admin):
                    print("['5'] for search an account \n['6'] for delete an other account")
                    print("['7'] for creat a client \n['8'] for creat a new admin")
                print("['*'] for out")
                code = input("entre  the code : ")

            if code == "1":
                money = float(input("entre money you will add : "))
                userstate.add(money)
            elif code == "2":
                money = float(input("entre money you will take : "))
                userstate.take(money)
            elif code == "3":
                userstate.information()
            elif code == "4":
                userstate.information()
                print("deleted")
                userstate.suprime()
                sleep(2)
                # Clearing the Screen
                os.system('cls')

                break
            elif code == "6":
                exist = False
                acccount = input("entre name of the account you want to delete or type 'none' t cancel : ")
                userstate.deleteothers(acccount)
            elif code == "5":
                account = input("name of use you want ti search about : ")
                userstate.search(account)
            elif code == "7":
                lyrice = "0"
                newclientZ = "f"
                newpassZ = "d"
                while (len(newclientZ) < 2 or len(newpassZ) < 4) and lyrice == "0":
                    newclientZ = input("Entre your name ('2'): ")
                    newpassZ = input("entre pass word('4') : ")
                    if len(newclientZ) < 2 or len(newpassZ) < 4:
                        lyrice = "dff"
                        while lyrice != "1" and lyrice != "0":
                            print("the name or the pass word  is rong type '1' for continue or '0' to repeat : ",
                                  end="")
                            lyrice = input()
                    if lyrice == "0":
                        addclient(newclientZ, newpassZ, 0)
            elif code == "8":
                lyriceW = "0"
                newclientW = "f"
                newpassW = "d"
                while (len(newclientW) < 2 or len(newpassW) < 4) and lyriceW == "0":
                    newclientW = input("Entre your name ('2'): ")
                    newpassW = input("entre pass word('4') : ")
                    if len(newclientW) < 2 or len(newpassW) < 4:
                        lyriceW = "dff"
                        while lyriceW != "1" and lyriceW != "0":
                            print("the name or the pass word  is rong type '1' for continue or '0' to repeat : ",
                                  end="")
                            lyriceW = input()
                if lyriceW == "0":
                    addadmin(newclientW, newpassW, 0)
            elif code == "*":
                sleep(4)
                # Clearing the Screen
                os.system('cls')
                break
            print(f"list des clients{users}")
            print(f"list des admins {admins}")
            sleep(4)
            # Clearing the Screen
            os.system('cls')

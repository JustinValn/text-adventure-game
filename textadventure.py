import time
import random
#Justin Valencia Ivarra
#CS 115

#Starting variables:
already_visited = [] #Similar to backpack, it stores the rooms already visited, so that the player doesn't repeat parts of the game... and also stores, if a player has interacted with an object before, and not give infinite amounts of the item.
room = "" #"(ROOM)" is variable that sets where the player is
mission = "" #Variable to show the mission that player has..., only avaliable after the outside function
health = 100 #Starts off with player health 100
backpack = [] #starts off with nothing in backpack
money = 0 #no money at the beginning
charname = "" #no name assigned yet #fo#r charatcer
art = open("oneetern.txt", "r") #Ascii Art for in the living room, spongebob 

def start(room, mission, already_visited, health, backpack, money, charname):
    if "Bedroom" not in already_visited:
        room = "Bedroom"
        already_visited = []
        health = 100
        backpack = []
        money = 0
        charname = ""
        ascii_art = r"""        

██     ██ ███████ ██       ██████  ██████  ███    ███ ███████ 
██     ██ ██      ██      ██      ██    ██ ████  ████ ██      
██  █  ██ █████   ██      ██      ██    ██ ██ ████ ██ █████   
██ ███ ██ ██      ██      ██      ██    ██ ██  ██  ██ ██      
 ███ ███  ███████ ███████  ██████  ██████  ██      ██ ███████ 
                                                              
                                                              

"""
        print(ascii_art)
        time.sleep(1)
        while True:
            charname = input("Character name: \n") #User inputs a character name
            if charname == "": #If name is empty, then will be invalid
                print("\n\033[31mInvalid name: Choose a real name\033[0m\n")
            else:
                break
        print(
            f"\n{charname}, you are currently hibernating in your bed, with no worry in the world."
            f"\nIt's been a tough week and you're just out of it...\n")
        time.sleep(2)
        while True: #Keeps looping until an option is chosen
      #  health = 100
            choice = input(f"Choices: 'Yell' to wake up {charname}, or 'Continue' sleeping\n")

            if choice == "Yell":
                print(f"\n{charname} wakes up, but due to the previous night of staying up extremeley late, you lose 20 health\n")
                health -= 20 #Player loses health for staying up late lol
                time.sleep(1)
                print(f"\033[32m{health} health remains\n\033[0m") #Prints the remaining health
            #kitchen(health,backpack,money,charname) 
                break
 
            elif choice == "Continue": #Automatic failure
                print("\nDue you your laziness, you will remain sleeping forever")
                gameover() #Gameover functon
            elif choice == "Phone": #Calls Phone function later usefull in the game
                phone(money, backpack, charname)
            elif choice == "Inventory": #Inventory call, shuold be none
                inventory(backpack)
            elif choice == "Wallet": #Wallet, displays the money
                wallet(money)
            elif choice == "Health": #Health function, displays the player health
                health_function(health)
            #elif choice == "Go back": #Used for testing
             #   inside_room(room, mission, already_visited, health, backpack, money, charname)
            #elif choice == "Go forward": #Not part of the game at first
             #   future_room(room, mission, already_visited, health, backpack, money, charname)
            else:
                print("\n\033[31mInvalid option.\033[0m\n") #invalid choice is option that is not up there is choosen
        return kitchen(room, mission, already_visited, health, backpack, money, charname)
        #Saves variablesl like the name, money, missions, health, backpack, money, and room name
        #Sends player to the next room, so far is a linear game..

    else: #Makes sure that after this room was visited in the past, it goes to here now, and not repeats everything from above
        time.sleep(2)
        print(f"\nWelcome back to the bedroom {charname}\n")
        #found_doll = False #local variables that didn't work as they didn't store after being sent out this function
        #found_key = False
        
        time.sleep(1)
        if "FindingKey" not in already_visited: #Makes sure that if the key is already found, this text is not displayed
            print("\nTime to find where that pesky key is located at..\n")
        while True:
            choice = input("\nChoices: 'Open' bedside drawer, 'Unplug' phone, or 'Go' into bathroom, or 'Look' at the safe.\n")
            if choice == "Open": #User opens the bedside drawer and finds a doll
                if "DollFound" not in already_visited:
                    time.sleep(1)
                    print(f"\n{charname} opened the bedside drawer and discovered a very weird doll..")
                    time.sleep(1)
                    while True:
                        choice = input("\nWant it? (Yes/No)\n")
                        if choice == "Yes":
                            print("\nCongratulations, you have a weird doll now :?\n")
                            print("\n\033[33mSaved weird doll in inventory\033[0m\n")
                            backpack.append("Weird Doll") #Adds doll to inventory
                            inventory(backpack)
                            already_visited.append("DollFound")
                            break
                        elif choice == "No":
                            print("\nAlright then.\n")
                            break
                        else:
                            print("\n\033[31mInvalid option.\033[0m\n")
                else:
                    print("\nAlready found that ;)")

            elif choice == "Unplug":
                if "Phone" not in backpack:
                    time.sleep(1)
                    print(f"\n{charname} unplugged the phone and now has access to their phone\n")
                    backpack.append("Phone")
                    inventory(backpack)
                    time.sleep(1)
                    print("\n\033[1mHint: Doing 'Phone' will now bring up the phone\n Beware of it's consequences!\033[0m\n") 
                else:
                    print("\nAlready have that ;)\n")

            elif choice == "Go":
                print(f"\n{charname} walks into the bathroom, and stumbles upon some loot?")
                time.sleep(1)
                print("\nSeems like you need to access some Spongebob knowledge for this?\n")
                if "FoundKey" not in already_visited: #Checks if this has been visited by the player again because the local variables don't save 
                    if "TV Knowledge" in backpack:  #Makes sure you watch the TV in the living room to advance              
                        print("\n\033[33mUtilizing 'TV Knowledge'\033[0m\n")
                        while True:
                            choice = input("\nUnplug the main drain? (Yes/No)\n")
                            if choice == "Yes":
                                print("\nPulling out the main drain...\n")
                                time.sleep(3)
                                print("\nThe key was stuck in a string under the main drain haha\n")
                                backpack.append("Key")
                                print("\n\033[33mSaved Key in inventory\033[0m\n")
                                already_visited.append("FoundKey")
                                backpack.remove("TV Knowledge") #Removes TV KNOWLEDGE from backpack, no longer needed
                                break

                            elif choice == "No":
                                print("\nAlright then.\n")
                                break
 
                    else:
                        print("\n\033[31mInvalid: Haven't Watched Spongebob :(\033[0m\n")
                else:
                    print("\nAlready found the key ;)\n")

            elif choice == "Phone":
                phone(money, backpack, charname)
            elif choice == "Look":
                if "FoundSafe" not in already_visited: #If FoundSafe is added to alreadyvisited then, it will product errors as its found already
                    print("\nLooks like you need a code for this safe..\n")
                    time.sleep(2)            
                    while True:
                        #Code for safe is SpongeDab2004
                        choice = input("\nSafe Code:, or 'Exit'\n")
                        if choice == "SpongeDab2004":
                            print("\n\033[32mSuccessfully opened safe..\033[0m\n")
                            print("Searching safe...")
                            time.sleep(2)
                            backpack.append("Car Keys")
                            already_visited.append("FoundSafe")
                            print("Looks like you've left you car keys in here :)")
                            print("\n\033[33mSaved Car Keys in inventory\033[0m\n")
                            time.sleep(1)
                            print("\033[1mHint: 'Go forward' back to Living Room!\033[0m")
                            time.sleep(2)
                            break
                        elif choice == "Exit":
                            break
                        else:
                            print("\n\033[31mInvalid Safe Code :(\033[0m\n")                        
                else:
                    print("Already found ;)")

            elif choice == "Inventory":
                inventory(backpack)
            elif choice == "Wallet":
                wallet(money)
            elif choice == "Health":
                health_function(health)

            elif choice == "Go forward":
                future_room(room, mission, already_visited, health, backpack, money, charname)
            elif choice == "Go back":
                inside_room(room, mission, already_visited, health, backpack, money, charname)
            else:
                print("\n\033[31mInvalid option.\033[0m\n")
#Returns the values for future use in the game


#Kitchen room
def kitchen(room, mission, already_visited, health, backpack, money, charname):
    if "Kitchen" not in already_visited:    
        cereal_crafted = False
        already_visited.append("Bedroom")
        room = "Kitchen"
        print(f"{charname} is getting up from bed, and is quickly getting dressed. It's a big day, so its important to stay fresh.\n")
        print(f"{charname} grabs their backpack and is ready for the day..\nKeep in mind, 'Inventory' access the inventory ;), and now has access to wallet with 'wallet'")
        time.sleep(1)
        print(f"\n{charname} opens the bedroom door and travels through the hallway leading to the kitchen.")
        time.sleep(1)
        print("\nNow that you're in the kitchen, its time to prepare some food...")
        print("\nSeems like the only food you can make is cereal :k")
        time.sleep(1)

#While keep looping
        while True:
            choice = input("Choice: 'Open' the Cabient, 'Explore' the kitchen, 'Search' the fridge, or 'Prepare' the cereal\n")
            if choice == "Open":
                if "bowl" not in backpack:
                    print("You've opened the cabinet and have found a bowl")
                    backpack.append("bowl")
                    print("\033[33mSaved bowl in inventory\033[0m")  
                    inventory(backpack)
                else:
                    print("Nothing else")

            elif choice == "Go back":
                inside_room(room, mission, already_visited, health, backpack, money, charname)
            elif choice == "Health":
                health_function(health)
            elif choice == "Explore":
                if "spoon" not in backpack:
                    print("You've explored the kitchen, and were only able to find a boring old spoon :l")
                    backpack.append("spoon")
                    print("\033[33mSaved spoon in inventory\033[0m")
                    inventory(backpack)
                else:
                    print("Nothing else")

            elif choice == "Search":
                if "milk" not in backpack:
                    print("You've opened the fridge, and only have milk avaliable")
                    backpack.append("milk")
                    print("\033[33mSaved milk in inventory\033[0m")  
                    inventory(backpack)
                else:
                    print("Nothing else")
            elif choice == "Wallet":
                wallet(money)
            elif choice == "Phone":
                phone(money, backpack, charname)

            elif choice == "Prepare":
                if "bowl" in backpack and "spoon" in backpack and "milk" in backpack:
                    print("\nYou have now assembled cereal")
                    backpack.remove("bowl")
                    backpack.remove("spoon")
                    backpack.remove("milk")
                    while True:
                        choice = input("Want to save your cereal? (Yes/No)\n")
                        if choice == "Yes":
                            backpack.append("cereal")
                            print("\n\033[33mSaved cereal in inventory\033[0m\n") #yello text
                            cereal_crafted = True
                            break
                        elif choice == "No":
                            print("\nConsumed cereal, + 5 health")
                            health += 5
                            print(f"\n\033[92m{health-5} health regenerated 5 health = {health}\033[0m\n")
                            cereal_crafted = True
                            break
                        elif choice == "Wallet":
                            print(f"\033[92mWallet: ${money}\033[0m")
                        elif choice == "Inventory":
                            print(f"\n\033IInventory: \033[36m{backpack}\033[0m")
                        else:
                            print("\n\033[31mInvalid option.\033[0m\n")
                else:
                    print("\n\033[31mInvalid items: Don't have all items.\033[0m\n")
            elif choice == "Inventory":
                inventory(backpack)
        
            else:
                print("\n\033[31mInvalid option.\033[0m\n")
            if cereal_crafted:
                break
        time.sleep(1)
        print(f"\nNow that {charname} has spent time in the kitchen, it's time to explore the other parts of the house...\n")
        return living_room(art, mission, room, already_visited, health, backpack, money, charname)
    
    #This else prevents from going back and redoing the steps in the above function...
    else:
        print("\nNothing left in the kitchen currently.. :(\n")
        #already_visited.append("Living Room")
        if mission != "GetWeapon": #If the mission GetWeapon isnt activated then it will do this:
            while True:
                choice = input("\nChoices: 'Go back' or 'Go forward'\n")
                if choice == "Go back":
                    inside_room(room, mission, already_visited, health, backpack, money, charname)
                elif choice == "Go forward":
                    future_room(room, mission, already_visited, health, backpack, money, charname)
                elif choice == "Inventory":
                    inventory(backpack)
                elif choice == "Wallet":
                    wallet(money)
                elif choice == "Health":
                    health_function(health)
                elif choice == "Phone":
                    phone(money, backpack, charname)
                else:
                    print("\n\033[31mInvalid option.\033[0m\n")
        else:
            print("\nCouple things left to din the Kitchen")
            while True: #Loops until
                choice = input("\nChoices: 'Search' the Cabinets, 'Go' into the fridge, or 'Open' the oven.\n")
                if choice == "Search":
                    print("\nFound a new clue under the cabient where there might be a weapon inside that creepy doll..")
                    if "Small Dagger" not in already_visited:
                        if "Weird Doll" in backpack:
                            print("\nGreat, you have the weird doll!\n")
                            time.sleep(1)
                            backpack.remove("Weird Doll")
                            backpack.append("Small Dagger")
                            already_visited.append("Small Dagger")
                            print("\n\033[33mSaved Small Dagger in Inventory\033[0m\n")
                        else:
                            print("\n\033[31mInvalid item: Don't Have\033[0m\n")  
                    else:
                        print("\nAlready have that ;)\n")
                elif choice == "Go":
                    print("\nNothing left\n")
                elif choice == "Open":
                    print("Nothing left\n")
                elif choice == "Go back":
                    inside_room(room, mission, already_visited, health, backpack, money, charname)
                elif choice == "Go forward":
                    future_room(room, mission, already_visited, health, backpack, money, charname)
                elif choice == "Inventory":
                    inventory(backpack)
                elif choice == "Wallet":
                    wallet(money)
                elif choice == "Health":
                    health_function(health)
                elif choice == "Phone":
                    phone(money, backpack, charname)
                else:
                    print("\n\033[31mInvalid option.\033[0m\n")



#Living room "ROOM"
def living_room(art, room, mission, already_visited, health, backpack, money, charname):
    room = "Living Room"
    already_visited.append("Kitchen")
    if "Living Room" not in already_visited:
        print(f"{charname} walks out of the kitchen and into the living room.")
        time.sleep(1)
        if "WatchTV" not in already_visited:
            print(f"{charname} finds the Television turned on, playing some old school cartooon about a sponge who lives under the ocean")
            while True:
                choice = input("\nWant to sit down and watch TV? (Yes/No)\n")
                if choice == "Yes":
                    print(art.read())
                    time.sleep(2)
                    backpack.append("TV Knowledge")
                    already_visited.append("WatchTV")
                    break
                elif choice == "No":
                    print("Saved yourself the hours of watching TV")
                    break
                elif choice == "Inventory":
                    inventory(backpack)
                elif choice == "Go back":
                    inside_room(room, mission, already_visited, health, backpack, money, charname)
                elif choice == "Wallet":
                    wallet(money)
                elif choice == "Health":
                    health_function(health)
                else:
                    print("\n\033[31mInvalid option.\033[0m\n")

        print("There's lots of treasure hidden in this living room...\n")
        already_found_money = False #variable for fidning money in couch
        already_found_watch = False #variable for finding watch
        take_watch = False #Variable for taking gold watch
        found_key = False #Variabel for taking keyy
        while True:
            choice = input("\nChoices: 'Dig' in the couch, 'Search' the bookshelve, 'Look' at the painting, or 'Go' through front entrance.\n")
            if choice == "Inventory":
                inventory(backpack)
            elif choice == "Wallet":
                wallet(money)
            elif choice == "Dig":
                if "FoundCouchMoney" not in already_visited:
                    print("Searched through the couch cushions, and found a crumpled up $20 bill.. :D")
                    money += 20
                    already_visited.append("FoundCouchMoney")
                    print(f"\033[92mWallet: ${money}\033[0m")
                else:
                    print("\nAlready found that ;)")
            elif choice == "Look":
                if "KeyUsed" not in backpack:
                    print("\nThe painting looks quite old, possibly from the late 19th century\n")
                    while True:
                        choice = input("Want to inspect it? (Yes/No)\n")
                        if choice == "Yes":
                            print("\nLooks like it needs a key on the back? Maybe go back to your bedroom and find one?\n")
                            time.sleep(3)
                            print("\033[1mHint: You now have access to 'go back' and 'go forward' to return to previous rooms... ;)\033[0m")
                            time.sleep(5)
                            if "Key" in backpack:
                                print("\nWow. Looks like you've already got the key..\n")
                                time.sleep(2)
                                backpack.remove("Key")
                                already_visited.append("KeyUsed")
                                print("\nThe painting seems to have a passcode of around 4 characters: 2467, wonder what its for :?\n")
                                found_key = True
                                break
                            else:
                                break
                        if choice == "No":
                            print("\nVery well then...\n")
                            break
                else:
                    print("\nAlready found that ;)")

            elif choice == "Search":
                print("\nThe bookshelf has 4 levels...\n")
                while True:
                    choice = input("\nChoices: '1', '2', '3', '4', or 'Exit'\n")
                    if choice == "1":
                        print("\nJust dust")
                    elif choice == "2":
                        print("\nFound dust")
                    elif choice == "Exit":
                        break
                    elif choice == "3":
                        print("\nJust dust")
                    elif choice == "4":
                        if "FoundGoldWatch" not in already_visited:
                            print("\nFound a gold watch")
                            while True:
                                choice = input("\nTake it? (Yes/No)\n")
                                if choice == "Yes":
                                    backpack.append("gold watch")
                                    already_visited.append("FoundGoldWatch")
                                    print("\n\033[33mSaved gold watch in inventory\033[0m\n")                
                                    #take_watch = True
                                    break
                                elif choice == "No":
                                    print("\nAlright then.\n")
                                    break
                                else:
                                    print("\n\033[31mInvalid option.\033[0m\n")
                        else:
                            print("\nJust dust")
                    else:
                        print("\n\033[31mInvalid option.\033[0m\n")
            elif choice == "Go back":
                inside_room(room, mission, already_visited, health, backpack, money, charname)
            elif choice == "Go forward":
                print("\n\033[31mUnable to go forward :(\033[0m\n")            
            elif choice == "Phone":
                phone(money, backpack, charname)
            elif choice == "Health":
                health_function(health)

            elif choice == "Go":
                if "FoundSafe" not in already_visited:
                    print("\n\033[31mUnable to go forward :(\033[0m\n")
                else:
                    return outside(room, mission, already_visited, health, backpack, money, charname)

            else:
                print("\n\033[31mInvalid option.\033[0m\n")  


    else:
        if mission == "":
            while True:
                print("\nNothing to do yet in the Living Room :(\n")
                choice = input("\nChoices: 'Go back' or 'Go forward'\n")
                if choice == "Go back":
                    inside_room(room, mission, already_visited, health, backpack, money, charname)
                elif choice == "Go forward":
                    future_room(room, mission, already_visited, health, backpack, money, charname)
                elif choice == "Inventory":
                    inventory(backpack)
                elif choice == "Wallet":
                    wallet(money)
                elif choice == "Health":
                    health_function(health)
                elif choice == "Phone":
                    phone(money, backpack, charname)
                else:
                    print("\n\033[31mInvalid option.\033[0m\n")

        elif mission == "GetWeapon":
            while True:
                print("\nNothing to do in the Living Room\n")
                choice = input("\nChoices: 'Go back' or 'Go forward'\n")
                if choice == "Go back":  
                    inside_room(room, mission, already_visited, health, backpack, money, charname)
                elif choice == "Go forward":              
                    future_room(room, mission, already_visited, health, backpack, money, charname)
                elif choice == "Inventory":
                    inventory(backpack)
                elif choice == "Wallet":
                    wallet(money)
                elif choice == "Health":
                    health_function(health)
                elif choice == "Phone":
                    phone(money, backpack, charname)
                else:
                    print("\n\033[31mInvalid option.\033[0m\n")

#The Outside Room
def outside(room, mission, already_visited, health, backpack, money, charname):
    room = "Outside"
    already_visited.append("Living Room")
    time.sleep(1)
    if "outdoor_intro" not in already_visited:
        print(f"\n{charname} walks out of the house and into the great outdoors...\n")
        already_visited.append("outdoor_intro")
        mission = ""

    time.sleep(2)
    while True:
        choice = input("\nChoices: 'Talk' to stranger, 'Enter' your car, or 'Walk' into the street\n")
        if choice == "Talk":
            if "FirstEncounter" not in already_visited:
                print("\033[3m\n<Stranger> What do you want? >:(\n\033[0m")
                already_visited.append("FirstEncounter")

            elif "SecondEncounter" not in already_visited:    
                if "TakenCar" in already_visited:
                    print("\033[3m\n<Stranger> Hey buddy! I saw everything across the street.\n\033[0m") 
                    time.sleep(1)
                    print("\033[3m\n<Stranger> Say what do you think, I can get your car keys back...\n\033[0m")
                    time.sleep(1)
                    print("\033[3m\n<Stranger> For a price >:)\n\033[0m")
                    time.sleep(1)
                    print(f"\033[3m\n<{charname}> What do you want?\n\033[0m")
                    if "NotHelped" not in already_visited:
                        if "gold watch" in backpack:
                            print("\033[3m\n<Stranger> That gold watch you have looks nice :)\n\033[0m") 
                            time.sleep(1)
                            print("\033[3m\n<Stranger> How about you give me that and i'll help\n\033[0m")
                            while True:
                                choice = input("\nGive Stranger your watch? (Yes/No)\n")
                                if choice == "Yes":
                                    print("\n\033[31mGiven gold watch.\033[0m\n")
                                    backpack.remove("gold watch")
                                    already_visited.append("NotHelped")
                                    already_visited.append("SecondEncounter")
                                    mission = "GetWeapon"
                                    break
                                elif choice == "No":
                                    print("\033[3m\n<Stranger> You Need Me...\n\033[0m")
                                elif choice == "Inventory":
                                    inventory(backpack)
                                elif choice == "Wallet":
                                    wallet(money)
                                else:
                                    print("\n\033[31mInvalid option.\033[0m\n")
                        elif money > 20:
                            print("\033[3m\n<Stranger> looks like you got money.\n\033[0m")  
                            time.sleep(1)
                            print("\033[3m\n<Stranger> Give me $15\n\033[0m") 
                            while True:
                                choice = input("\nGive Stranger $15? (Yes/No)\n")
                                if choice == "Yes":
                                    print("\n\033[31mGiven $15\033[0m\n")
                                    money -= 15
                                    already_visited.append("NotHelped") 
                                    already_visited.append("SecondEncounter")
                                    mission = "GetWeapon"
                                    break
                                elif choice == "No":
                                    print("\033[3m\n<Stranger> You Need Me...\n\033[0m")
                                else:
                                    print("\n\033[31mInvalid option.\033[0m\n")

                        else:
                            print("\033[3m\n<Stranger> Looks like you have nothing I want..\n\033[0m")
                            time.sleep(1)
                            print("\033[3m\n<Stranger> Get out of here!\n\033[0m") 
                            time.sleep(1)
                            print("\nThe Stranger did not help you, and are now stranded without a car\n")
                            time.sleep(3)
                            gameover()
            elif  mission == "GetWeapon": #sends player to go get weapons in the kitchen.
                if "Murder" not in already_visited:
                    if "Small Dagger" not in backpack:
                        print("\033[3m\n<Stranger> Great doing business my friend, now time to help you!\n\033[0m")       
                        time.sleep(1)
                        print("\033[3m\n<Stranger> Go into the kitchen and find yourself a weapon!\n\033[0m")
                        time.sleep(1)
                    else:
                        print("\033[3m\n<Stranger> Great you have a weapon now!\n\033[0m")
                        time.sleep(1)
                        print("\033[3m\n<Stranger> Now hand it over and ill finish the job...\n\033[0m")
                        time.sleep(1)
                        backpack.remove("Small Dagger")
                        print("\n\033[31mRemoved Small Dagger from inventory\033[0m\n")
                        ascii_art = r"""

▗▄▄▄▖▗▖ ▗▖▗▄▄▖ ▗▄▄▄▖▗▄▄▄▖    ▗▖ ▗▖ ▗▄▖ ▗▖ ▗▖▗▄▄▖  ▗▄▄▖
  █  ▐▌ ▐▌▐▌ ▐▌▐▌   ▐▌       ▐▌ ▐▌▐▌ ▐▌▐▌ ▐▌▐▌ ▐▌▐▌   
  █  ▐▛▀▜▌▐▛▀▚▖▐▛▀▀▘▐▛▀▀▘    ▐▛▀▜▌▐▌ ▐▌▐▌ ▐▌▐▛▀▚▖ ▝▀▚▖
  █  ▐▌ ▐▌▐▌ ▐▌▐▙▄▄▖▐▙▄▄▖    ▐▌ ▐▌▝▚▄▞▘▝▚▄▞▘▐▌ ▐▌▗▄▄▞▘
▗▖    ▗▄▖▗▄▄▄▖▗▄▄▄▖▗▄▄▖▄ ▄ ▄                          
▐▌   ▐▌ ▐▌ █  ▐▌   ▐▌ ▐▌                              
▐▌   ▐▛▀▜▌ █  ▐▛▀▀▘▐▛▀▚▖                              
▐▙▄▄▖▐▌ ▐▌ █  ▐▙▄▄▖▐▌ ▐▌                              
                                                      
                                                      
                                                      
""" 
                        print(ascii_art)
                        time.sleep(4)
                        print("\n\033[31m<Stranger> i've done it, you're welcome...\033[0m\n")             
                        time.sleep(2)
                        print("\n\033[33mSaved Car Keys in inventory\033[0m\n")
                        backpack.append("Car Keys")
                        print("\nCops are heard in the distance...\n")
                        already_visited.append("Murder")
                        mission = ""
                        time.sleep(2)
                        already_visited.append("CarBack") #Car is returned
    
            #elif "SecondEncounter"
        elif choice == "Enter":
            if "CarBack" not in already_visited:
                if "TakenCar" not in already_visited:
                    print(f"\n{charname} walks over to their car, and enters...\n")
                    time.sleep(1)
                    print(f"\nAs you're starting the car, a criminal comes and demands for your keys!\n")
                    time.sleep(1)
                    print("Reluctantly you give in and lose your car keys...")
                    time.sleep(1)
                    print("\nLuckily the stranger across the street saw the entire thing!\n")
                    backpack.remove("Car Keys")
                    already_visited.append("TakenCar")
                
                else:
                    print("\n\033[31mInvalid: Car Taken\033[0m\n")
            else:
                ascii_art = r"""

▓██   ██▓ ▒█████   █    ██     █     █░ ██▓ ███▄    █           
 ▒██  ██▒▒██▒  ██▒ ██  ▓██▒   ▓█░ █ ░█░▓██▒ ██ ▀█   █           
  ▒██ ██░▒██░  ██▒▓██  ▒██░   ▒█░ █ ░█ ▒██▒▓██  ▀█ ██▒          
  ░ ▐██▓░▒██   ██░▓▓█  ░██░   ░█░ █ ░█ ░██░▓██▒  ▐▌██▒          
  ░ ██▒▓░░ ████▓▒░▒▒█████▓    ░░██▒██▓ ░██░▒██░   ▓██░ ██▓  ██▓ 
   ██▒▒▒ ░ ▒░▒░▒░ ░▒▓▒ ▒ ▒    ░ ▓░▒ ▒  ░▓  ░ ▒░   ▒ ▒  ▒▓▒  ▒▓▒ 
 ▓██ ░▒░   ░ ▒ ▒░ ░░▒░ ░ ░      ▒ ░ ░   ▒ ░░ ░░   ░ ▒░ ░▒   ░▒  
 ▒ ▒ ░░  ░ ░ ░ ▒   ░░░ ░ ░      ░   ░   ▒ ░   ░   ░ ░  ░    ░   
 ░ ░         ░ ░     ░            ░     ░           ░   ░    ░  
 ░ ░
                                                    ░    ░  
"""
                print(ascii_art)
                time.sleep(4)
                gameover()
        elif choice == "Walk":
            while True:
                choice = input("\nAre you sure you want to walk into the street? (Yes/No)\n")
                if choice == "Yes":
                    while True:
                        choice = input("\nAre you absolutley sure? (Yes/No)\n")
                        if choice == "Yes":
                            while True:
                                choice = input("\n\033[31mAre you REALLY sure? (Yes/No)\033[0m\n")
                                if choice == "Yes":
                                    print(f"\n{charname} was ran over by a semi-truck...\n")
                                    time.sleep(2)
                                    gameover()
                                elif choice == "No":
                                    break
                        elif choice == "No":
                            break
                elif choice == "No":
                    break
        elif choice == "Go forward":
            future_room(room, mission, already_visited, health, backpack, money, charname)
        elif choice == "Go back":
            inside_room(room, mission, already_visited, health, backpack, money, charname)
        elif choice == "Inventory":
            inventory(backpack)
        elif choice == "Wallet":
            wallet(money)
        elif choice == "Phone":
            phone(money, backpack, charname)
        else:
            print("\n\033[31mInvalid option.\033[0m\n")
    #print("Hi")


def inventory(backpack): #Backpack function
    print(f"\033\nIInventory: \033[36m{backpack}\n\033[0m")
    
def wallet(money): #Function that tracks money
    print(f"\033[92mWallet: ${money}\033[0m") 

def health_function(health): #Function that repeats health to player
    print(f"\033[92mHealth: {health} health\033[0m") 

def phone(money, backpack, charname): #Opens up a phone with apps for player
    #passcode = "2467" Passcode for the Phone, found in the Safe
    attempts = 3
    choice = ""
    if "Phone" in backpack:
        print(f"\nWelcome back, {charname}\n")
        while True:
            password = input("\nType in your passcode (4 characters):, or 'Exit'\n")
            if password == "2467":
                while True:
                    choice = input("\nCurrent Apps Installed: 'Wallet', 'Inventory', 'Notes', or 'Exit'\n")
                    if choice == "Wallet":
                        wallet(money)
                    elif choice == "Inventory":
                        inventory(backpack)
                    #elif choice == "Gamble":
                     #   print("\nLaunching the Gamble App...\n")
                     #   time.sleep(3)
                     #   print("\n\033[31mWarning: App not responsible for losses.\nLosses to 0 will result in game over!\033[0m\n")
                     #   time.sleep(1)
                     #   if money != 0:
                     #       while True:
                     #           choice = int(input("\nChoose a number 1-10, or '0' to Exit\n"))
                     #           lucky_num = random.randint(1,10)
                        
                     #           if choice != lucky_num:
                     #               money -= lucky_num
                     #               print(f"\033[31m\nLost {lucky_num} from your original balance of: {money+lucky_num}\n\033[0m")
                     #           elif choice == 0: 
                     #               break 
                     #           else:
                     #               print(f"Successfully added ${lucky_num} to bank")
                     #   else:
                     #       gameover()
                    elif choice == "Exit": #Exits the Phone app :)
                        return money
                    elif choice == "Notes": #Notes app
                        print("Launching the Notes app...")
                        time.sleep(3) 
                        while True:
                            choice = input("\nOpen Notes: '1', '2', '3', or 'Exit'\n")
                            if choice == "1":
                                print("Mitochondria is the power of the house?") #Random Note
                            elif choice == "2":
                                print("Safe code: SpongeDab2004") #Safe code
                            elif choice == "3":
                                print("john pork") #Random word
                            elif choice == "Exit": #Exits the Notes app
                                break
                            else:
                                print("\n\033[31mInvalid option.\033[0m\n") #Invalid Option
                    else: #Invalid Option
                        print("\n\033[31mInvalid option.\033[0m\n") 
                    
            elif password == "Exit":
                break   
            else:
                print("\n\033[31mInvalid passcode\033[0m\n") #Will Fail the game after 3 incorrect attempts, resets everytime function is called, to not be evil
                attempts -= 1
                print(f"\n\033[31m{attempts} attempts remain..\033[0m\n")
                if attempts == 0:
                    print("\n\033[31mReached 0 attempts\033[0m\n")
                    gameover()
    else:
        print("\n\033[31mInvalid: Not in Inventory.\033[0m\n") #If phone not in inventory, then won't work

#Function that takes you forward rooms...
def future_room(room, mission, already_visited, health, backpack, money, charname):
    while True:
        choice = input("\033[1m\nAre you sure you want to go forward? (Yes/No)\n\033[0m")
        if choice == "Yes":
            if room == "Bedroom":
                print("\033[3m\nTraveling forward to Kitchen...\n\033[0m")
                room = "Kitchen"
                return(kitchen(room, mission, already_visited, health, backpack, money, charname))
            if room == "Kitchen":
                print("\033[3m\nTraveling forward to Living Room...\n\033[0m")
                room = "Living Room"
                return living_room(art, room, mission, already_visited, health, backpack, money, charname)
            if room == "Living Room":
                print("\033[3m\nTraveling forward to Outside...\n\033[0m")
                room = "Outside"
                return (outside(room, mission, already_visited, health, backpack, money, charname))
            if room == "Outside":
                print("\n\033[31mCan't travel further forward...\033[0m\n")
                break
        elif choice == "No":
            print("\nAlright then.\n")
        else:
            print("\n\033[31mInvalid option.\033[0m\n")

#Function that takes you back rooms...
def inside_room(room, mission, already_visited, health, backpack, money, charname):
    while True:
        choice = input("\033[1m\nAre you sure you want to go back? (Yes/No)\n\033[0m")
        #choice = input("\nAre you sure you want to go back? (Yes/No)\n")
        if choice == "Yes":
           if room == "Bedroom":
                print("\n\033[31mCan't travel further back...\033[0m\n") #Can't send you further back than the starting room...
                break
           elif room == "Kitchen": #If room = Kitchen, then it will send you back to Bedroom
                print("\033[3m\nTraveling back to Bedroom...\n\033[0m")
                room = "Bedroom"
                return start(room, mission, already_visited, health, backpack, money, charname)
           elif room == "Living Room": #If room = Living Room, then sends back to Kitchen
                print("\033[3m\nTraveling back to Kitchen...\n\033[0m")
                room = "Kitchen"
                return kitchen(room, mission, already_visited, health, backpack, money, charname)
           elif room == "Outside": #if room = Outside, then sends back to living room.
                print("\033[3m\nTraveling back to Living Room...\n\033[0m")
                room = "Living Room"
                return living_room(art, room, mission, already_visited, health, backpack, money, charname)
        elif choice == "No":
            print("\nAlright then.\n")
            break
        else:
            print("\n\033[31mInvalid option.\033[0m\n")

def gameover(): #Function that sends you to the game over screen
    ascii_art = r"""         

 (  (     )    )     (         )     (  (    
 )\))( ( /(   (     ))\    (  /((   ))\ )(   
((_))\ )(_))  )\  '/((_)   )\(_))\ /((_|()\  
 (()(_|(_)_ _((_))(_))    ((_))((_|_))  ((_) 
/ _` |/ _` | '  \() -_)  / _ \ V // -_)| '_| 
\__, |\__,_|_|_|_|\___|  \___/\_/ \___||_|   
|___/

"""  
    print(ascii_art)
    #print("\n\033[31mGame over.\033[0m\n")
    time.sleep(3)
    while True:
        choice = input("\nPlay again? (Yes/No)\n")
        if choice == "Yes":
            start(room, mission, already_visited, health, backpack, money, charname)
        elif choice == "No":
            quit() #If choosen no, then exits the program
        else:
            print("\n\033[31mInvalid option.\033[0m\n") #If no valid option is chosen

#Function starts game
start(room, mission, already_visited, health, backpack, money, charname)

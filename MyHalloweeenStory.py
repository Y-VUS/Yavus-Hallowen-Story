# Begin by asking the user to enter their name.
name = input("Enter your name: ")
print()
print("Greetings " + name + ". So, you and a couple of friends are sent to a castle to explore and loot the abandoned area. As you cross the bridge in your dune buggy, your car comes to a complete stop. You check out what happened, and you see that you have no more fuel. You walk the rest of the way towards the door of the castle, and you stumble upon a lever.")
print()
start = input("Are you going to pull the lever? (yes or no) ")
print()

#Start coding your adventure below this comment! Have fun!
if start == "yes":
    print("The lever opened up the bridge that your car was parked on. Your car falls into the dangerous waters next to the castle. The walls outside push you closer and closer to the opening bridge. You make a leap to get across, and your friends help you reach the other side. They, however, don't make it and fall into the water. They disappear in an instant. You call for backup, and exit the horrifying place. (ending 1)")
    quit()
elif start == "no":
    print("You enter the dungeon with your friends. The lighting is dim, but you can still see some ropes set up as traps in front of you, and treasure behind it. There are many statues next to the wall, and a ladder is placed on both sides of the castle.")
else:
    print("Not an option. BEEP BOOP BAP.")
    quit()
print()
choice_one = input("Will you and your friends risk going through the ropes or turn around and climb up to the next floor? (ropes or up) ")
print()
if choice_one == "ropes":
    print("You carefully traverse through the ropes and make it to the other side. However, one of your friends trips on one of the ropes. The statues next to the wall come to life and begin tearing through the ropes to chase you down. You and your friends rush towards a window, but at the other side, the dangerous water is the only thing below. You have no choice but to fall to your demise. (ending 2)")
    quit()
elif choice_one == "up":
    print("Everybody safely makes it to the second floor of the castle. A ghost emerges from the painting on the wall. You see two hallways and a window.")
    choice_two = input("Which direction are you heading to? (right, left, or window) ")
    print()
    if choice_two == "right":
        print("Everybody rushes down the right hallway. There is a staircase leading back to the first floor. You have no choice but to head back down. The ghost disappears, and you are greeted by the treasure, which was a chest filled with many jewels. You call for backup, and you leave the place with lots of money and everyone safe. (ending 3")
        quit()
    elif choice_two == "left":
        print("Everybody rushes down the left hallway. There is a room that is surrounded by a magical barrier. You enter, but the ghost stops in his tracks. There is a book with mysterious symbols and rays emitting from it.")
        choice_three = input("Do you close the book in hopes of making the ghost disappear or you make a run for the nearest window? (window or book) ")
        if choice_three == "window":
            print("You make a run for the window, but once you leave the barrier, you get knocked out. Nobody makes it out of the castle, and your are trapped by the ghost forever. (ending 5)")
            quit()
        elif choice_three == "book":
            print("You close the book, and the barrier disappears. The ghost starts heading towards you, so you open the book up again. The barrier expands and blasts the ghost away. One of your friends were taken by the ghost, but the rest of you guys make it out of the castle safely. (ending 6)")
            quit()
    elif choice_two == "window":
        print("Everybody climbs down the window back to the car. You guys leave the place with little information but everyone survives. (ending 4)")
        quit()
    else:
        print("INVALID OPTION")
        quit()
else:
    print("PICK AN OPTION THAT IS VALID.")
    quit()
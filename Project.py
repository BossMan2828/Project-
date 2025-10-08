# Text-Based Adventure Game - STARTER CODE
# "Escape the Haunted School"
# Complete the functions to create your adventure!

import random
def get_player_inventory(player):
    print(player)
    in_player = player["inventory"]
    return in_player
def display_intro(inventory):
    
    """Display the game introduction"""
    print("Rob The Reaper ")
    print("=" * 40)
    print("You Board The Treacherous Reaper \nyour goal is to rob the ship of it's treasure and \nescape without dying")
    print("\nYou begin in the Galley \nwhere you snuck on the ship by hiding in a food crate")
    print("Your current items are")
    print(inventory)
def get_player_choice(options, place, items, item_description,inventory):
    print("Your options are:") 
    # players location and items
    player = { 
        "location": place,
        "inventory" : inventory,
        "win_condition": False
    }
    

    # Gets choice
    while True:
        try:    
            choice = int(input(options))
            print(choice)
        except ValueError:
            print("That wasn't a number")
            continue

        if choice > 4:
            print("That number was too high")
            continue
        elif choice < 1:
            print("That number was too low")
            continue
        # Checks if we need to go to a new room
        if choice == 1:
            if len(items) > 0:
                if items[0] not in player['inventory']:
                    print(item_description[0])
                    print(items[0])
                    player['inventory'].append(items[0])
                else:
                    print("You already picked that up.")
                print(player['inventory'])
                continue
            if options[0] == "Go to Hold":
                player["location"] = "Hold"
                print("You went to the Hold")
                hold_scene(player["inventory"])
            elif options[0] == "Go to Mast":
                player["location"] = "Mast"
                break
            elif options[0] == "Go to Galley":
                player["location"] = "Galley"
                print("You went to the Galley")
            elif options[0] == "Go to Back of the Ship":
                player["location"] = "Back of the Ship"
                break
            elif options[0] == "Go to Main Deck":
                player["location"] = "Main Deck"
                print("You went to the Main Deck")
            elif options[0] == "Go to Crew's Quaters":
                player["location"] = "Crew's Quaters"
                print("You went to the Crew's Quaters")
            elif options[0] == "Go to Captains Quaters":
                player["location"] = "Captains Quaters"
                break
            elif options[0] == "Get on a Lifeboat":
                player["location"] = "Lifeboats"
                print("You Won, Congratulations")
                break
            elif options[0] == "Go to Crowsnest":
                player["location"] = "Crowsnest"
                break
            break
       
        elif choice == 2:
            if len(items) > 1:
                if items[1] not in player['inventory']:
                    print(item_description[1])
                    player['inventory'].append(items[1])
                else:
                    print("You already picked that up.")
                print(player['inventory'])
                continue
            elif options[1] == "Go to Hold":
                player["location"] = "Hold"
                print("You went to the Hold")
                hold_scene(inventory)
            elif options[1] == "Go to Mast":
                player["location"] = "Mast"
                break
            elif options[1] == "Go to Galley":
                player["location"] = "Galley"           
                print("You went to the Galley") 
                galley_scene(inventory)
                                           
            elif options[1] == "Go to Back of the Ship":
                player["location"] = "Back of the Ship"
                break
            elif options[1] == "Go to Main Deck":
                player["location"] = "Main Deck"
                print("You went to the Main Deck")
                main_deck_scene(inventory)
                player["win_condition"] = True
                break
            elif options[1] == "Go to Crew's Quaters":
                player["location"] = "Crew's Quaters"
                print("You went to the Crew's Quaters")
            elif options[1] == "Go to Captains Quaters":
                player["location"] = "Captains Quaters"
                break
            elif options[1] == "Go to Life Boats":
                player["location"] = "Life Boats"
                break
            elif options[1] == "Go to Crowsnest":
                player["location"] = "Crowsnest"
                break
            break
        elif choice == 3:
            if len(items) > 2:
                if items[2] not in player['inventory']:
                    print(item_description[2])
                    player['inventory'].append(items[2])
                else:
                    print("You already picked that up.")
                print(player['inventory'])
                continue
            elif options[2] == "Go to Hold":
                player["location"] = "Hold"
                print("You went to the Hold")
                hold_scene(player["inventory"])
            elif options[2] == "Go to Mast":
                player["location"] = "Mast"
                break
            elif options[2] == "Go to Galley":
                player["location"] = "Galley"
                print("You went to the Galley") 
                galley_scene(inventory)
            elif options[2] == "Go to Back of the Ship":
                player["location"] = "Back of the Ship"
            elif options[2] == "Go to Main Deck":
                player["location"] = "Main Deck"
                print("You went to the Main Deck")
            elif options[2] == "Go to Crew's Quaters":
                player["location"] = "Crew's Quaters"
                print("You went to the Crews Quarters")
            elif options[2] == "Go to Captains Quaters":
                player["location"] = "Captains Quaters"
                break
            elif options[2] == "Go to Life Boats":
                player["location"] = "Life Boats"
                break
            elif options[2] == "Go to Crowsnest":
                player["location"] = "Crowsnest"
                break
            break
        if len(options) >=4:
            if choice == 4:
                if len(items) > 3:
                    if items[3] not in player['inventory']:
                        print(item_description[3])
                        player['inventory'].append(items[3])
                    else:
                        print("You already picked that up.")
                    print(player['inventory'])
                    continue
                elif options[3] == "Go to Hold":
                    player["location"] = "Hold"
                    print("You went to the Hold")
                    break
                elif options[3] == "Go to Mast":
                    player["location"] = "Mast"
                    break
                elif options[3] == "Go to Galley":
                    player["location"] = "Galley"
                    print("You went to the Galley") 
                    galley_scene(inventory)
                elif options[3] == "Go to Back of the Ship":
                    player["location"] = "Back of the Ship"
                    break
                elif options[3] == "Go to Main Deck":
                    player["location"] = "Main Deck"                    
                    print("You went to the Main Deck")

                elif options[3] == "Go to Crew's Quaters":
                    player["location"] = "Crew's Quaters"
                    print("You went to the Crew's Quaters")
                elif options[3] == "Go to Captains Quaters":
                    player["location"] = "Captains Quaters"
                    break
                elif options[3] == "Go to Life Boats":
                    player["location"] = "Life Boats"
                    break
                elif options[3] == "Go to Crowsnest":
                    player["location"] = "Crowsnest"
                    break
                break
        else:
            print("there are only three options")
        break
       
  
        
    

def galley_scene(inventory):
    
    print("Your items: "+str(inventory))
    # possible items
    items = ["Duck", "Crackers"]
    # items description
    items_des = ["You Found A Duck", "You Found Some Crackers"]
    # player location
    location = "Galley"
    # options
    options = ["Open Stove", "Open Cabinets", "Go to Hold"]
    player = get_player_choice(options, location, items, items_des,inventory)
    
   
    
def hold_scene(inventory):
    print("You see a Bottle of Rum, a exit to th Main Deck, and a exit to the Galley")
    print("Your items: "+str(inventory))
    # possible items
    items = []
    items_des = ["You Picked Up The Rum "]
    # player location
    location = "Hold"
    
    # options
    options = ["Grab a Bottle of Rum", "Go to Main Deck", "Go to Galley"]
    
    player = get_player_choice(options, location, items, items_des,inventory)
   

def main_deck_scene(inventory):
    print("You enter the Main Deck where you see the Mast, a Lifeboat you an get on.")
    print("Your items: "+str(inventory))
    # possible items
    items = []
    items_des = []
    # player location
    location = "Main Deck"
    
    # options
    options = ["Get on a Lifeboat"]

    
    player = get_player_choice(options, location, items, items_des,inventory)

def crew_quarters_scene(inventory):
    """
    Handle the principal's office scene
    
    Parameters:
        inventory (list): Player's current items
    
    Returns:
        bool: True if player finds something useful
    """
    print("\n🏢 You sneak into the principal's office...")
    
    # TODO: Describe the scene
    # TODO: Check if player has flashlight - affects what they can do
    # TODO: Maybe add keys to inventory if they have flashlight
    # TODO: Return True if successful, False if not
    pass

def crowsnest_scene(inventory):
    """
    Handle the gymnasium scene
    
    Returns:
        str: 'escape' if player escapes, 'continue' if they return to hallway
    """
    print("\n🏀 You enter the gymnasium...")
    
    # TODO: Describe the scene
    # TODO: Use random.random() to give chance of finding unlocked exit
    # TODO: Return 'escape' if they escape, 'continue' if they don't
    pass


def check_win_condition(inventory):
    """
    Check if player has what they need to win
    
    Parameters:
        inventory (list): Player's current items
    
    Returns:
        bool: True if player can escape
    """
    # TODO: Check if player has the right items to escape
    # TODO: Return True or False
    pass

def display_inventory(inventory):
    """
    Show player what items they have
    
    Parameters:
        inventory (list): Player's current items
    """
    # TODO: Display player's inventory in a nice format
    # TODO: If empty, tell them they have no items
    pass

def main():
    """Main game loop"""
    
    # Game variables
    inventory = []  # Player's items
    location = "Galley"  # Starting location
    display_intro(inventory)
    if location == "Galley":
        galley_scene(inventory)
        # inventory = player['inventory']
        # location = player['location'] 
main()    
    
    # Main game loop
    
        
        # TODO: Get next location from hallway_scene
        
        # TODO: Use if/elif to handle different locations:
        # - 'office': call office_scene
        # - 'gym': call gym_scene  
        # - 'library': call library_scene
        
        # TODO: Check win condition after each scene
        # TODO: Set escaped = True if player wins
        
        # TODO: Warn player when time is running out
        
    # Game ending
'''if escaped:
print("\n🎉 CONGRATULATIONS!")
print("🏆 You Robbed The Treacherous Reaper")
else:
print("\n💀 GAME OVER!")
print("You Walked the Plank")
'''
    # TODO: Display final game stats (turns used, items collected, etc.)

# HELPER FUNCTIONS YOU CAN ADD:

def random_spooky_event():
    """Add random spooky events to make game more interesting"""
    events = [
        "You hear footsteps behind you...",
        "A locker slams shut nearby!",
        "The lights flicker ominously...",
        "You feel a cold breeze..."
    ]
    # TODO: Pick random event and print it
    pass



# STUDENT INSTRUCTIONS:
# 1. Complete each function marked with TODO
# 2. Test individual functions before running the full game
# 3. Add your own creative scenes and items
# 4. Make the story your own - change the setting, characters, etc.
# 5. Add more locations and items for a longer game
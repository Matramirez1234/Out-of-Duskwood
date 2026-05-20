from data_loader import load_game_data
import os
import sys
import time # Needed for character delays

def run_story_sequence(text_lines):
    """
    Prints a line of story text, then pauses the game
    until the user presses Enter to see the next line.
    """
    for line in text_lines:
        print(f"\n{line}")
        input("[...]")

titlecard = r"""

       ccee88oo                                                                                                    ccee88oo
  C8OTBLNSPoOb o8oo                                                                                           C8O8O8Q8PoOb o8oo
 dOB69QO8PdUOpugosadO9bD                                                                                   dOBAQP69QO8PdUOpugoO9bD
CgggbU8OU qOp qOdEasTeroUOdcb                                                                              CgggbU8eggOU qOp qOdoUOdcb
    6OuU  /p u gcoUsafdpP                                                                                     6OuU  /p u gcoUodpP
      \\\//  /douUP     _____ _   _ _____   ___________  ______ _   _ _____ _   ___    _  _____  ___________     \\\//  /douUP
        \\\////        |  _  | | | |_   _| |  _  |  ___| |  _  \ | | /  ___| | / / |  | ||  _  ||  _  |  _  \     \\\////
         |||/\         | | | | | | | | |   | | | | |_    | | | | | | \ `--.| |/ /| |  | || | | || | | | | | |      |||\\
         |||\/         | | | | | | | | |   | | | |  _|   | | | | | | |`--. \    \| |/\| || | | || | | | | | |      |||\/
         |||||         \ \_/ / |_| | | |   \ \_/ / |     | |/ /| |_| /\__/ / |\  \  /\  /\ \_/ /\ \_/ / |/ /       |||||
   .....//||||\....     \___/ \___/  \_/    \___/\_|     |___/  \___/\____/\_| \_/\/  \/  \___/  \___/|___/   ....//||||\....

                                                Inspired by the works of Blizzard Entertainment                   By: MRM
"""

print(titlecard)

print("Initializing Duskwood Engine...\n")

def typewriter_print(text: str, delay: float = 0.02):
    """
    Prints text to the screen character by character to mimic typing in real time.
    """
    for character in text:
        sys.stdout.write(character)
        sys.stdout.flush()  # Forces the terminal to show the character immediately
        time.sleep(delay)
    print()  # Moves down to a new line once the sentence finishes

# Load the data maps into variables
world_map, item_db, entity_db = load_game_data()

# Quick test to make sure it worked
if world_map:
    print("Successfully loaded game data!")
    print(f"Starting Location: {world_map['House']['name']}")
else:
    print("Initialization failed.")
    import sys; sys.exit(0)

def print_commands():
    """
    Prints the list of available commands in a clean, readable format.
    """
    commands_text = """
----------------------------------------------------
               AVAILABLE COMMANDS
----------------------------------------------------
  next          - Move forward to the next area
  inventory     - Check the items you are carrying
  help          - Display this list of commands again
  quit          - Exit the game safely
  take {item}   - Takes object
----------------------------------------------------"""
    print(commands_text)

print_commands()

# Initialize Player State
player = {
    "current_room": "House",  # Matches the key in your environments.json
    "inventory": []           # Starts completely empty
}

# ==========================================
# MAIN GAME LOOP
# ==========================================

# Get current room data from the world map
room_key = player["current_room"]
room_data = world_map[room_key]
exit_con = True

# FIX: Play the opening transition story lines for the House if they exist!
if room_data.get("transition_story"):
    print("\n--- STORY TRANSITION ---")
    for line in room_data["transition_story"]:
        print("")
        typewriter_print(line, delay=0.02)
        input("[...]")
    room_data["transition_story"] = []

# Display the room to the player
print("\n" + "=" * 40)
print(f"LOCATION: {room_data['name']}")
print("=" * 40)
print(room_data["description"])

# Show items on the ground if there are any
if room_data["ground_items"]:
    print(f"\nYou see here: {', '.join(room_data['ground_items'])}")

while True:

    room_key = player["current_room"]
    room_data = world_map[room_key]

    # Check for the Win Condition (Terminal State)
    if room_key == "Town":
        print("\n*** CONGRATULATIONS! YOU HAVE COMPLETED THE QUEST ***")
        break  # Safely exits the game

    # Get and sanitize user input
    command = input("\nWhat would you like to do? > ").lower().strip()

    # Process basic structural commands
    if command == "quit":
        print("Thanks for playing Duskwood!")
        break

    elif command == "help":
        # Call our helper function to print the command listing dynamically
        print_commands()
        continue

    elif command == "inventory":
        if player["inventory"]:
            print(f"\nYour Inventory: {', '.join(player['inventory'])}")
        else:
            print("\nYour inventory is empty.")
        continue

    elif command == "take sword":
        if "Sword" in room_data["ground_items"]:
            player["inventory"].append("Sword")
            room_data["ground_items"].remove("Sword")
            print("\nYou picked up the Rusty Iron Sword.")
        else:
            print("\nThere is no sword here.")
        continue

    elif command == "take lantern":
        if "Lantern" in room_data["ground_items"]:
            player["inventory"].append("Lantern")
            room_data["ground_items"].remove("Lantern")
            print("\nYou picked up the Old Lantern.")
        else:
            print("\nThere is no lantern here.")
        continue

    elif command == "take potion":
        if "Potion" in room_data["ground_items"]:
            player["inventory"].append("Potion")
            room_data["ground_items"].remove("Potion")
            print("\nYou picked up the Healing Potion.")
        else:
            print("\nThere is no potion here.")
        continue

    elif command == "next":
        # Encounter protocol
        entity_key = room_data["active_entity"]

        if entity_key is not None:
            entity_data = entity_db[entity_key]

            # Text 1: Loop through the enemy's arrival script from JSON
            print(f"\n[ALERT] A {entity_data['name']} blocks your path!")
            intro_lines = entity_data.get("intro_story", [entity_data["description"]])
            for line in intro_lines:
                print("")
                typewriter_print(line, delay=0.02)
                input("[...]")

            if entity_key == "Worgen":
                typewriter_print(f"\nYou swing wildly, but the {entity_data['name']} catches your blade in its bare claws, snapping the steel like glass.", delay=0.02)
                typewriter_print("The impact throws you into the dirt; your weapon is gone, your body is battered, and the beast towers over you.", delay=0.02)
                typewriter_print("Suddenly, a piercing, monstrous howl echoes from deep within the forest, vibrating through the trees.", delay=0.02)
                input("[...]")
                typewriter_print(f"The {entity_data['name']} freezes, its attention snapped away as if it just realized it is the one being hunted.", delay=0.02)
                typewriter_print("Ignoring your broken form, the beast turns and vanishes into the canopy with a single, massive leap.", delay=0.02)
                typewriter_print("You are alive by pure luck, but you are bleeding out fast—you need to do something, or you won't last long.", delay=0.02)
                input("[...]")
                # Clear the blocker so it's gone forever
                room_data["active_entity"] = None
                encounter_active = False

            else:
                # Encounter decision loop
                encounter_active = True
                while encounter_active:
                    print(f"\n--- ENCOUNTER: {entity_data['name'].upper()} ---")
                    action = input("Choose action (fight / run) > ").lower().strip()

                    if action == "fight":
                        if "Sword" in player["inventory"]:
                            # Text 2: Loop through victory script from JSON
                            for line in entity_data["defeat_story"]:
                                print("")
                                typewriter_print(line, delay=0.02)
                                input("[...]")

                            # Clear the room's blocker
                            room_data["active_entity"] = None
                            encounter_active = False
                        else:
                            typewriter_print(f"\nYou lunged toward the {entity_data['name']} near the rotting fountain, but rage is no substitute for steel.", delay=0.02)
                            typewriter_print(f"The rotting monstrosity easily overpowered your bare fists, pinning you to the damp courtyard earth.", delay=0.02)
                            typewriter_print(f"You try to fight the {entity_data['name']} empty-handed, but it tears you apart!", delay=0.02)
                            print("\n========================== GAME OVER ==========================")

                            os._exit(0)

                    elif action == "run":
                        typewriter_print("\nYou bolt from the courtyard, but your frantic panic makes far too much noise.", delay=0.02)
                        typewriter_print("A massive, sickening thud shakes the earth behind you, followed by the wet scrape of a giant hook.", delay=0.02)
                        typewriter_print("As a towering, stitched nightmare lumbers out of the fog, you realize the ghoul wouldn't have been so bad.", delay=0.02)
                        typewriter_print("No one survives Stitches", delay=0.04)
                        print("\n========================== GAME OVER ==========================")

                        os._exit(0)
                    else:
                        print("Invalid action! You must fight or run.")
                continue
                # End of encounter protocol

        exit_condition = room_data["exit_condition"]
        if exit_condition is not None:
            if room_data["exit_condition"] in player["inventory"]:
                exit_con = True
            else:
                exit_con = False
        else:
            exit_con = True
        # Grab the dictionary of exits for the current room
        current_exits = room_data["exits"]

        # Check if any exits exist (if the dictionary is not empty)
        if current_exits and exit_con:
            # Get the first available exit target from the dictionary values
            # e.g., if exits is {"door": "Courtyard"}, this gets "Courtyard"
            available_exit_names = list(current_exits.values())
            next_room_key = available_exit_names[0]

            # Update the player's state to transition to the new room!
            player["current_room"] = next_room_key
            # Fetch the NEW room data to process its transition story and description immediately
            room_data = world_map[next_room_key]

            # Play New Area Transition Story if it exists
            if room_data.get("transition_story"):
                print("\n--- STORY TRANSITION ---")
                for line in room_data["transition_story"]:
                    print("")
                    typewriter_print(line, delay=0.02)
                    input("[...]")
                room_data["transition_story"] = []  # Clear so it doesn't replay

            # Print the NEW room details exactly once upon entry!
            print("\n" + "=" * 40)
            print(f"LOCATION: {room_data['name']}")
            print("=" * 40)
            print(room_data["description"])
            if room_data["ground_items"]:
                print(f"\nYou see here: {', '.join(room_data['ground_items'])}")
        elif room_key == "Courtyard":
            typewriter_print("\nThe pitch-black fog of Duskwood swallows you whole without a light.", delay=0.02)
            typewriter_print("You blindly stumble into the trees, helpless as a low snarl echoes near your ear.", delay=0.02)
            typewriter_print("Before you can even turn, cold claws tear through the darkness.", delay=0.02)
            print("\n========================== GAME OVER ==========================")
            os._exit(0)

        elif room_key == "Road":
            typewriter_print("\nYou collapse onto the dirt road just as the flickering torches of Darkshire come into view.", delay=0.02)
            typewriter_print("The Nightwatch guards rush toward your bleeding form, but without healing, your wounds are too deep.", delay=0.02)
            typewriter_print("As their shouting voices fade into a blur, your vision goes dark right at the town's gates.", delay=0.02)
            print("\n========================== GAME OVER ==========================")
            os._exit(0)

        continue


    else:
        print("\nInvalid command. Type 'help' for available commands")
        continue
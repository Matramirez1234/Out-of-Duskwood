import json
import os

def load_game_data():
    """
    Loads all JSON configuration files from the current directory 
    and returns them as Python dictionaries.
    """
    # Get the directory where this script is running
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Define the exact filenames you saved
    environments_file = os.path.join(current_dir, "COMP9001_project_enviroments.json")
    items_file = os.path.join(current_dir, "COMP9001_project_items.json")
    entities_file = os.path.join(current_dir, "COMP9001_project_entities.json")
    
    try:
        # Load Environments
        with open(environments_file, 'r') as f:
            environments = json.load(f)
            
        # Load Items
        with open(items_file, 'r') as f:
            items = json.load(f)
            
        # Load Entities (Enemies/NPCs)
        with open(entities_file, 'r') as f:
            entities = json.load(f)
            
        return environments, items, entities
        
    except FileNotFoundError as e:
        print(f"Error: Could not find a required data file. Details: {e}")
        return None, None, None
    except json.JSONDecodeError as e:
        print(f"Error: One of your JSON files has a syntax error. Details: {e}")
        return None, None, None
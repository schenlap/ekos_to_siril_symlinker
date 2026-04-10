import os
import sys

# Mapping: Siril expected name (plural/lowercase) : Ekos default name (singular/capitalized)
FOLDER_MAPPING = {
    'lights': 'Light',
    'darks': 'Dark',
    'flats': 'Flat',
    'biases': 'Bias'
}

def setup_siril_workspace():
    """
    Creates symbolic links from Ekos singular folders to Siril plural folders.
    If an Ekos folder is missing, an empty Siril folder is created to prevent script errors.
    """
    base_dir = os.getcwd()
    
    # SAFETY CHECK: Ensure we are in an Ekos project directory
    if not os.path.isdir('Light'):
        print(f"ERROR: 'Light' folder not found in: {base_dir}")
        print("Please set your Siril working directory to the folder containing your Ekos 'Light' folder.")
        return

    print(f"Ekos structure detected. Preparing Siril workspace in: {base_dir}")

    for siril_name, ekos_name in FOLDER_MAPPING.items():
        # Check if the target link/folder already exists
        if os.path.exists(siril_name):
            print(f"SKIP: '{siril_name}' already exists.")
            continue

        # Case A: Ekos source folder exists -> Create Symbolic Link
        if os.path.isdir(ekos_name):
            try:
                os.symlink(ekos_name, siril_name)
                print(f"LINK CREATED: {siril_name} -> {ekos_name}")
            except OSError as e:
                # Fallback for Windows without Developer Mode / Admin rights
                os.makedirs(siril_name, exist_ok=True)
                print(f"FALLBACK: Created empty folder '{siril_name}' (Link failed: {e})")
        
        # Case B: Ekos source folder is missing -> Create empty folder for Siril compatibility
        else:
            os.makedirs(siril_name, exist_ok=True)
            print(f"CREATED: Empty folder '{siril_name}' (Source '{ekos_name}' was missing)")

    # Optional: Create 'process' folder often required by Siril scripts
    if not os.path.exists('process'):
        os.makedirs('process', exist_ok=True)
        print("CREATED: 'process' folder.")

if __name__ == "__main__":
    setup_siril_workspace()


# Ekos to Siril Folder Linker

A simple Python script for [Siril](https://siril.org) to bridge the naming convention gap between **KStars/Ekos** and **Siril scripts**.

## The Problem
- **Ekos** saves frames in singular, capitalized folders (e.g., `Light`, `Dark`, `Flat`).
- **Siril Scripts** (like `OSC_Preprocessing`) expect plural, lowercase folders (e.g., `lights`, `darks`, `flats`).

## The Solution
This script automatically:
1. Detects if you are in an Ekos project directory.
2. Creates **Symbolic Links** (aliases) so Siril can see `lights` while the files remain in `Light`.
3. Creates empty folders for missing calibration frames to prevent Siril scripts from crashing.
4. Saves disk space by using links instead of copying files.

## Installation
1. Copy `ekos_to_siril_symlinker.py` into your Siril scripts directory.
2. In Siril, go to **Preferences -> Scripts** and click **Refresh**.
3. Enable Python support in Siril settings if you haven't already.

## Usage
1. Open Siril and set your **Working Directory** to your Ekos project folder (the one containing the `Light` folder).
2. Run the script from the **Scripts -> Python** menu.
3. Run your standard Siril Preprocessing script.

## Note for Windows Users
To create symbolic links without administrator privileges, enable **Developer Mode** in your Windows System Settings (*Settings -> Update & Security -> For developers*).


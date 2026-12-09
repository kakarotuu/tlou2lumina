Lumina is a lightweigth mod manager for The Last of Us Part II built in Python with a modern Qt user-interface, useful when dealing with a lot of mods
# Installation instructions:
Put lumina.exe in a new folder, run it, select your game folder and you can now drag and drop mods ( both zip and psarc files work ) into the mod manager's window. Only supports .psarc mods that must go in the mods folder.
# Main features
- One-click mods toggle
- Mod presets
- interface customization
- custom title, description and image icons for your mods
- more features coming soon

##How to use
Download from the Releases tab, put the .exe in an empty folder and run it


## How to Build

Install the dependencies and build using the included `.spec` file:

```bash
pip install -r requirements.txt
python -m PyInstaller --noconfirm --clean Lumina.spec

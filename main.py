from pathlib import Path
import shutil
folder=Path(r"D:\haajra\Other assignments")
from pathlib import Path

def build_rules(base_folder: Path):
    """
    Interactively build sorting rules.
    Returns a list of (extension_set, destination_folder_path) tuples.
    """

    rules = []
    option=input("Enter 1 to create auto folders,2 to input: ")
    if option =="2":
        while True:
            choice = input("Enter 0 to stop making further folders, 1 to continue creating: ")

            # Stop if user chooses 0
            if choice == "0":
                break
            sub_folder_name = input("Enter folder name to create: ")
            exts = input("Enter extensions separated by commas: ")
            ext_set = {ext.strip().lower() for ext in exts.split(",")}
            dest_folder = base_folder / sub_folder_name
            dest_folder.mkdir(exist_ok=True)
            rules.append((ext_set, dest_folder))
    else:
        mediaFolder = folder / "Media" 
        srcFolder = folder / "Source" 
        fileFolder = folder / "Documents" 
        dataFolder = folder / "Data"
        rules = [({".jpeg", ".jpg", ".png", ".mp4"}, mediaFolder), ({".cpp", ".asm", ".py"}, srcFolder), ({".pdf", ".txt", ".doc", ".docx"}, fileFolder), ({".xlsx",".pptx"}, dataFolder)]
    return rules


def sortIfContains(rules,folder):
    "uses param1:extension+dest and param2 source folder to sortfiles"
    for file in folder.iterdir():
        print("here:")
        if not file.is_file():
            print("breaking")
            continue
        ext=file.suffix.lower()
        print (f"looking at file with ext {ext}")
        for exts,dests in rules:
            print(f"dest:{dests}")
            if(ext in exts):
                dests.mkdir(exist_ok=True)
                shutil.move(str(file),str(dests))
                break

def main():
    mainF = Path(r"D:\haajra\Other assignments")

    rules=build_rules(mainF)
    sortIfContains(rules,mainF)


    

main()

    


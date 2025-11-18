from pathlib import Path
import shutil

from pathlib import Path
import logging
from datetime import datetime

logging.basicConfig(
    filename='file_sorter.log',
    level=logging.INFO,
    format='%(asctime)s: %(message)s',
    datefmt='%Y-%m-%d %H:%M'
)

def log_action(message):
    logging.info(message)


def build_rules(folder: Path):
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
            dest_folder = folder / sub_folder_name
            dest_folder.mkdir(exist_ok=True)
            log_action(f"created folder {dest_folder}")
            rules.append((ext_set, dest_folder))
    else:
        mediaFolder = folder / "Media" 
        srcFolder = folder / "Source" 
        fileFolder = folder / "Documents" 
        dataFolder = folder / "Data"
        rules = [({".jpeg", ".jpg", ".png", ".mp4"}, mediaFolder), ({".cpp", ".asm", ".py"}, srcFolder), ({".pdf", ".txt", ".doc", ".docx"}, fileFolder), ({".xlsx",".pptx"}, dataFolder)]
        for ex,folder in rules:
            log_action("made folder {folder}")
    return rules


def sortIfContains(rules,folder):
    "uses param1:extension+dest and param2 source folder to sortfiles"
    for file in folder.iterdir():
        if not file.is_file():
            continue
        ext=file.suffix.lower()
        log_action (f"looking at file with ext {ext}")
        for exts,dests in rules:
            if(ext in exts):
                dests.mkdir(exist_ok=True)
                shutil.move(str(file),str(dests))
                log_action (f"moved file {file} -> {dests}")
                break

def main():
    mainF = Path(r"D:\haajra\Other assignments")

    rules=build_rules(mainF)
    sortIfContains(rules,mainF)


    

main()

    


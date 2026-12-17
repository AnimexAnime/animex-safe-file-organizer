"""ANiMExANiME Universe TECH - Safe File Organizer. Dry-run by default, never deletes. TSGG community."""
import shutil, sys
from pathlib import Path
TYPES={".jpg":"Images",".png":"Images",".gif":"Images",".mp3":"Audio",".mp4":"Video",".pdf":"Documents",".txt":"Documents",".zip":"Archives",".py":"Code",".js":"Code",".html":"Code"}
def organize(folder, apply=False):
    root=Path(folder).expanduser()
    for f in root.iterdir():
        if f.is_file():
            dest=root/TYPES.get(f.suffix.lower(),"Other")/f.name
            print(("MOVE " if apply else "DRY-RUN ")+f.name+" -> "+str(dest))
            if apply and not dest.exists():
                dest.parent.mkdir(exist_ok=True)
                shutil.move(str(f),str(dest))
if __name__=="__main__":
    folder=sys.argv[1] if len(sys.argv)>1 else "."
    organize(folder, apply="--apply" in sys.argv)

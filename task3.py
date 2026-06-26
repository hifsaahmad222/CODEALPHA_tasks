import os
import shutil

os.makedirs("source_folder " , exist_ok=True)
os.makedirs("jpg_folder " , exist_ok=True)

for i in range(3):
    open(f"source_folder/image{i}.jpg" , "w").close()
open("source_folder/notes.text", "w").close()

print("moving .jpg files.....")

moved = 0
for filename in os.listdir("source_folder"):
    if filename.endswith(".jpg"):
        shutil.move(
            os.path.join("source_folder", filename),
            os.path.join("jpg_folder", filename)
        )
        print(f"moved: {filename}")
        moved +=1
print(f"\n Done! {moved} file(s) moved tp 'jpg_folder'")        
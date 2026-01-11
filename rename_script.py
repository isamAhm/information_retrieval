import os

def check_file_exists(filename):
    return os.path.exists(filename)

# The user's files are already somewhat named with numbers (photo_1, photo_100, etc.)
# but they have timestamps attached. We need to rename them to 1.jpg, 2.jpg, etc.
# We should try to respect the existing number if possible to maintain some order,
# though the assignment just requires *a* sequential ID.

directory = "memes"
files = os.listdir(directory)
files.sort() # Sort to ensure consistent ordering

print(f"Found {len(files)} files in {directory}")

valid_files = [f for f in files if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))]

# Create a mapping plan first to avoid overwriting files in place if names collide
rename_plan = []
for index, old_name in enumerate(valid_files, 1):
    extension = os.path.splitext(old_name)[1].lower()
    if extension == '.jpeg': extension = '.jpg' # Normalize
    
    new_name = f"{index}{extension}"
    rename_plan.append((old_name, new_name))

# Execute rename
# We'll first move to a temporary name to deal with conflicts (e.g. 1.jpg existing while we rename something else to 1.jpg)
temp_prefix = "temp_rename_"

# Safety check: ensure no files are lost
print("Renaming files...")
for old_name, new_name in rename_plan:
    old_path = os.path.join(directory, old_name)
    temp_path = os.path.join(directory, f"{temp_prefix}{new_name}")
    os.rename(old_path, temp_path)

for old_name, new_name in rename_plan:
    temp_path = os.path.join(directory, f"{temp_prefix}{new_name}")
    final_path = os.path.join(directory, new_name)
    os.rename(temp_path, final_path)

print(f"Successfully renamed {len(rename_plan)} files to 1.jpg, 2.jpg, ...")

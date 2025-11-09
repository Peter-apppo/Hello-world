import os
name="D:\\+Dev.python"
for root, dirs, files in os.walk(name):
    for dir in dirs:
        print(os.path.join(root, dir))
    for file in files:
        print(os.path.join(root, file))
import os

folder_start = "C:\\Users"
extension = input("Extension ")
rezultate = []

for root, dirs, files in os.walk(folder_start):
    for file in files:
        if file.lower().endswith(extension):
            path = os.path.join(root, file)
            rezultate.append(path)

with open("lista_files.txt", "w", encoding="utf-8") as f:
    for r in rezultate:
        f.write(r + "\n")

print("Gasite:", len(rezultate), "fisiere tip",extension)
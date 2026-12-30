
import os
import shutil

print("Welcome to File Organizer!")

folder_path = input("Enter folder path: ")

if not os.path.exists(folder_path):

    print("Folder not found!")

else:

    files = os.listdir(folder_path)

    for file in files:

        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):

            extension = os.path.splitext(file)[1].lower()

            if extension == ".pdf":
                folder_name = "PDF Files"

            elif extension in [".jpg", ".jpeg", ".png"]:
                folder_name = "Images"

            elif extension in [".doc", ".docx", ".txt"]:
                folder_name = "Documents"

            elif extension in [".mp3", ".wav"]:
                folder_name = "Music"

            elif extension in [".mp4", ".mkv"]:
                folder_name = "Videos"

            else:
                folder_name = "Other Files"

            new_folder = os.path.join(folder_path, folder_name)

            if not os.path.exists(new_folder):
                os.mkdir(new_folder)

            destination = os.path.join(new_folder, file)

            shutil.move(file_path, destination)

            print(file, "moved to", folder_name)

    print("\nFile organization completed!")

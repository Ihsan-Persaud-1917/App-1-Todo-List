import zipfile
import pathlib

def make_archive(filepath, dest_folder):
    dest_path = pathlib.Path(dest_folder, 'compressed.zip')
    with zipfile.ZipFile(dest_path, 'w') as archive:
        archive.write(filepath)
        
if __name__ == "__main__":
    make_archive(filepath='one.txt', dest_folder='destination_folder')
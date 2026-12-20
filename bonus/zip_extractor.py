import zipfile

def extract_archive(archive_filepath, dest_folder):
    with zipfile.ZipFile(archive_filepath, 'r') as archive:
        archive.extractall(dest_folder)
        
if __name__ == '__main__':
    extract_archive('destination_folder/compressed.zip', 'destination_folder')
#!/usr/bin/env python3
import os
import sys
import shutil
import time
from datetime import datetime

def backup_files(source_dir, dest_dir):
    # Check if source exists
    if not os.path.isdir(source_dir):
        print(f"Error: Source directory '{source_dir}' does not exist.")
        sys.exit(1)
    
    # Check if destination exists
    if not os.path.isdir(dest_dir):
        print(f"Error: Destination directory '{dest_dir}' does not exist.")
        sys.exit(1)

    # Iterate over files in the source directory
    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)
        
        # Only process files (skip directories)
        if os.path.isfile(source_path):
            dest_path = os.path.join(dest_dir, filename)
            
            # If file already exists, append timestamp
            if os.path.exists(dest_path):
                name, ext = os.path.splitext(filename)
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"{name}_{timestamp}{ext}"
                dest_path = os.path.join(dest_dir, filename)

            try:
                shutil.copy2(source_path, dest_path)  # copy2 preserves metadata
                print(f"Copied: {filename}")
            except Exception as e:
                print(f"Failed to copy {filename}: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python backup.py /path/to/source /path/to/destination")
        sys.exit(1)
    
    source_directory = sys.argv[1]
    destination_directory = sys.argv[2]
    
    backup_files(source_directory, destination_directory)

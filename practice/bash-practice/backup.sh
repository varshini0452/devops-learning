
#!/bin/bash

# Function to display usage
usage() {
    echo "Usage: $0 <source_directory> <backup_directory>"
    exit 1
}

# Check arguments
if [ "$#" -ne 2 ]; then
    usage
fi

SOURCE="$1"
DESTINATION="$2"

# Check source directory
if [ ! -d "$SOURCE" ]; then
    echo "Error: Source directory does not exist."
    exit 1
fi

# Create backup directory
mkdir -p "$DESTINATION"

# Generate timestamp
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")

# Get source directory details
SOURCE_PATH=$(realpath "$SOURCE")
SOURCE_NAME=$(basename "$SOURCE_PATH")
SOURCE_PARENT=$(dirname "$SOURCE_PATH")

# Create backup archive
BACKUP_FILE="$DESTINATION/${SOURCE_NAME}_${TIMESTAMP}.tar.gz"

tar -czf "$BACKUP_FILE" -C "$SOURCE_PARENT" "$SOURCE_NAME"

# Check backup result
if [ $? -eq 0 ]; then
    echo "Backup successful!"
    echo "Backup saved at: $BACKUP_FILE"
else
    echo "Backup failed!"
    exit 1
fi

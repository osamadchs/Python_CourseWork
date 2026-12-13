import os

# Specify the directory path (use "." for the current directory)
directory = "."

# Get the contents of the directory
contents = os.listdir(directory)

# Print each item
print(f"Contents of {directory}:")
for item in contents:
    print(item)
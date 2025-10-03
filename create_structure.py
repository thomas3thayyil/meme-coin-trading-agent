import os

# Define the base directory and structure
base_dir = "meme-coin-trading-agent"
folders = [
    "data",
    "src",
    "tests"
]
files = [
    "src/twitter_api.py",
    "src/binance_api.py", 
    "src/scoring.py",
    "src/alert.py",
    "src/main.py",
    "requirements.txt",
    "README.md"
]

# Create the base directory
os.makedirs(base_dir, exist_ok=True)

# Create folders
for folder in folders:
    os.makedirs(os.path.join(base_dir, folder), exist_ok=True)

# Create empty files
for file in files:
    filepath = os.path.join(base_dir, file)
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    # Create empty file
    open(filepath, 'a').close()

print(f"✅ Project structure created successfully in ./{base_dir}/")
print("\nCreated folders:")
for folder in folders:
    print(f"  📁 {folder}/")
print("\nCreated files:")
for file in files:
    print(f"  📄 {file}")

# Make sure you are NOT inside the venv right now
# If you are, deactivate it first:
deactivate

# Delete the venv folder entirely
Remove-Item -Recurse -Force venv

# Delete the .chroma folder entirely
Remove-Item -Recurse -Force .chroma

# Recreate it
python -m venv venv

# Activate it again
venv\Scripts\activate

# Upgrade pip
python -m pip install --upgrade pip

# Install from your new trimmed requirements.txt
pip install -r requirements.txt

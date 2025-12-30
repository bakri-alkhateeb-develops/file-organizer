#!/bin/bash

echo "Installing PyInstaller..."
pip3 install pyinstaller

echo ""
echo "Building executable..."
pyinstaller --onefile --windowed --name "FileOrganizer" main.py

echo ""
echo "Build complete! check the 'dist' folder for FileOrganizer"
echo "To make it executable, run: chmod +x dist/FileOrganizer"
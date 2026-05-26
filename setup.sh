#!/bin/bash

# Exit immediately if any command fails
set -e

echo "🚀 [Setup] Updating system package repositories..."
sudo apt update

echo "📦 [Setup] Installing system tools (Tesseract OCR and core dependencies)..."
sudo apt install -y tesseract-ocr python3-pip python3-venv

echo "🐍 [Setup] Checking for virtual environment..."
# Create a virtual environment if it doesn't exist yet
if [ ! -d ".venv" ]; then
    echo "⚙️ Creating a fresh Python virtual environment (.venv)..."
    python3 -m venv .venv
fi

echo "🔌 [Setup] Activating virtual environment..."
source .venv/bin/activate

echo "💎 [Setup] Upgrading pip to the latest version..."
pip install --upgrade pip

echo "📚 [Setup] Installing required Python libraries inside virtual environment..."
pip install pyautogui pytesseract pillow temp-mails

echo "✅ [Setup] Installation complete!"
echo "------------------------------------------------"
echo "💡 To start your script, run the following commands:"
echo "   source .venv/bin/activate"
echo "   python honeygain_bot.py"
echo "------------------------------------------------"

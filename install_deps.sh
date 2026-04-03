#!/bin/bash
# HEIC to PNG Converter - Dependency Installer
# This script installs required dependencies for the HEIC to PNG converter

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}HEIC to PNG Converter - Dependency Installer${NC}"
echo "=============================================="

# Detect operating system
if [[ "$OSTYPE" == "darwin"* ]]; then
    OS="macos"
    echo "Detected: macOS"
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    OS="linux"
    echo "Detected: Linux"
else
    echo -e "${RED}Unsupported operating system: $OSTYPE${NC}"
    echo "Please install dependencies manually."
    exit 1
fi

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to install Python package
install_python_package() {
    echo -e "\nInstalling Python package: $1"
    pip install "$1"
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✓ Installed $1${NC}"
    else
        echo -e "${RED}✗ Failed to install $1${NC}"
    fi
}

# Install system dependencies
echo -e "\n${YELLOW}Installing system dependencies...${NC}"

if [ "$OS" == "macos" ]; then
    # Check for Homebrew
    if ! command_exists brew; then
        echo -e "${RED}Homebrew not found. Please install Homebrew first:${NC}"
        echo '  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'
        exit 1
    fi

    # Install libheif
    echo "Installing libheif..."
    brew install libheif

    # Optional: Install ImageMagick
    echo -e "\n${YELLOW}Skipping optional ImageMagick installation (run manually if needed)${NC}"
    # To install ImageMagick manually: brew install imagemagick

elif [ "$OS" == "linux" ]; then
    # Check for apt
    if command_exists apt-get; then
        echo "Updating package list..."
        sudo apt-get update

        echo "Installing libheif..."
        sudo apt-get install -y libheif-dev

        # Optional: Install heif-convert and ImageMagick
        echo -e "\n${YELLOW}Skipping optional conversion tools (run manually if needed)${NC}"
        # To install optional tools manually:
        # sudo apt-get install -y libheif-examples imagemagick
    else
        echo -e "${RED}apt-get not found. Please install dependencies manually:${NC}"
        echo "  libheif-dev, libheif-examples (optional), imagemagick (optional)"
    fi
fi

# Install Python dependencies
echo -e "\n${YELLOW}Installing Python dependencies...${NC}"

# Check for Python 3
if ! command_exists python3; then
    echo -e "${RED}Python 3 not found. Please install Python 3.7 or later.${NC}"
    exit 1
fi

# Check for pip
if ! command_exists pip; then
    echo "Installing pip..."
    python3 -m ensurepip --upgrade
fi

# Install Python packages from requirements.txt
if [ -f "requirements.txt" ]; then
    echo "Installing packages from requirements.txt..."
    pip install -r requirements.txt
else
    echo "requirements.txt not found, installing packages individually..."
    install_python_package "Flask==2.3.3"
    install_python_package "Werkzeug==2.3.7"
    install_python_package "Pillow==10.0.0"
    install_python_package "pyheif==0.7.1"
fi

# Verify installations
echo -e "\n${YELLOW}Verifying installations...${NC}"

# Check Python packages
echo "Checking Python packages..."
python3 -c "
try:
    import flask
    print('✓ Flask')
except ImportError:
    print('✗ Flask not installed')

try:
    import pyheif
    print('✓ pyheif')
except ImportError:
    print('✗ pyheif not installed')

try:
    from PIL import Image
    print('✓ Pillow (PIL)')
except ImportError:
    print('✗ Pillow not installed')
"

# Check system tools
echo -e "\nChecking system tools..."
if [ "$OS" == "macos" ]; then
    if brew list libheif &>/dev/null; then
        echo "✓ libheif"
    else
        echo "✗ libheif"
    fi
elif [ "$OS" == "linux" ]; then
    if dpkg -l | grep -q libheif-dev; then
        echo "✓ libheif-dev"
    else
        echo "✗ libheif-dev"
    fi
fi

echo -e "\n${GREEN}Installation complete!${NC}"
echo -e "\nTo start the HEIC to PNG converter:"
echo "  1. Run: python3 app.py"
echo "  2. Open browser to: http://localhost:5000"
echo -e "\nFor troubleshooting, see README_HEIC.md"
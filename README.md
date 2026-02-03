# CrXGen
CrXGen is a cross-platform CRX builder that packages Chrome extensions securely and effortlessly from the terminal without requiring Google Chrome. It features an advanced terminal UI, automatic dependency detection and installation, batch CRX building.

---

## Description

CrXGen is built for developers, security researchers, and power users who want full control over Chrome extension packaging. Unlike traditional workflows that rely on Google Chrome’s internal tools, CrXGen uses the open-source crx3 system to package extensions directly from the command line.

The tool automatically detects whether it is running on Linux or Termux, scans for required dependencies, installs missing components automatically, and builds CRX packages using the exact output name provided by the user.

CrXGen combines a professional installer-grade workflow with a visually striking hacker-terminal interface while keeping everything transparent and user-controlled.

---

## Features

- No Chrome required  
- Automatic dependency scanning  
- Automatic installation of missing requirements  
- Batch CRX building for multiple extensions  
- Persistent .pem key reuse to preserve extension IDs  
- Works on Linux and Termux  
- Matrix-style terminal animations  
- Exact output naming with no forced suffixes  
- Fast, lightweight, and reliable  

---

## How It Works

1. CrXGen detects the execution environment (Linux or Termux)  
2. It scans for required tools: node, npm, and crx3  
3. Missing dependencies are installed automatically  
4. The user provides one or more extension directories and a desired output name  
5. CrXGen verifies the presence of manifest.json, generates or reuses a .pem key, and builds the .crx package  
6. Output files are saved directly inside each extension directory  

---

## Core Functions

- Environment detection with automatic package manager selection  
- Dependency management and auto-installation 
- Batch CRX builder for multiple extensions  
- Secure key reuse to preserve Chrome extension IDs

---

## Installation

CrXGen supports both Linux and Termux automatically.

Install required dependencies:

    # Termux
    pkg install python nodejs -y
    npm install -g crx3

    # Linux (Debian/Ubuntu)
    sudo apt update
    sudo apt install python3 nodejs npm -y
    npm install -g crx3
    
Run the tool:

    git clone https://github.com/anonycodexia/CrXGen
    cd CrXGen
    chmod +x crxgen.py

---

## Usage

Run the tool:

    python crxgen.py

Follow the on-screen prompts:

- Enter extension folder paths (space separated)  
- Enter the output name (used exactly as typed)  
- CrXGen builds the CRX and key files automatically  

---

## License

This project is licensed under the MIT License.  
You are free to use, modify, and distribute this software with proper attribution.

---

## Acknowledgments

- Node.js for the runtime environment  
- npm for package management  
- crx3 for Chrome extension packaging  
- Termux for providing a Linux environment on Android  
- The open-source community for enabling tools like this  

---

## Final Note

CrXGen is designed to feel powerful, transparent, and fully under your control.  
No hidden behavior. No forced naming. No browser dependency.

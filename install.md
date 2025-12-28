Installation Guide
System Requirements
Python: 3.7 or higher
Operating System: Windows, macOS, or Linux
Dependencies: None (uses Python standard library only)
Disk Space: ~5 MB for code, variable for saved sessions
RAM: Minimal (~50 MB during operation)
Installation Methods
Method 1: Direct Download (Recommended)
Download the project files
bash
   # Download as ZIP or clone repository
   git clone <repository-url>
   cd lawbot
Verify Python installation
bash
   python --version
   # Should show Python 3.7 or higher
Run the chatbot
bash
   python main.py
That's it! No pip install needed.

Method 2: Manual Setup
Create project directory
bash
   mkdir lawbot
   cd lawbot
Copy all Python files to the directory:
main.py
classifier.py
decision_engine.py
response_generator.py
memory_manager.py
session_manager.py
knowledge_base.py
utils.py
Run the chatbot
bash
   python main.py
Verification
Check Installation
bash
# Navigate to project directory
cd lawbot

# Test basic functionality
python -c "from classifier import LegalClassifier; print('✓ Installation successful!')"
Expected Output
✓ Installation successful!
Platform-Specific Instructions
Windows
Option 1: Command Prompt
cmd
cd C:\path\to\lawbot
python main.py
Option 2: PowerShell
powershell
cd C:\path\to\lawbot
python main.py
Troubleshooting Windows
If python doesn't work, try py or python3
Install Python from python.org if not installed
Make sure "Add Python to PATH" is checked during installation
macOS
bash
cd /path/to/lawbot
python3 main.py
Install Python on macOS (if needed)
bash
# Using Homebrew
brew install python3

# Or download from python.org
Linux
bash
cd /path/to/lawbot
python3 main.py
Install Python on Linux (if needed)
bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install python3

# Fedora
sudo dnf install python3

# Arch
sudo pacman -S python
Folder Structure After Installation
lawbot/
├── main.py                 # Main entry point
├── classifier.py           # Classification engine
├── decision_engine.py      # Decision logic
├── response_generator.py   # Response formatting
├── memory_manager.py       # Memory system
├── session_manager.py      # Session handling
├── knowledge_base.py       # Legal knowledge
├── utils.py               # Utilities
├── README.md              # Full documentation
├── QUICKSTART.md          # Quick start guide
├── INSTALL.md             # This file
├── sessions/              # Auto-created on first save
└── exports/               # Auto-created on first export
First Run
What to Expect
Banner Display
Welcome message
Feature overview
Command list
Greeting
   🤖 Bot: Hello! I'm your legal assistance bot with memory.
Ready for Input
   👤 You: [Type your legal issue here]
Test Run
Try this simple test:

You: I have a landlord dispute
Bot: [Provides property dispute guidance]

You: memory
Bot: [Shows stored context]

You: exit
Configuration (Optional)
Customize Terminal Width
Edit response_generator.py:

python
class ResponseGenerator:
    def __init__(self):
        self.width = 80  # Change from 60 to 80 for wider terminals
Adjust Memory Retention
Edit memory_manager.py:

python
# In add_context method, change from 10 to 20
if len(self.short_term) > 20:  # Keep more recent messages
Change Save Directory
Edit session_manager.py:

python
def __init__(self):
    self.sessions_dir = Path('my_sessions')  # Custom directory
Troubleshooting
Problem: "Python not found"
Solution:

Windows: Install Python from python.org
Mac: brew install python3
Linux: sudo apt-get install python3
Problem: "Module not found"
Solution: Make sure all files are in the same directory:

bash
ls -l  # Linux/Mac
dir    # Windows

# Should show all .py files
Problem: "Permission denied"
Solution:

bash
# Linux/Mac
chmod +x main.py
python3 main.py

# Windows: Run as Administrator
Problem: "Unicode errors" (Windows)
Solution: Set UTF-8 encoding:

cmd
chcp 65001
python main.py
Problem: "No color output"
Solution:

Windows: Use Windows Terminal or PowerShell 7+
Mac/Linux: Most terminals support colors by default
Alternative: Disable colors in utils.py
Problem: "Can't save files"
Solution: Check write permissions:

bash
# Create directories manually
mkdir sessions exports

# Check permissions (Linux/Mac)
ls -la
Advanced Setup
Virtual Environment (Optional)
bash
# Create virtual environment
python -m venv lawbot_env

# Activate
# Windows
lawbot_env\Scripts\activate
# Mac/Linux
source lawbot_env/bin/activate

# Run bot
python main.py

# Deactivate when done
deactivate
Create Desktop Shortcut
Windows
Create lawbot.bat:

batch
@echo off
cd C:\path\to\lawbot
python main.py
pause
Mac/Linux
Create lawbot.sh:

bash
#!/bin/bash
cd /path/to/lawbot
python3 main.py
Make executable:

bash
chmod +x lawbot.sh
Updating
Update to New Version
bash
# Backup your sessions
cp -r sessions sessions_backup
cp -r exports exports_backup

# Download new version files
# Replace all .py files EXCEPT your customizations

# Your data in sessions/ and exports/ is preserved
Uninstallation
Remove Application
bash
# Just delete the folder
rm -rf /path/to/lawbot  # Linux/Mac
rmdir /S /Q C:\path\to\lawbot  # Windows
Backup Before Uninstall
bash
# Backup your sessions
cp -r sessions ~/lawbot_backup_sessions
cp -r exports ~/lawbot_backup_exports
Getting Help
In-App Help
> help        # Full command reference
> ?           # Same as help
Documentation
README.md - Complete documentation
QUICKSTART.md - Quick start guide
INSTALL.md - This file
Support Channels
GitHub Issues: Report bugs
Pull Requests: Contribute features
Email: [Your support email]
Performance Tips
For Slower Systems
Limit memory retention to 5 recent messages
Disable colored output if laggy
Clear screen less frequently
For Large Conversations
Save sessions periodically
Export and start fresh after 50+ messages
Use reset to clear memory if needed
Security Notes
Local Storage
All data stored locally
No cloud uploads
No API calls
No network access required
Privacy
Your conversations are private
Sessions saved in plain JSON (readable but local)
Delete session files anytime
No tracking or analytics
System Integration (Optional)
Add to PATH (Linux/Mac)
bash
# Add to ~/.bashrc or ~/.zshrc
alias lawbot='cd /path/to/lawbot && python3 main.py'

# Then use from anywhere:
lawbot
Windows PATH
Right-click Computer → Properties
Advanced System Settings → Environment Variables
Add lawbot folder to PATH
Open new terminal and run: python C:\path\to\lawbot\main.py
Dependencies Check
Run this diagnostic:

python
python -c "
import json
import datetime
import pathlib
import re
import sys
import os
print('✓ All dependencies available!')
print(f'Python version: {sys.version}')
"
Next Steps
After installation:

Read QUICKSTART.md for usage guide
Run python main.py
Type help to see all commands
Try a test conversation
Explore features with memory, timeline, etc.
Installation complete! 🎉

Run the bot: python main.py

Need help? Check README.md or type help in the bot.


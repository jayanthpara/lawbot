"""
Utility Functions
Helper functions for terminal operations and file handling
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path

# ANSI color codes for terminal
COLORS = {
    'red': '\033[91m',
    'green': '\033[92m',
    'yellow': '\033[93m',
    'blue': '\033[94m',
    'magenta': '\033[95m',
    'cyan': '\033[96m',
    'white': '\033[97m',
    'reset': '\033[0m',
    'bold': '\033[1m',
    'underline': '\033[4m'
}

def print_colored(text, color='white', bold=False):
    """Print colored text to terminal"""
    color_code = COLORS.get(color.lower(), COLORS['white'])
    reset_code = COLORS['reset']
    bold_code = COLORS['bold'] if bold else ''
    
    print(f"{bold_code}{color_code}{text}{reset_code}")

def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def save_conversation(session, memory):
    """Save conversation and memory to files"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    # Create exports directory
    exports_dir = Path('exports')
    exports_dir.mkdir(exist_ok=True)
    
    # Save session
    session_file = exports_dir / f'conversation_{timestamp}.json'
    session.save_session(session_file)
    
    # Save memory summary
    memory_file = exports_dir / f'memory_{timestamp}.txt'
    with open(memory_file, 'w', encoding='utf-8') as f:
        f.write("="*70 + "\n")
        f.write("CASE MEMORY SNAPSHOT\n")
        f.write("="*70 + "\n\n")
        f.write(memory.get_summary())
        f.write("\n\n" + "="*70 + "\n")
        f.write("TIMELINE OF EVENTS\n")
        f.write("="*70 + "\n")
        for event in memory.get_timeline():
            f.write(f"{event}\n")
        f.write("\n" + "="*70 + "\n")
        f.write("EVIDENCE CHECKLIST\n")
        f.write("="*70 + "\n")
        for item in memory.get_evidence_list():
            f.write(f"☐ {item}\n")
    
    return str(session_file)

def load_conversation(filename):
    """Load a saved conversation"""
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def list_saved_sessions():
    """List all saved sessions"""
    sessions_dir = Path('sessions')
    if not sessions_dir.exists():
        return []
    
    sessions = []
    for file in sessions_dir.glob('session_*.json'):
        with open(file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            sessions.append({
                'filename': str(file),
                'session_id': data['metadata']['session_id'],
                'start_time': data['metadata']['start_time'],
                'message_count': data['message_count']
            })
    
    return sorted(sessions, key=lambda x: x['start_time'], reverse=True)

def format_duration(start_time, end_time=None):
    """Format time duration"""
    if end_time is None:
        end_time = datetime.now()
    
    duration = end_time - start_time
    hours = duration.seconds // 3600
    minutes = (duration.seconds % 3600) // 60
    seconds = duration.seconds % 60
    
    if hours > 0:
        return f"{hours}h {minutes}m {seconds}s"
    elif minutes > 0:
        return f"{minutes}m {seconds}s"
    else:
        return f"{seconds}s"

def create_backup():
    """Create backup of all sessions and exports"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_dir = Path(f'backup_{timestamp}')
    backup_dir.mkdir(exist_ok=True)
    
    # Copy sessions
    sessions_dir = Path('sessions')
    if sessions_dir.exists():
        import shutil
        shutil.copytree(sessions_dir, backup_dir / 'sessions', dirs_exist_ok=True)
    
    # Copy exports
    exports_dir = Path('exports')
    if exports_dir.exists():
        import shutil
        shutil.copytree(exports_dir, backup_dir / 'exports', dirs_exist_ok=True)
    
    return str(backup_dir)

def sanitize_filename(filename):
    """Sanitize filename for safe file operations"""
    import re
    # Remove invalid characters
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    # Limit length
    if len(filename) > 200:
        filename = filename[:200]
    return filename

def print_progress_bar(iteration, total, prefix='', suffix='', length=50):
    """Print a progress bar"""
    percent = f"{100 * (iteration / float(total)):.1f}"
    filled_length = int(length * iteration // total)
    bar = '█' * filled_length + '-' * (length - filled_length)
    print(f'\r{prefix} |{bar}| {percent}% {suffix}', end='')
    if iteration == total:
        print()

def validate_input(prompt, validation_func, error_msg="Invalid input. Please try again."):
    """Get and validate user input"""
    while True:
        user_input = input(prompt).strip()
        if validation_func(user_input):
            return user_input
        print_colored(error_msg, 'red')

def confirm_action(message):
    """Ask for user confirmation"""
    response = input(f"{message} (yes/no): ").strip().lower()
    return response in ['yes', 'y']

def display_menu(title, options):
    """Display a menu and get user choice"""
    print_colored(f"\n{title}", 'cyan', bold=True)
    print("=" * len(title))
    
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")
    
    print(f"{len(options) + 1}. Cancel/Back")
    
    choice = validate_input(
        "\nEnter your choice: ",
        lambda x: x.isdigit() and 1 <= int(x) <= len(options) + 1,
        "Please enter a valid option number."
    )
    
    return int(choice)

def wrap_text(text, width=60):
    """Wrap text to specified width"""
    words = text.split()
    lines = []
    current_line = []
    current_length = 0
    
    for word in words:
        if current_length + len(word) + len(current_line) <= width:
            current_line.append(word)
            current_length += len(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
            current_line = [word]
            current_length = len(word)
    
    if current_line:
        lines.append(' '.join(current_line))
    
    return lines

def print_box(text, width=60, color='cyan'):
    """Print text in a box"""
    lines = wrap_text(text, width - 4)
    
    print_colored("╔" + "═" * (width - 2) + "╗", color)
    for line in lines:
        padding = width - len(line) - 4
        print_colored(f"║ {line}{' ' * padding} ║", color)
    print_colored("╚" + "═" * (width - 2) + "╝", color)

def export_to_csv(data, filename):
    """Export data to CSV file"""
    import csv
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        if not data:
            return
        
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

def get_system_info():
    """Get system information"""
    info = {
        'platform': sys.platform,
        'python_version': sys.version,
        'encoding': sys.getdefaultencoding(),
        'cwd': os.getcwd()
    }
    return info

def check_dependencies():
    """Check if all dependencies are available"""
    dependencies = {
        'json': True,
        'datetime': True,
        'pathlib': True,
        're': True
    }
    
    for dep in dependencies:
        try:
            __import__(dep)
            dependencies[dep] = True
        except ImportError:
            dependencies[dep] = False
    
    return dependencies

def print_stats(session, memory):
    """Print session statistics"""
    print_colored("\n📊 SESSION STATISTICS\n", 'cyan', bold=True)
    
    messages = session.get_history()
    user_msgs = [m for m in messages if m['role'] == 'user']
    bot_msgs = [m for m in messages if m['role'] == 'assistant']
    
    print(f"Total Messages: {len(messages)}")
    print(f"User Messages: {len(user_msgs)}")
    print(f"Bot Responses: {len(bot_msgs)}")
    print(f"Duration: {format_duration(session.start_time)}")
    print(f"Session ID: {session.session_id}")
    
    if memory.long_term['issue_type']:
        print(f"Issue Type: {memory.long_term['issue_type']}")
    
    if memory.long_term['urgency']:
        print(f"Urgency: {memory.long_term['urgency']}")
    
    print()
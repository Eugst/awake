Awake

Keep your laptop or PC awake by moving the cursor periodically to prevent sleep mode.

[![Version](https://img.shields.io/badge/version-0.2.1-blue.svg)](https://github.com/eugst/awake/releases)
[![Python](https://img.shields.io/badge/python-3.6%2B-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## Features

- Periodic cursor movement - Moves cursor by 1 pixel at specified intervals
- Shift key presses - Additional system wake-up signals
- Flexible time formats - Support for hours, minutes, seconds (e.g., `2h30m`)
- Smart cursor positioning - Moves based on current screen position
- Session tracking - Shows progress and completion statistics
- Graceful interruption - Clean exit with Ctrl+C

## Installation

### Option 1: Using Virtual Environment (Recommended)

The easiest way to run Awake without installing dependencies globally:

**On macOS/Linux:**
```bash
# Clone the repository
git clone https://github.com/eugst/awake.git
cd awake

# Run setup script (creates venv and installs dependencies)
./setup.sh

# Use the convenient run script
./run.sh --help
./run.sh -p 2h -t 60
```

**On Windows:**
```cmd
# Clone the repository
git clone https://github.com/eugst/awake.git
cd awake

# Run setup script (creates venv and installs dependencies)
setup.bat

# Use the convenient run script
run.bat --help
run.bat -p 2h -t 60
```

The setup script creates a virtual environment and installs all dependencies inside it, so nothing is installed on your system globally.

### Option 2: Homebrew (macOS only)

```bash
# Add the tap
brew tap eugst/awake

# Install
brew install awake

# Use immediately
awake --help
```

### Option 3: Manual Installation

```bash
# Clone the repository
git clone https://github.com/eugst/awake.git
cd awake

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt

# Run
python awake.py --help
```

## Usage

### Basic Examples

```bash
# Keep awake for 8 hours with 100-second intervals (default)
awake

# Keep awake for 2 hours
awake -p 2h

# Keep awake with 30-second intervals
awake -t 30

# Keep awake for 1.5 hours with 60-second intervals
awake -p 1h30m -t 60

# Short meeting (30 minutes, 15-second intervals)
awake -p 30m -t 15
```

### Advanced Examples

```bash
# Long work session
awake -p 10h -t 120

# Presentation mode (frequent movements)
awake -p 45m -t 10

# Overnight download
awake -p 12h -t 300
```

### Time Format Options

| Format | Description | Example |
|--------|-------------|---------|
| `2h` | 2 hours | `awake -p 2h` |
| `30m` | 30 minutes | `awake -p 30m` |
| `45s` | 45 seconds | `awake -p 45s` |
| `1h30m` | 1 hour 30 minutes | `awake -p 1h30m` |
| `90` | 90 hours (number defaults to hours) | `awake -p 90` |

### Legacy Support

The old positional argument format still works:

```bash
awake 50  # 50-second intervals, 8-hour duration
```

## Command Line Options

```
Usage: awake [-h] [-t TIMEOUT] [-p PERIOD] [-v]

Keep your computer awake by moving the cursor periodically

Options:
  -h, --help            Show help message and exit
  -t, --timeout TIMEOUT
                        Timeout between cursor movements in seconds (default: 100)
  -p, --period PERIOD   Total period to keep system awake (default: 8h)
                        Format: 2h, 30m, 1h30m, etc.
  -v, --version         Show version number and exit
```

## Sample Output

```
Awake - Keep Your Computer Awake
Version: 0.2.1
==================================================
Movement interval: 100 seconds
Total duration: 2h (2h)
Will stop at: 15:30:45
Screen size: 1920x1080
==================================================
System is now being kept awake...
Press Ctrl+C to stop early

Wake-up #1 at 13:32:25 (remaining: 1h 58m 20s)
Wake-up #2 at 13:34:05 (remaining: 1h 56m 40s)
...
Awake session completed successfully!
Total movements made: 72
Total runtime: 2h
System can now go to sleep normally
```

## System Requirements

- Python 3.6 or higher
- PyAutoGUI library (installed automatically by setup script)
- macOS, Windows, or Linux with GUI support
- Screen access permissions (macOS may prompt for accessibility permissions)

### macOS Permissions

When first running on macOS, you may need to grant accessibility permissions:

1. Go to **System Preferences** → **Security & Privacy** → **Privacy**
2. Click **Accessibility** in the left sidebar
3. Add **Terminal** or your terminal application
4. Restart the terminal and try again

## Development

### Running from Source

```bash
git clone https://github.com/eugst/awake.git
cd awake

# Setup virtual environment
./setup.sh  # or setup.bat on Windows

# Run with venv
./run.sh --help  # or run.bat --help on Windows
```

### Creating a Release

```bash
# Tag a new version
git tag v0.2.0
git push origin v0.2.0

# The Homebrew formula will automatically use the latest release
```

## Use Cases

- Long downloads or uploads
- Presentations or demos
- Remote work sessions
- Preventing screen savers during monitoring
- Video calls or streaming
- Build or deployment processes
- Data processing tasks

## FAQ

### Q: Why does the cursor move?
A: The script moves the cursor by just 1 pixel to signal user activity to the operating system, preventing sleep mode.

### Q: Can I stop it early?
A: Yes! Press `Ctrl+C` at any time to stop the script gracefully.

### Q: Does it work on all operating systems?
A: Yes, it works on macOS, Windows, and Linux systems with GUI support.

### Q: Will it interfere with my work?
A: The cursor movement is minimal (1 pixel) and shouldn't interfere with normal computer use.

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Support

- Issues: [GitHub Issues](https://github.com/eugst/awake/issues)
- Discussions: [GitHub Discussions](https://github.com/eugst/awake/discussions)

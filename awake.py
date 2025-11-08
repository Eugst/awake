#!/usr/bin/env python3
"""
Awake - Keep your computer awake by moving the cursor periodically
"""

__version__ = "0.2.1"

import pyautogui
import time
import sys
import signal
import argparse
from datetime import datetime, timedelta

pyautogui.FAILSAFE = False

def signal_handler(sig, frame):
    print('\n[INTERRUPTED] Stopped by user (Ctrl+C)')
    print('System can now go to sleep normally')
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

def parse_time_duration(duration_str):
    """
    Parse time duration strings into seconds.

    Supports formats like:
    - '2h' -> 2 hours
    - '30m' -> 30 minutes
    - '45s' -> 45 seconds
    - '1h30m' -> 1 hour 30 minutes
    - '90' -> 90 hours (plain numbers default to hours)

    Returns the total duration in seconds, defaulting to 8 hours if parsing fails.
    """
    if duration_str.isdigit():
        return int(duration_str) * 3600

    duration_str = duration_str.lower()
    total = 0

    if 'h' in duration_str:
        parts = duration_str.split('h')
        try:
            total += int(parts[0]) * 3600
        except ValueError:
            pass
        duration_str = parts[1] if len(parts) > 1 else ''

    if 'm' in duration_str:
        parts = duration_str.split('m')
        try:
            total += int(parts[0]) * 60
        except ValueError:
            pass
        duration_str = parts[1] if len(parts) > 1 else ''

    if 's' in duration_str:
        parts = duration_str.split('s')
        try:
            total += int(parts[0])
        except ValueError:
            pass

    return total if total > 0 else 8 * 3600

def format_duration(seconds):
    """Convert seconds to a human-readable duration string like '2h 30m 15s'"""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60

    parts = []
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0:
        parts.append(f"{minutes}m")
    if secs > 0:
        parts.append(f"{secs}s")

    return " ".join(parts) if parts else "0s"

def main():
    parser = argparse.ArgumentParser(
        description="Keep your computer awake by moving the cursor periodically",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  awake                    # Run for 8 hours with 100 second intervals
  awake -t 30              # Run for 8 hours with 30 second intervals
  awake -p 2h              # Run for 2 hours with default intervals
  awake -p 1h30m -t 60     # Run for 1.5 hours with 60 second intervals
  awake -p 30m -t 15       # Run for 30 minutes with 15 second intervals

Duration formats:
  2h       = 2 hours
  30m      = 30 minutes
  45s      = 45 seconds
  1h30m    = 1 hour 30 minutes
  90       = 90 hours (number defaults to hours)
        """
    )

    parser.add_argument(
        '-t', '--timeout',
        type=int,
        default=100,
        help='Timeout between cursor movements in seconds (default: 100)'
    )

    parser.add_argument(
        '-p', '--period',
        type=str,
        default='8h',
        help='Total period to keep system awake (default: 8h). Format: 2h, 30m, 1h30m, etc.'
    )

    parser.add_argument(
        '-v', '--version',
        action='version',
        version=f'awake {__version__}'
    )

    # For backward compatibility, accept positional timeout argument
    parser.add_argument(
        'legacy_timeout',
        nargs='?',
        type=int,
        help=argparse.SUPPRESS  # Hide from help
    )

    args = parser.parse_args()

    # Handle legacy positional argument
    if args.legacy_timeout is not None:
        timeout_seconds = args.legacy_timeout
        if timeout_seconds < 1:
            timeout_seconds = 100
    else:
        timeout_seconds = args.timeout

    # Parse period duration
    period_seconds = parse_time_duration(args.period)

    # Display startup information
    print("Awake - Keep Your Computer Awake")
    print(f"Version: {__version__}")
    print("=" * 50)
    print(f"Movement interval: {timeout_seconds} seconds")
    print(f"Total duration: {format_duration(period_seconds)} ({args.period})")
    print(f"Will stop at: {(datetime.now() + timedelta(seconds=period_seconds)).strftime('%H:%M:%S')}")
    print(f"Screen size: {pyautogui.size()[0]}x{pyautogui.size()[1]}")
    print("=" * 50)
    print("System is now being kept awake...")
    print("Press Ctrl+C to stop early")
    print()

    screen_width, screen_height = pyautogui.size()
    start_time = time.time()
    movement_count = 0

    try:
        while True:
            time.sleep(timeout_seconds)

            elapsed = time.time() - start_time
            if elapsed >= period_seconds:
                break

            current_x, current_y = pyautogui.position()

            # Move cursor 1 pixel toward the center to avoid hitting screen edges
            offset_x = -1 if current_x > screen_width / 2 else 1
            offset_y = -1 if current_y > screen_height / 2 else 1

            pyautogui.moveTo(current_x + offset_x, current_y + offset_y)

            # Send shift key presses as an additional wake signal
            for _ in range(3):
                pyautogui.press("shift")

            movement_count += 1
            time_left = period_seconds - elapsed

            print(f"Wake-up #{movement_count} at {datetime.now().strftime('%H:%M:%S')} "
                  f"(remaining: {format_duration(int(time_left))})")

    except KeyboardInterrupt:
        signal_handler(signal.SIGINT, None)

    # Normal completion
    print()
    print("Awake session completed successfully!")
    print(f"Total movements made: {movement_count}")
    print(f"Total runtime: {format_duration(int(time.time() - start_time))}")
    print("System can now go to sleep normally")

if __name__ == "__main__":
    main()

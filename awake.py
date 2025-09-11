#!/usr/bin/env python3
"""
Awake - Keep your computer awake by moving the cursor periodically
"""

__version__ = "0.2.0"

import pyautogui
import time
import sys
import signal
import argparse
from datetime import datetime, timedelta

pyautogui.FAILSAFE = False

def signal_handler(sig, frame):
    print('\n🛑 Interrupted by user (Ctrl+C)')
    print('💤 System can now go to sleep normally')
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

def parse_time_duration(duration_str):
    """Parse time duration string like '2h', '30m', '45s', '1h30m'"""
    if duration_str.isdigit():
        return int(duration_str) * 3600  # Default to hours if just number

    duration_str = duration_str.lower()
    total_seconds = 0

    # Parse hours
    if 'h' in duration_str:
        hours_part = duration_str.split('h')[0]
        try:
            total_seconds += int(hours_part) * 3600
        except ValueError:
            pass
        duration_str = duration_str.split('h')[1] if 'h' in duration_str else ''

    # Parse minutes
    if 'm' in duration_str:
        minutes_part = duration_str.split('m')[0]
        try:
            total_seconds += int(minutes_part) * 60
        except ValueError:
            pass
        duration_str = duration_str.split('m')[1] if 'm' in duration_str else ''

    # Parse seconds
    if 's' in duration_str:
        seconds_part = duration_str.split('s')[0]
        try:
            total_seconds += int(seconds_part)
        except ValueError:
            pass

    return total_seconds if total_seconds > 0 else 8 * 3600  # Default 8 hours

def format_duration(seconds):
    """Format seconds into human readable duration"""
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
    print("🔋 Awake - Keep Your Computer Awake")
    print(f"📊 Version: {__version__}")
    print("=" * 50)
    print(f"⏱️  Movement interval: {timeout_seconds} seconds")
    print(f"⏳ Total duration: {format_duration(period_seconds)} ({args.period})")
    print(f"🏁 Will stop at: {(datetime.now() + timedelta(seconds=period_seconds)).strftime('%H:%M:%S')}")
    print(f"🖱️  Screen size: {pyautogui.size()[0]}x{pyautogui.size()[1]}")
    print("=" * 50)
    print("✅ System is now being kept awake...")
    print("🛑 Press Ctrl+C to stop early")
    print()

    screen_width, screen_height = pyautogui.size()
    start_time = time.time()
    movement_count = 0

    try:
        while True:
            time.sleep(timeout_seconds)

            # Check if we've exceeded the period
            elapsed_time = time.time() - start_time
            if elapsed_time >= period_seconds:
                break

            # Move cursor by 1 pixel
            current_x, current_y = pyautogui.position()

            # Determine movement direction based on current position
            move_x = -1 if current_x > screen_width / 2 else 1
            move_y = -1 if current_y > screen_height / 2 else 1

            # Move cursor
            pyautogui.moveTo(current_x + move_x, current_y + move_y)

            # Press shift key 3 times to ensure system stays awake
            for _ in range(3):
                pyautogui.press("shift")

            movement_count += 1
            remaining_time = period_seconds - elapsed_time

            print(f"⚡ Wake-up #{movement_count} at {datetime.now().strftime('%H:%M:%S')} "
                  f"(remaining: {format_duration(int(remaining_time))})")

    except KeyboardInterrupt:
        signal_handler(signal.SIGINT, None)

    # Normal completion
    print()
    print("✅ Awake session completed successfully!")
    print(f"📈 Total movements made: {movement_count}")
    print(f"⏱️  Total runtime: {format_duration(int(time.time() - start_time))}")
    print("💤 System can now go to sleep normally")

if __name__ == "__main__":
    main()

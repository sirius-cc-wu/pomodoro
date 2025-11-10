import time
import sys
import argparse

def countdown(minutes):
    """Counts down from a given number of minutes."""
    seconds = minutes * 60
    while seconds > 0:
        mins, secs = divmod(seconds, 60)
        timer = f'{int(mins):02d}:{int(secs):02d}'
        sys.stdout.write(timer + '\r')
        sys.stdout.flush()
        time.sleep(1)
        seconds -= 1
    sys.stdout.write(' ' * len(timer) + '\r') # Clear the line

def main():
    """Main function to run the Pomodoro timer."""
    parser = argparse.ArgumentParser(description="A simple command-line Pomodoro timer.")
    parser.add_argument('-w', '--work', type=float, default=25, help="Duration of the work session in minutes.")
    parser.add_argument('-p', '--pause', type=float, default=5, help="Duration of the pause session in minutes.")
    args = parser.parse_args()

    try:
        print(f"Starting {args.work}-minute work session...")
        countdown(args.work)
        print("Work session finished!")

        print(f"\nStarting {args.pause}-minute pause session...")
        countdown(args.pause)
        print("Pause session finished!")

        print("\nPomodoro cycle complete.")
    except KeyboardInterrupt:
        print("\nTimer interrupted. Exiting.")
        sys.exit(0)

if __name__ == "__main__":
    main()

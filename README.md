# Command-Line Pomodoro Timer

A simple and customizable command-line Pomodoro timer written in Python. This tool helps you manage focused work sessions and short breaks directly from your terminal.

## Features

-   **Configurable Durations**: Set custom work and pause times using command-line arguments.
-   **Real-time Countdown**: Displays the remaining time in `MM:SS` format.
-   **Session Notifications**: Provides clear messages for the start and end of work and pause sessions.
-   **Clean Exit**: Terminates automatically after one complete Pomodoro cycle.

## Prerequisites

-   Python 3.11+
-   `pytest` (for running tests)

## Installation

1.  **Clone the repository** (if you haven't already):
    ```bash
    git clone <repository_url>
    cd pomodoro
    ```
    (Replace `<repository_url>` with the actual URL of your repository.)

2.  **Create and activate a Python virtual environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run the Pomodoro timer, navigate to the project's root directory and execute the `pomodoro.py` script.

-   **Default 25/5 minute cycle**:
    ```bash
    ./pomodoro.py
    ```

-   **Custom durations** (e.g., 1 minute work, 30 seconds pause):
    ```bash
    ./pomodoro.py --work 1 --pause 0.5
    ```
    (Durations are in minutes; fractions are allowed for seconds.)

-   **Interrupting the timer**:
    Press `Ctrl+C` at any time to stop the timer and exit the application.

## Running Tests

To ensure everything is working correctly, you can run the unit tests using `pytest`:

1.  **Activate your virtual environment** (if not already active).
2.  **Run pytest from the project root**:
    ```bash
    pytest
    ```

## Contributing

Feel free to fork the repository, make improvements, and submit pull requests.

## License

This project is open-source and available under the [MIT License](LICENSE).

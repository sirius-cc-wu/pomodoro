# Quickstart: Command-Line Pomodoro Timer

This guide explains how to run the Pomodoro timer application and its tests.

## Prerequisites

- Python 3.11+
- `pytest` for running tests (`pip install pytest`)

## Running the Application

1.  Navigate to the root of the project directory.
2.  Run the application using the Python interpreter:

    ```bash
    python pomodoro.py
    ```

3.  The timer will start automatically. It will run a 25-minute work session followed by a 5-minute break session and then exit.
4.  To stop the timer at any time, press `Ctrl+C`.

## Running Tests

1.  Navigate to the root of the project directory.
2.  Run the tests using `pytest`:

    ```bash
    pytest
    ```

3.  All tests should pass.

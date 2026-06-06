# Time Calculator

A simple and idiot Python tool for adding time values in different formats and keeping a running total.

## Features

* Supports the following time formats:

  * `HH:MM:SS` (hours:minutes:seconds)
  * `MM:SS` (minutes:seconds)
  * `SS` (seconds)
* Automatically adds entered values.
* Displays the accumulated total at any time.
* Allows resetting the accumulator.
* Shows the final total when the program exits.

## Usage Example

```text
==================================================
TIME CALCULATOR
==================================================

> 01:30:44
Added: 01:30:44 | Total: 01:30:44

> 13:09
Added: 00:13:09 | Total: 01:43:53

> 10
Added: 00:00:10 | Total: 01:44:03

> total
Accumulated total: 01:44:03

> reset
Total reset.

> exit

Final total: 00:00:00
```

## Requirements

* Python 3.6 or higher

## Installation

Clone the repository:

```bash
git clone https://github.com/Gabrick75/calctime.git
cd calctime
```

## Running the Program

Execute the script:

```bash
python3 calctime.py
```

or

```bash
python3 time_calculator.py
```

## Available Commands

* `total` → Displays the accumulated total.
* `reset` → Resets the accumulator to zero.
* `exit` → Closes the program.

## Project Structure

```text
time-calculator/
├── time_calculator.py
└── README.md
```

## How It Works

The program converts each input value into seconds, adds it to an internal accumulator, and displays the result formatted as `HH:MM:SS`.

### Supported Conversions

| Input    | Result       |
| -------- | ------------ |
| 01:30:44 | 5444 seconds |
| 13:09    | 789 seconds  |
| 10       | 10 seconds   |

## License

This project is licensed under the MIT License.


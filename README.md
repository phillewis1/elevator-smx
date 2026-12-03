# Elevator Project
This repository was created as a project for a job interview at SMX. I opted to use Python as my programming language since the job heavily utilizes Python.

## Python Version
3.15.2

## Instructions from employer
Elevator Project:

- Provide code that simulates an elevator. You are free to use any language.

- Upload the completed project to GitHub (public) for discussion during interview.

- Document all assumptions and any features that weren't implemented.

- The result should be an executable, or script, that can be run with the following inputs and generate the following outputs.

  - Inputs: [list of floors to visit] (e.g. elevator start=12 floor=2,9,1,32)

  - Outputs: [total travel time, floors visited in order] (e.g. 560 12,2,9,1,32)

  - Program Constants: Single floor travel time: 10

Submission Instructions:

Once your project is complete, please upload it to GitHub and send me the link by the day prior to your scheduled interview. This will allow the team enough time to review your project.

## Assumptions made
- The user will run this script in a terminal on a machine where `python3` is installed.
- The user will provide any number of floors with no maximum range of floors.
- The user will provide the starting floor.
- There are no floors below 1 (No basement, etc); every floor is a positive integer.
- The floors will be visited in the order provided by the user.
- There is no stop time on each floor visited.

## Instructions for use
This script was built to be as flexible as possible. The user may pass arguments into the script for:

| Argument | Flag | Data Type |
| -------- | ---- | --------- |
| Starting floor | --start | integer |
| Floors to visit | --floors | comma seperated integers |
| Travel time per floor | --seconds-per-floor | integer |

If these values are ommited when running the command, the script will ask the user to input values for `start` and `floors`. If not specified by the user, the travel time per floor will default to `10`.

## Not Implemented
- Stop time for floors visited
- Slow down time when approaching a floor to be visited
- Optimizing travel time

## Steps
1. Clone this repo (or copy the contents of `elevator.py` into a local file with the same name):
```
git clone git@github.com:phillewis1/elevator-smx.git
```
2. Change into the directory (if not already in it):
```
cd elevator-smx
```
3. Run the script:
```
python3 elevator.py
```
4. If the user would like to provide starting values when running the command, simply pass arguments with the command:
```
python3 elevator.py --start 12 --seconds-per-floor 10 --floors 2,9,1,32
```
5. If arguments are not provided when running the script, the user will be asked to input values. If the values are not entered correctly (letters, decimals, negative values), the program will tell the user what is wrong and ask them to re-enter the value.

6. The program will print to the console the result.

## Testing
Unit tests are provided in `test_elevator.py`. To run them, install `pytest` first:

```
python3 -m pip install pytest
```

Then, simply run:
```
pytest
```

This file tests the functions and that bad inputs raise errors. In order to manually test this script, simply run the script with various inputs.
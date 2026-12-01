# Elevator Project
This repository was created as a project for a job interview at SMX. I opted to use Python as my programming language since the job heavily utilizes Python.

### Python Version
3.15.2

### Instructions from employer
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
- The user will provide the starting floor. If none is provided, the elevator will start at floor 1.
- There are no floors below 1 (No basement, etc); every floor is a positive integer.
- The floors will be visited in the order provided by the user.

### Instructions for use
1. Clone this repo (or copy the contents of `elevator.py` into a local file with the same name):
`git clone git@github.com:phillewis1/elevator-smx.git`
2. Change into the directory (if not already in it):
`cd elevator-smx`
3. Run the script:
`python3 elevator.py`
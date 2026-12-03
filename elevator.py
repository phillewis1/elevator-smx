#!/usr/bin/env python3
import argparse

def positive_int(input_value):
  try:
    value = int(input_value)
  except ValueError:
    raise argparse.ArgumentTypeError(f'{input_value} must be a whole number')
  if value <= 0:
    raise argparse.ArgumentTypeError('must be greater than 0')
  return value

def floor_list(input_value):
  parts = [part.strip() for part in input_value.split(',')]
  if not parts or any(part == '' for part in parts):
    raise argparse.ArgumentTypeError('floors should be comma separted values with no empty entries (ex. 7,2,12)')
  return [positive_int(part) for part in parts]

def prompt(message, parser_fun):
  while True:
    raw = input(message)
    try:
      return parser_fun(raw)
    except argparse.ArgumentTypeError as e:
      print(f'Invalid input: {e}')

def main():
  parser = argparse.ArgumentParser(description='Elevator travel time calculator')
  parser.add_argument('--start', type=positive_int)
  parser.add_argument('--floors', type=floor_list)
  parser.add_argument('--seconds-per-floor', type=positive_int)

  args = parser.parse_args()
  start_prompt_msg = 'Starting floor: '
  floors_prompt_msg = 'Floors to visit: '

  start = args.start
  if start is None:
    start = prompt(start_prompt_msg, positive_int)

  floors = args.floors
  if floors is None:
    floors = prompt(floors_prompt_msg, floor_list)

  seconds_per_floor = args.seconds_per_floor
  if seconds_per_floor is None:
    seconds_per_floor = 10

  print(f'{start}: starting floor')
  print(f'{floors}: floors visited')
  print(f'{seconds_per_floor}: seconds per floor')


if __name__ == "__main__":
  main()
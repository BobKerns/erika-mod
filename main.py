#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "click",
#     "numpy",
#     "pandas",
# ]
# ///
import numpy as np
import pandas as pd
import math;

def normalize_vec(v):
  return v / np.linalg.norm(v)

def time_of_year(t):
  direction = math.sin(12 * math.pi * t)
  if direction > 1:
     a = [1, 0.0, 0.0, 0.0, 0.0]
     b = [4.0 * abs(direction), 0, 0.0, 0.0, 0.0]
     c = [3.0 * abs(direction), 4.0 * abs(direction), 0, 0.0, 0.0]
     d = [2.0 * abs(direction), 3.0 * abs(direction), 4.0 * abs(direction), 0, 0.0]
     e = [1.0 * abs(direction), 2.0 * abs(direction), 3.0 * abs(direction), 4.0 * abs(direction), 0]
  else:
    a = [0, 4.0 * abs(direction), 3.0 * abs(direction), 2.0 * abs(direction), 1.0 * abs(direction)]
    b = [0.0, 0, 4.0 * abs(direction), 3.0 * abs(direction), 2.0 * abs(direction)]
    c = [0.0, 0.0, 0, 4.0 * abs(direction), 3.0 * abs(direction)]
    d = [0.0, 0.0, 0.0, 0, 4.0 * abs(direction)]
    e = [0.0, 0.0, 0.0, 0.0, 1]

  return np.matrix([normalize_vec(a), normalize_vec(b), normalize_vec(c), normalize_vec(d), normalize_vec(e)])

def do_the_thing(n):
  start = np.array([20.0, 20.0, 20.0, 20.0, 20.0])

  sum = start
  for t in range(1, n):
    sum @= time_of_year(t)

  print(sum)


do_the_thing(2)

if __name__ == "__main__":
    import click
    @click.command()
    @click.argument("n", default=2)
    def main(n):
        do_the_thing(n)
    main()

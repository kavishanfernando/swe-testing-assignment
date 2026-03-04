# Quick-Calc (PyTest Edition)

A small Python calculator that supports basic arithmetic and includes automated tests using **pytest**.

## What it can do
- Add / subtract / multiply / divide
- Reset using `clear()`
- Prevent division by zero

## Setup
Install dependencies:

pip3 install -r requirements.txt

## Run tests
python3 -m pytest

## Notes on the testing framework
This project uses **pytest** because it keeps tests short and readable, and it provides helpful output when a test fails.

Python’s built-in `unittest` is also common, but it usually needs more boilerplate (more code) to do the same work.
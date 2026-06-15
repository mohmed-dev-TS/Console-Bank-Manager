# Bank Console Application

## Description
This project contains a simple Python banking application that manages client accounts and administrator accounts.

- `bank.py` implements login logic, account manipulation, and file management.
- `users.txt` stores client account information.
- `admins.txt` stores administrator account information.

## Main Features

- Login for clients or administrators using username and password.
- Create a new client account.
- Add or withdraw money from an account.
- Display account information.
- Delete your own account.
- For administrators:
  - Search for an account by name.
  - Delete other accounts.
  - Create new clients and administrators.

## Code Structure

- `client`: class to handle client actions.
- `admin`: class derived from `client` with extra administrator privileges.
- `init()`: loads data from `users.txt` and `admins.txt` into memory.
- `reinit()`: writes in-memory data back to the files.
- `addclient()` and `addadmin()`: functions to create new accounts.
- The main loop handles the console user interface.

## Requirements

- Python 3.x
- The files `users.txt` and `admins.txt` must exist in the same folder as `bank.py`.

## Usage

1. Open a terminal in the project folder.
2. Run `python bank.py`.
3. Follow the instructions shown in the console.

## Author

TASTAOUTE Mohamed

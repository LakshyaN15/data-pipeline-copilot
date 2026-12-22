# Python Virtual Environments

## What is a Virtual Environment?

A virtual environment is an isolated Python environment
that maintains project-specific packages and dependencies.

## Why Do We Need Virtual Environments?

Different projects may require different versions of
the same library.

Example:

Project A requires NumPy 1.26.4.
Project B requires NumPy 2.2.0.

Installing both versions in the same Python environment
can create dependency conflicts.

Virtual environments allow each project to maintain
its own dependencies independently.

## Benefits

- Dependency isolation
- Prevention of version conflicts
- Cleaner global Python environment
- Reproducible development environments
- Easier collaboration

## Creating a Virtual Environment

```bash
python -m venv .venv
```

Command breakdown:

- python: Executes the Python interpreter.
- -m: Executes a Python module.
- venv: Python's built-in virtual environment module.
- .venv: Name of the environment directory.

## Activating a Virtual Environment

### Windows CMD

```cmd
.venv\Scripts\activate
```

### macOS/Linux

```bash
source .venv/bin/activate
```

Activation temporarily modifies the terminal's PATH
so that Python and pip resolve to the virtual
environment first.

## Deactivating a Virtual Environment

```bash
deactivate
```

Restores the previous terminal environment.
It does not delete the virtual environment.

## Virtual Environment Structure

.venv/
    Include/
    Lib/
        site-packages/
    Scripts/
    pyvenv.cfg

This is the typical Windows directory structure.

site-packages contains installed third-party libraries.

## Package Management

Install a package:

```bash
pip install pandas
```

List installed packages:

```bash
pip list
```

Display installed package versions:

```bash
pip freeze
```

Export dependencies:

```bash
pip freeze > requirements.txt
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## What is requirements.txt?

A dependency specification file containing packages
required by a Python project.

Example:

pandas==2.2.3
numpy==2.2.0

The versions above are illustrative examples.

## Virtual Environment vs Virtual Machine

A virtual environment isolates Python dependencies.

A virtual machine provides an isolated computing
environment with its own operating system.

## Best Practices

- Create a separate environment for each project.
- Do not commit virtual environments to GitHub.
- Track required dependencies in requirements.txt.
- Verify which Python interpreter is being used.
- Avoid installing unnecessary packages globally.

## Interview Questions

Q: Why do we use virtual environments?
A: To isolate project dependencies and avoid conflicts.

Q: Does activation install Python packages?
A: No. It changes which environment the terminal uses.

Q: Does deactivation delete installed packages?
A: No.

Q: Should .venv be uploaded to GitHub?
A: No. Dependency specifications should be shared instead.
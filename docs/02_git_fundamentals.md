# Git Fundamentals

## What is Version Control?

Version control is a system for recording and managing
changes to files over time.

## What is Git?

Git is a distributed version control system that
tracks changes to source code and maintains a history
of development.

## Why Use Git?

- Track code changes.
- Restore previous versions.
- Collaborate with developers.
- Develop features independently.
- Maintain accountability and development history.

## Git vs GitHub

Git is a version control system.

GitHub is an online platform that hosts Git repositories
and provides collaboration, code reviews, pull requests
and CI/CD capabilities.

Git can operate without GitHub or internet access.

## Initializing a Repository

```bash
git init
```

Creates a hidden .git directory containing repository
metadata and version history.

## Checking Repository Status

```bash
git status
```

Displays the current branch and the status of files
in the working directory and staging area.

## The Three Areas of Git

### Working Directory

Contains the files being created or modified.

### Staging Area

Contains selected changes intended for the next commit.

### Local Repository

Stores committed snapshots and version history.

Workflow:

Working Directory -> Staging Area -> Local Repository
                  git add          git commit

## File States

### Untracked

A file Git has not started tracking.

### Modified

A tracked file with changes that have not been staged.

### Staged

Changes selected for the next commit.

### Committed

Changes recorded in the local repository.

## Gitignore

.gitignore specifies which untracked files and
directories Git should ignore.

Examples:

- Virtual environments
- Python cache files
- Secret configuration files
- Generated databases
- Log files

Adding an already tracked file to .gitignore does
not automatically remove it from Git tracking.

## Git Branches

A branch is a movable reference to a commit.

Rename the current branch:

```bash
git branch -M main
```

## Staging Files

Stage a specific file:

```bash
git add filename.py
```

Stage changes within the current directory:

```bash
git add .
```

## Creating a Commit

```bash
git commit -m "commit message"
```

A commit records a snapshot of staged changes and
includes a unique identifier, author information,
timestamp and commit message.

## Viewing Commit History

```bash
git log --oneline
```

Displays a concise history of commits.

## Conventional Commits

A commonly used convention for meaningful commit messages.

Format:

<type>: <description>

Types:

- feat: New functionality
- fix: Bug correction
- docs: Documentation changes
- test: Testing changes
- refactor: Code restructuring
- chore: Maintenance or setup
- perf: Performance improvements
- ci: CI/CD configuration changes

Examples:

feat: generate synthetic order data
fix: handle duplicate order records
test: add data validation tests

## Empty Directories

Git tracks files, not empty directories.

A placeholder file such as .gitkeep can be added
to preserve an otherwise empty directory.

.gitkeep is a naming convention, not a built-in
Git feature.

## Interview Questions

Q: What is the difference between Git and GitHub?
A: Git tracks versions locally, while GitHub hosts
repositories and supports collaboration.

Q: What is the difference between git add and git commit?
A: git add stages changes; git commit records them.

Q: Can Git work offline?
A: Yes, local Git operations work offline.

Q: Does git commit upload files to GitHub?
A: No. git push transfers commits to a remote repository.
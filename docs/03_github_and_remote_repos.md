# GitHub and Remote Repositories

## Local Repository

A Git repository stored on the developer's computer.

It contains source code, commits and development history.

## Remote Repository

A Git repository accessible through another location,
usually a server or hosting platform such as GitHub.

## Origin

Origin is the conventional name given to the primary
remote repository.

It is not a reserved Git keyword.

## Adding a Remote Repository

```bash
git remote add origin <repository-url>
```

Connects a local repository to a remote repository.

## Viewing Remote Connections

```bash
git remote -v
```

Displays configured remote names and URLs.

## Git Push

```bash
git push -u origin main
```

Uploads local commits and establishes upstream tracking
between the local main branch and the remote main branch.

Subsequent pushes can generally use:

```bash
git push
```

## Git Fetch

```bash
git fetch
```

Downloads remote updates without integrating them into
the current working branch.

## Git Pull

```bash
git pull
```

Fetches remote changes and integrates them into the
current branch according to the configured strategy.

## Git Clone

```bash
git clone <repository-url>
```

Creates a local copy of an existing repository,
including its version history.

## Complete Development Workflow

1. Modify files.
2. Review changes using git status and git diff.
3. Stage changes using git add.
4. Record changes using git commit.
5. Upload commits using git push.

## Security Best Practices

Never commit:

- API keys
- Passwords
- Access tokens
- Database credentials
- Proprietary company code
- Confidential customer data

Store secrets in environment variables and exclude
local secret files using .gitignore.
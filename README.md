# Django Expense Tracker

This is an expense tracker app for Django.


## Features

> TODO


## Quickstart 🚀

> TODO


## Repository Structure 📐

```md
django-expense-tracker/
├── expense_tracker/              
│   ├── migrations/
│   ├── static/expense_tracker/
│   ├── templates/expense_tracker/
│   ├── admin.py  
│   ├── apps.py               
│   ├── models.py
│   ├── tests.py
│   ├── urls.py    
│   └── views.py
├── example_project/          # Test project
│   ├── example_project/
|   |   ├── settings.py
|   |   └── urls.py
│   ├── .env.example           
│   └── manage.py
├── docs/   
├── tests/                    
├── .github/workflows/        # GitHub Actions
│   └── publish-to-pypi.yml
├── LICENSE                   
├── MANIFEST.in               
├── pyproject.toml            
├── CHANGELOG.md
├── requirements.txt
└── README.md
```

> TODO


## Release Process 🆕

This repository is distributed via PyPI. It uses semantic versioning for release management.
Below, you find the process for creating a new release.

### Prerequisites

- [ ] All tests passing.
- [ ] Documentation updated.
- [ ] CHANGELOG.md updated.
- [ ] PyPI Trusted Publisher configured.

### Steps

To create a new release, follow these steps:

1. **Prepare Release**
```bash
git checkout main
git pull origin main
git merge dev  # merge introduced changes
```

2. **Version Bump**
```bash
# Preview changes
bumpver update --patch --dry  # or --minor --major

# Apply changes
bumpver update --patch
```

This will (a) update the version numbers in the places specified in the `pyproject.toml` file and (b)create a new commit with the updated files and (c) tag the new commit.

The current setup follows [semantic versioning](https://semver.org/):
- `--patch`: Bug fixes (1.0.0 → 1.0.1)
- `--minor`: New features, backward compatible (1.0.0 → 1.1.0)  
- `--major`: Breaking changes (1.0.0 → 2.0.0)

3. **Push and Deploy**
```bash
git push origin main --tags
```
This will trigger the GitHub Action to compile the package and publish to PyPI.


4. **Sync Development Branch**
```bash
git checkout dev
git merge main
git push origin dev
```


## License

This template is released under the MIT License (MIT). See `LICENSE` file for details.

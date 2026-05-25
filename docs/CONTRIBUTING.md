# Contributing to Shortest Path Router

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing.

## Code of Conduct

Please review our [Code of Conduct](CODE_OF_CONDUCT.md) before contributing.

## How to Contribute

### Reporting Issues

Found a bug? Please open an issue with:

1. **Clear title and description**
2. **Steps to reproduce**
3. **Expected vs actual behavior**
4. **QGIS version and OS**
5. **Error messages or logs**
6. **Screenshots if applicable**

```markdown
## Bug Report: [Title]

**QGIS Version:** 3.28 LTR  
**Operating System:** Windows 10  
**Python Version:** 3.9

**Steps to Reproduce:**
1. Open QGIS
2. Load roads shapefile
3. ...

**Expected Behavior:**
Route should be calculated

**Actual Behavior:**
Error: ...

**Error Log:**
```
error text
```
```

### Feature Requests

Have an idea? Submit a feature request:

```markdown
## Feature Request: [Title]

**Use Case:**
Why do you need this?

**Proposed Solution:**
How would it work?

**Alternatives:**
Any workarounds?

**Additional Context:**
Any other details?
```

### Contributing Code

#### Setup Development Environment

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/shortest-path-router.git
   cd shortest-path-router
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. **Install development dependencies**
   ```bash
   pip install -r requirements-dev.txt
   ```

4. **Create feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

#### Code Style

We use:
- **Black** for code formatting (line length: 88)
- **isort** for import sorting
- **flake8** for linting
- **mypy** for type checking

Run before committing:
```bash
black shortest_path_router/
isort shortest_path_router/
flake8 shortest_path_router/
mypy shortest_path_router/
```

#### Testing

Add tests for new features:

```bash
pytest tests/
pytest --cov=shortest_path_router tests/  # With coverage
```

Test structure:
```
tests/
├── test_pathfinding.py      # A* and routing tests
├── test_dialog.py           # UI tests
└── fixtures/                # Test data
    └── sample_network.shp
```

#### Documentation

- Update docstrings for public functions
- Follow Google-style docstrings
- Update README.md if behavior changes
- Add examples for new features

Example docstring:
```python
def find_route(self, start_point: QgsPoint, end_point: QgsPoint) -> List[QgsPoint]:
    """
    Find optimal route between two points.
    
    Uses A* algorithm for efficient pathfinding.
    
    Args:
        start_point: Starting location
        end_point: Destination location
    
    Returns:
        List of route points in order
    
    Raises:
        ValueError: If points too far from network
    
    Example:
        >>> engine = RoutingEngine(roads_layer)
        >>> path = engine.find_route(point1, point2)
        >>> print(len(path))
        42
    """
```

### Pull Request Process

1. **Update from main**
   ```bash
   git pull origin main
   ```

2. **Make changes on feature branch**
   - One feature per PR
   - Keep commits atomic
   - Write clear commit messages

3. **Test locally**
   ```bash
   pytest tests/
   black --check shortest_path_router/
   flake8 shortest_path_router/
   ```

4. **Push and create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

5. **PR Description**
   Include:
   - What changes does this PR introduce?
   - Why are these changes needed?
   - Related issues (close #123)
   - Testing performed
   - Screenshots (if UI changes)

Example PR template:
```markdown
## Description
Adds support for one-way streets in routing calculations.

## Related Issue
Closes #45

## Changes
- Modified Edge class to track direction
- Updated NetworkGraph to respect one-way field
- Added tests for bidirectional networks

## Testing
- [x] Unit tests added
- [x] Manual testing on test network
- [x] No regressions in existing tests

## Checklist
- [x] Code follows style guidelines
- [x] Documentation updated
- [x] Tests added/updated
- [x] No breaking changes
```

### Commit Message Guidelines

Write clear, descriptive commit messages:

```
<type>(<scope>): <subject>

<body>

<footer>
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style (formatting)
- `refactor`: Code refactoring
- `test`: Adding tests
- `chore`: Maintenance

Examples:
```
feat(algorithm): implement bidirectional search

Adds bidirectional A* search for faster routing
on large networks. Reduces computation time by ~30%.

Closes #42
```

```
fix(dialog): correct snap distance validation

Snap distance was accepting negative values.
Now validates to ensure positive values only.
```

## Review Process

1. **Automated checks**
   - GitHub Actions runs tests and linting
   - Code coverage must be >= 80%

2. **Manual review**
   - Maintainers review for:
     - Code quality
     - Architecture
     - Documentation
     - Compatibility

3. **Feedback**
   - May request changes
   - Discussion of approach
   - Suggestions welcome

4. **Merge**
   - After approval, maintainers merge
   - Closes related issues

## Development Tips

### Running the Plugin

1. **Copy to QGIS plugins directory**
   ```bash
   cp -r shortest_path_router ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/
   ```

2. **Reload in QGIS**
   - Plugins → Manage Plugins → Search "Shortest Path Router" → Toggle

3. **Debug in QGIS Console**
   - Plugins → Python Console
   - Import and test directly

### Useful Commands

```bash
# Run tests with output
pytest -v tests/

# Run specific test
pytest tests/test_pathfinding.py::TestAStarPathfinder

# Coverage report
pytest --cov=shortest_path_router --cov-report=html tests/

# Format code
black shortest_path_router/
isort shortest_path_router/

# Type checking
mypy shortest_path_router/

# Lint
flake8 shortest_path_router/ --max-line-length=88
```

### Project Structure

```
shortest-path-router/
├── shortest_path_router/      # Main plugin code
│   ├── __init__.py
│   ├── metadata.txt
│   ├── shortest_path_router.py
│   ├── router_dialog.py
│   └── pathfinding.py
├── tests/                      # Test suite
│   ├── test_pathfinding.py
│   ├── test_dialog.py
│   └── fixtures/
├── docs/                       # Documentation
│   ├── architecture.md
│   └── api.md
├── examples/                   # Example usage
│   └── simple_route.py
├── setup.py
├── requirements.txt
├── README.md
└── LICENSE
```

## Questions?

- Check existing [issues](https://github.com/yourusername/shortest-path-router/issues)
- Read [documentation](docs/)
- Email: lalitiaas@gmail.com

## Recognition

Contributors will be:
- Added to CONTRIBUTORS.md
- Credited in CHANGELOG.md
- Thanked in release notes

Thank you for contributing! 🎉

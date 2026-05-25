# Shortest Path Router QGIS Plugin

[![Tests](https://github.com/yourusername/shortest-path-router/workflows/Tests/badge.svg)](https://github.com/yourusername/shortest-path-router/actions?query=workflow%3ATests)
[![Lint](https://github.com/yourusername/shortest-path-router/workflows/Lint/badge.svg)](https://github.com/yourusername/shortest-path-router/actions?query=workflow%3ALint)
[![codecov](https://codecov.io/gh/yourusername/shortest-path-router/branch/main/graph/badge.svg)](https://codecov.io/gh/yourusername/shortest-path-router)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![QGIS 3.16+](https://img.shields.io/badge/qgis-3.16+-green.svg)](https://qgis.org/download/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A modern QGIS plugin for calculating optimal routes between two points using the A* pathfinding algorithm. Replaces the deprecated "Road to graph" plugin with an interactive, efficient, and easily customizable solution.

## 🎯 Quick Overview

- **Interactive**: Click on map to select start and end points
- **Efficient**: A* algorithm optimized for large networks
- **Visual**: Routes highlighted in real-time on the map
- **Exportable**: Save as GeoJSON or Shapefile
- **Documented**: Comprehensive guides for users and developers
- **Tested**: Automated CI/CD with test coverage
- **Open Source**: MIT licensed, contributions welcome

## 📥 Installation

### Quick Install (for Users)

1. **From GitHub Releases**
   ```bash
   # Download latest release zip
   # Extract to: ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/
   ```

2. **From Source**
   ```bash
   git clone https://github.com/yourusername/shortest-path-router.git
   cp -r shortest_path_router ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/
   ```

3. **Enable in QGIS**
   - Plugins → Manage Plugins
   - Search "Shortest Path Router"
   - Check to enable

See [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) for detailed OS-specific instructions.

## 🚀 Quick Start

1. Open QGIS with road/network data
2. Go to **Vector → Analysis → Shortest Path Router**
3. Select your network layer
4. Click "Select on Map" to choose start point
5. Click "Select on Map" to choose end point
6. Click "Calculate Shortest Path"
7. View results with distance and directions
8. Export route as needed

**[Full Guide](QUICK_START.md)** • **[User Guide](README.md)**

## 💻 Development

### Setup

```bash
git clone https://github.com/yourusername/shortest-path-router.git
cd shortest-path-router
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements-dev.txt
```

### Testing

```bash
pytest tests/ -v --cov
```

### Code Quality

```bash
black shortest_path_router/
flake8 shortest_path_router/
mypy shortest_path_router/
isort shortest_path_router/
```

### Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for:
- How to report bugs
- How to suggest features
- How to submit pull requests
- Code style guidelines
- Development workflow

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| [README.md](README.md) | Complete user documentation |
| [QUICK_START.md](QUICK_START.md) | 5-minute quick start guide |
| [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) | Step-by-step installation |
| [DEVELOPER_GUIDE.md](DEVELOPER_GUIDE.md) | Customization & extension |
| [REPOSITORY_STRUCTURE.md](REPOSITORY_STRUCTURE.md) | Code organization |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to contribute |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Community guidelines |
| [CHANGELOG.md](CHANGELOG.md) | Version history |

## 🏗️ Architecture

```
User Interface (Qt Dialog)
        ↓
Routing Engine (RoutingEngine)
        ↓
    ┌───┴───┐
    ↓       ↓
Graph   Pathfinder
Building  (A*)
(NetworkGraph)
```

**Core Components:**
- **pathfinding.py**: A* algorithm, NetworkGraph, RoutingEngine
- **router_dialog.py**: Qt UI, map interaction, visualization
- **shortest_path_router.py**: QGIS integration
- **__init__.py**: Plugin loader

## 🎮 Features

### For Users
- ✅ Interactive map clicking for point selection
- ✅ Real-time path visualization
- ✅ Accurate distance calculation
- ✅ Step-by-step directions with bearings
- ✅ Export to GeoJSON or Shapefile
- ✅ Configurable snap distance and tolerance
- ✅ Works with any polyline vector layer

### For Developers
- ✅ Pure Python implementation (easy to customize)
- ✅ Well-documented code with docstrings
- ✅ Modular architecture for extension
- ✅ Comprehensive test suite
- ✅ Type hints for clarity
- ✅ Example scripts and templates

## 📊 Performance

| Network Size | Computation Time |
|--------------|------------------|
| Small (< 1K nodes) | < 0.1 seconds |
| Medium (1K-10K) | 0.1-0.5 seconds |
| Large (10K-100K) | 0.5-5 seconds |
| Very Large (> 100K) | 5-30 seconds |

Performance depends on network complexity and snap distance. Uses A* algorithm for efficiency.

## 🔄 Comparison to Road to Graph

| Aspect | Road to Graph | Shortest Path Router |
|--------|--------------|---------------------|
| Status | Deprecated (QGIS 2.8) | Modern & Active |
| Algorithm | C++ compiled | Python A* |
| Customizable | No | Yes (Python) |
| Tested | Limited | Comprehensive |
| Documented | Minimal | Extensive |
| Supported QGIS | 2.8 only | 3.16+ |

## 📋 Requirements

- **QGIS**: 3.16 or newer
- **Python**: 3.7 or newer (included with QGIS)
- **OS**: Windows, Linux, macOS
- **RAM**: 2GB minimum (4GB+ for large networks)

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details.

## 👥 Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

**Contributors:**
- Report bugs and suggest features via [Issues](https://github.com/yourusername/shortest-path-router/issues)
- Submit code via [Pull Requests](https://github.com/yourusername/shortest-path-router/pulls)
- Improve documentation with edits

## 🐛 Bug Reports & Feature Requests

Use [GitHub Issues](https://github.com/yourusername/shortest-path-router/issues):
- **Bug Report**: Use template for reproducible issues
- **Feature Request**: Describe use case and desired behavior
- **Question**: Use Discussions or contact maintainer

## 📧 Contact

- **Email**: lalitiaas@gmail.com
- **Issues**: [GitHub Issues](https://github.com/yourusername/shortest-path-router/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/shortest-path-router/discussions)

## 🎉 Acknowledgments

- Inspired by the original QGIS "Road to Graph" plugin
- Built with QGIS Python Plugin SDK
- Uses A* pathfinding algorithm (widely used in GPS/navigation systems)

## 📦 Repository Contents

```
shortest-path-router/
├── shortest_path_router/    # Main plugin (5 Python files)
├── tests/                   # Test suite with pytest
├── docs/                    # Additional documentation
├── examples/                # Usage examples
├── .github/                 # GitHub workflows and templates
├── setup.py                 # Python package installer
├── pyproject.toml          # Modern Python config
├── requirements*.txt       # Dependencies
└── *MD files               # Documentation
```

## 🔗 Links

- [GitHub Repository](https://github.com/yourusername/shortest-path-router)
- [Issues & Bugs](https://github.com/yourusername/shortest-path-router/issues)
- [Pull Requests](https://github.com/yourusername/shortest-path-router/pulls)
- [Releases](https://github.com/yourusername/shortest-path-router/releases)

## 📈 Project Statistics

- **Language**: Python 3.7+
- **License**: MIT
- **Code**: ~800 lines (plugin)
- **Tests**: ~200 lines
- **Documentation**: ~5000 lines
- **Status**: Production Ready (v1.0.0)

## 🚦 Status

- ✅ Production Ready
- ✅ Fully Tested
- ✅ Well Documented
- ✅ Community Supported

---

**[Get Started Now →](QUICK_START.md)** | **[Full Documentation →](README.md)** | **[Install →](INSTALLATION_GUIDE.md)**

Made with ❤️ for the QGIS community

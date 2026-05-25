# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Potential features for future versions

### Changed
- TBD

### Fixed
- TBD

### Deprecated
- TBD

### Removed
- TBD

### Security
- TBD

## [1.0.0] - 2024-05-25

### Added
- Initial release of Shortest Path Router plugin
- Interactive map clicking for selecting start/end points
- A* pathfinding algorithm for optimal route calculation
- Real-time visualization of routes on map
- Export routes as GeoJSON memory layers
- Export routes as Shapefiles
- Step-by-step directions with cardinal directions and distances
- Distance calculation in map units
- Configurable snap distance for network snapping
- Configurable node tolerance for graph building
- Comprehensive documentation and installation guide
- Quick start guide for new users
- Developer guide for customization
- Unit tests for pathfinding algorithms
- Support for any polyline vector layer

### Changed
- N/A (Initial release)

### Fixed
- N/A (Initial release)

## [0.9.0] - 2024-05-20 (Beta)

### Added
- Alpha version for testing
- Core pathfinding algorithm
- Basic UI dialog

### Known Issues
- Large networks (>100k nodes) may be slow
- One-way streets not yet supported
- Travel time estimation not implemented

---

## Version Compatibility

| Version | QGIS Min | QGIS Max | Python Min | Status |
|---------|----------|----------|------------|--------|
| 1.0.0 | 3.16 | Latest | 3.7 | ✅ Stable |
| 0.9.0 | 3.16 | 3.28 | 3.7 | ⚠️ Beta |

## Migration Guides

### Upgrading from 0.9.0 to 1.0.0

No breaking changes. Simply:
1. Uninstall 0.9.0
2. Install 1.0.0
3. Restart QGIS

All settings are preserved.

## Future Roadmap

### v1.1.0 (Q3 2024)
- [ ] Speed field support for travel time
- [ ] One-way direction support
- [ ] Multi-destination routing
- [ ] Performance optimizations for large networks

### v1.2.0 (Q4 2024)
- [ ] Turn restriction support
- [ ] Isochrone generation
- [ ] Interactive route editing
- [ ] Batch routing

### v2.0.0 (2025)
- [ ] Custom algorithm plugins
- [ ] Real-time traffic integration
- [ ] Vehicle restrictions (size, weight)
- [ ] Web API support

## How to Report

Found an issue? Report it [here](https://github.com/yourusername/shortest-path-router/issues).

## Acknowledgments

Thanks to all contributors and users for helping improve Shortest Path Router!

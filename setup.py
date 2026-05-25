"""
Setup script for Shortest Path Router QGIS Plugin
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="shortest-path-router",
    version="1.0.0",
    author="Your Name",
    author_email="lalitiaas@gmail.com",
    description="Interactive shortest path routing plugin for QGIS using A* algorithm",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/shortest-path-router",
    packages=find_packages(exclude=["tests", "docs", "examples"]),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 5 - Production/Stable",
        "Environment :: Plugins",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Scientific/Engineering :: GIS",
    ],
    python_requires=">=3.7",
    install_requires=[
        # QGIS itself provides these, listed for reference
        # "PyQt5>=5.9",
        # "qgis>=3.16",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.10",
            "black>=21.0",
            "flake8>=3.9",
            "pylint>=2.8",
            "mypy>=0.900",
        ],
    },
    project_urls={
        "Bug Reports": "https://github.com/yourusername/shortest-path-router/issues",
        "Source": "https://github.com/yourusername/shortest-path-router",
        "Documentation": "https://github.com/yourusername/shortest-path-router/wiki",
    },
)

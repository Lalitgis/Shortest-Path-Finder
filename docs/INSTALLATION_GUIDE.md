# Shortest Path Router Plugin - Installation Guide

## Step-by-Step Installation

### Step 1: Locate Your QGIS Plugin Directory

The location depends on your operating system:

#### Windows
```
C:\Users\[YourUsername]\AppData\Roaming\QGIS\QGIS3\profiles\default\python\plugins
```

If this folder doesn't exist, create it.

#### Linux
```
~/.local/share/QGIS/QGIS3/profiles/default/python/plugins
```

Or if using Snap:
```
~/snap/qgis/current/.local/share/QGIS/QGIS3/profiles/default/python/plugins
```

#### macOS
```
~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins
```

### Step 2: Create Plugin Folder

Open a file manager or terminal and navigate to your plugins directory.

Create a new folder named: `shortest_path_router`

```bash
mkdir shortest_path_router
cd shortest_path_router
```

### Step 3: Copy Plugin Files

Copy these files into the `shortest_path_router` folder:

```
shortest_path_router/
├── __init__.py                 ← Copy this
├── metadata.txt                ← Copy this
├── shortest_path_router.py     ← Copy this
├── router_dialog.py            ← Copy this
└── pathfinding.py              ← Copy this
```

**File Checklist:**
- [ ] `__init__.py` (entry point)
- [ ] `metadata.txt` (plugin metadata)
- [ ] `shortest_path_router.py` (main plugin)
- [ ] `router_dialog.py` (UI)
- [ ] `pathfinding.py` (algorithms)

### Step 4: Verify File Structure

Your plugin directory should look like this:

```
C:\Users\YourUsername\AppData\Roaming\QGIS\QGIS3\profiles\default\python\plugins\
└── shortest_path_router/
    ├── __init__.py
    ├── metadata.txt
    ├── shortest_path_router.py
    ├── router_dialog.py
    └── pathfinding.py
```

### Step 5: Restart QGIS

Close and reopen QGIS completely to load the new plugin.

### Step 6: Enable the Plugin

1. Open QGIS
2. Go to **Plugins** menu → **Manage and Install Plugins**
3. Search for "Shortest Path Router"
4. Check the checkbox next to "Shortest Path Router" to enable it
5. Click **Close**

### Step 7: Verify Installation

After enabling:
1. Go to **Vector** menu
2. Look for an **Analysis** submenu
3. You should see **"Shortest Path Router"** option
4. You can also look for the toolbar icon

## Using the Plugin

### First Run

1. **Load Network Data**
   - Open QGIS with a project containing road/network data
   - The layer should have line/polyline geometries

2. **Open Plugin**
   - Go to **Vector** → **Analysis** → **Shortest Path Router**
   - A dock widget will appear on the left side of the screen

3. **Select Network Layer**
   - In the plugin dialog, choose your network layer from the dropdown

4. **Set Start and End Points**
   - Use the "📍 Select on Map" buttons to click on the map
   - OR manually enter coordinates in the X, Y fields

5. **Calculate Route**
   - Click "🚀 Calculate Shortest Path"
   - Wait for the calculation to complete
   - The route will appear highlighted in red

6. **View Results**
   - See the distance in map units
   - Read the step-by-step directions
   - Optionally export the route

## Troubleshooting Installation

### Plugin Not Appearing in Manager

**Problem**: "Shortest Path Router" doesn't show in Plugins → Manage Plugins

**Solutions**:
1. Check that all 5 files are in the folder
2. Verify file names are exactly correct (case-sensitive on Linux/Mac)
3. Check `metadata.txt` has correct format
4. Restart QGIS completely
5. Try restarting your computer

### Plugin Loads but Dialog Won't Open

**Problem**: Plugin appears in menu but nothing happens when clicked

**Solutions**:
1. Check QGIS Console for error messages:
   - Plugins → Python Console
   - Look for red error text
2. Verify all Python imports are available
3. Try reinstalling the plugin
4. Check QGIS version is 3.16 or newer

### Error: "ModuleNotFoundError"

**Problem**: Console shows "ModuleNotFoundError: No module named..."

**Solutions**:
1. Check Python version: should be 3.7+
2. Verify all plugin files are present
3. Check file names for typos
4. Restart QGIS completely

### Import Errors

**Problem**: Plugin loads but shows import errors

**Solutions**:
1. Check that `__init__.py` imports are correct
2. Verify `router_dialog.py` imports
3. Ensure PyQt5 is available (comes with QGIS)
4. Try: Plugins → Python Console → `import qgis.core` (should work)

## Uninstalling the Plugin

### Method 1: Using Plugin Manager (Recommended)

1. Open **Plugins** → **Manage and Install Plugins**
2. Search for "Shortest Path Router"
3. Click **Uninstall** button

### Method 2: Manual Deletion

1. Close QGIS completely
2. Navigate to your plugin folder:
   - Windows: `C:\Users\YourUsername\AppData\Roaming\QGIS\QGIS3\profiles\default\python\plugins`
   - Linux/Mac: Use the paths above
3. Delete the entire `shortest_path_router` folder
4. Restart QGIS

## Updating the Plugin

### To Update to a Newer Version

1. Close QGIS completely
2. Navigate to your plugin folder
3. Delete the `shortest_path_router` folder
4. Follow the installation steps again with the new files

OR if keeping settings:
1. Replace individual `.py` files (except don't edit `metadata.txt` version)
2. Restart QGIS

## Configuration (Advanced)

### QGIS Profile Configuration

If you use multiple QGIS profiles, repeat installation for each profile:

1. Switch to different profile in QGIS (requires restart)
2. Repeat installation steps
3. Each profile can have its own plugin settings

### Customizing the Plugin

To modify the plugin for your specific needs:

1. Edit the `.py` files with a text editor
2. Changes take effect after restarting QGIS
3. Make backups before modifying

**Common customizations**:
- Change default snap distance in `router_dialog.py`
- Modify colors/styling in the visualization code
- Adjust algorithm parameters in `pathfinding.py`

## Getting Help

### Check for Common Issues

1. **Is QGIS updated?**
   - Go to Help → About QGIS
   - Should be version 3.16 or newer

2. **Are all files present?**
   - Check the file listing in installation folder

3. **Are file names correct?**
   - Check capitalization (critical on Linux/Mac)
   - File names must be exactly: `__init__.py`, `metadata.txt`, etc.

### Checking Plugin Console

```
Plugins → Python Console
```

Run this test:
```python
# Should return True if installed correctly
from qgis.core import QgsProject
QgsProject.instance() is not None
```

## System Requirements

- **QGIS**: 3.16 or newer (3.28 LTR recommended)
- **Python**: 3.7 or newer (usually comes with QGIS)
- **Operating System**: Windows, Linux, or macOS
- **RAM**: 2+ GB (for large networks)
- **Disk Space**: 50 MB for plugin + dependencies

## Quick Checklist

- [ ] QGIS version 3.16+ installed
- [ ] Plugin folder created in correct location
- [ ] All 5 files copied to plugin folder
- [ ] File names are exactly correct
- [ ] QGIS restarted completely
- [ ] Plugin enabled in Manager
- [ ] "Shortest Path Router" appears in Vector menu
- [ ] Test with sample network data

## Performance Tips

### For Large Networks

If working with large network datasets (>50,000 segments):

1. **Increase snap distance slightly** (e.g., 200 instead of 100)
2. **Filter the network layer** to only relevant segments before routing
3. **Use a projected CRS** (e.g., UTM) instead of geographic
4. **Simplify line geometries** if they have many vertices

### Recommended Hardware

- **Small networks** (< 10k nodes): Any modern computer
- **Medium networks** (10k - 100k nodes): 4+ GB RAM recommended
- **Large networks** (> 100k nodes): 8+ GB RAM, SSD recommended

## FAQ - Installation

**Q: Where is the plugins folder on my computer?**
A: See "Step 1" above for your operating system. It's usually in an AppData or Library folder.

**Q: Can I install in a different location?**
A: No, QGIS only looks in the official plugins directory. Follow the steps above.

**Q: Do I need to compile anything?**
A: No, this is a pure Python plugin. No compilation needed.

**Q: Will it work offline?**
A: Yes, completely offline. No internet required.

**Q: Can multiple people use it on the same computer?**
A: Each QGIS profile needs the plugin installed separately.

**Q: How do I backup my plugin?**
A: Zip the `shortest_path_router` folder. Keep the backup in case you need to reinstall.

---

**Need Help?** Check the README.md file for usage documentation and troubleshooting.

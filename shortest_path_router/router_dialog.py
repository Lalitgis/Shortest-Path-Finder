"""
Dialog UI for Shortest Path Router Plugin
"""

from PyQt5.QtWidgets import (
    QDockWidget, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QComboBox, QTextEdit, QSpinBox, QDoubleSpinBox,
    QGroupBox, QMessageBox, QProgressBar, QTableWidget, QTableWidgetItem
)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer
from PyQt5.QtGui import QIcon, QColor, QFont
from qgis.core import (
    QgsProject, QgsVectorLayer, QgsGeometry, QgsLineString,
    QgsFeature, QgsFields, QgsField, QgsVectorFileWriter,
    QgsSymbol, QgsSimpleLineSymbolLayer, QgsRuleBasedRenderer
)
from qgis.gui import QgsMapToolEmitPoint
from PyQt5.QtCore import QVariant
import os


class PointPickerTool(QgsMapToolEmitPoint):
    """Custom map tool for picking points on the canvas"""

    def __init__(self, canvas):
        super().__init__(canvas)
        self.canvas = canvas


class ShortestPathRouterDialog(QDockWidget):
    """Main dialog for the Shortest Path Router plugin"""

    point_selected = pyqtSignal(float, float, str)  # x, y, point_type

    def __init__(self, iface):
        super().__init__("Shortest Path Router")
        self.iface = iface
        self.canvas = iface.mapCanvas()
        self.layers_dict = {}  # Store layer references

        self.map_tool = PointPickerTool(self.canvas)
        self.map_tool.canvasClicked.connect(self.on_canvas_click)

        self.init_ui()
        self.setWidget(self.main_widget)

    def init_ui(self):
        """Initialize the user interface"""
        self.main_widget = QWidget()
        main_layout = QVBoxLayout()

        # Layer Selection
        layer_group = QGroupBox("Network Layer")
        layer_layout = QVBoxLayout()

        layer_layout.addWidget(QLabel("Select road/network layer:"))
        self.layer_combo = QComboBox()
        self.layer_combo.currentIndexChanged.connect(self.on_layer_selected)
        self.refresh_layers()
        layer_layout.addWidget(self.layer_combo)

        layer_group.setLayout(layer_layout)
        main_layout.addWidget(layer_group)

        # Start Point Selection
        start_group = QGroupBox("Start Point")
        start_layout = QVBoxLayout()

        start_layout.addWidget(QLabel("Click 'Select on Map' or enter coordinates:"))

        start_coords_layout = QHBoxLayout()
        start_coords_layout.addWidget(QLabel("X:"))
        self.start_x = QDoubleSpinBox()
        self.start_x.setRange(-180, 180)
        self.start_x.setDecimals(6)
        start_coords_layout.addWidget(self.start_x)

        start_coords_layout.addWidget(QLabel("Y:"))
        self.start_y = QDoubleSpinBox()
        self.start_y.setRange(-90, 90)
        self.start_y.setDecimals(6)
        start_coords_layout.addWidget(self.start_y)

        start_layout.addLayout(start_coords_layout)

        self.start_button = QPushButton("📍 Select on Map")
        self.start_button.setStyleSheet("background-color: #90EE90;")
        self.start_button.clicked.connect(self.select_start_point)
        start_layout.addWidget(self.start_button)

        start_group.setLayout(start_layout)
        main_layout.addWidget(start_group)

        # End Point Selection
        end_group = QGroupBox("End Point")
        end_layout = QVBoxLayout()

        end_layout.addWidget(QLabel("Click 'Select on Map' or enter coordinates:"))

        end_coords_layout = QHBoxLayout()
        end_coords_layout.addWidget(QLabel("X:"))
        self.end_x = QDoubleSpinBox()
        self.end_x.setRange(-180, 180)
        self.end_x.setDecimals(6)
        end_coords_layout.addWidget(self.end_x)

        end_coords_layout.addWidget(QLabel("Y:"))
        self.end_y = QDoubleSpinBox()
        self.end_y.setRange(-90, 90)
        self.end_y.setDecimals(6)
        end_coords_layout.addWidget(self.end_y)

        end_layout.addLayout(end_coords_layout)

        self.end_button = QPushButton("📍 Select on Map")
        self.end_button.setStyleSheet("background-color: #87CEEB;")
        self.end_button.clicked.connect(self.select_end_point)
        end_layout.addWidget(self.end_button)

        end_group.setLayout(end_layout)
        main_layout.addWidget(end_group)

        # Settings
        settings_group = QGroupBox("Settings")
        settings_layout = QVBoxLayout()

        settings_layout.addWidget(QLabel("Snap Distance (map units):"))
        self.snap_distance = QDoubleSpinBox()
        self.snap_distance.setValue(100)
        self.snap_distance.setRange(1, 10000)
        settings_layout.addWidget(self.snap_distance)

        settings_layout.addWidget(QLabel("Node Tolerance (coordinates):"))
        self.tolerance = QDoubleSpinBox()
        self.tolerance.setValue(0.001)
        self.tolerance.setRange(0.0001, 1)
        self.tolerance.setDecimals(6)
        settings_layout.addWidget(self.tolerance)

        settings_group.setLayout(settings_layout)
        main_layout.addWidget(settings_group)

        # Calculate Button
        self.calculate_button = QPushButton("🚀 Calculate Shortest Path")
        self.calculate_button.setStyleSheet(
            "background-color: #FF6B6B; color: white; font-weight: bold; padding: 8px;"
        )
        self.calculate_button.clicked.connect(self.calculate_path)
        main_layout.addWidget(self.calculate_button)

        # Results Display
        results_group = QGroupBox("Route Information")
        results_layout = QVBoxLayout()

        self.distance_label = QLabel("Total Distance: -- units")
        font = self.distance_label.font()
        font.setPointSize(10)
        font.setBold(True)
        self.distance_label.setFont(font)
        results_layout.addWidget(self.distance_label)

        results_layout.addWidget(QLabel("Directions:"))
        self.directions_text = QTextEdit()
        self.directions_text.setReadOnly(True)
        self.directions_text.setMaximumHeight(150)
        results_layout.addWidget(self.directions_text)

        results_group.setLayout(results_layout)
        main_layout.addWidget(results_group)

        # Output Options
        output_group = QGroupBox("Output Options")
        output_layout = QVBoxLayout()

        output_layout.addWidget(QLabel("Save route as:"))
        self.export_button = QPushButton("💾 Save to Layer (GeoJSON)")
        self.export_button.clicked.connect(self.export_route)
        output_layout.addWidget(self.export_button)

        self.save_shape_button = QPushButton("💾 Save to Shapefile")
        self.save_shape_button.clicked.connect(self.export_shapefile)
        output_layout.addWidget(self.save_shape_button)

        output_group.setLayout(output_layout)
        main_layout.addWidget(output_group)

        # Status
        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet("color: blue;")
        main_layout.addWidget(self.status_label)

        main_layout.addStretch()
        self.main_widget.setLayout(main_layout)

    def refresh_layers(self):
        """Refresh available layers in combo box"""
        self.layer_combo.clear()
        self.layers_dict.clear()

        project = QgsProject.instance()
        for layer in project.mapLayers().values():
            if layer.type() == 0 and layer.geometryType() == 1:  # Vector, Line
                self.layer_combo.addItem(layer.name(), layer)
                self.layers_dict[layer.name()] = layer

    def on_layer_selected(self):
        """Handle layer selection change"""
        if self.layer_combo.count() > 0:
            self.status_label.setText(
                f"Selected layer: {self.layer_combo.currentText()}"
            )
            self.status_label.setStyleSheet("color: green;")

    def select_start_point(self):
        """Activate map tool for start point selection"""
        self.start_button.setText("🎯 Click on map to select START point...")
        self.start_button.setStyleSheet("background-color: #FFD700;")
        self.current_point_type = "start"
        self.canvas.setMapTool(self.map_tool)

    def select_end_point(self):
        """Activate map tool for end point selection"""
        self.end_button.setText("🎯 Click on map to select END point...")
        self.end_button.setStyleSheet("background-color: #FFD700;")
        self.current_point_type = "end"
        self.canvas.setMapTool(self.map_tool)

    def on_canvas_click(self, point):
        """Handle canvas click events"""
        if hasattr(self, 'current_point_type'):
            if self.current_point_type == "start":
                self.start_x.setValue(point.x())
                self.start_y.setValue(point.y())
                self.start_button.setText("📍 Select on Map")
                self.start_button.setStyleSheet("background-color: #90EE90;")
                self.status_label.setText(
                    f"Start point selected: ({point.x():.6f}, {point.y():.6f})"
                )
                self.status_label.setStyleSheet("color: green;")

            elif self.current_point_type == "end":
                self.end_x.setValue(point.x())
                self.end_y.setValue(point.y())
                self.end_button.setText("📍 Select on Map")
                self.end_button.setStyleSheet("background-color: #87CEEB;")
                self.status_label.setText(
                    f"End point selected: ({point.x():.6f}, {point.y():.6f})"
                )
                self.status_label.setStyleSheet("color: green;")

        # Reset to default tool
        self.canvas.unsetMapTool(self.map_tool)

    def calculate_path(self):
        """Calculate the shortest path"""
        from .pathfinding import RoutingEngine
        from qgis.core import QgsPoint

        if self.layer_combo.count() == 0:
            QMessageBox.warning(self, "Error", "No network layer selected")
            return

        try:
            # Get selected layer
            layer = self.layer_combo.currentData()
            if not layer:
                QMessageBox.warning(self, "Error", "Invalid layer selected")
                return

            # Create start and end points
            start_point = QgsPoint(self.start_x.value(), self.start_y.value())
            end_point = QgsPoint(self.end_x.value(), self.end_y.value())

            # Create routing engine
            self.status_label.setText("Computing shortest path...")
            self.status_label.setStyleSheet("color: orange;")
            self.iface.mainWindow().repaint()

            routing_engine = RoutingEngine(
                layer,
                tolerance=self.tolerance.value()
            )

            # Find route
            route_points, distance, directions = routing_engine.find_route(
                start_point,
                end_point,
                snap_distance=self.snap_distance.value()
            )

            if not route_points:
                QMessageBox.critical(
                    self, "Error", "No route found between selected points"
                )
                self.status_label.setText("Error: No route found")
                self.status_label.setStyleSheet("color: red;")
                return

            # Store route for export
            self.current_route = {
                'points': route_points,
                'distance': distance,
                'directions': directions,
                'start': start_point,
                'end': end_point
            }

            # Display results
            self.distance_label.setText(
                f"Total Distance: {distance:.2f} units"
            )
            self.directions_text.setPlainText("\n".join(directions))

            # Visualize on map
            self.visualize_route(route_points)

            self.status_label.setText("✓ Route calculated successfully")
            self.status_label.setStyleSheet("color: green;")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Calculation failed:\n{str(e)}")
            self.status_label.setText(f"Error: {str(e)}")
            self.status_label.setStyleSheet("color: red;")

    def visualize_route(self, route_points):
        """Visualize the route on the map"""
        try:
            # Remove previous route layer if it exists
            if hasattr(self, 'route_layer') and self.route_layer:
                QgsProject.instance().removeMapLayer(self.route_layer.id())

            # Create new memory layer
            line = QgsLineString(route_points)
            geometry = QgsGeometry(line)

            layer = QgsVectorLayer("LineString?crs=EPSG:4326", "Shortest Path Route", "memory")
            layer.startEditing()

            # Create feature
            feature = QgsFeature()
            feature.setGeometry(geometry)
            layer.addFeature(feature)
            layer.commitChanges()

            # Style the layer
            symbol = QgsSymbol.defaultSymbol(layer.geometryType())
            symbol.setColor(QColor(255, 0, 0))  # Red
            symbol.setOpacity(0.8)

            renderer = QgsRuleBasedRenderer(symbol)
            layer.setRenderer(renderer)

            # Add to project
            QgsProject.instance().addMapLayer(layer)
            self.route_layer = layer

            # Zoom to route
            self.canvas.zoomToFeatureExtent(layer.extent())

        except Exception as e:
            print(f"Visualization error: {str(e)}")

    def export_route(self):
        """Export route to GeoJSON layer"""
        if not hasattr(self, 'current_route'):
            QMessageBox.warning(self, "Error", "No route calculated yet")
            return

        try:
            route_points = self.current_route['points']
            line = QgsLineString(route_points)
            geometry = QgsGeometry(line)

            # Create memory layer
            layer = QgsVectorLayer("LineString", "Shortest Path (GeoJSON)", "memory")
            layer.startEditing()

            # Add fields
            layer.addAttribute(QgsField("distance", QVariant.Double))
            layer.addAttribute(QgsField("start_x", QVariant.Double))
            layer.addAttribute(QgsField("start_y", QVariant.Double))
            layer.addAttribute(QgsField("end_x", QVariant.Double))
            layer.addAttribute(QgsField("end_y", QVariant.Double))

            # Create feature
            feature = QgsFeature()
            feature.setGeometry(geometry)
            feature.setAttributes([
                self.current_route['distance'],
                self.current_route['start'].x(),
                self.current_route['start'].y(),
                self.current_route['end'].x(),
                self.current_route['end'].y()
            ])

            layer.addFeature(feature)
            layer.commitChanges()

            # Add to project
            QgsProject.instance().addMapLayer(layer)

            QMessageBox.information(
                self, "Success",
                f"Route layer created and added to the map.\nTotal distance: {self.current_route['distance']:.2f} units"
            )

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Export failed:\n{str(e)}")

    def export_shapefile(self):
        """Export route to Shapefile"""
        if not hasattr(self, 'current_route'):
            QMessageBox.warning(self, "Error", "No route calculated yet")
            return

        try:
            from PyQt5.QtWidgets import QFileDialog

            file_path, _ = QFileDialog.getSaveFileName(
                self, "Save Route as Shapefile", "", "Shapefiles (*.shp)"
            )

            if not file_path:
                return

            route_points = self.current_route['points']
            line = QgsLineString(route_points)
            geometry = QgsGeometry(line)

            # Create layer
            layer = QgsVectorLayer("LineString", "Shortest Path", "memory")
            layer.startEditing()

            # Add fields
            layer.addAttribute(QgsField("distance", QVariant.Double))
            layer.addAttribute(QgsField("start_x", QVariant.Double))
            layer.addAttribute(QgsField("start_y", QVariant.Double))
            layer.addAttribute(QgsField("end_x", QVariant.Double))
            layer.addAttribute(QgsField("end_y", QVariant.Double))

            # Create feature
            feature = QgsFeature()
            feature.setGeometry(geometry)
            feature.setAttributes([
                self.current_route['distance'],
                self.current_route['start'].x(),
                self.current_route['start'].y(),
                self.current_route['end'].x(),
                self.current_route['end'].y()
            ])

            layer.addFeature(feature)
            layer.commitChanges()

            # Export to shapefile
            QgsVectorFileWriter.writeAsVectorFormat(
                layer, file_path, "UTF-8", layer.crs()
            )

            QMessageBox.information(
                self, "Success",
                f"Route exported successfully to:\n{file_path}"
            )

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Export failed:\n{str(e)}")

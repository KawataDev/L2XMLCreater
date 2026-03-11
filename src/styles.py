# -*- coding: utf-8 -*-
"""Dark theme stylesheet for L2 XML Creator."""

APP_STYLE = """
/* ===== MAIN WINDOW ===== */
QMainWindow, QDialog {
    background-color: #1e2030;
    color: #cdd6f4;
}

QWidget {
    background-color: #1e2030;
    color: #cdd6f4;
    font-size: 13px;
}

/* ===== TABS ===== */
QTabWidget::pane {
    border: 1px solid #313244;
    background-color: #1e2030;
    border-radius: 0px 4px 4px 4px;
}

QTabBar::tab {
    background-color: #181825;
    color: #a6adc8;
    padding: 9px 18px;
    border-top-left-radius: 5px;
    border-top-right-radius: 5px;
    border: 1px solid #313244;
    margin-right: 2px;
    font-size: 13px;
}

QTabBar::tab:selected {
    background-color: #1e2030;
    color: #cba6f7;
    border-bottom-color: #1e2030;
    font-weight: bold;
}

QTabBar::tab:hover:!selected {
    background-color: #2a2b3d;
    color: #cdd6f4;
}

/* ===== GROUPBOX ===== */
QGroupBox {
    border: 1px solid #45475a;
    border-radius: 6px;
    margin-top: 14px;
    padding: 8px 6px 6px 6px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 12px;
    padding: 0 6px;
    color: #89b4fa;
    font-weight: bold;
    font-size: 12px;
}

/* ===== INPUTS ===== */
QLineEdit, QSpinBox, QDoubleSpinBox {
    background-color: #313244;
    color: #cdd6f4;
    border: 1px solid #45475a;
    border-radius: 4px;
    padding: 5px 8px;
    min-height: 22px;
}

QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {
    border: 1px solid #cba6f7;
    background-color: #363850;
}

QTextEdit, QPlainTextEdit {
    background-color: #181825;
    color: #cdd6f4;
    border: 1px solid #45475a;
    border-radius: 4px;
    padding: 4px;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 12px;
}

/* ===== COMBOBOX ===== */
QComboBox {
    background-color: #313244;
    color: #cdd6f4;
    border: 1px solid #45475a;
    border-radius: 4px;
    padding: 5px 8px;
    min-height: 22px;
}

QComboBox:focus {
    border: 1px solid #cba6f7;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
    background-color: transparent;
}

QComboBox::down-arrow {
    width: 10px;
    height: 10px;
}

QComboBox QAbstractItemView {
    background-color: #313244;
    color: #cdd6f4;
    selection-background-color: #585b70;
    selection-color: #cdd6f4;
    border: 1px solid #45475a;
    outline: none;
}

/* ===== BUTTONS ===== */
QPushButton {
    background-color: #313244;
    color: #cdd6f4;
    border: 1px solid #45475a;
    border-radius: 5px;
    padding: 6px 14px;
    font-size: 13px;
}

QPushButton:hover {
    background-color: #45475a;
    border-color: #89b4fa;
}

QPushButton:pressed {
    background-color: #585b70;
}

QPushButton#btn_save {
    background-color: #a6e3a1;
    color: #1e1e2e;
    font-weight: bold;
    border: none;
    padding: 8px 24px;
    font-size: 14px;
    border-radius: 5px;
}

QPushButton#btn_save:hover {
    background-color: #94e2d5;
}

QPushButton#btn_save:pressed {
    background-color: #74c7ac;
}

QPushButton#btn_add {
    background-color: #89b4fa;
    color: #1e1e2e;
    font-weight: bold;
    border: none;
    padding: 5px 12px;
    border-radius: 4px;
}

QPushButton#btn_add:hover {
    background-color: #b4d0ff;
}

QPushButton#btn_remove {
    background-color: #f38ba8;
    color: #1e1e2e;
    font-weight: bold;
    border: none;
    padding: 5px 12px;
    border-radius: 4px;
}

QPushButton#btn_remove:hover {
    background-color: #f5a8bb;
}

/* ===== TABLE ===== */
QTableWidget {
    background-color: #313244;
    color: #cdd6f4;
    gridline-color: #45475a;
    border: 1px solid #45475a;
    border-radius: 4px;
    selection-background-color: #585b70;
}

QTableWidget::item {
    padding: 3px 6px;
}

QTableWidget::item:selected {
    background-color: #585b70;
    color: #cdd6f4;
}

QHeaderView::section {
    background-color: #181825;
    color: #89b4fa;
    padding: 6px 8px;
    border: 1px solid #45475a;
    font-weight: bold;
    font-size: 12px;
}

QTableWidget QComboBox {
    border: none;
    border-radius: 0;
    padding: 2px 4px;
}

/* ===== CHECKBOX ===== */
QCheckBox {
    color: #cdd6f4;
    spacing: 8px;
}

QCheckBox::indicator {
    width: 16px;
    height: 16px;
    border: 2px solid #45475a;
    border-radius: 3px;
    background-color: #313244;
}

QCheckBox::indicator:checked {
    background-color: #cba6f7;
    border-color: #cba6f7;
    image: none;
}

QCheckBox::indicator:hover {
    border-color: #89b4fa;
}

/* ===== SCROLLBAR ===== */
QScrollBar:vertical {
    background-color: #1e2030;
    width: 10px;
    margin: 0;
}

QScrollBar::handle:vertical {
    background-color: #45475a;
    border-radius: 5px;
    min-height: 30px;
    margin: 2px;
}

QScrollBar::handle:vertical:hover {
    background-color: #585b70;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar:horizontal {
    background-color: #1e2030;
    height: 10px;
}

QScrollBar::handle:horizontal {
    background-color: #45475a;
    border-radius: 5px;
    min-width: 30px;
    margin: 2px;
}

/* ===== LABELS ===== */
QLabel {
    color: #cdd6f4;
}

QLabel#lbl_hint {
    color: #a6adc8;
    font-style: italic;
    font-size: 11px;
}

QLabel#lbl_section {
    color: #89b4fa;
    font-weight: bold;
    font-size: 14px;
}

/* ===== SPLITTER ===== */
QSplitter::handle {
    background-color: #45475a;
}

QSplitter::handle:horizontal {
    width: 3px;
}

QSplitter::handle:vertical {
    height: 3px;
}

/* ===== TREEWIDGET ===== */
QTreeWidget {
    background-color: #1e2030;
    color: #cdd6f4;
    border: 1px solid #45475a;
    border-radius: 4px;
    font-size: 13px;
}

QTreeWidget::item {
    padding: 4px 6px;
}

QTreeWidget::item:selected {
    background-color: #313244;
    color: #cba6f7;
}

QTreeWidget::item:hover {
    background-color: #2a2b3d;
}

QTreeWidget::branch:has-children:!has-siblings:closed,
QTreeWidget::branch:closed:has-children:has-siblings {
    border-image: none;
}

/* ===== STATUS BAR ===== */
QStatusBar {
    color: #a6adc8;
    background-color: #181825;
    border-top: 1px solid #313244;
    font-size: 12px;
}

/* ===== MENU ===== */
QMenuBar {
    background-color: #181825;
    color: #cdd6f4;
    border-bottom: 1px solid #313244;
}

QMenuBar::item {
    padding: 5px 12px;
}

QMenuBar::item:selected {
    background-color: #313244;
    color: #cba6f7;
}

QMenu {
    background-color: #313244;
    color: #cdd6f4;
    border: 1px solid #45475a;
}

QMenu::item {
    padding: 6px 20px;
}

QMenu::item:selected {
    background-color: #45475a;
    color: #cba6f7;
}

/* ===== TOOLTIP ===== */
QToolTip {
    background-color: #181825;
    color: #cdd6f4;
    border: 1px solid #cba6f7;
    border-radius: 4px;
    padding: 5px 8px;
    font-size: 12px;
}

/* ===== SEARCH ===== */
QLineEdit#search_bar {
    background-color: #313244;
    border: 1px solid #89b4fa;
    border-radius: 15px;
    padding: 6px 14px;
    font-size: 13px;
}

QLineEdit#search_bar:focus {
    border: 1px solid #cba6f7;
}

/* ===== SCROLL AREA ===== */
QScrollArea {
    border: none;
    background-color: transparent;
}

QScrollArea > QWidget > QWidget {
    background-color: #1e2030;
}
"""


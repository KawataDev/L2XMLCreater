# -*- coding: utf-8 -*-
"""
Reusable widgets for L2 XML Creator.
"""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QComboBox, QLabel, QAbstractItemView, QHeaderView,
    QSizePolicy, QCompleter
)
from PyQt5.QtCore import Qt, pyqtSignal, QEvent, QStringListModel
from PyQt5.QtGui import QSyntaxHighlighter, QTextCharFormat, QColor, QFont
import re


class NoWheelComboBox(QComboBox):
    """ComboBox that ignores mouse wheel scrolling — prevents accidental value changes in tables."""
    def wheelEvent(self, event):
        event.ignore()  # Don't change value on scroll — use dropdown instead


class StatComboBox(NoWheelComboBox):
    """
    Editable ComboBox for stat selection:
    - Opens full dropdown on ANY click (text area or arrow)
    - Filters list as you type (contains match, case-insensitive)
    - Accepts custom stat names not in the list
    """
    def __init__(self, items: list, parent=None):
        super().__init__(parent)
        self.setEditable(True)
        self.setInsertPolicy(QComboBox.NoInsert)
        self.addItems(items)
        self.setMaxVisibleItems(20)
        self.setCurrentIndex(0)

        # Completer: type to filter (MatchContains = matches anywhere in name)
        self._completer = QCompleter(items, self)
        self._completer.setCaseSensitivity(Qt.CaseInsensitive)
        self._completer.setFilterMode(Qt.MatchContains)
        self._completer.setCompletionMode(QCompleter.PopupCompletion)
        self.setCompleter(self._completer)

        # Open full dropdown when the text field is clicked
        self.lineEdit().installEventFilter(self)
        self.lineEdit().setPlaceholderText('Нажмите для выбора...')

    def eventFilter(self, obj, event):
        """Open popup on mouse press anywhere on the widget."""
        if obj is self.lineEdit() and event.type() == QEvent.MouseButtonPress:
            self.showPopup()
            return False
        return super().eventFilter(obj, event)

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from i18n import tr


# ─────────────────────────────────────────────
#  STAT / COMBO TABLE  (used by Items & Option Data)
# ─────────────────────────────────────────────

ALL_STATS = [
    # Combat
    'pAtk', 'mAtk', 'pDef', 'mDef',
    'atkBaseSpeed', 'baseCrit', 'critDmg',
    'accCombat', 'rEvas', 'sDef', 'rShld',
    # HP/MP/CP
    'maxHp', 'maxMp', 'maxCp',
    'regHp', 'regMp', 'regCp',
    # Base stats
    'STR', 'DEX', 'CON', 'INT', 'WIT', 'MEN',
    # Speed
    'runSpd', 'walkSpd',
    # Special
    'enchantEff', 'mAtk', 'mpConsume',
]

ALL_STATS_SORTED = sorted(set(ALL_STATS))

OPERATIONS = ['add', 'set', 'mul']

ORDERS = [
    '0x08 — Базовое (SET)',
    '0x10 — Добавление (ADD)',
    '0x20 — Умножение (MUL)',
    '0x40 — Бонус (ADD)',
    '0x60 — Финал (ADD)',
]
ORDER_VALUES = ['0x08', '0x10', '0x20', '0x40', '0x60']


class StatTableWidget(QWidget):
    """A table widget for editing stat rows (add/set/mul + stat + order + value)."""
    changed = pyqtSignal()

    def __init__(self, parent=None, show_order=True):
        super().__init__(parent)
        self.show_order = show_order
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        # Table
        cols = 4 if self.show_order else 3
        self.table = QTableWidget(0, cols)
        headers = [tr('col_operation'), tr('col_stat'), tr('col_order'), tr('col_value')]
        if not self.show_order:
            headers = [tr('col_operation'), tr('col_stat'), tr('col_value')]
        self.table.setHorizontalHeaderLabels(headers)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setAlternatingRowColors(True)
        self.table.setMinimumHeight(150)
        self.table.setMaximumHeight(380)  # Increased: fits ~10 rows comfortably
        layout.addWidget(self.table)

        # Buttons
        btn_layout = QHBoxLayout()
        self.btn_add = QPushButton(tr('btn_add'))
        self.btn_add.setObjectName('btn_add')
        self.btn_remove = QPushButton(tr('btn_remove'))
        self.btn_remove.setObjectName('btn_remove')
        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_remove)
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        self.btn_add.clicked.connect(self._add_row)
        self.btn_remove.clicked.connect(self._remove_row)

    def _add_row(self):
        row = self.table.rowCount()
        self.table.insertRow(row)

        # Operation combo
        op_combo = NoWheelComboBox()
        op_combo.addItems(OPERATIONS)
        op_combo.currentIndexChanged.connect(self.changed.emit)
        self.table.setCellWidget(row, 0, op_combo)

        # Stat combo — click to open full list, type to filter
        stat_combo = StatComboBox(ALL_STATS_SORTED)
        stat_combo.currentIndexChanged.connect(self.changed.emit)
        stat_combo.editTextChanged.connect(lambda _: self.changed.emit())
        self.table.setCellWidget(row, 1, stat_combo)

        if self.show_order:
            # Order combo
            order_combo = NoWheelComboBox()
            order_combo.addItems(ORDERS)
            order_combo.setCurrentIndex(1)  # Default: 0x10 ADD
            order_combo.currentIndexChanged.connect(self.changed.emit)
            self.table.setCellWidget(row, 2, order_combo)
            # Value
            val_item = QTableWidgetItem('0')
            self.table.setItem(row, 3, val_item)
        else:
            # Value
            val_item = QTableWidgetItem('0')
            self.table.setItem(row, 2, val_item)

        self.table.cellChanged.connect(lambda r, c: self.changed.emit())
        self.changed.emit()

    def _remove_row(self):
        row = self.table.currentRow()
        if row >= 0:
            self.table.removeRow(row)
            self.changed.emit()

    def get_rows(self) -> list:
        """Returns list of dicts: {op, stat, order, value}"""
        rows = []
        for r in range(self.table.rowCount()):
            op_w = self.table.cellWidget(r, 0)
            stat_w = self.table.cellWidget(r, 1)
            op = op_w.currentText() if op_w else 'add'
            # currentText() works for both editable and non-editable combos
            stat = stat_w.currentText() if stat_w else ''

            if self.show_order:
                order_w = self.table.cellWidget(r, 2)
                order = ORDER_VALUES[order_w.currentIndex()] if order_w else '0x10'
                val_item = self.table.item(r, 3)
            else:
                order = '0x60'
                val_item = self.table.item(r, 2)

            value = val_item.text() if val_item else '0'
            if stat:
                rows.append({'op': op, 'stat': stat, 'order': order, 'value': value})
        return rows

    def clear_rows(self):
        self.table.setRowCount(0)


# ─────────────────────────────────────────────
#  NPC / SKILL LIST TABLE  (id + level)
# ─────────────────────────────────────────────

class SkillListWidget(QWidget):
    """Simple table: skill id + level."""
    changed = pyqtSignal()

    def __init__(self, parent=None, col1='ID', col2='Уровень'):
        super().__init__(parent)
        self.col1 = col1
        self.col2 = col2
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels([self.col1, self.col2])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setMaximumHeight(180)
        layout.addWidget(self.table)

        btn_layout = QHBoxLayout()
        self.btn_add = QPushButton(tr('btn_add'))
        self.btn_add.setObjectName('btn_add')
        self.btn_remove = QPushButton(tr('btn_remove'))
        self.btn_remove.setObjectName('btn_remove')
        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_remove)
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        self.btn_add.clicked.connect(self._add_row)
        self.btn_remove.clicked.connect(self._remove_row)
        self.table.cellChanged.connect(lambda r, c: self.changed.emit())

    def _add_row(self):
        row = self.table.rowCount()
        self.table.insertRow(row)
        self.table.setItem(row, 0, QTableWidgetItem(''))
        self.table.setItem(row, 1, QTableWidgetItem('1'))
        self.changed.emit()

    def _remove_row(self):
        row = self.table.currentRow()
        if row >= 0:
            self.table.removeRow(row)
            self.changed.emit()

    def get_rows(self) -> list:
        rows = []
        for r in range(self.table.rowCount()):
            id_item = self.table.item(r, 0)
            lv_item = self.table.item(r, 1)
            id_val = id_item.text().strip() if id_item else ''
            lv_val = lv_item.text().strip() if lv_item else '1'
            if id_val:
                rows.append({'id': id_val, 'level': lv_val})
        return rows

    def clear_rows(self):
        self.table.setRowCount(0)


# ─────────────────────────────────────────────
#  TWO-COLUMN TABLE  (id + count, generic)
# ─────────────────────────────────────────────

class IdCountTableWidget(QWidget):
    """Generic two-column table: id + count."""
    changed = pyqtSignal()

    def __init__(self, parent=None, col1='ID', col2='Кол-во', default_count='1'):
        super().__init__(parent)
        self.col1 = col1
        self.col2 = col2
        self.default_count = default_count
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels([self.col1, self.col2])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setMaximumHeight(150)
        layout.addWidget(self.table)

        btn_layout = QHBoxLayout()
        self.btn_add = QPushButton(tr('btn_add'))
        self.btn_add.setObjectName('btn_add')
        self.btn_remove = QPushButton(tr('btn_remove'))
        self.btn_remove.setObjectName('btn_remove')
        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_remove)
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        self.btn_add.clicked.connect(self._add_row)
        self.btn_remove.clicked.connect(self._remove_row)
        self.table.cellChanged.connect(lambda r, c: self.changed.emit())

    def _add_row(self):
        row = self.table.rowCount()
        self.table.insertRow(row)
        self.table.setItem(row, 0, QTableWidgetItem(''))
        self.table.setItem(row, 1, QTableWidgetItem(self.default_count))
        self.changed.emit()

    def _remove_row(self):
        row = self.table.currentRow()
        if row >= 0:
            self.table.removeRow(row)
            self.changed.emit()

    def get_rows(self) -> list:
        rows = []
        for r in range(self.table.rowCount()):
            id_item = self.table.item(r, 0)
            cnt_item = self.table.item(r, 1)
            id_val = id_item.text().strip() if id_item else ''
            cnt_val = cnt_item.text().strip() if cnt_item else '1'
            if id_val:
                rows.append({'id': id_val, 'count': cnt_val})
        return rows

    def clear_rows(self):
        self.table.setRowCount(0)


# ─────────────────────────────────────────────
#  XML SYNTAX HIGHLIGHTER
# ─────────────────────────────────────────────

class XmlHighlighter(QSyntaxHighlighter):
    """Simple XML syntax highlighting."""

    def __init__(self, document):
        super().__init__(document)
        self._rules = []

        def fmt(color, bold=False):
            f = QTextCharFormat()
            f.setForeground(QColor(color))
            if bold:
                f.setFontWeight(QFont.Bold)
            return f

        # Tag names: <skill, </weapon, etc.
        self._rules.append((re.compile(r'</?[\w:-]+'), fmt('#89b4fa', True)))
        # Attribute names
        self._rules.append((re.compile(r'\b[\w:-]+='), fmt('#f5c2e7')))
        # Attribute values "..."
        self._rules.append((re.compile(r'"[^"]*"'), fmt('#a6e3a1')))
        # Comments <!-- ... -->
        self._rules.append((re.compile(r'<!--.*?-->', re.DOTALL), fmt('#6c7086', False)))
        # Tags < >
        self._rules.append((re.compile(r'[<>/]'), fmt('#cba6f7')))
        # Numbers
        self._rules.append((re.compile(r'\b\d+\.?\d*\b'), fmt('#fab387')))
        # Processing instruction
        self._rules.append((re.compile(r'<\?.*?\?>'), fmt('#6c7086')))
        # DOCTYPE
        self._rules.append((re.compile(r'<!DOCTYPE.*?>'), fmt('#6c7086')))

    def highlightBlock(self, text):
        for pattern, fmt in self._rules:
            for m in pattern.finditer(text):
                self.setFormat(m.start(), m.end() - m.start(), fmt)


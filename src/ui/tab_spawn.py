# -*- coding: utf-8 -*-
"""Spawn Tab — создание XML для спавнов."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QGroupBox, QLabel, QLineEdit, QComboBox,
    QTextEdit, QPushButton, QSplitter, QScrollArea,
    QFileDialog, QMessageBox, QTableWidget, QTableWidgetItem,
    QHeaderView, QAbstractItemView, QFrame
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from i18n import tr
from ui.widgets import XmlHighlighter

PERIOD_OPTIONS = ['none', 'day', 'night']


# ── XML Generator ────────────────────────────────

def generate_spawn_xml(blocks: list) -> str:
    lines = [
        '<?xml version="1.0" encoding="utf-8"?>',
        '<!DOCTYPE list SYSTEM "spawn.dtd">',
        '<list>',
    ]

    for block in blocks:
        count = block.get('count', '1')
        respawn = block.get('respawn', '60')
        rnd = block.get('respawn_random', '0')
        period = block.get('period_of_day', 'none')
        npc_id = block.get('npc_id', '0')
        zone_type = block.get('zone_type', 'territory')
        points = block.get('points', [])

        lines.append(f'\t<spawn count="{count}" respawn="{respawn}" respawn_random="{rnd}" period_of_day="{period}">')

        if zone_type == 'territory' and points:
            lines.append('\t\t<territory>')
            for p in points:
                x = p.get('x', '0')
                y = p.get('y', '0')
                zmin = p.get('zmin', '-5000')
                zmax = p.get('zmax', '-4800')
                lines.append(f'\t\t\t<add x="{x}" y="{y}" zmin="{zmin}" zmax="{zmax}" />')
            lines.append('\t\t</territory>')
        elif zone_type == 'point' and points:
            p = points[0]
            x, y, z = p.get('x', '0'), p.get('y', '0'), p.get('zmin', '0')
            h = p.get('zmax', '0')  # reuse zmax field as heading for points
            lines.append(f'\t\t<point x="{x}" y="{y}" z="{z}" h="{h}" />')
        elif zone_type == 'rectangle' and points:
            p = points[0]
            x1, y1 = p.get('x', '0'), p.get('y', '0')
            zmin, zmax = p.get('zmin', '-5000'), p.get('zmax', '-4800')
            x2 = p.get('x2', str(int(x1) + 500 if x1.lstrip('-').isdigit() else 0))
            y2 = p.get('y2', str(int(y1) + 500 if y1.lstrip('-').isdigit() else 0))
            lines.append(f'\t\t<rectangle x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" zmin="{zmin}" zmax="{zmax}" />')

        if npc_id:
            lines.append(f'\t\t<npc id="{npc_id}" />')

        lines.append('\t</spawn>')

    lines.append('</list>')
    return '\n'.join(lines)


# ── Spawn Block Widget ─────────────────────────────

class SpawnBlockWidget(QGroupBox):
    """A single spawn block editor."""

    def __init__(self, number: int, parent=None):
        super().__init__(f'Блок спауна #{number}', parent)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self._e_npc_id = QLineEdit()
        self._e_npc_id.setPlaceholderText('ID моба/НПЦ')
        self._e_npc_id.setToolTip('ID НПЦ или монстра из файлов датапака npc/.')
        form.addRow(tr('field_npc_id') + ':', self._e_npc_id)

        self._e_count = QLineEdit('1')
        self._e_count.setToolTip('Сколько мобов в этой территории.\nОбычно 1, для больших локаций можно 3-5.')
        form.addRow(tr('field_count') + ':', self._e_count)

        self._e_respawn = QLineEdit('60')
        self._e_respawn.setToolTip('Время до следующего спауна в секундах после смерти моба.')
        form.addRow(tr('field_respawn') + ':', self._e_respawn)

        self._e_respawn_rnd = QLineEdit('0')
        self._e_respawn_rnd.setToolTip('Случайное добавление к времени респауна (сек).\nНапример respawn=60 + random=30 = 60-90 сек.')
        form.addRow(tr('field_respawn_random') + ':', self._e_respawn_rnd)

        self._cb_period = QComboBox()
        self._cb_period.addItems(PERIOD_OPTIONS)
        self._cb_period.setToolTip('none — спаун всегда\nday — только днём (6:00-20:00)\nnight — только ночью (20:00-6:00)')
        form.addRow(tr('field_period_of_day') + ':', self._cb_period)

        self._cb_zone_type = QComboBox()
        self._cb_zone_type.addItems([
            tr('spawn_type_territory'),
            tr('spawn_type_point'),
            tr('spawn_type_rectangle'),
        ])
        self._cb_zone_type.setToolTip(
            'Территория — полигон из точек, моб появляется случайно внутри.\n'
            'Точка — фиксированное место с ориентацией.\n'
            'Прямоугольник — прямоугольная зона.'
        )
        form.addRow(tr('spawn_type') + ':', self._cb_zone_type)

        layout.addLayout(form)

        # Points table (territory / point)
        self._tbl_label = QLabel('Точки территории (x, y, zmin, zmax):')
        self._tbl_label.setObjectName('lbl_hint')
        layout.addWidget(self._tbl_label)

        self._tbl = QTableWidget(0, 4)
        self._tbl.setHorizontalHeaderLabels(['X', 'Y', 'Z min', 'Z max'])
        self._tbl.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self._tbl.setSelectionBehavior(QAbstractItemView.SelectRows)
        self._tbl.setMaximumHeight(150)
        layout.addWidget(self._tbl)

        btn_row = QHBoxLayout()
        btn_add = QPushButton(tr('add_point'))
        btn_add.setObjectName('btn_add')
        btn_rem = QPushButton(tr('btn_remove'))
        btn_rem.setObjectName('btn_remove')
        btn_add.clicked.connect(self._add_point)
        btn_rem.clicked.connect(self._remove_point)
        btn_row.addWidget(btn_add)
        btn_row.addWidget(btn_rem)
        btn_row.addStretch()
        layout.addLayout(btn_row)

        # Separator
        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet('color: #45475a;')
        layout.addWidget(sep)

        self._cb_zone_type.currentIndexChanged.connect(self._update_table_header)
        self._update_table_header()

    def _update_table_header(self):
        idx = self._cb_zone_type.currentIndex()
        if idx == 1:  # point
            self._tbl.setHorizontalHeaderLabels(['X', 'Y', 'Z', 'Heading'])
            self._tbl_label.setText('Точка (x, y, z, heading):')
        elif idx == 2:  # rectangle
            self._tbl.setHorizontalHeaderLabels(['X1', 'Y1', 'Z min', 'Z max'])
            self._tbl_label.setText('Прямоугольник (x1, y1, zmin, zmax):')
        else:
            self._tbl.setHorizontalHeaderLabels(['X', 'Y', 'Z min', 'Z max'])
            self._tbl_label.setText('Точки территории (x, y, zmin, zmax):')

    def _add_point(self):
        row = self._tbl.rowCount()
        self._tbl.insertRow(row)
        defaults = ['0', '0', '-5000', '-4800']
        for col, val in enumerate(defaults):
            self._tbl.setItem(row, col, QTableWidgetItem(val))

    def _remove_point(self):
        row = self._tbl.currentRow()
        if row >= 0:
            self._tbl.removeRow(row)

    def get_data(self) -> dict:
        zone_idx = self._cb_zone_type.currentIndex()
        zone_types = ['territory', 'point', 'rectangle']
        zone_type = zone_types[zone_idx]

        points = []
        for r in range(self._tbl.rowCount()):
            row_data = {}
            keys = ['x', 'y', 'zmin', 'zmax']
            if zone_idx == 1:
                keys = ['x', 'y', 'zmin', 'zmax']  # zmax used as heading
            for col, key in enumerate(keys):
                item = self._tbl.item(r, col)
                row_data[key] = item.text() if item else '0'
            points.append(row_data)

        return {
            'npc_id': self._e_npc_id.text().strip(),
            'count': self._e_count.text().strip() or '1',
            'respawn': self._e_respawn.text().strip() or '60',
            'respawn_random': self._e_respawn_rnd.text().strip() or '0',
            'period_of_day': self._cb_period.currentText(),
            'zone_type': zone_type,
            'points': points,
        }


# ── Tab Widget ────────────────────────────────────

class SpawnTab(QWidget):
    def __init__(self):
        super().__init__()
        self._blocks: list[SpawnBlockWidget] = []
        self._block_counter = 0
        self._setup_ui()
        self._add_block()
        self._schedule_preview()

    def _setup_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(8, 8, 8, 8)

        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)

        # ── LEFT ────────────────────────────────
        form_container = QWidget()
        form_container.setMinimumWidth(480)
        form_outer = QVBoxLayout(form_container)
        form_outer.setContentsMargins(0, 0, 0, 0)

        # Header controls
        header = QHBoxLayout()
        lbl = QLabel(tr('spawn_blocks_label'))
        lbl.setObjectName('lbl_section')
        header.addWidget(lbl)
        header.addStretch()

        btn_add_block = QPushButton(tr('add_spawn_block'))
        btn_add_block.setObjectName('btn_add')
        btn_add_block.clicked.connect(self._add_block)
        header.addWidget(btn_add_block)

        btn_rem_block = QPushButton(tr('remove_spawn_block'))
        btn_rem_block.setObjectName('btn_remove')
        btn_rem_block.clicked.connect(self._remove_last_block)
        header.addWidget(btn_rem_block)

        form_outer.addLayout(header)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        self._blocks_widget = QWidget()
        self._blocks_layout = QVBoxLayout(self._blocks_widget)
        self._blocks_layout.setSpacing(6)
        self._blocks_layout.setContentsMargins(4, 4, 4, 4)
        self._blocks_layout.addStretch()

        scroll.setWidget(self._blocks_widget)
        form_outer.addWidget(scroll)

        save_btn = QPushButton(tr('btn_save'))
        save_btn.setObjectName('btn_save')
        save_btn.setMinimumHeight(40)
        save_btn.clicked.connect(self._save_xml)
        form_outer.addWidget(save_btn)
        self._save_btn = save_btn

        splitter.addWidget(form_container)

        # ── RIGHT ────────────────────────────────
        preview_cont = QWidget()
        prev_layout = QVBoxLayout(preview_cont)
        prev_layout.setContentsMargins(0, 0, 0, 0)

        hint = QLabel(
            '📋 Файл спавна привязывается к координатам карты.\n'
            'Имя файла обычно соответствует сектору: например 22_16.xml\n'
            'Добавляйте столько блоков, сколько нужно мест спавна.'
        )
        hint.setObjectName('lbl_hint')
        hint.setWordWrap(True)
        prev_layout.addWidget(hint)

        lbl2 = QLabel(tr('preview_title'))
        lbl2.setObjectName('lbl_section')
        prev_layout.addWidget(lbl2)

        self._preview = QTextEdit()
        self._preview.setReadOnly(True)
        self._preview.setFont(QFont('Consolas', 11))
        self._highlighter = XmlHighlighter(self._preview.document())
        prev_layout.addWidget(self._preview)

        splitter.addWidget(preview_cont)
        splitter.setSizes([500, 500])

        self._preview_timer = QTimer()
        self._preview_timer.setSingleShot(True)
        self._preview_timer.timeout.connect(self._refresh_preview)

    def _add_block(self):
        self._block_counter += 1
        block = SpawnBlockWidget(self._block_counter)
        self._blocks.append(block)

        # Insert before stretch
        idx = self._blocks_layout.count() - 1
        self._blocks_layout.insertWidget(idx, block)

        # Connect changes
        block._e_npc_id.textChanged.connect(self._schedule_preview)
        block._e_count.textChanged.connect(self._schedule_preview)
        block._e_respawn.textChanged.connect(self._schedule_preview)
        block._e_respawn_rnd.textChanged.connect(self._schedule_preview)
        block._cb_period.currentIndexChanged.connect(self._schedule_preview)
        block._cb_zone_type.currentIndexChanged.connect(self._schedule_preview)
        block._tbl.cellChanged.connect(lambda r, c: self._schedule_preview())
        block._tbl.model().rowsInserted.connect(lambda: self._schedule_preview())
        block._tbl.model().rowsRemoved.connect(lambda: self._schedule_preview())

        self._schedule_preview()

    def _remove_last_block(self):
        if len(self._blocks) > 1:
            block = self._blocks.pop()
            self._blocks_layout.removeWidget(block)
            block.deleteLater()
            self._schedule_preview()

    def _schedule_preview(self, *_):
        self._preview_timer.start(200)

    def _refresh_preview(self):
        blocks_data = [b.get_data() for b in self._blocks]
        self._preview.setPlainText(generate_spawn_xml(blocks_data))

    def _save_xml(self):
        blocks_data = [b.get_data() for b in self._blocks]
        xml = generate_spawn_xml(blocks_data)
        fname, _ = QFileDialog.getSaveFileName(
            self, tr('save_dialog_title'),
            'spawn.xml', tr('save_filter')
        )
        if fname:
            with open(fname, 'w', encoding='utf-8') as f:
                f.write(xml)
            p = self.parent()
            while p:
                if hasattr(p, 'show_status'):
                    p.show_status(tr('status_saved', path=fname))
                    break
                p = p.parent()

    def retranslate(self):
        self._save_btn.setText(tr('btn_save'))
        self._schedule_preview()


# -*- coding: utf-8 -*-
"""Option Data Tab — создание XML для бонусов аугментации."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QGroupBox, QLabel, QLineEdit,
    QTextEdit, QPushButton, QSplitter, QScrollArea,
    QFileDialog, QMessageBox
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from i18n import tr
from ui.widgets import StatTableWidget, XmlHighlighter

# ── XML Generator ────────────────────────────────

def generate_option_data_xml(entries: list) -> str:
    """
    entries: list of dicts {id, stats: [{op, stat, order, value}]}
    """
    lines = [
        "<?xml version='1.0' encoding='utf-8'?>",
        '<!DOCTYPE list SYSTEM "option_data.dtd">',
        '<list>',
    ]

    for entry in entries:
        eid = str(entry.get('id', '0')).strip() or '0'
        stats = entry.get('stats', [])
        lines.append(f'\t<option_data id="{eid}">')
        if stats:
            lines.append('\t\t<for>')
            for s in stats:
                op = s.get('op', 'add')
                stat = s.get('stat', '')
                order = s.get('order', '0x60')
                value = s.get('value', '0')
                if stat:
                    lines.append(f'\t\t\t<{op} order="{order}" stat="{stat}" value="{value}" />')
            lines.append('\t\t</for>')
        lines.append('\t</option_data>')

    lines.append('</list>')
    return '\n'.join(lines)


# ── Single Option Entry Widget ─────────────────────

class OptionEntryWidget(QGroupBox):
    def __init__(self, number: int, parent=None):
        super().__init__(f'Option Data #{number}', parent)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)

        form = QFormLayout()
        self._e_id = QLineEdit()
        self._e_id.setPlaceholderText(f'Уникальный ID (например: 90001)')
        self._e_id.setToolTip(
            'Уникальный ID опции аугментации.\n'
            'ID привязывается к variationdata — файлам вариаций, '
            'которые определяют какая опция выпадет при аугментации.'
        )
        form.addRow('ID:', self._e_id)
        layout.addLayout(form)

        hint = QLabel(
            'Добавьте статы, которые даёт эта опция.\n'
            'Порядок 0x60 = финальное добавление (стандартный для option_data).'
        )
        hint.setObjectName('lbl_hint')
        hint.setWordWrap(True)
        layout.addWidget(hint)

        self._stat_table = StatTableWidget(show_order=True)
        layout.addWidget(self._stat_table)

    def get_data(self) -> dict:
        return {
            'id': self._e_id.text().strip(),
            'stats': self._stat_table.get_rows(),
        }

    def connect_changed(self, callback):
        self._e_id.textChanged.connect(callback)
        self._stat_table.changed.connect(callback)


# ── Tab Widget ────────────────────────────────────

class OptionDataTab(QWidget):
    def __init__(self):
        super().__init__()
        self._entries: list[OptionEntryWidget] = []
        self._entry_counter = 0
        self._setup_ui()
        self._add_entry()
        self._schedule_preview()

    def _setup_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(8, 8, 8, 8)

        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)

        # ── LEFT ─────────────────────────────────
        form_container = QWidget()
        form_container.setMinimumWidth(460)
        form_outer = QVBoxLayout(form_container)
        form_outer.setContentsMargins(0, 0, 0, 0)

        # Header
        header = QHBoxLayout()
        lbl = QLabel('Option Data записи:')
        lbl.setObjectName('lbl_section')
        header.addWidget(lbl)
        header.addStretch()

        btn_add = QPushButton(tr('btn_add'))
        btn_add.setObjectName('btn_add')
        btn_add.clicked.connect(self._add_entry)
        header.addWidget(btn_add)

        btn_rem = QPushButton(tr('btn_remove'))
        btn_rem.setObjectName('btn_remove')
        btn_rem.clicked.connect(self._remove_last)
        header.addWidget(btn_rem)

        form_outer.addLayout(header)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        self._entries_widget = QWidget()
        self._entries_layout = QVBoxLayout(self._entries_widget)
        self._entries_layout.setSpacing(8)
        self._entries_layout.setContentsMargins(4, 4, 4, 4)
        self._entries_layout.addStretch()

        scroll.setWidget(self._entries_widget)
        form_outer.addWidget(scroll)

        save_btn = QPushButton(tr('btn_save'))
        save_btn.setObjectName('btn_save')
        save_btn.setMinimumHeight(40)
        save_btn.clicked.connect(self._save_xml)
        form_outer.addWidget(save_btn)
        self._save_btn = save_btn

        splitter.addWidget(form_container)

        # ── RIGHT ─────────────────────────────────
        preview_cont = QWidget()
        prev_layout = QVBoxLayout(preview_cont)
        prev_layout.setContentsMargins(0, 0, 0, 0)

        hint = QLabel(tr('od_hint'))
        hint.setObjectName('lbl_hint')
        hint.setWordWrap(True)
        prev_layout.addWidget(hint)

        hint2 = QLabel(
            '📋 Файлы option_data хранятся в папке option_data/\n'
            'и называются по диапазону ID: например 90001-90099.xml\n'
            'Ссылки на ID указываются в файлах variationdata/'
        )
        hint2.setObjectName('lbl_hint')
        hint2.setWordWrap(True)
        prev_layout.addWidget(hint2)

        lbl2 = QLabel(tr('preview_title'))
        lbl2.setObjectName('lbl_section')
        prev_layout.addWidget(lbl2)

        self._preview = QTextEdit()
        self._preview.setReadOnly(True)
        self._preview.setFont(QFont('Consolas', 11))
        self._highlighter = XmlHighlighter(self._preview.document())
        prev_layout.addWidget(self._preview)

        splitter.addWidget(preview_cont)
        splitter.setSizes([460, 540])

        self._preview_timer = QTimer()
        self._preview_timer.setSingleShot(True)
        self._preview_timer.timeout.connect(self._refresh_preview)

    def _add_entry(self):
        self._entry_counter += 1
        entry = OptionEntryWidget(self._entry_counter)
        self._entries.append(entry)
        idx = self._entries_layout.count() - 1
        self._entries_layout.insertWidget(idx, entry)
        entry.connect_changed(self._schedule_preview)
        self._schedule_preview()

    def _remove_last(self):
        if len(self._entries) > 1:
            entry = self._entries.pop()
            self._entries_layout.removeWidget(entry)
            entry.deleteLater()
            self._schedule_preview()

    def _schedule_preview(self, *_):
        self._preview_timer.start(200)

    def _refresh_preview(self):
        entries = [e.get_data() for e in self._entries]
        self._preview.setPlainText(generate_option_data_xml(entries))

    def _save_xml(self):
        entries = [e.get_data() for e in self._entries]
        xml = generate_option_data_xml(entries)
        fname, _ = QFileDialog.getSaveFileName(
            self, tr('save_dialog_title'),
            'option_data.xml', tr('save_filter')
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


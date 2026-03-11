# -*- coding: utf-8 -*-
"""Multisell Tab — создание XML для мультиселлов."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QGroupBox, QLabel, QLineEdit, QComboBox, QCheckBox,
    QTextEdit, QPushButton, QSplitter, QScrollArea,
    QFileDialog, QMessageBox, QFrame
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from i18n import tr
from ui.widgets import IdCountTableWidget, XmlHighlighter


# ── XML Generator ────────────────────────────────

def generate_multisell_xml(config: dict, items: list) -> str:
    showall = 'true' if config.get('showall') else 'false'
    notax = 'true' if config.get('notax') else 'false'
    keepench = 'true' if config.get('keepenchanted') else 'false'

    lines = [
        "<?xml version='1.0' encoding='utf-8'?>",
        '<list>',
        f'\t<config showall="{showall}" notax="{notax}" keepenchanted="{keepench}" />',
    ]

    for item in items:
        ingredients = item.get('ingredients', [])
        productions = item.get('productions', [])
        if not ingredients and not productions:
            continue

        lines.append('\t<item>')
        for ing in ingredients:
            lines.append(f'\t\t<ingredient id="{ing["id"]}" count="{ing["count"]}" />')
        for prod in productions:
            lines.append(f'\t\t<production id="{prod["id"]}" count="{prod["count"]}" />')
        lines.append('\t</item>')

    lines.append('</list>')
    return '\n'.join(lines)


# ── Exchange Item Widget ─────────────────────────

class ExchangeItemWidget(QGroupBox):
    """One exchange item (ingredients → productions)."""

    def __init__(self, number: int, parent=None):
        super().__init__(f'Обмен #{number}', parent)
        self._build_ui()

    def _build_ui(self):
        layout = QHBoxLayout(self)

        # Ingredients
        ing_grp = QGroupBox(tr('group_ms_ingredients'))
        ing_layout = QVBoxLayout(ing_grp)
        ing_hint = QLabel('Что игрок отдаёт.\nID=-300 → Слава, ID=57 → Adena')
        ing_hint.setObjectName('lbl_hint')
        ing_layout.addWidget(ing_hint)
        self._ing_table = IdCountTableWidget(
            col1=tr('col_ms_id'), col2=tr('col_ms_count'), default_count='1'
        )
        ing_layout.addWidget(self._ing_table)
        layout.addWidget(ing_grp)

        # Arrow
        arrow = QLabel('→')
        arrow.setAlignment(Qt.AlignCenter)
        arrow.setStyleSheet('font-size: 24px; color: #a6e3a1; min-width: 30px;')
        layout.addWidget(arrow)

        # Productions
        prod_grp = QGroupBox(tr('group_ms_products'))
        prod_layout = QVBoxLayout(prod_grp)
        prod_hint = QLabel('Что игрок получает.')
        prod_hint.setObjectName('lbl_hint')
        prod_layout.addWidget(prod_hint)
        self._prod_table = IdCountTableWidget(
            col1=tr('col_ms_id'), col2=tr('col_ms_count'), default_count='1'
        )
        prod_layout.addWidget(self._prod_table)
        layout.addWidget(prod_grp)

    def get_data(self) -> dict:
        return {
            'ingredients': self._ing_table.get_rows(),
            'productions': self._prod_table.get_rows(),
        }

    def connect_changed(self, callback):
        self._ing_table.changed.connect(callback)
        self._prod_table.changed.connect(callback)


# ── Tab Widget ────────────────────────────────────

class MultisellTab(QWidget):
    def __init__(self):
        super().__init__()
        self._items: list[ExchangeItemWidget] = []
        self._item_counter = 0
        self._setup_ui()
        self._add_item()
        self._schedule_preview()

    def _setup_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(8, 8, 8, 8)

        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)

        # ── LEFT ─────────────────────────────────
        form_container = QWidget()
        form_container.setMinimumWidth(500)
        form_outer = QVBoxLayout(form_container)
        form_outer.setContentsMargins(0, 0, 0, 0)

        # Config
        config_grp = QGroupBox(tr('group_ms_config'))
        config_form = QFormLayout(config_grp)

        self._chk_showall = QCheckBox()
        self._chk_showall.setChecked(True)
        self._chk_showall.setToolTip(
            'true — показывает все рецепты, даже если у игрока нет нужных предметов.\n'
            'false — показывает только доступные обмены.'
        )
        config_form.addRow(tr('field_showall') + ':', self._chk_showall)

        self._chk_notax = QCheckBox()
        self._chk_notax.setToolTip(
            'true — без налога (обычно для чистых обменов).\n'
            'false — с налогом замка/крепости.'
        )
        config_form.addRow(tr('field_notax') + ':', self._chk_notax)

        self._chk_keepench = QCheckBox()
        self._chk_keepench.setToolTip(
            'true — сохраняет уровень заточки входного предмета на выходном.\n'
            '⚠ НЕ использовать если в одном блоке два одинаковых нестекуемых предмета!'
        )
        config_form.addRow(tr('field_keepenchanted') + ':', self._chk_keepench)

        form_outer.addWidget(config_grp)

        # Items list header
        items_header = QHBoxLayout()
        items_lbl = QLabel(tr('group_ms_items'))
        items_lbl.setObjectName('lbl_section')
        items_header.addWidget(items_lbl)
        items_header.addStretch()

        btn_add = QPushButton(tr('add_ms_item'))
        btn_add.setObjectName('btn_add')
        btn_add.clicked.connect(self._add_item)
        items_header.addWidget(btn_add)

        btn_rem = QPushButton(tr('remove_ms_item'))
        btn_rem.setObjectName('btn_remove')
        btn_rem.clicked.connect(self._remove_last_item)
        items_header.addWidget(btn_rem)

        form_outer.addLayout(items_header)

        # Scroll for items
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        self._items_widget = QWidget()
        self._items_layout = QVBoxLayout(self._items_widget)
        self._items_layout.setSpacing(6)
        self._items_layout.setContentsMargins(4, 4, 4, 4)
        self._items_layout.addStretch()

        scroll.setWidget(self._items_widget)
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

        hint = QLabel(
            '📋 Мультиселл — это магазин обмена предметов у НПЦ.\n'
            'Имя файла = ID мультиселла, который вызывается в скрипте НПЦ.\n'
            'Например: showMultisell(player, 103) → файл 103.xml'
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
        splitter.setSizes([550, 450])

        # Signals
        self._chk_showall.stateChanged.connect(self._schedule_preview)
        self._chk_notax.stateChanged.connect(self._schedule_preview)
        self._chk_keepench.stateChanged.connect(self._schedule_preview)

        self._preview_timer = QTimer()
        self._preview_timer.setSingleShot(True)
        self._preview_timer.timeout.connect(self._refresh_preview)

    def _add_item(self):
        self._item_counter += 1
        item_widget = ExchangeItemWidget(self._item_counter)
        self._items.append(item_widget)
        idx = self._items_layout.count() - 1
        self._items_layout.insertWidget(idx, item_widget)
        item_widget.connect_changed(self._schedule_preview)
        self._schedule_preview()

    def _remove_last_item(self):
        if len(self._items) > 1:
            item = self._items.pop()
            self._items_layout.removeWidget(item)
            item.deleteLater()
            self._schedule_preview()

    def _schedule_preview(self, *_):
        self._preview_timer.start(200)

    def _collect_config(self) -> dict:
        return {
            'showall': self._chk_showall.isChecked(),
            'notax': self._chk_notax.isChecked(),
            'keepenchanted': self._chk_keepench.isChecked(),
        }

    def _refresh_preview(self):
        config = self._collect_config()
        items = [item.get_data() for item in self._items]
        self._preview.setPlainText(generate_multisell_xml(config, items))

    def _save_xml(self):
        config = self._collect_config()
        items = [item.get_data() for item in self._items]
        xml = generate_multisell_xml(config, items)
        fname, _ = QFileDialog.getSaveFileName(
            self, tr('save_dialog_title'),
            'multisell.xml', tr('save_filter')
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


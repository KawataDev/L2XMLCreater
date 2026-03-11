# -*- coding: utf-8 -*-
"""Main window for L2 XML Creator."""

from PyQt5.QtWidgets import (
    QMainWindow, QTabWidget, QStatusBar, QMenuBar,
    QMenu, QAction, QActionGroup, QWidget
)
from PyQt5.QtCore import Qt

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from i18n import tr, set_language, get_language

from ui.tab_items import ItemsTab
from ui.tab_skills import SkillsTab
from ui.tab_npc import NpcTab
from ui.tab_spawn import SpawnTab
from ui.tab_multisell import MultisellTab
from ui.tab_option_data import OptionDataTab
from ui.tab_faq import FaqTab


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(tr('app_title'))
        self.setMinimumSize(1100, 720)
        self.resize(1300, 800)

        self._build_menu()
        self._build_tabs()
        self._build_status_bar()

    # ── Build UI ────────────────────────────────

    def _build_menu(self):
        menu_bar = self.menuBar()
        lang_menu = menu_bar.addMenu(tr('menu_language'))

        self._lang_group = QActionGroup(self)
        self._lang_group.setExclusive(True)

        act_ru = QAction('🇷🇺  ' + tr('lang_ru'), self, checkable=True)
        act_en = QAction('🇺🇸  ' + tr('lang_en'), self, checkable=True)
        act_ru.setData('ru')
        act_en.setData('en')

        if get_language() == 'ru':
            act_ru.setChecked(True)
        else:
            act_en.setChecked(True)

        for a in (act_ru, act_en):
            self._lang_group.addAction(a)
            lang_menu.addAction(a)

        self._lang_group.triggered.connect(self._on_lang_change)

    def _build_tabs(self):
        self.tabs = QTabWidget()
        self.tabs.setTabPosition(QTabWidget.North)
        self.setCentralWidget(self.tabs)

        self._tab_items = ItemsTab()
        self._tab_skills = SkillsTab()
        self._tab_npc = NpcTab()
        self._tab_spawn = SpawnTab()
        self._tab_multisell = MultisellTab()
        self._tab_option = OptionDataTab()
        self._tab_faq = FaqTab()

        self.tabs.addTab(self._tab_items, tr('tab_items'))
        self.tabs.addTab(self._tab_skills, tr('tab_skills'))
        self.tabs.addTab(self._tab_npc, tr('tab_npc'))
        self.tabs.addTab(self._tab_spawn, tr('tab_spawn'))
        self.tabs.addTab(self._tab_multisell, tr('tab_multisell'))
        self.tabs.addTab(self._tab_option, tr('tab_option_data'))
        self.tabs.addTab(self._tab_faq, tr('tab_faq'))

        self._all_tabs = [
            self._tab_items, self._tab_skills, self._tab_npc,
            self._tab_spawn, self._tab_multisell, self._tab_option,
            self._tab_faq
        ]

    def _build_status_bar(self):
        self._status = QStatusBar()
        self.setStatusBar(self._status)
        self._status.showMessage(tr('status_ready'))

    # ── Language Switch ─────────────────────────

    def _on_lang_change(self, action: QAction):
        lang = action.data()
        set_language(lang)
        self._retranslate()

    def _retranslate(self):
        self.setWindowTitle(tr('app_title'))

        # Update menu
        mb = self.menuBar()
        mb.clear()
        self._build_menu()

        # Update tab labels
        tab_keys = [
            'tab_items', 'tab_skills', 'tab_npc', 'tab_spawn',
            'tab_multisell', 'tab_option_data', 'tab_faq'
        ]
        for i, key in enumerate(tab_keys):
            self.tabs.setTabText(i, tr(key))

        # Update each tab
        for tab in self._all_tabs:
            if hasattr(tab, 'retranslate'):
                tab.retranslate()

        self._status.showMessage(tr('status_ready'))

    def show_status(self, msg: str):
        self._status.showMessage(msg)


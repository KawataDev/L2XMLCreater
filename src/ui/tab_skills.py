# -*- coding: utf-8 -*-
"""Skills Tab — создание XML для скиллов."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QGroupBox, QLabel, QLineEdit, QComboBox, QCheckBox,
    QTextEdit, QPushButton, QSplitter, QScrollArea,
    QFileDialog, QMessageBox, QTableWidget, QTableWidgetItem,
    QHeaderView, QAbstractItemView
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from i18n import tr
from ui.widgets import XmlHighlighter, NoWheelComboBox

# ── Data ────────────────────────────────────────

SKILL_TYPES = [
    'PDAM', 'MDAM', 'MDOT', 'PDOT',
    'BUFF', 'DEBUFF', 'HEAL', 'HOT',
    'RESURRECT', 'AGGRESSION', 'STUN', 'PARALYZE',
    'ROOT', 'SLEEP', 'CONFUSION', 'CHARGE',
    'NEGATE', 'SUMMON', 'MANADAM', 'CP_DAM',
    'CONT', 'PASSIVE', 'TOGGLE', 'FEED',
    'SIGNET', 'SIGNET_CASTTIME', 'ENCHANT', 'UNLOCK'
]

OPERATE_TYPES = ['OP_ACTIVE', 'OP_PASSIVE', 'OP_TOGGLE']

TARGETS = [
    'TARGET_ONE', 'TARGET_SELF', 'TARGET_AREA',
    'TARGET_AURA', 'TARGET_PARTY', 'TARGET_CLAN',
    'TARGET_ALLY', 'TARGET_CORPSE_MOB', 'TARGET_CORPSE_PLAYER',
    'TARGET_GROUND', 'TARGET_NONE', 'TARGET_SUMMON',
    'TARGET_FRONT_AREA', 'TARGET_BEHIND_AREA',
]

MAGIC_TYPES = ['MAGIC', 'PHYSIC', 'BUFF', 'DANCE']

ELEMENTS = ['none', 'fire', 'water', 'wind', 'earth', 'holy', 'unholy']

COMMON_EFFECTS = [
    'Stun', 'Paralyze', 'Root', 'Sleep', 'Confusion',
    'Bleed', 'Poison', 'Silence', 'Disarm', 'Betray',
    'HpDam', 'MpDam', 'CpDam', 'Heal', 'HealOverTime',
    'Mana', 'ManaHealOverTime', 'Recharge',
    'PhysicalDefence', 'MagicDefence',
    'SpeedUp', 'Buff', 'Debuff', 'Blessed',
    'RandomHate', 'Agathion', 'FakeDeath',
]

TOOLTIPS = {
    'id': 'Уникальный ID скилла. Не должен повторяться с другими скиллами.',
    'name': 'Название скилла (отображается в игре и в логах).',
    'levels': 'Количество уровней скилла. Если 1 — обычный скилл.\nЕсли > 1 — нужно задать таблицы значений.',
    'skill_type': '''Тип скилла:
• PDAM — физический урон
• MDAM — магический урон  
• BUFF — положительный эффект
• DEBUFF — отрицательный эффект
• HEAL — лечение
• HOT — регенерация HP (HealOverTime)
• STUN / ROOT / SLEEP — контроль
• AGGRESSION — агрессия
• RESURRECT — воскрешение
• NEGATE — очищение от баффов''',
    'operate_type': '''Тип применения:
• OP_ACTIVE — активный скилл (нужно нажать кнопку)
• OP_PASSIVE — пассивный (всегда активен)
• OP_TOGGLE — переключатель (вкл/выкл)''',
    'target': '''Цель скилла:
• TARGET_ONE — один враг/цель
• TARGET_SELF — сам кастер
• TARGET_AREA — область вокруг цели
• TARGET_AURA — область вокруг кастера
• TARGET_PARTY — вся группа
• TARGET_CLAN — весь клан''',
    'hit_time': 'Время каста в миллисекундах.\n1000мс = 1 секунда. Обычно 1500-3000 для атак.',
    'cool_time': 'Время анимации ПОСЛЕ применения скилла (мс).\nОбычно 500-1000мс.',
    'reuse_delay': 'Перезарядка скилла в миллисекундах.\n5000 = 5 сек, 30000 = 30 сек.',
    'cast_range': 'Максимальная дальность применения (единицы мира).\n600 — обычный диапазон, 900 — дальнобойный.',
    'mp1': 'MP расходуется в НАЧАЛЕ каста (если каст прерван — не расходуется полностью).',
    'mp2': 'MP расходуется при ПРИМЕНЕНИИ скилла (финальный расход).',
    'power': 'Сила скилла. Для урона — базовый урон.\nДля лечения — количество HP.\nДля баффов — обычно 0.',
    'magic_level': 'Уровень магии скилла. Влияет на сопротивление цели.\nОбычно равен уровню персонажа, которому доступен скилл.',
    'effect_point': 'Очки эффекта. Влияют на шанс попадания дебаффа.\nЧем выше — тем сложнее сопротивляться.',
    'over_hit': 'Если true — возможен Over-hit (урон сверх HP).',
    'critical_rate': 'Шанс критического удара скилла (%).\nОбычно 10-30.',
    'element': 'Стихия атаки скилла.',
    'element_power': 'Сила стихийного атрибута (0-300).',
}


# ── XML Generator ────────────────────────────────

def generate_skill_xml(data: dict) -> str:
    skill_id = data.get('id', '0').strip() or '0'
    name = data.get('name', 'Unnamed').strip() or 'Unnamed'
    levels = data.get('levels', '1').strip() or '1'

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<!DOCTYPE list SYSTEM "skill.dtd">',
        '<list>',
        f'\t<skill id="{skill_id}" levels="{levels}" name="{name}">',
    ]

    # Tables
    tables = data.get('tables', [])
    for t in tables:
        tname = t.get('name', '').strip()
        tvals = t.get('values', '').strip()
        if tname and tvals:
            lines.append(f'\t\t<table name="#{tname}">{tvals}</table>')

    def add_set(n, v, default=None):
        v = str(v).strip() if v is not None else ''
        if v and v != (str(default) if default is not None else ''):
            # If value references a table
            if v.startswith('#') or v in ('true', 'false') or v.replace('.', '').replace('-', '').isdigit():
                lines.append(f'\t\t<set name="{n}" value="{v}"/>')
            else:
                lines.append(f'\t\t<set name="{n}" value="{v}"/>')

    icon = data.get('icon', '').strip()
    if icon:
        lines.append(f'\t\t<set name="icon" value="{icon}"/>')

    # Timing
    if data.get('hit_time', '').strip():
        add_set('hitTime', data['hit_time'])
    if data.get('cool_time', '').strip():
        add_set('coolTime', data['cool_time'])
    if data.get('hit_cancel_time', '').strip():
        add_set('hitCancelTime', data['hit_cancel_time'])
    if data.get('reuse_delay', '').strip():
        add_set('reuseDelay', data['reuse_delay'])
    if data.get('cast_range', '').strip():
        add_set('castRange', data['cast_range'])

    # MP
    if data.get('mp_consume1', '').strip():
        add_set('mpConsume1', data['mp_consume1'])
    if data.get('mp_consume2', '').strip():
        add_set('mpConsume2', data['mp_consume2'])

    # Combat
    if data.get('power', '').strip():
        add_set('power', data['power'])
    if data.get('magic_level', '').strip():
        add_set('magicLevel', data['magic_level'])
    if data.get('effect_point', '').strip():
        add_set('effectPoint', data['effect_point'])
    if data.get('over_hit'):
        add_set('overHit', 'true')
    if data.get('critical_rate', '').strip():
        add_set('criticalRate', data['critical_rate'])

    # Element
    element = data.get('element', 'none')
    if element != 'none':
        add_set('element', element)
        if data.get('element_power', '').strip():
            add_set('elementPower', data['element_power'])

    # Magic type
    mt = data.get('magic_type', '')
    if mt:
        add_set('magicType', mt)

    # Core
    target = data.get('target', 'TARGET_ONE')
    add_set('target', target)
    skill_type = data.get('skill_type', 'PDAM')
    add_set('skillType', skill_type)
    operate_type = data.get('operate_type', 'OP_ACTIVE')
    add_set('operateType', operate_type)

    # Extra
    if data.get('next_action', '').strip():
        add_set('nextAction', data['next_action'])
    if data.get('trait', '').strip():
        add_set('trait', data['trait'])

    # Effects
    effects = data.get('effects', [])
    if effects:
        lines.append('\t\t<for>')
        for e in effects:
            name_e = e.get('name', '')
            count = e.get('count', '1')
            time_e = e.get('time', '0')
            value = e.get('value', '0')
            stack_type = e.get('stack_type', '')
            stack_order = e.get('stack_order', '')

            attrs = f'count="{count}" name="{name_e}" time="{time_e}" value="{value}"'
            if stack_type:
                attrs += f' stackType="{stack_type}"'
            if stack_order:
                attrs += f' stackOrder="{stack_order}"'

            # Sub-stats
            sub_stats = e.get('sub_stats', [])
            if sub_stats:
                lines.append(f'\t\t\t<effect {attrs}>')
                for ss in sub_stats:
                    lines.append(f'\t\t\t\t<add order="{ss["order"]}" stat="{ss["stat"]}" value="{ss["value"]}"/>')
                lines.append('\t\t\t</effect>')
            else:
                lines.append(f'\t\t\t<effect {attrs}/>')
        lines.append('\t\t</for>')

    # Conditions
    cond_weapon = data.get('cond_weapon', '').strip()
    if cond_weapon:
        lines.append(f'\t\t<cond msgId="113" addName="1">')
        lines.append(f'\t\t\t<using kind="{cond_weapon}"/>')
        lines.append(f'\t\t</cond>')

    lines.append('\t</skill>')
    lines.append('</list>')
    return '\n'.join(lines)


# ── Tab Widget ────────────────────────────────────

class SkillsTab(QWidget):
    def __init__(self):
        super().__init__()
        self._setup_ui()
        self._connect_signals()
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

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        form_widget = QWidget()
        self._fl = QVBoxLayout(form_widget)
        self._fl.setSpacing(8)
        self._fl.setContentsMargins(4, 4, 4, 4)

        self._build_form()

        scroll.setWidget(form_widget)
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

        lbl = QLabel(tr('preview_title'))
        lbl.setObjectName('lbl_section')
        prev_layout.addWidget(lbl)

        self._preview = QTextEdit()
        self._preview.setReadOnly(True)
        self._preview.setFont(QFont('Consolas', 11))
        self._highlighter = XmlHighlighter(self._preview.document())
        prev_layout.addWidget(self._preview)

        splitter.addWidget(preview_cont)
        splitter.setSizes([500, 500])

    def _build_form(self):
        fl = self._fl

        # ── Basic ─────────────────────────────
        grp = QGroupBox(tr('group_skill_basic'))
        form = QFormLayout(grp)
        form.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)

        self._e_id = QLineEdit()
        self._e_id.setPlaceholderText('например: 90001')
        self._e_id.setToolTip(TOOLTIPS['id'])
        form.addRow(tr('field_id') + ':', self._e_id)

        self._e_name = QLineEdit()
        self._e_name.setPlaceholderText('например: Fire Blast')
        self._e_name.setToolTip(TOOLTIPS['name'])
        form.addRow(tr('field_name') + ':', self._e_name)

        self._e_levels = QLineEdit('1')
        self._e_levels.setToolTip(TOOLTIPS['levels'])
        form.addRow(tr('field_levels') + ':', self._e_levels)

        self._e_icon = QLineEdit()
        self._e_icon.setPlaceholderText('icon.skill90001')
        form.addRow(tr('field_icon') + ':', self._e_icon)

        self._cb_skill_type = QComboBox()
        self._cb_skill_type.addItems(SKILL_TYPES)
        self._cb_skill_type.setToolTip(TOOLTIPS['skill_type'])
        form.addRow(tr('field_skill_type') + ':', self._cb_skill_type)

        self._cb_operate_type = QComboBox()
        self._cb_operate_type.addItems(OPERATE_TYPES)
        self._cb_operate_type.setToolTip(TOOLTIPS['operate_type'])
        form.addRow(tr('field_operate_type') + ':', self._cb_operate_type)

        self._cb_target = QComboBox()
        self._cb_target.addItems(TARGETS)
        self._cb_target.setToolTip(TOOLTIPS['target'])
        form.addRow(tr('field_target') + ':', self._cb_target)

        self._cb_magic_type = QComboBox()
        self._cb_magic_type.addItems(['', 'MAGIC', 'PHYSIC', 'BUFF', 'DANCE'])
        form.addRow(tr('field_magic_type') + ':', self._cb_magic_type)

        fl.addWidget(grp)

        # ── Timing ───────────────────────────────
        grp2 = QGroupBox(tr('group_skill_timing'))
        form2 = QFormLayout(grp2)

        self._e_hit_time = QLineEdit('1500')
        self._e_hit_time.setToolTip(TOOLTIPS['hit_time'])
        form2.addRow(tr('field_hit_time') + ':', self._e_hit_time)

        self._e_cool_time = QLineEdit('500')
        self._e_cool_time.setToolTip(TOOLTIPS['cool_time'])
        form2.addRow(tr('field_cool_time') + ':', self._e_cool_time)

        self._e_hit_cancel = QLineEdit('500')
        form2.addRow(tr('field_hit_cancel_time') + ':', self._e_hit_cancel)

        self._e_reuse = QLineEdit('5000')
        self._e_reuse.setToolTip(TOOLTIPS['reuse_delay'])
        form2.addRow(tr('field_reuse_delay') + ':', self._e_reuse)

        self._e_cast_range = QLineEdit()
        self._e_cast_range.setPlaceholderText('600 (оставить пустым для ближнего)')
        self._e_cast_range.setToolTip(TOOLTIPS['cast_range'])
        form2.addRow(tr('field_cast_range') + ':', self._e_cast_range)

        fl.addWidget(grp2)

        # ── Resources ───────────────────────────
        grp3 = QGroupBox('Ресурсы')
        form3 = QFormLayout(grp3)

        self._e_mp1 = QLineEdit()
        self._e_mp1.setPlaceholderText('необязательно')
        self._e_mp1.setToolTip(TOOLTIPS['mp1'])
        form3.addRow(tr('field_mp_consume1') + ':', self._e_mp1)

        self._e_mp2 = QLineEdit('50')
        self._e_mp2.setToolTip(TOOLTIPS['mp2'])
        form3.addRow(tr('field_mp_consume2') + ':', self._e_mp2)

        fl.addWidget(grp3)

        # ── Combat ──────────────────────────────
        grp4 = QGroupBox(tr('group_skill_combat'))
        form4 = QFormLayout(grp4)

        self._e_power = QLineEdit()
        self._e_power.setPlaceholderText('0 или значение из таблицы: #power')
        self._e_power.setToolTip(TOOLTIPS['power'])
        form4.addRow(tr('field_power') + ':', self._e_power)

        self._e_magic_level = QLineEdit()
        self._e_magic_level.setPlaceholderText('70')
        self._e_magic_level.setToolTip(TOOLTIPS['magic_level'])
        form4.addRow(tr('field_magic_level') + ':', self._e_magic_level)

        self._e_effect_point = QLineEdit()
        self._e_effect_point.setPlaceholderText('необязательно')
        self._e_effect_point.setToolTip(TOOLTIPS['effect_point'])
        form4.addRow(tr('field_effect_point') + ':', self._e_effect_point)

        self._chk_over_hit = QCheckBox()
        self._chk_over_hit.setToolTip(TOOLTIPS['over_hit'])
        form4.addRow(tr('field_over_hit') + ':', self._chk_over_hit)

        self._e_crit_rate = QLineEdit()
        self._e_crit_rate.setPlaceholderText('необязательно')
        self._e_crit_rate.setToolTip(TOOLTIPS['critical_rate'])
        form4.addRow(tr('field_critical_rate') + ':', self._e_crit_rate)

        self._e_next_action = NoWheelComboBox()
        self._e_next_action.setEditable(True)
        self._e_next_action.setInsertPolicy(QComboBox.NoInsert)
        self._e_next_action.addItems(['', 'attack', 'cast', 'move', 'none'])
        self._e_next_action.setCurrentIndex(0)
        self._e_next_action.setToolTip(
            'Действие, которое автоматически выполняется ПОСЛЕ применения скилла.\n\n'
            'attack — сразу атаковать цель (для физических скиллов)\n'
            'cast — начать каст следующего скилла\n'
            'move — начать движение\n'
            'none / пусто — ничего не делать после скилла'
        )
        form4.addRow(tr('field_next_action') + ':', self._e_next_action)

        self._e_trait = QLineEdit()
        self._e_trait.setPlaceholderText('например: SLASH (необязательно)')
        form4.addRow(tr('field_trait') + ':', self._e_trait)

        fl.addWidget(grp4)

        # ── Element ─────────────────────────────
        grp5 = QGroupBox(tr('group_skill_element'))
        form5 = QFormLayout(grp5)

        self._cb_element = QComboBox()
        self._cb_element.addItems(ELEMENTS)
        self._cb_element.setToolTip(TOOLTIPS['element'])
        form5.addRow(tr('field_element') + ':', self._cb_element)

        self._e_elem_power = QLineEdit('0')
        self._e_elem_power.setToolTip(TOOLTIPS['element_power'])
        form5.addRow(tr('field_element_power') + ':', self._e_elem_power)

        fl.addWidget(grp5)

        # ── Conditions ──────────────────────────
        grp6 = QGroupBox(tr('group_skill_cond'))
        form6 = QFormLayout(grp6)

        self._e_cond_weapon = QLineEdit()
        self._e_cond_weapon.setPlaceholderText('например: Dual Sword (необязательно)')
        self._e_cond_weapon.setToolTip('Скилл доступен только при ношении определённого типа оружия.\nПримеры: Dual Sword, Bow, Dagger, Two-handed Weapon')
        form6.addRow('Тип оружия (using kind):', self._e_cond_weapon)

        fl.addWidget(grp6)

        # ── Effects <for> ────────────────────────
        grp7 = QGroupBox(tr('group_skill_effects'))
        eff_layout = QVBoxLayout(grp7)

        eff_hint = QLabel('Эффекты применяются при использовании скилла.\nДля простых атак обычно не нужны.')
        eff_hint.setObjectName('lbl_hint')
        eff_layout.addWidget(eff_hint)

        self._eff_table = QTableWidget(0, 5)
        self._eff_table.setHorizontalHeaderLabels([
            tr('col_effect_name'), tr('col_effect_count'),
            tr('col_effect_time'), tr('col_effect_value'), tr('col_effect_stack')
        ])
        self._eff_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self._eff_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self._eff_table.setMaximumHeight(160)
        eff_layout.addWidget(self._eff_table)

        eff_btns = QHBoxLayout()
        btn_add_eff = QPushButton(tr('btn_add'))
        btn_add_eff.setObjectName('btn_add')
        btn_rem_eff = QPushButton(tr('btn_remove'))
        btn_rem_eff.setObjectName('btn_remove')
        btn_add_eff.clicked.connect(self._add_effect)
        btn_rem_eff.clicked.connect(self._remove_effect)
        eff_btns.addWidget(btn_add_eff)
        eff_btns.addWidget(btn_rem_eff)
        eff_btns.addStretch()
        eff_layout.addLayout(eff_btns)

        fl.addWidget(grp7)

        # ── Tables ──────────────────────────────
        grp8 = QGroupBox(tr('group_skill_tables'))
        tbl_layout = QVBoxLayout(grp8)

        tbl_hint = QLabel(tr('table_hint'))
        tbl_hint.setObjectName('lbl_hint')
        tbl_hint.setWordWrap(True)
        tbl_layout.addWidget(tbl_hint)

        self._tbl_table = QTableWidget(0, 2)
        self._tbl_table.setHorizontalHeaderLabels([tr('col_table_name'), tr('col_table_values')])
        self._tbl_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self._tbl_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self._tbl_table.setMaximumHeight(180)
        tbl_layout.addWidget(self._tbl_table)

        tbl_btns = QHBoxLayout()
        btn_add_t = QPushButton(tr('add_table'))
        btn_add_t.setObjectName('btn_add')
        btn_rem_t = QPushButton(tr('btn_remove'))
        btn_rem_t.setObjectName('btn_remove')
        btn_add_t.clicked.connect(self._add_table_row)
        btn_rem_t.clicked.connect(self._remove_table_row)
        tbl_btns.addWidget(btn_add_t)
        tbl_btns.addWidget(btn_rem_t)
        tbl_btns.addStretch()
        tbl_layout.addLayout(tbl_btns)

        # Quick tables
        quick_lbl = QLabel('Быстро добавить стандартные таблицы:')
        quick_lbl.setObjectName('lbl_hint')
        tbl_layout.addWidget(quick_lbl)

        quick_row = QHBoxLayout()
        for tname in ['power', 'mpConsume2', 'magicLevel', 'effectPoint']:
            btn = QPushButton(tname)
            btn.setMaximumWidth(100)
            btn.clicked.connect(lambda checked, n=tname: self._quick_add_table(n))
            quick_row.addWidget(btn)
        quick_row.addStretch()
        tbl_layout.addLayout(quick_row)

        fl.addWidget(grp8)
        fl.addStretch()

    def _add_effect(self):
        row = self._eff_table.rowCount()
        self._eff_table.insertRow(row)

        # Effect name combo
        cb = QComboBox()
        cb.addItems(COMMON_EFFECTS)
        cb.setEditable(True)
        cb.currentIndexChanged.connect(self._schedule_preview)
        cb.editTextChanged.connect(lambda _: self._schedule_preview())
        self._eff_table.setCellWidget(row, 0, cb)

        for col, val in enumerate(['1', '0', '0', ''], start=1):
            item = QTableWidgetItem(val)
            self._eff_table.setItem(row, col, item)

        self._eff_table.cellChanged.connect(lambda r, c: self._schedule_preview())
        self._schedule_preview()

    def _remove_effect(self):
        row = self._eff_table.currentRow()
        if row >= 0:
            self._eff_table.removeRow(row)
            self._schedule_preview()

    def _add_table_row(self):
        row = self._tbl_table.rowCount()
        self._tbl_table.insertRow(row)
        self._tbl_table.setItem(row, 0, QTableWidgetItem('power'))
        self._tbl_table.setItem(row, 1, QTableWidgetItem(''))
        self._tbl_table.cellChanged.connect(lambda r, c: self._schedule_preview())
        self._schedule_preview()

    def _remove_table_row(self):
        row = self._tbl_table.currentRow()
        if row >= 0:
            self._tbl_table.removeRow(row)
            self._schedule_preview()

    def _quick_add_table(self, name: str):
        row = self._tbl_table.rowCount()
        self._tbl_table.insertRow(row)
        self._tbl_table.setItem(row, 0, QTableWidgetItem(name))
        self._tbl_table.setItem(row, 1, QTableWidgetItem(''))
        self._schedule_preview()

    def _connect_signals(self):
        for w in [self._e_id, self._e_name, self._e_levels, self._e_icon,
                  self._e_hit_time, self._e_cool_time, self._e_hit_cancel,
                  self._e_reuse, self._e_cast_range, self._e_mp1, self._e_mp2,
                  self._e_power, self._e_magic_level, self._e_effect_point,
                  self._e_crit_rate, self._e_trait,
                  self._e_elem_power, self._e_cond_weapon]:
            w.textChanged.connect(self._schedule_preview)
        for w in [self._cb_skill_type, self._cb_operate_type, self._cb_target,
                  self._cb_element, self._cb_magic_type, self._e_next_action]:
            w.currentIndexChanged.connect(self._schedule_preview)
        self._e_next_action.editTextChanged.connect(self._schedule_preview)
        self._chk_over_hit.stateChanged.connect(self._schedule_preview)

        self._preview_timer = QTimer()
        self._preview_timer.setSingleShot(True)
        self._preview_timer.timeout.connect(self._refresh_preview)

    def _schedule_preview(self, *_):
        self._preview_timer.start(200)

    def _collect_effects(self) -> list:
        effects = []
        for r in range(self._eff_table.rowCount()):
            cb = self._eff_table.cellWidget(r, 0)
            name = cb.currentText() if cb else ''
            count = (self._eff_table.item(r, 1) or QTableWidgetItem('1')).text()
            time_v = (self._eff_table.item(r, 2) or QTableWidgetItem('0')).text()
            value = (self._eff_table.item(r, 3) or QTableWidgetItem('0')).text()
            stack = (self._eff_table.item(r, 4) or QTableWidgetItem('')).text()
            if name:
                effects.append({
                    'name': name, 'count': count,
                    'time': time_v, 'value': value,
                    'stack_type': stack, 'stack_order': ''
                })
        return effects

    def _collect_tables(self) -> list:
        tables = []
        for r in range(self._tbl_table.rowCount()):
            n_item = self._tbl_table.item(r, 0)
            v_item = self._tbl_table.item(r, 1)
            n = n_item.text().strip() if n_item else ''
            v = v_item.text().strip() if v_item else ''
            if n:
                tables.append({'name': n, 'values': v})
        return tables

    def _collect_data(self) -> dict:
        return {
            'id': self._e_id.text(),
            'name': self._e_name.text(),
            'levels': self._e_levels.text(),
            'icon': self._e_icon.text(),
            'skill_type': self._cb_skill_type.currentText(),
            'operate_type': self._cb_operate_type.currentText(),
            'target': self._cb_target.currentText(),
            'magic_type': self._cb_magic_type.currentText(),
            'hit_time': self._e_hit_time.text(),
            'cool_time': self._e_cool_time.text(),
            'hit_cancel_time': self._e_hit_cancel.text(),
            'reuse_delay': self._e_reuse.text(),
            'cast_range': self._e_cast_range.text(),
            'mp_consume1': self._e_mp1.text(),
            'mp_consume2': self._e_mp2.text(),
            'power': self._e_power.text(),
            'magic_level': self._e_magic_level.text(),
            'effect_point': self._e_effect_point.text(),
            'over_hit': self._chk_over_hit.isChecked(),
            'critical_rate': self._e_crit_rate.text(),
            'next_action': self._e_next_action.currentText(),
            'trait': self._e_trait.text(),
            'element': self._cb_element.currentText(),
            'element_power': self._e_elem_power.text(),
            'cond_weapon': self._e_cond_weapon.text(),
            'effects': self._collect_effects(),
            'tables': self._collect_tables(),
        }

    def _refresh_preview(self):
        xml = generate_skill_xml(self._collect_data())
        self._preview.setPlainText(xml)

    def _save_xml(self):
        data = self._collect_data()
        if not data['id']:
            QMessageBox.warning(self, tr('error_title'), tr('error_empty_id'))
            return

        xml = generate_skill_xml(data)
        fname, _ = QFileDialog.getSaveFileName(
            self, tr('save_dialog_title'),
            f"{data['id']}.xml", tr('save_filter')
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


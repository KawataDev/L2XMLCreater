# -*- coding: utf-8 -*-
"""
Items Tab — создание XML для weapon, armor, etcitem.
"""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QGroupBox, QLabel, QLineEdit, QComboBox, QCheckBox,
    QTextEdit, QPushButton, QSplitter, QScrollArea,
    QFileDialog, QMessageBox, QSpacerItem, QSizePolicy
)
from PyQt5.QtCore import Qt, QTimer

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from i18n import tr
from ui.widgets import StatTableWidget, XmlHighlighter, SkillListWidget

# ── Data ────────────────────────────────────────

WEAPON_TYPES = [
    'SWORD', 'BLUNT', 'DAGGER', 'BOW', 'CROSSBOW',
    'BIGBLUNT', 'BIGSWORD', 'DUAL', 'DUALDAGGER',
    'FIST', 'POLE', 'RAPIER', 'ANCIENTSWORD', 'ETC', 'NONE'
]
ARMOR_TYPES = ['LIGHT', 'HEAVY', 'MAGIC', 'NONE', 'SIGIL']
ETC_TYPES = [
    'SHOT', 'SCROLL', 'BLESS_SCROLL', 'POTION', 'HERB',
    'MATERIAL', 'QUEST', 'TICKET', 'BOOK', 'ARROW', 'BOLT',
    'RECIPE', 'RUNE', 'OTHER'
]
CRYSTAL_TYPES = ['NONE', 'D', 'C', 'B', 'A', 'S', 'S80', 'S84']
SHOT_COUNTS = ['0', '1', '2']
ELEMENTS = ['fire', 'water', 'wind', 'earth', 'holy', 'unholy']

WEAPON_SLOTS = [
    ('RIGHT_HAND', 'slot_right_hand'),
    ('LEFT_HAND', 'slot_left_hand'),
    ('LEFT_RIGHT_HAND', 'slot_lr_hand'),
]
ARMOR_SLOTS = [
    ('HEAD', 'slot_head'),
    ('CHEST', 'slot_chest'),
    ('LEGS', 'slot_legs'),
    ('FEET', 'slot_feet'),
    ('GLOVES', 'slot_gloves'),
    ('FULL_ARMOR', 'slot_full_armor'),
    ('UNDERWEAR', 'slot_underwear'),
    ('BACK', 'slot_back'),
    ('NECK', 'slot_neck'),
    ('LR_EAR', 'slot_lr_ear'),
    ('LR_FINGER', 'slot_lr_finger'),
    ('LR_BRACELET', 'slot_lr_bracelet'),
]

TOOLTIPS_RU = {
    'id': 'Уникальный числовой ID предмета в датапаке.\nНе может повторяться с другими предметами!',
    'name': 'Название предмета в игре (на английском для датапака).',
    'add_name': 'Дополнительное название, отображается после основного.',
    'crystal_type': 'Кристальный грейд предмета.\nNONE — без грейда, D/C/B/A/S — стандартные грейды.\nВлияет на возможность заточки и распада.',
    'crystal_count': 'Сколько кристаллов даётся при распаде предмета.',
    'crystallizable': 'Если true — предмет можно распасть на кристаллы.',
    'price': 'Цена покупки у NPC-торговца в аденах.',
    'weight': 'Вес предмета в единицах. Влияет на перегруз персонажа.\nОбычные мечи ~1500-2000, луки ~1900-2200.',
    'icon': 'Путь к иконке предмета в клиентских файлах.\nФормат: icon.weapon_имя_i00 или icon.armor_имя_i00',
    'rnd_dam': 'Разброс урона в процентах (0-30).\nКинжалы/луки — обычно 5, мечи — 10, дубины — 20.',
    'soulshots': 'Сколько soul shot расходуется за один удар.\n0 — не использует, 1 — одиночное, 2 — двойное.',
    'spiritshots': 'Сколько spirit shot расходуется за одно применение.\n0 — не использует, 1 — одиночное, 2 — двойное.',
    'mp_consume': 'Количество MP расходуемое на каждый выстрел (для луков).',
    'atk_reuse': 'Задержка переатаки в миллисекундах (для луков и арбалетов).\nОбычно 1500мс для луков.',
    'is_magic': 'Если true — предмет считается магическим оружием.\nВлияет на анимацию и механику атаки.',
    'dropable': 'Если false — предмет нельзя выронить при смерти.',
    'tradeable': 'Если false — предмет нельзя передать другому игроку.',
    'sellable': 'Если false — предмет нельзя продать NPC.',
    'weapon_type': 'Тип оружия. Определяет анимацию, формулу урона и доступные скиллы.',
    'armor_type': 'Тип брони: LIGHT/HEAVY/MAGIC/NONE/SIGIL.',
    'stackable': 'Если true — предметы одного вида складываются в один стак.',
    'immediate_effect': 'Если true — предмет применяется немедленно при получении.',
    'handler': 'Java-класс обработчика для специальных предметов.',
}


# ── XML Generator ────────────────────────────────

def generate_item_xml(data: dict) -> str:
    item_type = data.get('item_type', 'weapon')
    item_id = data.get('id', '').strip() or '0'
    name = data.get('name', '').strip() or 'Unnamed'
    add_name = data.get('add_name', '').strip()

    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<!DOCTYPE list SYSTEM "item.dtd">',
             '<list>']

    tag_open = f'\t<{item_type} id="{item_id}" name="{name}"'
    if add_name:
        tag_open += f' add_name="{add_name}"'
    tag_open += '>'
    lines.append(tag_open)

    # Common sets
    def add_set(name_attr, value):
        if value is not None and str(value).strip() != '':
            lines.append(f'\t\t<set name="{name_attr}" value="{value}"/>')

    crystal_type = data.get('crystal_type', 'NONE')
    add_set('crystal_type', crystal_type)

    if crystal_type != 'NONE' and data.get('crystal_count', '').strip():
        add_set('crystal_count', data['crystal_count'])
        if data.get('crystallizable'):
            add_set('crystallizable', 'true')

    if data.get('is_magic'):
        add_set('is_magic_weapon', 'true')

    icon = data.get('icon', '').strip()
    if icon:
        add_set('icon', icon)

    price = data.get('price', '').strip()
    if price:
        add_set('price', price)

    # Restrictions
    if not data.get('dropable', True):
        add_set('dropable', 'false')
    if not data.get('tradeable', True):
        add_set('tradeable', 'false')
    if not data.get('sellable', True):
        add_set('sellable', 'false')

    # Type-specific sets
    if item_type == 'weapon':
        rnd_dam = data.get('rnd_dam', '10').strip() or '10'
        add_set('rnd_dam', rnd_dam)
        add_set('soulshots', data.get('soulshots', '1'))
        add_set('spiritshots', data.get('spiritshots', '1'))
        add_set('type', data.get('weapon_type', 'SWORD'))

        wp_type = data.get('weapon_type', 'SWORD')
        if wp_type in ('BOW', 'CROSSBOW') and data.get('mp_consume', '').strip():
            add_set('mp_consume', data['mp_consume'])
        if wp_type in ('BOW', 'CROSSBOW') and data.get('atk_reuse', '').strip():
            add_set('atk_reuse', data['atk_reuse'])

    elif item_type == 'armor':
        add_set('type', data.get('armor_type', 'LIGHT'))

    elif item_type == 'etcitem':
        add_set('type', data.get('etc_type', 'MATERIAL'))
        if data.get('stackable'):
            add_set('stackable', 'true')
        if data.get('immediate_effect'):
            add_set('immediate_effect', 'true')
        handler = data.get('handler', '').strip()
        if handler:
            add_set('handler', handler)

    weight = data.get('weight', '').strip()
    if weight:
        add_set('weight', weight)

    # Equip slot
    slot = data.get('slot', '')
    if slot and item_type in ('weapon', 'armor'):
        lines.append('\t\t<equip>')
        lines.append(f'\t\t\t<slot id="{slot}"/>')
        lines.append('\t\t</equip>')

    # Stats <for>
    stats = data.get('stats', [])
    if stats:
        lines.append('\t\t<for>')
        for s in stats:
            op = s.get('op', 'add')
            stat = s.get('stat', '')
            order = s.get('order', '0x10')
            value = s.get('value', '0')
            if stat:
                lines.append(f'\t\t\t<{op} stat="{stat}" order="{order}" value="{value}"/>')
        lines.append('\t\t</for>')

    # enchant4_skill
    e4_id = data.get('enchant4_skill_id', '').strip()
    e4_lv = data.get('enchant4_skill_lv', '1').strip() or '1'
    if e4_id:
        lines.append(f'\t\t<enchant4_skill id="{e4_id}" level="{e4_lv}"/>')

    # Skills granted by item
    item_skills = data.get('item_skills', [])
    if item_skills:
        lines.append('\t\t<skills>')
        for s in item_skills:
            lines.append(f'\t\t\t<skill id="{s["id"]}" level="{s["level"]}"/>')
        lines.append('\t\t</skills>')

    # Attributes
    attrs = data.get('attributes', [])
    if attrs and item_type in ('weapon', 'armor'):
        lines.append('\t\t<attributes>')
        for a in attrs:
            lines.append(f'\t\t\t<attribute element="{a["element"]}" value="{a["value"]}"/>')
        lines.append('\t\t</attributes>')

    lines.append(f'\t</{item_type}>')
    lines.append('</list>')
    return '\n'.join(lines)


# ── Tab Widget ────────────────────────────────────

class ItemsTab(QWidget):
    def __init__(self):
        super().__init__()
        self._setup_ui()
        self._connect_signals()
        self._update_type_widgets()
        self._schedule_preview()

    def _setup_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(8, 8, 8, 8)
        main_layout.setSpacing(8)

        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)

        # ── LEFT: Form ──────────────────────────
        form_container = QWidget()
        form_container.setMinimumWidth(480)
        form_outer = QVBoxLayout(form_container)
        form_outer.setContentsMargins(0, 0, 0, 0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        form_widget = QWidget()
        self._form_layout = QVBoxLayout(form_widget)
        self._form_layout.setSpacing(8)
        self._form_layout.setContentsMargins(4, 4, 4, 4)

        self._build_form()

        scroll.setWidget(form_widget)
        form_outer.addWidget(scroll)

        # Save button
        save_btn = QPushButton(tr('btn_save'))
        save_btn.setObjectName('btn_save')
        save_btn.setMinimumHeight(40)
        save_btn.clicked.connect(self._save_xml)
        form_outer.addWidget(save_btn)
        self._save_btn = save_btn

        splitter.addWidget(form_container)

        # ── RIGHT: Preview ───────────────────────
        preview_container = QWidget()
        preview_layout = QVBoxLayout(preview_container)
        preview_layout.setContentsMargins(0, 0, 0, 0)

        lbl = QLabel(tr('preview_title'))
        lbl.setObjectName('lbl_section')
        preview_layout.addWidget(lbl)

        self._preview = QTextEdit()
        self._preview.setReadOnly(True)
        self._preview.setFont(__import__('PyQt5.QtGui', fromlist=['QFont']).QFont('Consolas', 11))
        self._highlighter = XmlHighlighter(self._preview.document())
        preview_layout.addWidget(self._preview)

        splitter.addWidget(preview_container)
        splitter.setSizes([500, 500])

    def _build_form(self):
        fl = self._form_layout

        # ── Item type selector ───────────────────
        type_grp = QGroupBox('Тип предмета')
        type_form = QFormLayout(type_grp)
        self._cb_item_type = QComboBox()
        self._cb_item_type.addItems(['weapon — Оружие', 'armor — Броня', 'etcitem — Разное'])
        type_form.addRow('Категория:', self._cb_item_type)
        fl.addWidget(type_grp)

        # ── Basic ────────────────────────────────
        basic_grp = QGroupBox(tr('group_basic'))
        basic_form = QFormLayout(basic_grp)
        basic_form.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)

        self._e_id = QLineEdit()
        self._e_id.setPlaceholderText('например: 90001')
        self._e_id.setToolTip(TOOLTIPS_RU['id'])
        basic_form.addRow(tr('field_id') + ':', self._e_id)

        self._e_name = QLineEdit()
        self._e_name.setPlaceholderText('например: My Custom Sword')
        self._e_name.setToolTip(TOOLTIPS_RU['name'])
        basic_form.addRow(tr('field_name') + ':', self._e_name)

        self._e_add_name = QLineEdit()
        self._e_add_name.setPlaceholderText('необязательно')
        self._e_add_name.setToolTip(TOOLTIPS_RU['add_name'])
        basic_form.addRow(tr('field_add_name') + ':', self._e_add_name)

        self._cb_crystal = QComboBox()
        self._cb_crystal.addItems(CRYSTAL_TYPES)
        self._cb_crystal.setToolTip(TOOLTIPS_RU['crystal_type'])
        basic_form.addRow(tr('field_crystal_type') + ':', self._cb_crystal)

        self._e_crystal_count = QLineEdit()
        self._e_crystal_count.setPlaceholderText('0')
        self._e_crystal_count.setToolTip(TOOLTIPS_RU['crystal_count'])
        basic_form.addRow(tr('field_crystal_count') + ':', self._e_crystal_count)

        self._chk_crystallizable = QCheckBox()
        self._chk_crystallizable.setToolTip(TOOLTIPS_RU['crystallizable'])
        basic_form.addRow(tr('field_crystallizable') + ':', self._chk_crystallizable)

        self._e_icon = QLineEdit()
        self._e_icon.setPlaceholderText('icon.weapon_name_i00')
        self._e_icon.setToolTip(TOOLTIPS_RU['icon'])
        basic_form.addRow(tr('field_icon') + ':', self._e_icon)

        self._e_price = QLineEdit()
        self._e_price.setPlaceholderText('0')
        self._e_price.setToolTip(TOOLTIPS_RU['price'])
        basic_form.addRow(tr('field_price') + ':', self._e_price)

        self._e_weight = QLineEdit()
        self._e_weight.setPlaceholderText('1500')
        self._e_weight.setToolTip(TOOLTIPS_RU['weight'])
        basic_form.addRow(tr('field_weight') + ':', self._e_weight)

        fl.addWidget(basic_grp)

        # ── Restrictions ─────────────────────────
        rest_grp = QGroupBox(tr('group_restrictions'))
        rest_form = QFormLayout(rest_grp)

        self._chk_dropable = QCheckBox()
        self._chk_dropable.setChecked(True)
        self._chk_dropable.setToolTip(TOOLTIPS_RU['dropable'])
        rest_form.addRow(tr('field_dropable') + ':', self._chk_dropable)

        self._chk_tradeable = QCheckBox()
        self._chk_tradeable.setChecked(True)
        self._chk_tradeable.setToolTip(TOOLTIPS_RU['tradeable'])
        rest_form.addRow(tr('field_tradeable') + ':', self._chk_tradeable)

        self._chk_sellable = QCheckBox()
        self._chk_sellable.setChecked(True)
        self._chk_sellable.setToolTip(TOOLTIPS_RU['sellable'])
        rest_form.addRow(tr('field_sellable') + ':', self._chk_sellable)

        fl.addWidget(rest_grp)

        # ── Weapon-specific ──────────────────────
        self._weapon_grp = QGroupBox(tr('group_weapon'))
        w_form = QFormLayout(self._weapon_grp)

        self._chk_is_magic = QCheckBox()
        self._chk_is_magic.setToolTip(TOOLTIPS_RU['is_magic'])
        w_form.addRow(tr('field_is_magic') + ':', self._chk_is_magic)

        self._cb_weapon_type = QComboBox()
        self._cb_weapon_type.addItems(WEAPON_TYPES)
        self._cb_weapon_type.setToolTip(TOOLTIPS_RU['weapon_type'])
        w_form.addRow(tr('field_type') + ':', self._cb_weapon_type)

        self._e_rnd_dam = QLineEdit('10')
        self._e_rnd_dam.setToolTip(TOOLTIPS_RU['rnd_dam'])
        w_form.addRow(tr('field_rnd_dam') + ':', self._e_rnd_dam)

        self._cb_soulshots = QComboBox()
        self._cb_soulshots.addItems(SHOT_COUNTS)
        self._cb_soulshots.setCurrentIndex(1)
        self._cb_soulshots.setToolTip(TOOLTIPS_RU['soulshots'])
        w_form.addRow(tr('field_soulshots') + ':', self._cb_soulshots)

        self._cb_spiritshots = QComboBox()
        self._cb_spiritshots.addItems(SHOT_COUNTS)
        self._cb_spiritshots.setCurrentIndex(1)
        self._cb_spiritshots.setToolTip(TOOLTIPS_RU['spiritshots'])
        w_form.addRow(tr('field_spiritshots') + ':', self._cb_spiritshots)

        self._e_mp_consume = QLineEdit()
        self._e_mp_consume.setPlaceholderText('для луков/арбалетов')
        self._e_mp_consume.setToolTip(TOOLTIPS_RU['mp_consume'])
        w_form.addRow(tr('field_mp_consume') + ':', self._e_mp_consume)

        self._e_atk_reuse = QLineEdit()
        self._e_atk_reuse.setPlaceholderText('для луков: 1500')
        self._e_atk_reuse.setToolTip(TOOLTIPS_RU['atk_reuse'])
        w_form.addRow(tr('field_atk_reuse') + ':', self._e_atk_reuse)

        fl.addWidget(self._weapon_grp)

        # ── Armor-specific ───────────────────────
        self._armor_grp = QGroupBox(tr('group_armor'))
        a_form = QFormLayout(self._armor_grp)

        self._cb_armor_type = QComboBox()
        self._cb_armor_type.addItems(ARMOR_TYPES)
        self._cb_armor_type.setToolTip(TOOLTIPS_RU['armor_type'])
        a_form.addRow(tr('field_type') + ':', self._cb_armor_type)

        fl.addWidget(self._armor_grp)

        # ── EtcItem-specific ─────────────────────
        self._etc_grp = QGroupBox(tr('group_etcitem'))
        e_form = QFormLayout(self._etc_grp)

        self._cb_etc_type = QComboBox()
        self._cb_etc_type.addItems(ETC_TYPES)
        e_form.addRow(tr('field_type') + ':', self._cb_etc_type)

        self._chk_stackable = QCheckBox()
        self._chk_stackable.setToolTip(TOOLTIPS_RU['stackable'])
        e_form.addRow(tr('field_stackable') + ':', self._chk_stackable)

        self._chk_imm_effect = QCheckBox()
        self._chk_imm_effect.setToolTip(TOOLTIPS_RU['immediate_effect'])
        e_form.addRow(tr('field_immediate_effect') + ':', self._chk_imm_effect)

        self._e_handler = QLineEdit()
        self._e_handler.setPlaceholderText('необязательно')
        self._e_handler.setToolTip(TOOLTIPS_RU['handler'])
        e_form.addRow(tr('field_handler') + ':', self._e_handler)

        fl.addWidget(self._etc_grp)

        # ── Slot ─────────────────────────────────
        self._slot_grp = QGroupBox(tr('group_slot'))
        slot_form = QFormLayout(self._slot_grp)

        self._cb_weapon_slot = QComboBox()
        for val, key in WEAPON_SLOTS:
            self._cb_weapon_slot.addItem(tr(key), val)
        self._cb_weapon_slot_lbl = QLabel('Слот:')
        slot_form.addRow(self._cb_weapon_slot_lbl, self._cb_weapon_slot)

        self._cb_armor_slot = QComboBox()
        for val, key in ARMOR_SLOTS:
            self._cb_armor_slot.addItem(tr(key), val)
        self._cb_armor_slot_lbl = QLabel('Слот:')
        slot_form.addRow(self._cb_armor_slot_lbl, self._cb_armor_slot)

        fl.addWidget(self._slot_grp)

        # ── Stats <for> ──────────────────────────
        stats_grp = QGroupBox(tr('group_stats'))
        stats_layout = QVBoxLayout(stats_grp)

        hint = QLabel(tr('stat_table_hint'))
        hint.setObjectName('lbl_hint')
        stats_layout.addWidget(hint)

        self._stat_table = StatTableWidget(show_order=True)
        stats_layout.addWidget(self._stat_table)

        # Quick add buttons for common stats
        quick_lbl = QLabel('Быстрое добавление:')
        quick_lbl.setObjectName('lbl_hint')
        stats_layout.addWidget(quick_lbl)

        quick_row = QHBoxLayout()
        for stat_name in ['pAtk', 'mAtk', 'pDef', 'mDef', 'maxHp', 'maxMp']:
            btn = QPushButton(stat_name)
            btn.setMaximumWidth(70)
            btn.setToolTip(f'Быстро добавить стат {stat_name}')
            btn.clicked.connect(lambda checked, s=stat_name: self._quick_add_stat(s))
            quick_row.addWidget(btn)
        quick_row.addStretch()
        stats_layout.addLayout(quick_row)

        fl.addWidget(stats_grp)

        # ── Attributes ───────────────────────────
        self._attr_grp = QGroupBox(tr('group_attributes'))
        attr_layout = QVBoxLayout(self._attr_grp)
        attr_note = QLabel('Стихийные атрибуты (для оружия с элементом):')
        attr_note.setObjectName('lbl_hint')
        attr_layout.addWidget(attr_note)

        from ui.widgets import IdCountTableWidget
        self._attr_table = IdCountTableWidget(col1='Атрибут', col2='Значение', default_count='150')
        # Override with element combo
        attr_layout.addWidget(self._attr_table)

        fl.addWidget(self._attr_grp)

        # ── Skills ───────────────────────────────
        skills_grp = QGroupBox(tr('group_skills'))
        skills_layout = QVBoxLayout(skills_grp)

        skills_hint = QLabel(
            'Скиллы, которые предмет даёт при надевании (passive / trigger).\n'
            'Например: скилл-особенность Set Bonus, специальная способность оружия.\n'
            'ID и уровень скилла смотрите в папке data/skills/'
        )
        skills_hint.setObjectName('lbl_hint')
        skills_hint.setWordWrap(True)
        skills_layout.addWidget(skills_hint)

        self._item_skill_list = SkillListWidget(
            col1='ID скилла', col2='Уровень'
        )
        self._item_skill_list.changed.connect(self._schedule_preview)
        skills_layout.addWidget(self._item_skill_list)

        # enchant4_skill — skill granted at +4 enchant
        enchant4_form = QFormLayout()
        self._e_enchant4_id = QLineEdit()
        self._e_enchant4_id.setPlaceholderText('необязательно — ID скилла при +4 заточке')
        self._e_enchant4_id.setToolTip(
            'Скилл, который предмет даёт при заточке +4 и выше.\n'
            'Например: специальная способность оружия A/S-грейда.'
        )
        self._e_enchant4_id.textChanged.connect(self._schedule_preview)
        enchant4_form.addRow('enchant4_skill ID:', self._e_enchant4_id)

        self._e_enchant4_lv = QLineEdit('1')
        self._e_enchant4_lv.setPlaceholderText('1')
        self._e_enchant4_lv.textChanged.connect(self._schedule_preview)
        enchant4_form.addRow('enchant4_skill уровень:', self._e_enchant4_lv)
        skills_layout.addLayout(enchant4_form)

        fl.addWidget(skills_grp)
        fl.addStretch()

    def _quick_add_stat(self, stat_name: str):
        self._stat_table._add_row()
        row = self._stat_table.table.rowCount() - 1
        stat_w = self._stat_table.table.cellWidget(row, 1)
        if stat_w:
            idx = stat_w.findText(stat_name)
            if idx >= 0:
                stat_w.setCurrentIndex(idx)
            else:
                stat_w.setEditText(stat_name)
        self._schedule_preview()

    def _connect_signals(self):
        self._cb_item_type.currentIndexChanged.connect(self._update_type_widgets)
        self._cb_item_type.currentIndexChanged.connect(self._schedule_preview)
        self._cb_weapon_type.currentIndexChanged.connect(self._schedule_preview)
        for w in [self._e_id, self._e_name, self._e_add_name, self._e_crystal_count,
                  self._e_icon, self._e_price, self._e_weight,
                  self._e_rnd_dam, self._e_mp_consume, self._e_atk_reuse,
                  self._e_handler]:
            w.textChanged.connect(self._schedule_preview)
        for w in [self._cb_crystal, self._cb_weapon_type, self._cb_armor_type,
                  self._cb_etc_type, self._cb_soulshots, self._cb_spiritshots,
                  self._cb_weapon_slot, self._cb_armor_slot]:
            w.currentIndexChanged.connect(self._schedule_preview)
        for w in [self._chk_crystallizable, self._chk_dropable, self._chk_tradeable,
                  self._chk_sellable, self._chk_is_magic, self._chk_stackable,
                  self._chk_imm_effect]:
            w.stateChanged.connect(self._schedule_preview)
        self._stat_table.changed.connect(self._schedule_preview)
        self._attr_table.changed.connect(self._schedule_preview)

        self._preview_timer = QTimer()
        self._preview_timer.setSingleShot(True)
        self._preview_timer.timeout.connect(self._refresh_preview)

    def _schedule_preview(self, *_):
        self._preview_timer.start(200)

    def _update_type_widgets(self):
        idx = self._cb_item_type.currentIndex()
        is_weapon = (idx == 0)
        is_armor = (idx == 1)
        is_etc = (idx == 2)

        self._weapon_grp.setVisible(is_weapon)
        self._armor_grp.setVisible(is_armor)
        self._etc_grp.setVisible(is_etc)
        self._attr_grp.setVisible(is_weapon or is_armor)

        # Show correct slot combo
        self._cb_weapon_slot.setVisible(is_weapon)
        self._cb_weapon_slot_lbl.setVisible(is_weapon)
        self._cb_armor_slot.setVisible(is_armor)
        self._cb_armor_slot_lbl.setVisible(is_armor)
        self._slot_grp.setVisible(is_weapon or is_armor)

    def _collect_data(self) -> dict:
        idx = self._cb_item_type.currentIndex()
        item_types = ['weapon', 'armor', 'etcitem']
        item_type = item_types[idx]

        slot = ''
        if item_type == 'weapon':
            slot = self._cb_weapon_slot.currentData() or ''
        elif item_type == 'armor':
            slot = self._cb_armor_slot.currentData() or ''

        # Attributes
        attrs = []
        for row in self._attr_table.get_rows():
            attrs.append({'element': row['id'], 'value': row['count']})

        return {
            'item_type': item_type,
            'id': self._e_id.text(),
            'name': self._e_name.text(),
            'add_name': self._e_add_name.text(),
            'crystal_type': self._cb_crystal.currentText(),
            'crystal_count': self._e_crystal_count.text(),
            'crystallizable': self._chk_crystallizable.isChecked(),
            'is_magic': self._chk_is_magic.isChecked(),
            'icon': self._e_icon.text(),
            'price': self._e_price.text(),
            'weight': self._e_weight.text(),
            'dropable': self._chk_dropable.isChecked(),
            'tradeable': self._chk_tradeable.isChecked(),
            'sellable': self._chk_sellable.isChecked(),
            # Weapon
            'weapon_type': self._cb_weapon_type.currentText(),
            'rnd_dam': self._e_rnd_dam.text(),
            'soulshots': self._cb_soulshots.currentText(),
            'spiritshots': self._cb_spiritshots.currentText(),
            'mp_consume': self._e_mp_consume.text(),
            'atk_reuse': self._e_atk_reuse.text(),
            # Armor
            'armor_type': self._cb_armor_type.currentText(),
            # EtcItem
            'etc_type': self._cb_etc_type.currentText(),
            'stackable': self._chk_stackable.isChecked(),
            'immediate_effect': self._chk_imm_effect.isChecked(),
            'handler': self._e_handler.text(),
            # Slot
            'slot': slot,
            # Stats
            'stats': self._stat_table.get_rows(),
            # Attributes
            'attributes': attrs,
            # Skills
            'item_skills': self._item_skill_list.get_rows(),
            'enchant4_skill_id': self._e_enchant4_id.text().strip(),
            'enchant4_skill_lv': self._e_enchant4_lv.text().strip() or '1',
        }

    def _refresh_preview(self):
        xml = generate_item_xml(self._collect_data())
        self._preview.setPlainText(xml)

    def _save_xml(self):
        data = self._collect_data()
        if not data['id']:
            QMessageBox.warning(self, tr('error_title'), tr('error_empty_id'))
            return
        if not data['name']:
            QMessageBox.warning(self, tr('error_title'), tr('error_empty_name'))
            return

        xml = generate_item_xml(data)
        fname, _ = QFileDialog.getSaveFileName(
            self, tr('save_dialog_title'),
            f"{data['id']}.xml",
            tr('save_filter')
        )
        if fname:
            with open(fname, 'w', encoding='utf-8') as f:
                f.write(xml)
            # Update status bar via parent
            parent = self.parent()
            while parent:
                if hasattr(parent, 'show_status'):
                    parent.show_status(tr('status_saved', path=fname))
                    break
                parent = parent.parent()

    def retranslate(self):
        self._save_btn.setText(tr('btn_save'))
        self._schedule_preview()


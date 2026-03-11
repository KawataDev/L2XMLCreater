# -*- coding: utf-8 -*-
"""NPC Tab — создание XML для НПЦ."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QGroupBox, QLabel, QLineEdit, QComboBox, QCheckBox,
    QTextEdit, QPushButton, QSplitter, QScrollArea,
    QFileDialog, QMessageBox
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from i18n import tr
from ui.widgets import SkillListWidget, IdCountTableWidget, XmlHighlighter

# ── Data ────────────────────────────────────────

NPC_TYPES = [
    'Npc', 'Monster', 'RaidBoss', 'GrandBoss',
    'Merchant', 'Warehouse', 'Guard', 'Doorman',
    'FortManager', 'ClanHallManager', 'Fisherman',
    'Healer', 'ClassMaster', 'SymbolMaker', 'Teleporter',
    'SiegeFlagNpc', 'PetManager', 'VillageMaster',
]

AI_TYPES = [
    'NpcAI', 'AttackableAI', 'GuardAI',
    'SiegeGuardAI', 'FortGuardAI', 'WalkerAI',
    'ControllableMobAI', 'FortSiegeGuardAI',
]

SHOT_TYPES = ['NONE', 'SOULSHOT', 'SPIRITSHOT', 'BOTH']
ATTACK_TYPES = ['BLUNT', 'SWORD', 'BOW', 'FIST', 'DAGGER', 'BIGBLUNT', 'BIGSWORD', 'POLE']
ATTRIBUTES = ['fire', 'water', 'wind', 'earth', 'holy', 'unholy']

TOOLTIPS = {
    'type': '''Тип НПЦ:
• Npc — обычный НПЦ (мирный)
• Monster — монстр (атакует)
• RaidBoss — рейд-босс
• GrandBoss — гранд-босс
• Merchant — торговец
• Warehouse — склад
• Guard — охрана города
• Doorman — привратник''',
    'ai_type': '''Тип ИИ (Artificial Intelligence):
• NpcAI — базовый пассивный ИИ
• AttackableAI — стандартный ИИ атакующего моба
• GuardAI — ИИ городской охраны
• SiegeGuardAI — ИИ осадной охраны
• WalkerAI — патрульный ИИ''',
    'level': 'Уровень НПЦ. Влияет на расчёт урона, точности и уклонения.',
    'base_hp': 'Максимальное количество HP. Для рейд-боссов обычно 100000+.',
    'base_hp_reg': 'Регенерация HP в секунду.',
    'base_mp': 'Максимальное количество MP.',
    'base_mp_reg': 'Регенерация MP в секунду.',
    'str': 'STR — Сила. Влияет на физический урон.',
    'con': 'CON — Выносливость. Влияет на HP и регенерацию.',
    'dex': 'DEX — Ловкость. Влияет на скорость атаки и уклонение.',
    'int': 'INT — Интеллект. Влияет на магический урон.',
    'men': 'MEN — Ментальность. Влияет на MP и маг. защиту.',
    'wit': 'WIT — Мудрость. Влияет на скорость каста.',
    'patk': 'Физическая атака НПЦ.',
    'matk': 'Магическая атака НПЦ.',
    'pdef': 'Физическая защита НПЦ.',
    'mdef': 'Магическая защита НПЦ.',
    'patk_spd': 'Скорость атаки НПЦ. Обычно 200-350.',
    'run_spd': 'Скорость бега НПЦ. Обычно 120-200.',
    'walk_spd': 'Скорость ходьбы НПЦ. Обычно 40-80.',
    'aggro': 'Радиус агрессии. 0 — мирный НПЦ.\nОбычно 200-500 для монстров.',
    'exp': 'Количество опыта, получаемого за убийство.',
    'sp': 'Количество SP, получаемого за убийство.',
    'atk_range': 'Дальность атаки. 40 — ближний бой, 400+ — дальний.',
    'shots': 'Тип зарядов, использумых НПЦ:\nNONE, SOULSHOT, SPIRITSHOT, BOTH.',
    'attribute': 'Защита от стихийного атрибута (fire/water/wind/earth/holy/unholy).\nОбычно 0-200.',
    'collision': 'Размер коллизии персонажа (для движка).\nМелкий моб: radius=15, height=25\nКрупный: radius=40, height=70',
}


# ── XML Generator ────────────────────────────────

def generate_npc_xml(data: dict) -> str:
    npc_id = data.get('id', '0').strip() or '0'
    name = data.get('name', 'Unknown').strip() or 'Unknown'
    title = data.get('title', '').strip()

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<!DOCTYPE list SYSTEM "npc.dtd">',
        '<list>',
        f'\t<npc id="{npc_id}" name="{name}" title="{title}">',
    ]

    def add_set(n, v):
        v_str = str(v).strip()
        if v_str:
            lines.append(f'\t\t<set name="{n}" value="{v_str}"/>')

    add_set('type', data.get('npc_type', 'Monster'))
    add_set('ai_type', data.get('ai_type', 'AttackableAI'))
    add_set('collision_radius', data.get('collision_radius', '20'))
    add_set('collision_height', data.get('collision_height', '35'))
    add_set('level', data.get('level', '1'))
    add_set('rewardExp', data.get('reward_exp', '0'))
    add_set('rewardRp', data.get('reward_rp', '0'))
    add_set('rewardSp', data.get('reward_sp', '0'))
    add_set('baseHpMax', data.get('base_hp_max', '100'))
    add_set('baseHpRate', data.get('base_hp_rate', '1'))
    add_set('baseHpReg', data.get('base_hp_reg', '1'))
    add_set('baseMpMax', data.get('base_mp_max', '200'))
    add_set('baseMpReg', data.get('base_mp_reg', '1'))
    add_set('baseSTR', data.get('str', '40'))
    add_set('baseCON', data.get('con', '43'))
    add_set('baseDEX', data.get('dex', '30'))
    add_set('baseINT', data.get('int', '21'))
    add_set('baseMEN', data.get('men', '20'))
    add_set('baseWIT', data.get('wit', '20'))
    add_set('basePCritRate', data.get('pcrit_rate', '10'))
    add_set('basePAtk', data.get('patk', '10'))
    add_set('basePDef', data.get('pdef', '100'))
    add_set('basePAtkSpd', data.get('patk_spd', '253'))
    add_set('baseMAtk', data.get('matk', '5'))
    add_set('baseMDef', data.get('mdef', '100'))
    add_set('baseWalkSpd', data.get('walk_spd', '50'))
    add_set('baseRunSpd', data.get('run_spd', '160'))
    add_set('baseShldDef', data.get('shld_def', '0'))
    add_set('baseShldRate', data.get('shld_rate', '0'))
    add_set('baseAtkRange', data.get('atk_range', '40'))
    add_set('baseRandDam', data.get('rand_dam', '10'))
    add_set('baseAttackType', data.get('atk_type', 'BLUNT'))
    add_set('basePHitModify', data.get('phit_modify', '5'))
    add_set('basePAvoidModify', data.get('pavoid_modify', '0'))
    add_set('baseHitTimeFactor', data.get('hit_time_factor', '1.0'))
    add_set('baseReuseDelay', data.get('reuse_delay', '0'))
    add_set('baseSafeHeight', data.get('safe_height', '100'))
    add_set('aggroRange', data.get('aggro_range', '0'))
    add_set('shots', data.get('shots', 'NONE'))
    add_set('texture', '')
    add_set('baseDamageRange', data.get('damage_range', '0;0;80;120'))

    # Skills
    skills = data.get('skills', [])
    if skills:
        lines.append('\t\t<skills>')
        for s in skills:
            lines.append(f'\t\t\t<skill id="{s["id"]}" level="{s["level"]}"/>')
        lines.append('\t\t</skills>')

    # Attributes
    attr_vals = data.get('attributes', {})
    lines.append('\t\t<attributes>')
    for attr in ATTRIBUTES:
        val = attr_vals.get(attr, '0')
        lines.append(f'\t\t\t<defence attribute="{attr}" value="{val}"/>')
    lines.append('\t\t</attributes>')

    # Minions
    minions = data.get('minions', [])
    if minions:
        lines.append('\t\t<minions>')
        for m in minions:
            lines.append(f'\t\t\t<minion npc_id="{m["id"]}" count="{m["count"]}"/>')
        lines.append('\t\t</minions>')

    lines.append('\t</npc>')
    lines.append('</list>')
    return '\n'.join(lines)


# ── Tab Widget ────────────────────────────────────

class NpcTab(QWidget):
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

        # ── Basic ────────────────────────────────
        grp = QGroupBox(tr('group_npc_basic'))
        form = QFormLayout(grp)
        form.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)

        self._e_id = QLineEdit()
        self._e_id.setPlaceholderText('например: 90001')
        self._e_id.setToolTip('Уникальный ID НПЦ. Не должен повторяться.')
        form.addRow(tr('field_id') + ':', self._e_id)

        self._e_name = QLineEdit()
        self._e_name.setPlaceholderText('например: Cave Guardian')
        form.addRow(tr('field_name') + ':', self._e_name)

        self._e_title = QLineEdit()
        self._e_title.setPlaceholderText('например: Elite Monster')
        form.addRow(tr('field_title') + ':', self._e_title)

        self._cb_type = QComboBox()
        self._cb_type.addItems(NPC_TYPES)
        self._cb_type.setToolTip(TOOLTIPS['type'])
        form.addRow(tr('field_type') + ':', self._cb_type)

        self._cb_ai = QComboBox()
        self._cb_ai.addItems(AI_TYPES)
        self._cb_ai.setCurrentIndex(1)
        self._cb_ai.setToolTip(TOOLTIPS['ai_type'])
        form.addRow(tr('field_ai_type') + ':', self._cb_ai)

        self._e_level = QLineEdit('75')
        self._e_level.setToolTip(TOOLTIPS['level'])
        form.addRow(tr('field_level') + ':', self._e_level)

        self._e_col_radius = QLineEdit('20')
        self._e_col_radius.setToolTip(TOOLTIPS['collision'])
        form.addRow(tr('field_collision_radius') + ':', self._e_col_radius)

        self._e_col_height = QLineEdit('35')
        form.addRow(tr('field_collision_height') + ':', self._e_col_height)

        fl.addWidget(grp)

        # ── HP/MP ────────────────────────────────
        grp2 = QGroupBox('HP / MP')
        form2 = QFormLayout(grp2)

        self._e_hp = QLineEdit('1000')
        self._e_hp.setToolTip(TOOLTIPS['base_hp'])
        form2.addRow(tr('field_base_hp_max') + ':', self._e_hp)

        self._e_hp_reg = QLineEdit('5')
        self._e_hp_reg.setToolTip(TOOLTIPS['base_hp_reg'])
        form2.addRow(tr('field_base_hp_reg') + ':', self._e_hp_reg)

        self._e_mp = QLineEdit('500')
        self._e_mp.setToolTip(TOOLTIPS['base_mp'])
        form2.addRow(tr('field_base_mp_max') + ':', self._e_mp)

        self._e_mp_reg = QLineEdit('2')
        form2.addRow(tr('field_base_mp_reg') + ':', self._e_mp_reg)

        fl.addWidget(grp2)

        # ── Base stats ───────────────────────────
        grp3 = QGroupBox(tr('group_npc_stats'))
        form3 = QFormLayout(grp3)

        stat_defaults = [
            ('str', '40', tr('field_base_str')),
            ('con', '43', tr('field_base_con')),
            ('dex', '30', tr('field_base_dex')),
            ('int', '21', tr('field_base_int')),
            ('men', '20', tr('field_base_men')),
            ('wit', '20', tr('field_base_wit')),
        ]
        self._stat_edits = {}
        for key, default, label in stat_defaults:
            e = QLineEdit(default)
            e.setToolTip(TOOLTIPS.get(key, ''))
            form3.addRow(label + ':', e)
            self._stat_edits[key] = e

        fl.addWidget(grp3)

        # ── Combat stats ─────────────────────────
        grp4 = QGroupBox(tr('group_npc_combat'))
        form4 = QFormLayout(grp4)

        combat_stats = [
            ('patk', '50', tr('field_base_patk'), TOOLTIPS['patk']),
            ('pdef', '200', tr('field_base_pdef'), TOOLTIPS['pdef']),
            ('patk_spd', '253', tr('field_base_patk_spd'), TOOLTIPS['patk_spd']),
            ('matk', '10', tr('field_base_matk'), TOOLTIPS['matk']),
            ('mdef', '150', tr('field_base_mdef'), TOOLTIPS['mdef']),
            ('run_spd', '160', tr('field_base_run_spd'), TOOLTIPS['run_spd']),
            ('walk_spd', '50', tr('field_base_walk_spd'), TOOLTIPS['walk_spd']),
            ('atk_range', '40', tr('field_base_atk_range'), TOOLTIPS['atk_range']),
            ('rand_dam', '10', tr('field_base_rand_dam'), ''),
            ('aggro_range', '200', tr('field_aggro_range'), TOOLTIPS['aggro']),
        ]
        self._combat_edits = {}
        for key, default, label, tip in combat_stats:
            e = QLineEdit(default)
            if tip:
                e.setToolTip(tip)
            form4.addRow(label + ':', e)
            self._combat_edits[key] = e

        self._cb_atk_type = QComboBox()
        self._cb_atk_type.addItems(ATTACK_TYPES)
        form4.addRow(tr('field_base_atk_type') + ':', self._cb_atk_type)

        self._cb_shots = QComboBox()
        self._cb_shots.addItems(SHOT_TYPES)
        self._cb_shots.setToolTip(TOOLTIPS['shots'])
        form4.addRow(tr('field_shots') + ':', self._cb_shots)

        fl.addWidget(grp4)

        # ── Rewards ──────────────────────────────
        grp5 = QGroupBox('Награды за убийство')
        form5 = QFormLayout(grp5)

        self._e_exp = QLineEdit('0')
        self._e_exp.setToolTip(TOOLTIPS['exp'])
        form5.addRow(tr('field_reward_exp') + ':', self._e_exp)

        self._e_sp = QLineEdit('0')
        self._e_sp.setToolTip(TOOLTIPS['sp'])
        form5.addRow(tr('field_reward_sp') + ':', self._e_sp)

        self._e_rp = QLineEdit('0')
        form5.addRow(tr('field_reward_rp') + ':', self._e_rp)

        fl.addWidget(grp5)

        # ── Skills ───────────────────────────────
        grp6 = QGroupBox(tr('group_npc_skills'))
        skill_layout = QVBoxLayout(grp6)
        skill_hint = QLabel('ID скиллов, которые НПЦ имеет пассивно (влияют на характеристики).')
        skill_hint.setObjectName('lbl_hint')
        skill_layout.addWidget(skill_hint)
        self._skill_list = SkillListWidget(col1=tr('col_npc_skill_id'), col2=tr('col_npc_skill_level'))
        self._skill_list.changed.connect(self._schedule_preview)
        skill_layout.addWidget(self._skill_list)
        fl.addWidget(grp6)

        # ── Attributes ───────────────────────────
        grp7 = QGroupBox(tr('group_npc_attributes'))
        attr_layout = QFormLayout(grp7)
        attr_hint_lbl = QLabel('Защита от стихийных атрибутов (0-200+):')
        attr_hint_lbl.setObjectName('lbl_hint')

        self._attr_edits = {}
        for attr in ATTRIBUTES:
            e = QLineEdit('0')
            e.setToolTip(TOOLTIPS['attribute'])
            attr_layout.addRow(f'{attr}:', e)
            self._attr_edits[attr] = e

        fl.addWidget(grp7)

        # ── Minions ───────────────────────────────
        grp8 = QGroupBox(tr('group_npc_minions'))
        min_layout = QVBoxLayout(grp8)
        min_hint = QLabel('Миньоны появляются вместе с боссом.')
        min_hint.setObjectName('lbl_hint')
        min_layout.addWidget(min_hint)
        self._minion_list = IdCountTableWidget(
            col1=tr('col_minion_id'), col2=tr('col_minion_count'), default_count='2'
        )
        self._minion_list.changed.connect(self._schedule_preview)
        min_layout.addWidget(self._minion_list)
        fl.addWidget(grp8)
        fl.addStretch()

    def _connect_signals(self):
        all_edits = [
            self._e_id, self._e_name, self._e_title, self._e_level,
            self._e_col_radius, self._e_col_height,
            self._e_hp, self._e_hp_reg, self._e_mp, self._e_mp_reg,
            self._e_exp, self._e_sp, self._e_rp,
        ]
        all_edits += list(self._stat_edits.values())
        all_edits += list(self._combat_edits.values())
        all_edits += list(self._attr_edits.values())

        for w in all_edits:
            w.textChanged.connect(self._schedule_preview)
        for w in [self._cb_type, self._cb_ai, self._cb_atk_type, self._cb_shots]:
            w.currentIndexChanged.connect(self._schedule_preview)

        self._preview_timer = QTimer()
        self._preview_timer.setSingleShot(True)
        self._preview_timer.timeout.connect(self._refresh_preview)

    def _schedule_preview(self, *_):
        self._preview_timer.start(200)

    def _collect_data(self) -> dict:
        return {
            'id': self._e_id.text(),
            'name': self._e_name.text(),
            'title': self._e_title.text(),
            'npc_type': self._cb_type.currentText(),
            'ai_type': self._cb_ai.currentText(),
            'level': self._e_level.text(),
            'collision_radius': self._e_col_radius.text(),
            'collision_height': self._e_col_height.text(),
            'base_hp_max': self._e_hp.text(),
            'base_hp_reg': self._e_hp_reg.text(),
            'base_mp_max': self._e_mp.text(),
            'base_mp_reg': self._e_mp_reg.text(),
            'str': self._stat_edits['str'].text(),
            'con': self._stat_edits['con'].text(),
            'dex': self._stat_edits['dex'].text(),
            'int': self._stat_edits['int'].text(),
            'men': self._stat_edits['men'].text(),
            'wit': self._stat_edits['wit'].text(),
            'patk': self._combat_edits['patk'].text(),
            'pdef': self._combat_edits['pdef'].text(),
            'patk_spd': self._combat_edits['patk_spd'].text(),
            'matk': self._combat_edits['matk'].text(),
            'mdef': self._combat_edits['mdef'].text(),
            'run_spd': self._combat_edits['run_spd'].text(),
            'walk_spd': self._combat_edits['walk_spd'].text(),
            'atk_range': self._combat_edits['atk_range'].text(),
            'rand_dam': self._combat_edits['rand_dam'].text(),
            'aggro_range': self._combat_edits['aggro_range'].text(),
            'atk_type': self._cb_atk_type.currentText(),
            'shots': self._cb_shots.currentText(),
            'reward_exp': self._e_exp.text(),
            'reward_sp': self._e_sp.text(),
            'reward_rp': self._e_rp.text(),
            'skills': self._skill_list.get_rows(),
            'attributes': {a: self._attr_edits[a].text() for a in ATTRIBUTES},
            'minions': self._minion_list.get_rows(),
        }

    def _refresh_preview(self):
        self._preview.setPlainText(generate_npc_xml(self._collect_data()))

    def _save_xml(self):
        data = self._collect_data()
        if not data['id']:
            QMessageBox.warning(self, tr('error_title'), tr('error_empty_id'))
            return
        xml = generate_npc_xml(data)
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


# -*- coding: utf-8 -*-
"""
Internationalization module for L2 XML Creator.
Supports Russian and English.
"""

_current_lang = 'ru'

RU = {
    # App
    'app_title': 'L2 XML Creator',
    'lang_ru': 'Русский',
    'lang_en': 'English',
    'menu_language': 'Язык',
    'status_ready': 'Готов к работе',
    'status_saved': 'Файл сохранён: {path}',
    'btn_save': 'Сохранить XML',
    'btn_add': '+ Добавить',
    'btn_remove': '✕ Удалить',
    'btn_clear': 'Очистить',
    'btn_generate': 'Обновить превью',
    'preview_title': 'Превью XML',
    'save_dialog_title': 'Сохранить XML файл',
    'save_filter': 'XML файлы (*.xml)',
    'error_title': 'Ошибка',
    'error_empty_id': 'ID не может быть пустым!',
    'error_empty_name': 'Имя не может быть пустым!',

    # Tab names
    'tab_items': '🗡 Итемы',
    'tab_skills': '✨ Скиллы',
    'tab_npc': '👹 НПЦ',
    'tab_spawn': '📍 Спавны',
    'tab_multisell': '🏪 Мультиселлы',
    'tab_option_data': '💎 Option Data',
    'tab_faq': '📖 FAQ',

    # Common fields
    'field_id': 'ID',
    'field_name': 'Название',
    'field_title': 'Титул',
    'field_level': 'Уровень',
    'field_icon': 'Иконка',
    'field_price': 'Цена (Adena)',
    'field_weight': 'Вес',
    'field_type': 'Тип',
    'field_crystal_type': 'Тип кристалла',
    'field_crystal_count': 'Кол-во кристаллов',
    'field_crystallizable': 'Можно распасть',
    'field_dropable': 'Можно дропнуть',
    'field_tradeable': 'Можно передавать',
    'field_sellable': 'Можно продавать',
    'field_is_magic': 'Магическое оружие',
    'field_add_name': 'Доп. название',

    # Item groups
    'group_basic': 'Основные параметры',
    'group_weapon': 'Параметры оружия',
    'group_armor': 'Параметры брони',
    'group_etcitem': 'Параметры предмета',
    'group_slot': 'Слот экипировки',
    'group_stats': 'Характеристики (<for>)',
    'group_attributes': 'Атрибуты стихий',
    'group_enchant_options': 'Опции заточки',
    'group_restrictions': 'Ограничения',
    'group_skills': 'Скиллы',

    # Weapon fields
    'field_rnd_dam': 'Разброс урона (%)',
    'field_soulshots': 'Soul Shots',
    'field_spiritshots': 'Spirit Shots',
    'field_mp_consume': 'Расход MP (за выстрел)',
    'field_atk_reuse': 'Задержка атаки (мс)',

    # Armor fields
    'field_avoid_modify': 'Модификатор уклонения',

    # EtcItem fields
    'field_stackable': 'Стекается',
    'field_immediate_effect': 'Мгновенный эффект',
    'field_handler': 'Обработчик',
    'field_default_action': 'Действие по умолчанию',

    # Stat table
    'col_operation': 'Операция',
    'col_stat': 'Стат',
    'col_order': 'Порядок',
    'col_value': 'Значение',
    'col_attribute': 'Атрибут',
    'stat_table_hint': 'Добавьте характеристики, которые даёт предмет',

    # Slot names
    'slot_right_hand': 'Правая рука',
    'slot_left_hand': 'Левая рука',
    'slot_lr_hand': 'Обе руки (двуручное)',
    'slot_head': 'Голова',
    'slot_chest': 'Грудь',
    'slot_legs': 'Ноги',
    'slot_feet': 'Ступни',
    'slot_gloves': 'Перчатки',
    'slot_full_armor': 'Полный доспех',
    'slot_underwear': 'Нательное',
    'slot_back': 'Плащ',
    'slot_neck': 'Шея',
    'slot_lr_ear': 'Серьга',
    'slot_lr_finger': 'Кольцо',
    'slot_lr_bracelet': 'Браслет',

    # Skill fields
    'group_skill_basic': 'Основные параметры',
    'group_skill_timing': 'Время и задержки',
    'group_skill_combat': 'Боевые параметры',
    'group_skill_element': 'Стихия',
    'group_skill_effects': 'Эффекты (<for>)',
    'group_skill_tables': 'Таблицы уровней',
    'group_skill_cond': 'Условия применения',

    'field_levels': 'Количество уровней',
    'field_skill_type': 'Тип скилла',
    'field_operate_type': 'Тип применения',
    'field_target': 'Цель',
    'field_hit_time': 'Время каста (мс)',
    'field_cool_time': 'Анимация после (мс)',
    'field_reuse_delay': 'Перезарядка (мс)',
    'field_hit_cancel_time': 'Отмена (мс)',
    'field_cast_range': 'Дальность применения',
    'field_mp_consume1': 'MP расход 1 (начало)',
    'field_mp_consume2': 'MP расход 2 (конец)',
    'field_power': 'Сила (power)',
    'field_magic_level': 'Уровень магии',
    'field_effect_point': 'Очки эффекта',
    'field_over_hit': 'Over-hit',
    'field_critical_rate': 'Шанс крита',
    'field_element': 'Стихия',
    'field_element_power': 'Сила стихии',
    'field_magic_type': 'Тип магии',
    'field_trait': 'Признак (trait)',
    'field_next_action': 'След. действие',
    'field_charge_boost': 'Charge Boost',

    'effect_name': 'Имя эффекта',
    'effect_count': 'Кол-во',
    'effect_time': 'Время (сек)',
    'effect_value': 'Значение',
    'effect_stack_type': 'Stack Type',
    'effect_stack_order': 'Stack Order',
    'effect_abnormal': 'Abnormal',
    'col_effect_name': 'Эффект',
    'col_effect_count': 'Кол-во',
    'col_effect_time': 'Время',
    'col_effect_value': 'Знач.',
    'col_effect_stack': 'Stack',
    'add_effect_row': 'Добавить эффект в <for>',

    'table_hint': 'Для мульти-уровневых скиллов введите значения через пробел.\nНапример: 100 150 200 250 (по одному на каждый уровень)',
    'col_table_name': 'Имя таблицы',
    'col_table_values': 'Значения (через пробел)',
    'add_table': 'Добавить таблицу',

    # NPC fields
    'group_npc_basic': 'Основные параметры',
    'group_npc_stats': 'Базовые характеристики',
    'group_npc_combat': 'Боевые параметры',
    'group_npc_drops': 'Дроп',
    'group_npc_skills': 'Скиллы',
    'group_npc_attributes': 'Атрибуты защиты',
    'group_npc_minions': 'Миньоны',

    'field_ai_type': 'Тип ИИ',
    'field_base_hp_max': 'Макс. HP',
    'field_base_hp_reg': 'Реген HP',
    'field_base_mp_max': 'Макс. MP',
    'field_base_mp_reg': 'Реген MP',
    'field_base_str': 'STR (Сила)',
    'field_base_con': 'CON (Выносл.)',
    'field_base_dex': 'DEX (Ловкость)',
    'field_base_int': 'INT (Интеллект)',
    'field_base_men': 'MEN (Ментальн.)',
    'field_base_wit': 'WIT (Мудрость)',
    'field_base_patk': 'Физ. атака',
    'field_base_matk': 'Маг. атака',
    'field_base_pdef': 'Физ. защита',
    'field_base_mdef': 'Маг. защита',
    'field_base_patk_spd': 'Скорость атаки',
    'field_base_run_spd': 'Скорость бега',
    'field_base_walk_spd': 'Скорость ходьбы',
    'field_base_atk_range': 'Дальность атаки',
    'field_base_rand_dam': 'Разброс урона',
    'field_base_atk_type': 'Тип атаки',
    'field_aggro_range': 'Радиус агрессии',
    'field_shots': 'Заряды',
    'field_reward_exp': 'Опыт (EXP)',
    'field_reward_sp': 'Очки умений (SP)',
    'field_reward_rp': 'Очки репутации (RP)',
    'field_collision_radius': 'Радиус коллизии',
    'field_collision_height': 'Высота коллизии',

    'col_npc_skill_id': 'ID скилла',
    'col_npc_skill_level': 'Уровень',
    'col_minion_id': 'ID миньона',
    'col_minion_count': 'Кол-во',

    # Spawn fields
    'group_spawn_block': 'Блок спауна',
    'group_territory': 'Территория',
    'group_point': 'Точка спауна',

    'field_count': 'Кол-во мобов',
    'field_respawn': 'Респаун (сек)',
    'field_respawn_random': 'Случ. респаун (сек)',
    'field_period_of_day': 'Период суток',
    'field_npc_id': 'ID НПЦ/моба',
    'field_x': 'X координата',
    'field_y': 'Y координата',
    'field_z': 'Z координата',
    'field_zmin': 'Z минимум',
    'field_zmax': 'Z максимум',
    'field_h': 'Heading (ориентация)',
    'spawn_type': 'Тип зоны',
    'spawn_type_territory': 'Территория (полигон)',
    'spawn_type_point': 'Точная точка',
    'spawn_type_rectangle': 'Прямоугольник',
    'col_spawn_x': 'X',
    'col_spawn_y': 'Y',
    'col_spawn_zmin': 'Z min',
    'col_spawn_zmax': 'Z max',
    'add_spawn_block': 'Добавить блок спауна',
    'remove_spawn_block': 'Удалить блок',
    'add_point': 'Добавить точку',
    'spawn_blocks_label': 'Блоки спауна:',

    # Multisell fields
    'group_ms_config': 'Настройки магазина',
    'group_ms_items': 'Список обменов',
    'group_ms_item': 'Рецепт обмена',
    'group_ms_ingredients': 'Требуется (ингредиенты)',
    'group_ms_products': 'Получает (продукты)',

    'field_showall': 'Показывать все (showall)',
    'field_notax': 'Без налога (notax)',
    'field_keepenchanted': 'Сохр. заточку (keepenchanted)',
    'col_ms_id': 'ID предмета',
    'col_ms_count': 'Кол-во',
    'add_ingredient': '+ Ингредиент',
    'add_production': '+ Продукт',
    'add_ms_item': 'Добавить обмен',
    'remove_ms_item': 'Удалить обмен',
    'ms_item_label': 'Обмен #{n}',

    # Option Data
    'group_od_basic': 'Параметры',
    'group_od_stats': 'Бонусы к характеристикам',
    'od_hint': 'Option Data — это бонусы от аугментации (варьирования) предмета.\nКаждый ID соответствует определённому набору бонусов.',

    # FAQ
    'faq_search_placeholder': 'Поиск по FAQ...',
    'faq_select_category': 'Выберите тему в дереве слева',
    'faq_categories': 'Разделы',
}

EN = {
    # App
    'app_title': 'L2 XML Creator',
    'lang_ru': 'Русский',
    'lang_en': 'English',
    'menu_language': 'Language',
    'status_ready': 'Ready',
    'status_saved': 'File saved: {path}',
    'btn_save': 'Save XML',
    'btn_add': '+ Add',
    'btn_remove': '✕ Remove',
    'btn_clear': 'Clear',
    'btn_generate': 'Update Preview',
    'preview_title': 'XML Preview',
    'save_dialog_title': 'Save XML File',
    'save_filter': 'XML files (*.xml)',
    'error_title': 'Error',
    'error_empty_id': 'ID cannot be empty!',
    'error_empty_name': 'Name cannot be empty!',

    # Tab names
    'tab_items': '🗡 Items',
    'tab_skills': '✨ Skills',
    'tab_npc': '👹 NPC',
    'tab_spawn': '📍 Spawns',
    'tab_multisell': '🏪 Multisells',
    'tab_option_data': '💎 Option Data',
    'tab_faq': '📖 FAQ',

    # Common fields
    'field_id': 'ID',
    'field_name': 'Name',
    'field_title': 'Title',
    'field_level': 'Level',
    'field_icon': 'Icon',
    'field_price': 'Price (Adena)',
    'field_weight': 'Weight',
    'field_type': 'Type',
    'field_crystal_type': 'Crystal Type',
    'field_crystal_count': 'Crystal Count',
    'field_crystallizable': 'Crystallizable',
    'field_dropable': 'Dropable',
    'field_tradeable': 'Tradeable',
    'field_sellable': 'Sellable',
    'field_is_magic': 'Magic Weapon',
    'field_add_name': 'Add. Name',

    # Item groups
    'group_basic': 'Basic Parameters',
    'group_weapon': 'Weapon Parameters',
    'group_armor': 'Armor Parameters',
    'group_etcitem': 'Item Parameters',
    'group_slot': 'Equipment Slot',
    'group_stats': 'Stats (<for>)',
    'group_attributes': 'Element Attributes',
    'group_enchant_options': 'Enchant Options',
    'group_restrictions': 'Restrictions',
    'group_skills': 'Skills',

    # Weapon fields
    'field_rnd_dam': 'Damage Variance (%)',
    'field_soulshots': 'Soul Shots',
    'field_spiritshots': 'Spirit Shots',
    'field_mp_consume': 'MP Consume (per shot)',
    'field_atk_reuse': 'Attack Reuse (ms)',

    # Armor
    'field_avoid_modify': 'Evasion Modifier',

    # EtcItem
    'field_stackable': 'Stackable',
    'field_immediate_effect': 'Immediate Effect',
    'field_handler': 'Handler',
    'field_default_action': 'Default Action',

    # Stat table
    'col_operation': 'Operation',
    'col_stat': 'Stat',
    'col_order': 'Order',
    'col_value': 'Value',
    'col_attribute': 'Attribute',
    'stat_table_hint': 'Add stats granted by this item',

    # Slots
    'slot_right_hand': 'Right Hand',
    'slot_left_hand': 'Left Hand',
    'slot_lr_hand': 'Both Hands (2H)',
    'slot_head': 'Head',
    'slot_chest': 'Chest',
    'slot_legs': 'Legs',
    'slot_feet': 'Feet',
    'slot_gloves': 'Gloves',
    'slot_full_armor': 'Full Armor',
    'slot_underwear': 'Underwear',
    'slot_back': 'Back',
    'slot_neck': 'Neck',
    'slot_lr_ear': 'Earring',
    'slot_lr_finger': 'Ring',
    'slot_lr_bracelet': 'Bracelet',

    # Skill fields
    'group_skill_basic': 'Basic Parameters',
    'group_skill_timing': 'Timing',
    'group_skill_combat': 'Combat Parameters',
    'group_skill_element': 'Element',
    'group_skill_effects': 'Effects (<for>)',
    'group_skill_tables': 'Level Tables',
    'group_skill_cond': 'Conditions',

    'field_levels': 'Number of Levels',
    'field_skill_type': 'Skill Type',
    'field_operate_type': 'Operate Type',
    'field_target': 'Target',
    'field_hit_time': 'Cast Time (ms)',
    'field_cool_time': 'Cool Time (ms)',
    'field_reuse_delay': 'Reuse Delay (ms)',
    'field_hit_cancel_time': 'Cancel Time (ms)',
    'field_cast_range': 'Cast Range',
    'field_mp_consume1': 'MP Consume 1 (start)',
    'field_mp_consume2': 'MP Consume 2 (end)',
    'field_power': 'Power',
    'field_magic_level': 'Magic Level',
    'field_effect_point': 'Effect Point',
    'field_over_hit': 'Over-hit',
    'field_critical_rate': 'Critical Rate',
    'field_element': 'Element',
    'field_element_power': 'Element Power',
    'field_magic_type': 'Magic Type',
    'field_trait': 'Trait',
    'field_next_action': 'Next Action',
    'field_charge_boost': 'Charge Boost',

    'effect_name': 'Effect Name',
    'effect_count': 'Count',
    'effect_time': 'Time (sec)',
    'effect_value': 'Value',
    'effect_stack_type': 'Stack Type',
    'effect_stack_order': 'Stack Order',
    'effect_abnormal': 'Abnormal',
    'col_effect_name': 'Effect',
    'col_effect_count': 'Count',
    'col_effect_time': 'Time',
    'col_effect_value': 'Value',
    'col_effect_stack': 'Stack',
    'add_effect_row': 'Add Effect to <for>',

    'table_hint': 'For multi-level skills enter values separated by spaces.\nExample: 100 150 200 250 (one per level)',
    'col_table_name': 'Table Name',
    'col_table_values': 'Values (space-separated)',
    'add_table': 'Add Table',

    # NPC fields
    'group_npc_basic': 'Basic Parameters',
    'group_npc_stats': 'Base Stats',
    'group_npc_combat': 'Combat Parameters',
    'group_npc_drops': 'Drop',
    'group_npc_skills': 'Skills',
    'group_npc_attributes': 'Attribute Defence',
    'group_npc_minions': 'Minions',

    'field_ai_type': 'AI Type',
    'field_base_hp_max': 'Max HP',
    'field_base_hp_reg': 'HP Regen',
    'field_base_mp_max': 'Max MP',
    'field_base_mp_reg': 'MP Regen',
    'field_base_str': 'STR (Strength)',
    'field_base_con': 'CON (Constitution)',
    'field_base_dex': 'DEX (Dexterity)',
    'field_base_int': 'INT (Intelligence)',
    'field_base_men': 'MEN (Mentality)',
    'field_base_wit': 'WIT (Wisdom)',
    'field_base_patk': 'Physical Attack',
    'field_base_matk': 'Magic Attack',
    'field_base_pdef': 'Physical Defence',
    'field_base_mdef': 'Magic Defence',
    'field_base_patk_spd': 'Attack Speed',
    'field_base_run_spd': 'Run Speed',
    'field_base_walk_spd': 'Walk Speed',
    'field_base_atk_range': 'Attack Range',
    'field_base_rand_dam': 'Damage Variance',
    'field_base_atk_type': 'Attack Type',
    'field_aggro_range': 'Aggro Range',
    'field_shots': 'Shots',
    'field_reward_exp': 'EXP Reward',
    'field_reward_sp': 'SP Reward',
    'field_reward_rp': 'RP Reward',
    'field_collision_radius': 'Collision Radius',
    'field_collision_height': 'Collision Height',

    'col_npc_skill_id': 'Skill ID',
    'col_npc_skill_level': 'Level',
    'col_minion_id': 'Minion ID',
    'col_minion_count': 'Count',

    # Spawn fields
    'group_spawn_block': 'Spawn Block',
    'group_territory': 'Territory',
    'group_point': 'Spawn Point',

    'field_count': 'NPC Count',
    'field_respawn': 'Respawn (sec)',
    'field_respawn_random': 'Random Respawn (sec)',
    'field_period_of_day': 'Period of Day',
    'field_npc_id': 'NPC/Mob ID',
    'field_x': 'X Coordinate',
    'field_y': 'Y Coordinate',
    'field_z': 'Z Coordinate',
    'field_zmin': 'Z Minimum',
    'field_zmax': 'Z Maximum',
    'field_h': 'Heading',
    'spawn_type': 'Zone Type',
    'spawn_type_territory': 'Territory (polygon)',
    'spawn_type_point': 'Fixed Point',
    'spawn_type_rectangle': 'Rectangle',
    'col_spawn_x': 'X',
    'col_spawn_y': 'Y',
    'col_spawn_zmin': 'Z min',
    'col_spawn_zmax': 'Z max',
    'add_spawn_block': 'Add Spawn Block',
    'remove_spawn_block': 'Remove Block',
    'add_point': 'Add Point',
    'spawn_blocks_label': 'Spawn Blocks:',

    # Multisell fields
    'group_ms_config': 'Shop Settings',
    'group_ms_items': 'Exchange List',
    'group_ms_item': 'Exchange Recipe',
    'group_ms_ingredients': 'Required (ingredients)',
    'group_ms_products': 'Receive (products)',

    'field_showall': 'Show All (showall)',
    'field_notax': 'No Tax (notax)',
    'field_keepenchanted': 'Keep Enchant (keepenchanted)',
    'col_ms_id': 'Item ID',
    'col_ms_count': 'Count',
    'add_ingredient': '+ Ingredient',
    'add_production': '+ Product',
    'add_ms_item': 'Add Exchange',
    'remove_ms_item': 'Remove Exchange',
    'ms_item_label': 'Exchange #{n}',

    # Option Data
    'group_od_basic': 'Parameters',
    'group_od_stats': 'Stat Bonuses',
    'od_hint': 'Option Data — bonuses from item augmentation (variation).\nEach ID corresponds to a specific set of bonuses.',

    # FAQ
    'faq_search_placeholder': 'Search FAQ...',
    'faq_select_category': 'Select a topic from the tree on the left',
    'faq_categories': 'Categories',
}


def set_language(lang: str):
    global _current_lang
    if lang in ('ru', 'en'):
        _current_lang = lang


def get_language() -> str:
    return _current_lang


def tr(key: str, **kwargs) -> str:
    data = RU if _current_lang == 'ru' else EN
    text = data.get(key, EN.get(key, key))
    if kwargs:
        try:
            text = text.format(**kwargs)
        except (KeyError, IndexError):
            pass
    return text


# -*- coding: utf-8 -*-
"""FAQ Tab — справочник по параметрам XML."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QSplitter,
    QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel,
    QLineEdit
)
from PyQt5.QtCore import Qt

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from i18n import tr

# ─────────────────────────────────────────────────────────────────────────────
#  FAQ DATA  (key → (title, content_html))
# ─────────────────────────────────────────────────────────────────────────────

FAQ_DATA = [
    # ═══════════════════════════════════════
    ('О программе', [
        ('Что такое L2 XML Creator?', """
<h2>🛠 L2 XML Creator</h2>
<p>Это инструмент для создания XML-файлов для Lineage 2 сервера (датапака). 
Он позволяет удобно создавать и редактировать:</p>
<ul>
  <li>🗡 <b>Итемы</b> — оружие, броню, предметы (weapon/armor/etcitem)</li>
  <li>✨ <b>Скиллы</b> — умения и заклинания</li>
  <li>👹 <b>НПЦ</b> — монстры, торговцы, боссы</li>
  <li>📍 <b>Спавны</b> — места появления мобов</li>
  <li>🏪 <b>Мультиселлы</b> — магазины обмена у НПЦ</li>
  <li>💎 <b>Option Data</b> — бонусы аугментации</li>
</ul>
<p><b>Как пользоваться:</b></p>
<ol>
  <li>Выберите нужную вкладку (Итемы, Скиллы и т.д.)</li>
  <li>Заполните поля формы слева</li>
  <li>Справа в реальном времени отображается готовый XML</li>
  <li>Нажмите «Сохранить XML» и выберите путь</li>
  <li>Скопируйте файл в соответствующую папку датапака</li>
</ol>
"""),
        ('Куда копировать готовые файлы?', """
<h2>📁 Расположение файлов в датапаке</h2>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Тип</th><th>Папка</th><th>Пример имени</th></tr>
  <tr><td>Оружие/Броня/Итемы</td><td>data/items/</td><td>90000-90099.xml</td></tr>
  <tr><td>Скиллы</td><td>data/skills/</td><td>90000-90099.xml</td></tr>
  <tr><td>НПЦ</td><td>data/npc/</td><td>90000-90099.xml</td></tr>
  <tr><td>Спавны</td><td>data/spawn/</td><td>22_16.xml</td></tr>
  <tr><td>Мультиселлы</td><td>data/multisell/</td><td>90001.xml</td></tr>
  <tr><td>Option Data</td><td>data/option_data/</td><td>90000-90099.xml</td></tr>
</table>
<p><b>Совет:</b> Для кастомных итемов используйте ID от 90000+, чтобы не конфликтовать со стандартными.</p>
"""),
    ]),

    # ═══════════════════════════════════════
    ('🗡 Итемы (Items)', [
        ('Типы итемов: weapon / armor / etcitem', """
<h2>Типы предметов</h2>
<p>В датапаке Lineage 2 все предметы делятся на три категории XML-тегов:</p>

<h3>&lt;weapon&gt; — Оружие</h3>
<p>Любое оружие: мечи, луки, кинжалы, жезлы, копья, щиты.<br>
<i>Да, щиты тоже находятся в weapon-секции!</i></p>

<h3>&lt;armor&gt; — Броня и украшения</h3>
<p>Доспехи, шлемы, сапоги, перчатки, ожерелья, серьги, кольца, браслеты, плащи.</p>

<h3>&lt;etcitem&gt; — Разное (EtcItem)</h3>
<p>Всё остальное: зарядники, свитки, материалы, квестовые предметы, зелья, стрелы, книги умений.</p>
"""),
        ('Параметр: type (тип оружия)', """
<h2>type — Тип оружия</h2>
<p>Определяет <b>анимацию атаки</b>, <b>формулу урона</b> и доступные скиллы.</p>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Значение</th><th>Тип</th><th>Слот</th></tr>
  <tr><td>SWORD</td><td>Одноручный меч</td><td>RIGHT_HAND</td></tr>
  <tr><td>BLUNT</td><td>Одноручная дубина/жезл</td><td>RIGHT_HAND</td></tr>
  <tr><td>DAGGER</td><td>Кинжал</td><td>RIGHT_HAND</td></tr>
  <tr><td>BOW</td><td>Лук</td><td>LEFT_RIGHT_HAND</td></tr>
  <tr><td>CROSSBOW</td><td>Арбалет</td><td>LEFT_RIGHT_HAND</td></tr>
  <tr><td>BIGSWORD</td><td>Двуручный меч</td><td>LEFT_RIGHT_HAND</td></tr>
  <tr><td>BIGBLUNT</td><td>Двуручная дубина/посох</td><td>LEFT_RIGHT_HAND</td></tr>
  <tr><td>DUAL</td><td>Парные клинки</td><td>LEFT_RIGHT_HAND</td></tr>
  <tr><td>DUALDAGGER</td><td>Парные кинжалы</td><td>LEFT_RIGHT_HAND</td></tr>
  <tr><td>POLE</td><td>Копьё</td><td>LEFT_RIGHT_HAND</td></tr>
  <tr><td>FIST</td><td>Перчатки-кастеты</td><td>RIGHT_HAND + LEFT_HAND</td></tr>
  <tr><td>RAPIER</td><td>Рапира</td><td>RIGHT_HAND</td></tr>
  <tr><td>ANCIENTSWORD</td><td>Древний меч</td><td>RIGHT_HAND</td></tr>
  <tr><td>NONE</td><td>Щиты и прочее</td><td>LEFT_HAND</td></tr>
</table>
"""),
        ('Параметр: crystal_type (кристальный тип)', """
<h2>crystal_type — Кристальный грейд</h2>
<p>Определяет <b>грейд предмета</b> и возможность заточки.</p>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Значение</th><th>Описание</th></tr>
  <tr><td>NONE</td><td>Без грейда (стартовые предметы, кастомные)</td></tr>
  <tr><td>D</td><td>D-грейд (уровни 1-35)</td></tr>
  <tr><td>C</td><td>C-грейд (уровни 36-51)</td></tr>
  <tr><td>B</td><td>B-грейд (уровни 52-60)</td></tr>
  <tr><td>A</td><td>A-грейд (уровни 61-75)</td></tr>
  <tr><td>S</td><td>S-грейд (уровень 76+)</td></tr>
  <tr><td>S80</td><td>S80-грейд (уровень 76+, высший)</td></tr>
  <tr><td>S84</td><td>S84-грейд (уровень 76+, топовый)</td></tr>
</table>
<p><b>Важно:</b> Если crystal_type = NONE, предмет нельзя заточить стандартными свитками заточки!<br>
Для кастомных предметов часто используют S-грейд.</p>
"""),
        ('Параметр: rnd_dam (разброс урона)', """
<h2>rnd_dam — Разброс урона</h2>
<p>Параметр <b>rnd_dam</b> задаёт <b>случайный разброс урона в процентах</b> от базового значения атаки оружия.</p>
<p>Чем выше значение — тем «непредсказуемее» урон: удары будут варьироваться от 
<code>pAtk × (1 - rnd_dam/100)</code> до <code>pAtk × (1 + rnd_dam/100)</code>.</p>
<h3>Типичные значения по типу оружия:</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Тип оружия</th><th>rnd_dam</th><th>Пояснение</th></tr>
  <tr><td>Луки / Арбалеты</td><td>5</td><td>Минимальный разброс — стабильный урон</td></tr>
  <tr><td>Кинжалы</td><td>5</td><td>Стабильность важна для ударников</td></tr>
  <tr><td>Мечи / Рапиры</td><td>10</td><td>Стандартный разброс</td></tr>
  <tr><td>Дубины / Жезлы</td><td>20</td><td>Повышенный разброс — более случайны</td></tr>
  <tr><td>Двуручные</td><td>10–20</td><td>В зависимости от типа</td></tr>
</table>
<p><b>Пример:</b> оружие с pAtk=300 и rnd_dam=10<br>
→ Урон будет случайно от <b>270 до 330</b> за удар.</p>
<p><i>Значение 0 означает фиксированный урон без разброса.</i></p>
"""),
        ('Параметр: weight (вес)', """
<h2>weight — Вес предмета</h2>
<p>Влияет на перегруз персонажа. При превышении лимита веса персонаж теряет скорость и не может ничего делать.</p>
<p><b>Типичные значения для оружия:</b></p>
<ul>
  <li>Кинжалы: 1100-1200</li>
  <li>Одноручные мечи: 1500-1600</li>
  <li>Дубины/жезлы: 1300-1900</li>
  <li>Двуручные мечи: 2200-2500</li>
  <li>Луки: 1900-2200</li>
</ul>
<p><b>Типичные значения для брони:</b></p>
<ul>
  <li>Украшения (кольца, серьги): 150-300</li>
  <li>Ожерелья: 200-400</li>
  <li>Перчатки, сапоги: 800-1200</li>
  <li>Шлемы: 800-1500</li>
  <li>Доспехи (грудь): 2000-4000</li>
</ul>
"""),
        ('Секция <for> и статы', """
<h2>Секция &lt;for&gt; — характеристики предмета</h2>
<p>Содержит статы, которые добавляет предмет при экипировке.</p>
<h3>Операции:</h3>
<ul>
  <li><b>&lt;add&gt;</b> — добавляет значение к базовому стату</li>
  <li><b>&lt;set&gt;</b> — устанавливает базовое значение</li>
  <li><b>&lt;mul&gt;</b> — умножает на значение</li>
</ul>
<h3>Параметр order (порядок расчёта):</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Порядок</th><th>Значение</th><th>Когда использовать</th></tr>
  <tr><td>0x08</td><td>SET базовый</td><td>Установка скорости атаки, шанса крита (baseCrit, atkBaseSpeed)</td></tr>
  <tr><td>0x10</td><td>ADD базовый</td><td>Добавление физ/маг атаки (pAtk, mAtk)</td></tr>
  <tr><td>0x20</td><td>MUL базовый</td><td>Умножение (редко используется)</td></tr>
  <tr><td>0x40</td><td>ADD бонусный</td><td>Бонусы от энчанта и варьирования</td></tr>
  <tr><td>0x60</td><td>ADD финальный</td><td>Финальные бонусы, option_data</td></tr>
</table>
<h3>Основные статы:</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Стат</th><th>Описание</th><th>Пример</th></tr>
  <tr><td>pAtk</td><td>Физическая атака</td><td>+280 для S-грейд оружия</td></tr>
  <tr><td>mAtk</td><td>Магическая атака</td><td>+190 для магических жезлов</td></tr>
  <tr><td>pDef</td><td>Физическая защита</td><td>+120 для брони S-грейд</td></tr>
  <tr><td>mDef</td><td>Магическая защита</td><td>+80 для брони</td></tr>
  <tr><td>baseCrit</td><td>Шанс крита (0x08)</td><td>80 — обычное, 120 — кинжалы/луки</td></tr>
  <tr><td>atkBaseSpeed</td><td>Скорость атаки (0x08)</td><td>379 — меч, 433 — кинжал, 293 — лук</td></tr>
  <tr><td>accCombat</td><td>Точность в бою</td><td>+5 у дубин, -4 у кинжалов/луков</td></tr>
  <tr><td>sDef</td><td>Защита щита</td><td>+190 для обычного щита</td></tr>
  <tr><td>rShld</td><td>Шанс блока щита (%)</td><td>+20 для большинства щитов</td></tr>
  <tr><td>rEvas</td><td>Уклонение</td><td>-8 для щитов (штраф)</td></tr>
  <tr><td>maxHp</td><td>Максимальное HP</td><td>+200 для брони</td></tr>
  <tr><td>maxMp</td><td>Максимальное MP</td><td>+100 для магической брони</td></tr>
  <tr><td>maxCp</td><td>Максимальное CP</td><td>+200 для тяжёлой брони</td></tr>
  <tr><td>STR/CON/DEX/INT/WIT/MEN</td><td>Базовые характеристики</td><td>+2 у специальной брони</td></tr>
  <tr><td>runSpd</td><td>Скорость бега</td><td>+4 у сапог</td></tr>
</table>
"""),
        ('Скиллы предмета: &lt;skills&gt; и enchant4_skill', """
<h2>Скиллы, привязанные к предмету</h2>
<p>Предметы могут содержать скиллы, которые активируются при надевании или заточке.</p>

<h3>&lt;skills&gt; — пассивные скиллы предмета</h3>
<p>Скиллы, которые предмет даёт персонажу <b>при экипировке</b>.<br>
Обычно используются для:</p>
<ul>
  <li>Сет-бонусов (Set Bonus при надевании полного набора брони)</li>
  <li>Специальных способностей уникального оружия/брони</li>
  <li>Активируемых триггеров при надевании</li>
</ul>
<p><b>Пример в XML:</b></p>
<pre style="background:#1e1e2e;padding:8px;border-radius:4px;">
&lt;skills&gt;
  &lt;skill id="3262" level="1"/&gt;  &lt;!-- Специальная способность --&gt;
&lt;/skills&gt;
</pre>

<h3>enchant4_skill — скилл при +4 заточке</h3>
<p>Скилл, который оружие <b>даёт при заточке +4 и выше</b>.<br>
Это стандартная механика оружия A-грейда и выше — при достижении +4 
открывается специальная способность (например, шанс дополнительного эффекта).</p>
<p><b>Пример в XML:</b></p>
<pre style="background:#1e1e2e;padding:8px;border-radius:4px;">
&lt;enchant4_skill id="3262" level="1"/&gt;
</pre>
<p>ID скилла нужно создать в папке <code>data/skills/</code> отдельно.</p>
"""),
        ('Слоты экипировки', """
<h2>Слоты экипировки (&lt;slot id="..."/&gt;)</h2>
<h3>Оружие:</h3>
<ul>
  <li><b>RIGHT_HAND</b> — одноручное оружие (мечи, кинжалы, дубины, щиты)</li>
  <li><b>LEFT_HAND</b> — левая рука (щиты)</li>
  <li><b>LEFT_RIGHT_HAND</b> — двуручное оружие (2H мечи, луки, посохи, парные)</li>
</ul>
<h3>Броня:</h3>
<ul>
  <li><b>HEAD</b> — шлем</li>
  <li><b>CHEST</b> — грудь/верхняя броня</li>
  <li><b>LEGS</b> — штаны/нижняя броня</li>
  <li><b>FEET</b> — сапоги</li>
  <li><b>GLOVES</b> — перчатки</li>
  <li><b>FULL_ARMOR</b> — цельный доспех (занимает сразу грудь и ноги)</li>
  <li><b>UNDERWEAR</b> — нательное бельё</li>
  <li><b>BACK</b> — плащ</li>
</ul>
<h3>Украшения:</h3>
<ul>
  <li><b>NECK</b> — ожерелье</li>
  <li><b>LR_EAR</b> — серьга (в одно или оба уха)</li>
  <li><b>LR_FINGER</b> — кольцо (на один или оба пальца)</li>
  <li><b>LR_BRACELET</b> — браслет</li>
</ul>
"""),
    ]),

    # ═══════════════════════════════════════
    ('✨ Скиллы (Skills)', [
        ('Основные параметры скилла', """
<h2>Основные параметры &lt;skill&gt;</h2>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Параметр</th><th>Описание</th></tr>
  <tr><td>id</td><td>Уникальный ID скилла. Для кастомных: 90000+</td></tr>
  <tr><td>levels</td><td>Кол-во уровней. 1 для обычных скиллов, больше — для прокачиваемых</td></tr>
  <tr><td>name</td><td>Название скилла</td></tr>
  <tr><td>icon</td><td>Иконка: icon.skillXXXXX (замените XXXXX на ID)</td></tr>
</table>
"""),
        ('skillType — тип скилла', """
<h2>skillType — Тип скилла</h2>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Тип</th><th>Описание</th></tr>
  <tr><td>PDAM</td><td>Физический урон по цели</td></tr>
  <tr><td>MDAM</td><td>Магический урон по цели</td></tr>
  <tr><td>PDOT</td><td>Физический урон со временем (кровотечение)</td></tr>
  <tr><td>MDOT</td><td>Магический урон со временем (яд, огонь)</td></tr>
  <tr><td>BUFF</td><td>Положительный эффект на себя/союзника</td></tr>
  <tr><td>DEBUFF</td><td>Отрицательный эффект на врага</td></tr>
  <tr><td>HEAL</td><td>Мгновенное лечение HP</td></tr>
  <tr><td>HOT</td><td>Лечение со временем (HealOverTime)</td></tr>
  <tr><td>RESURRECT</td><td>Воскрешение игрока</td></tr>
  <tr><td>STUN</td><td>Оглушение</td></tr>
  <tr><td>ROOT</td><td>Обездвиживание</td></tr>
  <tr><td>SLEEP</td><td>Сон</td></tr>
  <tr><td>PARALYZE</td><td>Паралич</td></tr>
  <tr><td>CONFUSION</td><td>Смятение (путает врагов)</td></tr>
  <tr><td>NEGATE</td><td>Снятие баффов/дебаффов</td></tr>
  <tr><td>MANADAM</td><td>Урон по MP</td></tr>
  <tr><td>CP_DAM</td><td>Урон по CP</td></tr>
  <tr><td>CHARGE</td><td>Заряд (накопление)</td></tr>
  <tr><td>AGGRESSION</td><td>Принудительная атака на кастера</td></tr>
  <tr><td>SUMMON</td><td>Призыв питомца/слуги</td></tr>
</table>
"""),
        ('operateType — тип применения', """
<h2>operateType — Тип применения</h2>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Тип</th><th>Описание</th><th>Пример</th></tr>
  <tr><td>OP_ACTIVE</td><td>Активный скилл — нужно нажать кнопку</td><td>Удар, лечение, телепортация</td></tr>
  <tr><td>OP_PASSIVE</td><td>Пассивный — работает всегда, без применения</td><td>Увеличение HP, бонус к атаке</td></tr>
  <tr><td>OP_TOGGLE</td><td>Переключатель — включается/выключается</td><td>Stance, режим боя</td></tr>
</table>
"""),
        ('target — цель скилла', """
<h2>target — Цель применения</h2>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Значение</th><th>Описание</th></tr>
  <tr><td>TARGET_ONE</td><td>Один выбранный враг или союзник</td></tr>
  <tr><td>TARGET_SELF</td><td>Сам кастер</td></tr>
  <tr><td>TARGET_AREA</td><td>Область вокруг ЦЕЛИ (AOE вокруг врага)</td></tr>
  <tr><td>TARGET_AURA</td><td>Область вокруг КАСТЕРА (AOE вокруг себя)</td></tr>
  <tr><td>TARGET_PARTY</td><td>Вся группа кастера</td></tr>
  <tr><td>TARGET_CLAN</td><td>Весь клан</td></tr>
  <tr><td>TARGET_ALLY</td><td>Весь альянс</td></tr>
  <tr><td>TARGET_CORPSE_MOB</td><td>Труп моба</td></tr>
  <tr><td>TARGET_CORPSE_PLAYER</td><td>Труп игрока (для воскрешения)</td></tr>
  <tr><td>TARGET_GROUND</td><td>Земля (место на карте)</td></tr>
  <tr><td>TARGET_SUMMON</td><td>Призванный питомец</td></tr>
</table>
"""),
        ('Время и перезарядка', """
<h2>Временные параметры скилла</h2>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Параметр</th><th>Единица</th><th>Описание</th></tr>
  <tr><td>hitTime</td><td>мс</td><td>Время каста (анимация применения). 1000 = 1 сек</td></tr>
  <tr><td>coolTime</td><td>мс</td><td>Время анимации ПОСЛЕ применения. Обычно 500-1000</td></tr>
  <tr><td>hitCancelTime</td><td>мс</td><td>Через сколько мс можно отменить каст. Обычно 500</td></tr>
  <tr><td>reuseDelay</td><td>мс</td><td>Время до следующего использования. 5000 = 5 сек</td></tr>
  <tr><td>castRange</td><td>ед.</td><td>Максимальная дальность применения. 600 = стандарт</td></tr>
</table>
<p><b>Примеры reuseDelay:</b></p>
<ul>
  <li>3000 — 3 сек (обычные атаки)</li>
  <li>5000 — 5 сек</li>
  <li>10000 — 10 сек</li>
  <li>30000 — 30 сек</li>
  <li>60000 — 1 минута</li>
  <li>3600000 — 1 час</li>
</ul>
"""),
        ('Параметр: effectPoint (очки эффекта)', """
<h2>effectPoint — Очки эффекта</h2>
<p><b>effectPoint</b> определяет <b>шанс успешного применения дебаффа или контроля</b> к цели.</p>
<p>Используется в дебаффах, стунах, рутах, усыплении и других эффектах контроля.</p>
<h3>Как это работает:</h3>
<ol>
  <li>Кастер применяет дебафф-скилл с определённым <b>effectPoint</b></li>
  <li>Сервер сравнивает effectPoint атакующего с сопротивлением цели</li>
  <li>Рассчитывается итоговый шанс попадания дебаффа</li>
  <li>Если шанс не сработал — цель видит «Miss» или «Resisted»</li>
</ol>
<h3>Принцип значений:</h3>
<ul>
  <li><b>Высокое effectPoint</b> (5000–8000) — сложнее сопротивляться, дебафф чаще проходит</li>
  <li><b>Низкое effectPoint</b> (1000–3000) — легче сопротивляться</li>
  <li>У баффов effectPoint обычно не важен (используется только для шанса ДоТов)</li>
</ul>
<h3>Примеры из датапака:</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Скилл</th><th>effectPoint</th></tr>
  <tr><td>Confusion (уровень 1)</td><td>5316</td></tr>
  <tr><td>Confusion (уровень 19)</td><td>6542</td></tr>
  <tr><td>Dash (бафф скорости)</td><td>204</td></tr>
</table>
<p>Обычно для мульти-уровневых скиллов задаётся как <b>таблица #effectPoint</b>, 
где значение растёт с каждым уровнем скилла.</p>
"""),
        ('Параметр: nextAction (следующее действие)', """
<h2>nextAction — Следующее действие</h2>
<p><b>nextAction</b> определяет, что персонаж автоматически начнёт делать 
<b>сразу после применения скилла</b>.</p>
<h3>Доступные значения:</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Значение</th><th>Поведение</th><th>Когда использовать</th></tr>
  <tr><td><b>attack</b></td><td>Персонаж сразу начинает автоатаку на цель</td>
      <td>Физические атакующие скиллы: Power Strike, Triple Slash и т.д.</td></tr>
  <tr><td><b>cast</b></td><td>Персонаж готов к следующему касту</td>
      <td>Магические скиллы, которые следует комбинировать</td></tr>
  <tr><td><b>move</b></td><td>Персонаж начинает движение</td>
      <td>Редко используется</td></tr>
  <tr><td><b>none</b> / пусто</td><td>После скилла ничего не происходит</td>
      <td>Баффы, хилы, пассивные эффекты</td></tr>
</table>
<h3>Практический пример:</h3>
<p>У большинства физических ударных скиллов стоит <code>nextAction="attack"</code>:</p>
<pre style="background:#1e1e2e;padding:8px;border-radius:4px;">
&lt;set name="nextAction" value="attack"/&gt;
</pre>
<p>Это значит: после применения Power Strike персонаж <b>автоматически продолжит атаковать</b> 
цель без дополнительного нажатия кнопки атаки.</p>
<p>Для баффов, лечений и магических скиллов обычно <b>nextAction не указывается</b> (оставляется пустым).</p>
"""),
        ('Таблицы уровней (#tables)', """
<h2>Таблицы уровней — мульти-уровневые скиллы</h2>
<p>Если скилл имеет несколько уровней (levels > 1), значения параметров 
задаются через таблицы — список значений через пробел.</p>
<p><b>Пример для скилла с 4 уровнями:</b></p>
<pre style="background:#1e1e2e;padding:8px;border-radius:4px;">
&lt;table name="#power"&gt;100 150 200 250&lt;/table&gt;
&lt;table name="#mpConsume2"&gt;20 25 30 35&lt;/table&gt;
&lt;table name="#magicLevel"&gt;40 50 60 70&lt;/table&gt;
&lt;set name="power" value="#power"/&gt;
&lt;set name="mpConsume2" value="#mpConsume2"/&gt;
</pre>
<p>Значение <b>#power</b> в &lt;set&gt; означает "использовать таблицу power".</p>
<p><b>Стандартные имена таблиц:</b></p>
<ul>
  <li><b>power</b> — урон/лечение на каждом уровне</li>
  <li><b>mpConsume2</b> — расход MP на каждом уровне</li>
  <li><b>magicLevel</b> — уровень магии на каждом уровне</li>
  <li><b>effectPoint</b> — очки эффекта (шанс дебаффа)</li>
  <li><b>element / elementPower</b> — стихия и её сила</li>
</ul>
"""),
        ('Эффекты в секции <for>', """
<h2>Секция &lt;for&gt; — эффекты скилла</h2>
<p>Секция &lt;for&gt; содержит эффекты, накладываемые скиллом на цель.</p>
<p><b>Атрибуты &lt;effect&gt;:</b></p>
<ul>
  <li><b>name</b> — тип эффекта (Stun, Heal, Buff, HealOverTime...)</li>
  <li><b>count</b> — количество тиков эффекта. 1 для мгновенных</li>
  <li><b>time</b> — длительность в секундах. 0 для мгновенных</li>
  <li><b>value</b> — значение эффекта</li>
  <li><b>stackType</b> — тип стека (одинаковые эффекты перезаписывают друг друга)</li>
  <li><b>stackOrder</b> — порядок стека (уровень эффекта)</li>
  <li><b>abnormal</b> — аномальный статус (для дебаффов)</li>
</ul>
<p><b>Пример — баф скорости:</b></p>
<pre style="background:#1e1e2e;padding:8px;border-radius:4px;">
&lt;for&gt;
  &lt;effect count="1" name="Buff" stackOrder="1" stackType="speed_up" time="20" value="0"&gt;
    &lt;add order="0x40" stat="runSpd" value="33"/&gt;
  &lt;/effect&gt;
&lt;/for&gt;
</pre>
"""),
    ]),

    # ═══════════════════════════════════════
    ('👹 НПЦ (NPC)', [
        ('Типы НПЦ и ИИ', """
<h2>Типы НПЦ (type) и ИИ (ai_type)</h2>
<h3>Типы НПЦ:</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>type</th><th>Описание</th></tr>
  <tr><td>Npc</td><td>Обычный мирный НПЦ</td></tr>
  <tr><td>Monster</td><td>Монстр (атакует игроков)</td></tr>
  <tr><td>RaidBoss</td><td>Рейд-босс (мощный, дает особую добычу)</td></tr>
  <tr><td>GrandBoss</td><td>Гранд-босс (особо мощный)</td></tr>
  <tr><td>Merchant</td><td>НПЦ-торговец (открывает магазин)</td></tr>
  <tr><td>Warehouse</td><td>НПЦ-склад</td></tr>
  <tr><td>Guard</td><td>Городская охрана (атакует PK)</td></tr>
  <tr><td>Teleporter</td><td>НПЦ телепортации</td></tr>
  <tr><td>Doorman</td><td>Привратник (открывает двери)</td></tr>
  <tr><td>ClassMaster</td><td>НПЦ смены класса</td></tr>
</table>
<h3>Типы ИИ:</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>ai_type</th><th>Описание</th></tr>
  <tr><td>NpcAI</td><td>Базовый пассивный ИИ</td></tr>
  <tr><td>AttackableAI</td><td>ИИ атакующего монстра</td></tr>
  <tr><td>GuardAI</td><td>ИИ городского стража</td></tr>
  <tr><td>SiegeGuardAI</td><td>ИИ осадного стража</td></tr>
  <tr><td>WalkerAI</td><td>Патрулирующий ИИ</td></tr>
</table>
"""),
        ('Базовые характеристики НПЦ', """
<h2>Базовые характеристики НПЦ</h2>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Параметр</th><th>Описание</th></tr>
  <tr><td>level</td><td>Уровень НПЦ</td></tr>
  <tr><td>baseHpMax</td><td>Максимальное HP</td></tr>
  <tr><td>baseHpReg</td><td>Регенерация HP в секунду</td></tr>
  <tr><td>baseMpMax</td><td>Максимальное MP</td></tr>
  <tr><td>baseMpReg</td><td>Регенерация MP в секунду</td></tr>
  <tr><td>baseSTR</td><td>Сила — влияет на физ. урон</td></tr>
  <tr><td>baseCON</td><td>Выносливость — влияет на HP</td></tr>
  <tr><td>baseDEX</td><td>Ловкость — влияет на скорость атаки</td></tr>
  <tr><td>baseINT</td><td>Интеллект — влияет на маг. урон</td></tr>
  <tr><td>baseMEN</td><td>Ментальность — влияет на маг. защиту</td></tr>
  <tr><td>baseWIT</td><td>Мудрость — влияет на скорость каста</td></tr>
  <tr><td>basePAtk</td><td>Базовая физическая атака</td></tr>
  <tr><td>baseMAtk</td><td>Базовая магическая атака</td></tr>
  <tr><td>basePDef</td><td>Базовая физическая защита</td></tr>
  <tr><td>baseMDef</td><td>Базовая магическая защита</td></tr>
  <tr><td>basePAtkSpd</td><td>Скорость атаки (200-350 обычно)</td></tr>
  <tr><td>baseRunSpd</td><td>Скорость бега (120-200)</td></tr>
  <tr><td>baseWalkSpd</td><td>Скорость ходьбы (40-80)</td></tr>
  <tr><td>aggroRange</td><td>Радиус агрессии. 0 = мирный НПЦ</td></tr>
  <tr><td>rewardExp</td><td>EXP за убийство</td></tr>
  <tr><td>rewardSp</td><td>SP за убийство</td></tr>
</table>
"""),
        ('Скиллы НПЦ', """
<h2>Скиллы НПЦ</h2>
<p>НПЦ могут иметь скиллы двух типов:</p>
<h3>1. Пассивные скиллы (в секции &lt;skills&gt;):</h3>
<p>Влияют на характеристики НПЦ, задаются как "бонусы".<br>
Используются стандартные системные ID:</p>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>ID</th><th>Описание</th></tr>
  <tr><td>4408</td><td>HP Increase (1x)</td></tr>
  <tr><td>4409</td><td>MP Increase (1x)</td></tr>
  <tr><td>4410</td><td>Average P. Atk.</td></tr>
  <tr><td>4411</td><td>Average M. Atk.</td></tr>
  <tr><td>4412</td><td>Average P. Def.</td></tr>
  <tr><td>4413</td><td>Average M. Def.</td></tr>
  <tr><td>4390</td><td>NPC Abnormal Immunity</td></tr>
  <tr><td>4415</td><td>Blunt Weapons (тип оружия)</td></tr>
  <tr><td>4416</td><td>Animals (животные)</td></tr>
</table>
<h3>2. Активные скиллы (в AI-скриптах .java):</h3>
<p>Задаются в Java-скриптах AI НПЦ, не в XML-файлах НПЦ.</p>
"""),
    ]),

    # ═══════════════════════════════════════
    ('📍 Спавны (Spawns)', [
        ('Структура файла спавна', """
<h2>Структура файла спавна</h2>
<p>Файл спавна содержит один или несколько блоков &lt;spawn&gt;.<br>
Имя файла соответствует сектору карты (например: 22_16.xml)</p>
<pre style="background:#1e1e2e;padding:8px;border-radius:4px;">
&lt;list&gt;
  &lt;spawn count="3" respawn="120" respawn_random="30" period_of_day="none"&gt;
    &lt;territory&gt;
      &lt;add x="10000" y="-20000" zmin="-5000" zmax="-4800" /&gt;
      &lt;add x="10500" y="-20000" zmin="-5000" zmax="-4800" /&gt;
      &lt;add x="10500" y="-20500" zmin="-5000" zmax="-4800" /&gt;
    &lt;/territory&gt;
    &lt;npc id="20001" /&gt;
  &lt;/spawn&gt;
&lt;/list&gt;
</pre>
"""),
        ('Параметры блока спавна', """
<h2>Параметры блока &lt;spawn&gt;</h2>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Параметр</th><th>Описание</th></tr>
  <tr><td>count</td><td>Количество мобов в данной территории</td></tr>
  <tr><td>respawn</td><td>Время до следующего спауна (секунды) после смерти</td></tr>
  <tr><td>respawn_random</td><td>Случайное добавление к времени (секунды). respawn ± random</td></tr>
  <tr><td>period_of_day</td><td><b>none</b> — всегда, <b>day</b> — только днём, <b>night</b> — ночью</td></tr>
</table>
<h3>Типы зон:</h3>
<ul>
  <li><b>&lt;territory&gt;</b> — полигон из точек, моб появляется случайно внутри</li>
  <li><b>&lt;point x y z h&gt;</b> — фиксированная точка с ориентацией (h = heading 0-65535)</li>
  <li><b>&lt;rectangle x1 y1 x2 y2 zmin zmax&gt;</b> — прямоугольная область</li>
</ul>
"""),
        ('Координаты в Lineage 2', """
<h2>Система координат L2</h2>
<p>Lineage 2 использует трёхмерную систему координат:</p>
<ul>
  <li><b>X</b> — горизонтальная ось (запад-восток). Диапазон: -327680 до +327680</li>
  <li><b>Y</b> — вертикальная ось (юг-север). Диапазон: -327680 до +327680</li>
  <li><b>Z</b> — высота. Обычно от -20000 до +20000</li>
</ul>
<p><b>zmin / zmax</b> — диапазон высоты для спауна. Разница обычно 200-400 единиц.</p>
<p><b>Heading (h)</b> — ориентация НПЦ:</p>
<ul>
  <li>0 — смотрит на восток</li>
  <li>16384 — смотрит на север</li>
  <li>32768 — смотрит на запад</li>
  <li>49152 — смотрит на юг</li>
</ul>
<p>Координаты можно найти в игре командой <code>.coords</code> или через L2J GeoEditor.</p>
"""),
    ]),

    # ═══════════════════════════════════════
    ('🏪 Мультиселлы', [
        ('Что такое мультиселл?', """
<h2>Мультиселл — магазин обмена у НПЦ</h2>
<p>Мультиселл — это список обменов, который НПЦ показывает игроку.<br>
Игрок отдаёт ингредиенты и получает продукты.</p>
<p><b>Пример использования в скрипте Java:</b></p>
<pre style="background:#1e1e2e;padding:8px;border-radius:4px;">
player.sendPacket(new MultiSellList(MultiSell.getInstance().getList(103), 0));
// или через HTML:
// multisell=103
</pre>
<p>Файл мультиселла: <code>data/multisell/103.xml</code></p>
"""),
        ('Настройки config', """
<h2>Настройки &lt;config&gt;</h2>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Параметр</th><th>Значение</th><th>Описание</th></tr>
  <tr><td>showall</td><td>true/false</td><td>Показывать все обмены или только доступные</td></tr>
  <tr><td>notax</td><td>true/false</td><td>Без налога замка/крепости</td></tr>
  <tr><td>keepenchanted</td><td>true/false</td><td>Переносить уровень заточки на выходной предмет</td></tr>
</table>
<p><b>⚠ Важно:</b> keepenchanted=true нельзя использовать, если в одном блоке два одинаковых нестекуемых предмета!</p>
"""),
        ('Специальные ID ингредиентов', """
<h2>Специальные ID в мультиселлах</h2>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>ID</th><th>Описание</th></tr>
  <tr><td>57</td><td>Adena (обычная валюта)</td></tr>
  <tr><td>-300</td><td>Fame (Слава)</td></tr>
  <tr><td>-200</td><td>Clan Reputation (Репутация клана)</td></tr>
</table>
<p><b>Пример:</b></p>
<pre style="background:#1e1e2e;padding:8px;border-radius:4px;">
&lt;item&gt;
  &lt;ingredient id="57" count="1000000" /&gt;  &lt;!-- 1 млн Adena --&gt;
  &lt;ingredient id="-300" count="500" /&gt;     &lt;!-- 500 Fame --&gt;
  &lt;production id="90001" count="1" /&gt;
&lt;/item&gt;
</pre>
"""),
    ]),

    # ═══════════════════════════════════════
    ('💎 Option Data', [
        ('Что такое Option Data?', """
<h2>Option Data — бонусы аугментации</h2>
<p>Option Data (опции) — это бонусы, которые предмет получает после <b>аугментации</b> (варьирования).</p>
<p>Когда игрок аугментирует предмет у НПЦ Maestro Reorin, предмет получает 1-2 опции из файлов option_data.</p>
<h3>Цепочка данных:</h3>
<ol>
  <li><b>variationdata/</b> — определяет, какие опции могут выпасть и с какой вероятностью</li>
  <li><b>option_data/</b> — содержит сами бонусы (какие статы добавляет каждая опция)</li>
</ol>
<p><b>Пример option_data:</b></p>
<pre style="background:#1e1e2e;padding:8px;border-radius:4px;">
&lt;option_data id="100"&gt;
  &lt;for&gt;
    &lt;add order="0x60" stat="pAtk" value="50.0" /&gt;
  &lt;/for&gt;
&lt;/option_data&gt;
</pre>
<p>Это означает: опция с ID 100 даёт +50 физической атаки.</p>
"""),
        ('Порядок 0x60 в option_data', """
<h2>Почему в option_data используется order="0x60"?</h2>
<p>Порядок 0x60 — это <b>финальное добавление</b>, применяемое после всех остальных расчётов.</p>
<p>Это гарантирует, что бонусы аугментации добавляются поверх базовых статов предмета, не конфликтуя с ними.</p>
<p><b>Стандартные статы для option_data:</b></p>
<ul>
  <li>pAtk, mAtk — атака</li>
  <li>pDef, mDef — защита</li>
  <li>maxHp, maxMp, maxCp — максимальные HP/MP/CP</li>
  <li>regHp, regMp, regCp — регенерация</li>
  <li>accCombat — точность</li>
  <li>rEvas — уклонение</li>
  <li>baseCrit — крит</li>
  <li>STR, DEX, CON, INT, WIT, MEN — базовые характеристики</li>
  <li>runSpd — скорость бега</li>
</ul>
"""),
    ]),

    # ═══════════════════════════════════════
    ('📊 Статы и формулы', [
        ('Полная таблица статов', """
<h2>Полная таблица статов</h2>
<h3>Боевые характеристики:</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Стат</th><th>Описание</th></tr>
  <tr><td>pAtk</td><td>Физическая атака</td></tr>
  <tr><td>mAtk</td><td>Магическая атака</td></tr>
  <tr><td>pDef</td><td>Физическая защита</td></tr>
  <tr><td>mDef</td><td>Магическая защита</td></tr>
  <tr><td>atkBaseSpeed</td><td>Скорость атаки (SET: 0x08)</td></tr>
  <tr><td>baseCrit</td><td>Шанс крита (SET: 0x08)</td></tr>
  <tr><td>critDmg</td><td>Урон от крита (%)</td></tr>
  <tr><td>accCombat</td><td>Точность в бою</td></tr>
  <tr><td>rEvas</td><td>Уклонение</td></tr>
  <tr><td>sDef</td><td>Защита щита</td></tr>
  <tr><td>rShld</td><td>Шанс блока щитом (%)</td></tr>
</table>
<h3>HP/MP/CP:</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Стат</th><th>Описание</th></tr>
  <tr><td>maxHp</td><td>Максимальное HP</td></tr>
  <tr><td>maxMp</td><td>Максимальное MP</td></tr>
  <tr><td>maxCp</td><td>Максимальное CP (Combat Points)</td></tr>
  <tr><td>regHp</td><td>Регенерация HP</td></tr>
  <tr><td>regMp</td><td>Регенерация MP</td></tr>
  <tr><td>regCp</td><td>Регенерация CP</td></tr>
</table>
<h3>Базовые характеристики:</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Стат</th><th>Расшифровка</th><th>Влияет на</th></tr>
  <tr><td>STR</td><td>Сила (Strength)</td><td>Физический урон, нагрузку</td></tr>
  <tr><td>DEX</td><td>Ловкость (Dexterity)</td><td>Скорость атаки, уклонение</td></tr>
  <tr><td>CON</td><td>Выносливость (Constitution)</td><td>HP, регенерацию HP</td></tr>
  <tr><td>INT</td><td>Интеллект (Intelligence)</td><td>Магический урон</td></tr>
  <tr><td>WIT</td><td>Мудрость (Wit)</td><td>Скорость каста, маг. крит</td></tr>
  <tr><td>MEN</td><td>Ментальность (Mentality)</td><td>MP, маг. защиту</td></tr>
</table>
<h3>Скорость:</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Стат</th><th>Описание</th></tr>
  <tr><td>runSpd</td><td>Скорость бега</td></tr>
  <tr><td>walkSpd</td><td>Скорость ходьбы</td></tr>
</table>
"""),
        ('Порядки расчёта (order)', """
<h2>Порядки расчёта — параметр order</h2>
<p>Параметр <b>order</b> определяет, на каком этапе расчёта применяется бонус.</p>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>order</th><th>Тип</th><th>Описание</th><th>Когда использовать</th></tr>
  <tr><td>0x08</td><td>SET базовый</td><td>Устанавливает базовое значение (заменяет)</td><td>baseCrit, atkBaseSpeed для оружия</td></tr>
  <tr><td>0x10</td><td>ADD базовый</td><td>Добавляет к базовому значению</td><td>pAtk, mAtk, pDef для итемов</td></tr>
  <tr><td>0x20</td><td>MUL базовый</td><td>Умножает базовое значение</td><td>Редко используется</td></tr>
  <tr><td>0x40</td><td>ADD бонусный</td><td>Добавляет к суммарному значению</td><td>Бонусы от энчанта</td></tr>
  <tr><td>0x60</td><td>ADD финальный</td><td>Финальное добавление</td><td>Option Data, бонусы аугментации</td></tr>
</table>
<p><b>Пример: скорость атаки оружия</b></p>
<pre style="background:#1e1e2e;padding:8px;border-radius:4px;">
&lt;set stat="atkBaseSpeed" order="0x08" value="379"/&gt;
</pre>
<p>Здесь SET (0x08) устанавливает БАЗОВУЮ скорость атаки = 379, 
переопределяя значение по умолчанию.</p>
"""),
        ('Стихийные атрибуты', """
<h2>Стихийные атрибуты</h2>
<p>Lineage 2 использует 6 стихий для атак и защиты:</p>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;">
  <tr><th>Стихия</th><th>Описание</th><th>Противоположная</th></tr>
  <tr><td>fire (огонь)</td><td>Огненная атака/защита</td><td>water</td></tr>
  <tr><td>water (вода)</td><td>Водная атака/защита</td><td>fire</td></tr>
  <tr><td>wind (ветер)</td><td>Ветровая атака/защита</td><td>earth</td></tr>
  <tr><td>earth (земля)</td><td>Земная атака/защита</td><td>wind</td></tr>
  <tr><td>holy (святость)</td><td>Священная атака/защита</td><td>unholy</td></tr>
  <tr><td>unholy (тьма)</td><td>Тёмная атака/защита</td><td>holy</td></tr>
</table>
<p><b>Атрибут оружия</b> (в &lt;attributes&gt;) — добавляет стихийный урон.</p>
<p><b>Атрибут НПЦ</b> (в &lt;attributes&gt;&lt;defence&gt;) — защита от стихии.</p>
<p>Диапазон значений: 0 (нет атрибута) до 300 (максимум).</p>
"""),
    ]),
]


# ─────────────────────────────────────────────
#  Build flat search index
# ─────────────────────────────────────────────

def _build_index(faq_data):
    """Returns list of (category, title, html_content) tuples."""
    index = []
    for category, entries in faq_data:
        for title, html in entries:
            index.append((category, title, html))
    return index


FAQ_INDEX = _build_index(FAQ_DATA)


# ─────────────────────────────────────────────
#  FAQ Tab
# ─────────────────────────────────────────────

class FaqTab(QWidget):
    def __init__(self):
        super().__init__()
        self._setup_ui()
        self._populate_tree()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)

        # Search bar
        search_row = QHBoxLayout()
        search_icon = QLabel('🔍')
        search_icon.setFixedWidth(24)
        search_row.addWidget(search_icon)

        self._search = QLineEdit()
        self._search.setObjectName('search_bar')
        self._search.setPlaceholderText(tr('faq_search_placeholder'))
        self._search.textChanged.connect(self._on_search)
        search_row.addWidget(self._search)

        layout.addLayout(search_row)

        # Splitter: tree | content
        splitter = QSplitter(Qt.Horizontal)
        layout.addWidget(splitter)

        # Tree
        tree_container = QWidget()
        tree_layout = QVBoxLayout(tree_container)
        tree_layout.setContentsMargins(0, 0, 0, 0)

        tree_lbl = QLabel(tr('faq_categories'))
        tree_lbl.setObjectName('lbl_section')
        tree_layout.addWidget(tree_lbl)

        self._tree = QTreeWidget()
        self._tree.setHeaderHidden(True)
        self._tree.setMinimumWidth(220)
        self._tree.itemClicked.connect(self._on_item_clicked)
        tree_layout.addWidget(self._tree)

        splitter.addWidget(tree_container)

        # Content
        content_container = QWidget()
        content_layout = QVBoxLayout(content_container)
        content_layout.setContentsMargins(0, 0, 0, 0)

        self._content = QTextEdit()
        self._content.setReadOnly(True)
        self._content.setHtml(f'<p style="color:#a6adc8; padding:20px;">{tr("faq_select_category")}</p>')
        content_layout.addWidget(self._content)

        splitter.addWidget(content_container)
        splitter.setSizes([250, 750])

    def _populate_tree(self, filter_text=''):
        self._tree.clear()
        filter_lower = filter_text.lower()

        for category, entries in FAQ_DATA:
            cat_item = QTreeWidgetItem([category])
            cat_item.setData(0, Qt.UserRole, None)
            cat_visible = False

            for title, html in entries:
                if filter_lower and filter_lower not in title.lower() and filter_lower not in html.lower():
                    continue
                entry_item = QTreeWidgetItem([title])
                entry_item.setData(0, Qt.UserRole, (title, html))
                cat_item.addChild(entry_item)
                cat_visible = True

            if not filter_lower or cat_visible:
                self._tree.addTopLevelItem(cat_item)
                if filter_lower:
                    cat_item.setExpanded(True)

        self._tree.expandAll() if filter_lower else self._tree.collapseAll()

    def _on_search(self, text: str):
        self._populate_tree(text)

    def _on_item_clicked(self, item: QTreeWidgetItem, col: int):
        data = item.data(0, Qt.UserRole)
        if data:
            title, html = data
            styled_html = f"""
            <html>
            <head>
            <style>
              body {{ background-color: #1e2030; color: #cdd6f4; 
                     font-family: 'Segoe UI', Arial; font-size: 13px;
                     margin: 10px 20px; }}
              h2 {{ color: #cba6f7; border-bottom: 1px solid #45475a; padding-bottom: 6px; }}
              h3 {{ color: #89b4fa; }}
              table {{ border-collapse: collapse; width: 100%; margin: 10px 0; }}
              th {{ background-color: #181825; color: #89b4fa; padding: 6px 10px; }}
              td {{ background-color: #313244; color: #cdd6f4; padding: 5px 10px; }}
              tr:nth-child(even) td {{ background-color: #2a2b3d; }}
              code, pre {{ background-color: #181825; color: #a6e3a1; 
                           padding: 2px 6px; border-radius: 3px;
                           font-family: Consolas, monospace; font-size: 12px; }}
              pre {{ padding: 10px; margin: 10px 0; border-left: 3px solid #cba6f7; }}
              ul li {{ margin: 4px 0; }}
              b {{ color: #f5c2e7; }}
            </style>
            </head>
            <body>{html}</body>
            </html>
            """
            self._content.setHtml(styled_html)

    def retranslate(self):
        self._search.setPlaceholderText(tr('faq_search_placeholder'))


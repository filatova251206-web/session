# -*- coding: utf-8 -*-
import json, io, os

PATH = os.path.join(os.path.dirname(__file__), "data", "theory", "geometry.json")

content = {}

content[1] = r"""<b>Глава 1. Векторная алгебра. § 1. Направленные отрезки.</b>
<i>Лектор: Ставицкая Е. П. Литература: Атанасян, Базылев «Аналитическая геометрия»; Атанасян, Покровский «Геометрия» (2014); Попов Ю. И. «Аналитическая геометрия».</i>

<b>Лучи и сонаправленность.</b>
— Луч $AB$ — луч с началом в точке $A$, проходящий через точку $B$.
— Лучи коллинеарны ($AB \parallel CD$), если прямые $AB$ и $CD$ параллельны или совпадают.
— Лучи сонаправлены ($AB \uparrow\uparrow CD$), если они коллинеарны и лежат в одной полуплоскости с границей $AC$; либо один луч содержится в другом (на одной прямой).
— Лучи противоположно направлены ($AB \uparrow\downarrow CD$), если они параллельны и лежат в разных полуплоскостях с границей $AC$.
— Направление на прямой, плоскости или в пространстве — множество сонаправленных лучей.

<b>Направленный отрезок.</b> Направленный отрезок $\overrightarrow{AB}$ — отрезок с указанным порядком концов ($A$ — начало, $B$ — конец); $\overrightarrow{AB}$ и $\overrightarrow{BA}$ — разные направленные отрезки. Нулевой: $\overrightarrow{AA} = \vec{0}$. Длина $|\overrightarrow{AB}|$ — длина отрезка $AB$, при этом $|\vec{0}| = 0$.
Отношения: $\overrightarrow{AB} \parallel \overrightarrow{CD}$, $\overrightarrow{AB} \uparrow\uparrow \overrightarrow{CD}$, $\overrightarrow{AB} \uparrow\downarrow \overrightarrow{CD}$ — определяются соответственно через лучи $AB \parallel CD$, $AB \uparrow\uparrow CD$, $AB \uparrow\downarrow CD$.

<b>Эквивалентность направленных отрезков.</b> $\overrightarrow{AB} \sim \overrightarrow{CD}$, если выполнены два условия: $|\overrightarrow{AB}| = |\overrightarrow{CD}|$ (равны длины) и $\overrightarrow{AB} \uparrow\uparrow \overrightarrow{CD}$ (сонаправлены). Для прямоугольника $ABCD$: $\overrightarrow{AB} \sim \overrightarrow{DC}$, $\overrightarrow{BC} \sim \overrightarrow{AD}$, но $\overrightarrow{BD} \not\sim \overrightarrow{CA}$ (длины равны, направления не сонаправлены). Отношение эквивалентности транзитивно: если $\overrightarrow{AB} \sim \overrightarrow{CD}$ и $\overrightarrow{CD} \sim \overrightarrow{PQ}$, то $\overrightarrow{AB} \sim \overrightarrow{PQ}$.

<b>Лемма 1 (признак эквивалентности направленных отрезков).</b> $\overrightarrow{AB} \sim \overrightarrow{CD}$ тогда и только тогда, когда середины отрезков $AD$ и $BC$ совпадают.

<i>I. Необходимость.</i> Пусть $\overrightarrow{AB} \sim \overrightarrow{CD}$; докажем, что середины $AD$ и $BC$ совпадают.
— Если $\overrightarrow{AB} = \vec{0}$ и $\overrightarrow{CD} = \vec{0}$, то $A = B$ и $C = D$; тогда отрезки $AD$ и $BC$ совпадают, значит совпадают и их середины.
— Пусть $A, B, C, D$ не лежат на одной прямой. Так как $\overrightarrow{AB} \sim \overrightarrow{CD}$, то $AB = CD$ и $\overrightarrow{AB} \uparrow\uparrow \overrightarrow{CD}$ (значит $AB \parallel CD$). По признаку параллелограмма четырёхугольник $ABDC$ — параллелограмм. Его диагонали $AD$ и $BC$ точкой пересечения делятся пополам — середины совпадают.
— Пусть $A, B, C, D$ лежат на одной прямой. Из $AB = CD$ и сонаправленности следует $AB + BS = SC + CD$, откуда $AS = SD$, т. е. $S$ — середина $AD$ (и аналогично середина $BC$).

<i>II. Достаточность.</i> Пусть середины $AD$ и $BC$ совпадают в точке $S$. Докажем, что $\overrightarrow{AB} \sim \overrightarrow{DC}$.
— Если $A, B, C, D$ не лежат на одной прямой, то в четырёхугольнике $ABCD$ диагонали $AC$ и $BD$ делятся точкой $S$ пополам, значит $ABCD$ — параллелограмм. Тогда $AB = CD$, $AB \parallel DC$ и $\overrightarrow{AB} \uparrow\uparrow \overrightarrow{DC}$, т. е. $\overrightarrow{AB} \sim \overrightarrow{DC}$.
— Если точки лежат на одной прямой, равенство длин и сонаправленность следуют из совпадения середин и взаимного расположения точек. $\blacksquare$
"""

content[2] = r"""<b>Глава 1. § 2. Векторы.</b>

<b>Определение вектора.</b> Множество всех сонаправленных и равных по длине направленных отрезков называют свободным вектором (вектором). Векторы обозначают малыми буквами со стрелкой: $\vec{a}, \vec{b}, \vec{c}, \dots$ Множество $W$ всех направленных отрезков отношением эквивалентности $\sim$ разбивается на непересекающиеся классы эквивалентности — каждый класс и есть вектор.

<b>Представитель вектора.</b> Если $\overrightarrow{AB}$ принадлежит классу $\vec{a}$, то $\overrightarrow{AB}$ называют представителем вектора $\vec{a}$ и пишут $\overrightarrow{AB} = \vec{a}$. Так как любой представитель полностью задаёт вектор, вектор переобозначают через него: $\vec{a} = \vec{b}$ означает $\overrightarrow{AB} \sim \overrightarrow{CD}$.

<b>Лемма 2 (о равенстве векторов).</b> Если $\overrightarrow{AB} = \overrightarrow{CD}$, то $\overrightarrow{AC} = \overrightarrow{BD}$.
<i>Доказательство.</i> Из $\overrightarrow{AB} = \overrightarrow{CD}$ следует $\overrightarrow{AB} \sim \overrightarrow{CD}$. По Лемме 1 середины отрезков $AD$ и $BC$ совпадают. Тогда в четырёхугольнике $ABDC$ (для точек не на одной прямой) диагонали делятся пополам — это параллелограмм; значит $AC = BD$ и $\overrightarrow{AC} \uparrow\uparrow \overrightarrow{BD}$, т. е. $\overrightarrow{AC} \sim \overrightarrow{BD}$ и $\overrightarrow{AC} = \overrightarrow{BD}$. Случай одной прямой — аналогично. $\blacksquare$

<b>Откладывание вектора от точки.</b> Отложить вектор $\vec{a}$ от точки $O$ — значит найти такую точку $M$, что $\overrightarrow{OM} = \vec{a}$.
<b>Теорема (существование и единственность).</b> Для любого вектора $\vec{a}$ и любой точки $O$ существует и притом единственная точка $M$ такая, что $\overrightarrow{OM} = \vec{a}$.
<i>Существование.</i> Возьмём произвольного представителя $\overrightarrow{AB} \in \vec{a}$. Найдём середину $C$ отрезка $BO$ и построим точку $M$, симметричную $A$ относительно $C$ ($AC = CM$). Тогда середины $AM$ и $BO$ совпадают в точке $C$, значит по Лемме 1 $\overrightarrow{OM} \sim \overrightarrow{AB}$, т. е. $\overrightarrow{OM} = \vec{a}$.
<i>Единственность.</i> Если бы существовала вторая точка $M_1$ с $\overrightarrow{OM_1} = \vec{a}$, то $\overrightarrow{OM} = \overrightarrow{OM_1}$, откуда $M = M_1$. $\blacksquare$

<b>Параллельность вектора и прямой.</b> Ненулевой вектор $\overrightarrow{AB}$ параллелен прямой $l$, если все его представители либо параллельны $l$, либо лежат на ней.

<b>Коллинеарные векторы.</b> Два вектора коллинеарны ($\vec{a} \parallel \vec{b}$), если существует прямая, которой оба параллельны: $\exists\, l:\ \vec{a} \parallel l,\ \vec{b} \parallel l$. При этом отношения $\overrightarrow{AB} \parallel \overrightarrow{CD}$, $\overrightarrow{AB} \uparrow\uparrow \overrightarrow{CD}$, $\overrightarrow{AB} \uparrow\downarrow \overrightarrow{CD}$ понимаются в смысле соответствующих отношений лучей. Нулевой вектор коллинеарен любому вектору: $\vec{0} \parallel \vec{a}$.

<b>Противоположный вектор.</b> Если $\overrightarrow{AB} = \vec{a}$, то вектор $\overrightarrow{BA} = -\vec{a}$ называется противоположным вектору $\vec{a}$.
"""

with io.open(PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

count = 0
for obj in data:
    n = obj.get("ticketNumber")
    if obj.get("subjectId") == "geometry" and n in content:
        obj["content"] = content[n]
        count += 1

with io.open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Updated tickets:", count)

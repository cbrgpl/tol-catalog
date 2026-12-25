# Пулемётный тотем

[Анимации](gifs/motion.gif) · [Все GIF](gifs/) · [Комплект](review/collection/readme.md) · [Модели](review/collection/models/) · [Спрайты](review/collection/sprites/)

[Каталог башен](../towers.md) · [Референс тотема](references/master.png) · [Образец стиля](../../references/tower2.png) · [Задание](../../../art-generator/jobs/towers/tower-gatling-totem.json)

Основная, ID 1, ключ `gatling-totem`, уровень 0. Отдельная постройка на одной клетке без стыков. Опора по центру основания.

## Состав объекта

[object.json](object.json) описывает тотем по частям. [style.json](../../style.json) задаёт общую палитру, свет и ракурс. [Игровой эталон](review/collection/master.png) имеет размер 256 × 256 px.

Вложенные `parts` задают состав узла. Деталь наследует материал родителя, если свой не указан. Ключ детали уникален во всём объекте. Поле `mountedOn` указывает, к чему прикреплён узел. Все координаты заданы в кадре целиком.

В `states` поле `from` задаёт исходное состояние, а `changes` описывает изменения по ключам деталей. Если указан `keep`, остаются только перечисленные детали вместе с их вложенными частями.

## Начальный облик

Далее [Шквал хрома](../chrome-barrage/description.md) · [Импульсный бастион](../pulse-bastion/description.md).

Низкая дубовая чурка на двух полозьях. Одна железная скоба держит короткий одиночный ствол. Две зарубки под стволом напоминают глаза. Основание деревянное.

Низкая опора, один рабочий узел и один цветовой акцент. Исключить ступенчатый цоколь, позолоту, орнамент и декоративную броню.

## Промпт

Приложи [образец стиля](../../references/tower2.png) для стиля и освещения. Скопируй блок целиком. Он рассчитан на один референс стартовой башни в покое (1024 × 1024 px). Готовый игровой кадр — 256 × 256 px с опорой (128, 188).

```text
Draw a single starter machine-gun tower at rest for a woodland tower defense game. Render one full-resolution sprite directly on a 1024 × 1024 px canvas. Output a single PNG at this native resolution with a transparent background. Use the attached tower for its stepped pixel clusters, warm oak and forged metal under cool fill light. Follow the simple construction below. The tower should look like the first weapon a village carpenter and a smith could build together.

Measure pixel coordinates from the top-left corner, with X increasing rightward and Y downward. Center the base at (512, 752). The two runners together must span 400 px across and 306 px from back to front in the final image. These are the projected dimensions. Apply no further foreshortening to them.

Build the tower upward from this fixed base. Keep the full silhouette, including the muzzle and both runners, at least 48 px from every edge of the frame. Keep all layout guides, coordinates and measurements invisible.

Build the base from two parallel oak runners resting directly on the ground. Leave a visible gap between their squared front ends. A single short, roughly hewn oak stump straddles them. Its diameter is about half the width of the base, and its height is roughly equal to its diameter. Cut two shallow, inward-slanting notches into the front just below the top. The shadows in these cuts give the stump the suggestion of a watchful face. Leave the rest of the wood plain.

Seat a compact rectangular iron breech in a shallow saddle cut across the top of the stump. One bent iron strap crosses the breech and bolts into the wood on each side. A single short, straight steel barrel projects about half a stump diameter beyond the wood, pointing toward the lower right of the image. Show one dark open bore with a thin worn rim. A tiny recessed amber indicator on the breech is the only luminous detail.

Use warm brown oak (#754932) with broad grain cuts and pale axe marks (#AE8052). Give the forged iron a cool charcoal body (#29303A), blue-grey planes (#4F5D64) and a narrow edge highlight (#92A3A3). Keep the amber light (#EAA34E) inside its recess. Light the upper left edges warmly, fill the shadows with cool dusk light and deepen the contact shadows under the strap and breech.

Use an orthographic camera looking north from the south, 50 degrees above the ground. Keep the runners aligned vertically on screen. Show the top and front together. Paint crisp, chunky shapes with dark seams and restrained texture. At thumbnail size the two runners, the paired cuts and the single barrel must remain distinct.

Exclude multiple barrels, ammunition drums, ornate carved faces, glowing eyes, gold trim, armor panels, decorative runes, stone plinths, stacked platforms, roofs, muzzle flash, smoke, cast shadows on the ground, scenery, characters, labels, interface and borders.
```

## Движение механизма

В `destroy` за первые 700 мс коробка падает и труба ложится поперёк полозьев. На 700–980 мс труба отскакивает и оседает. Удерживать последнюю позу как `ruin` до разбора или восстановления. [Шкала движения](review/collection/readme.md#фазы).

## Состояния

| Кадр | Условие | Рисунок |
| --- | --- | --- |
| `master` | Свыше 75% здоровья | Целая башня в покое. |
| `attack` | Выстрел | На срезе ствола короткий янтарный огонёк. |
| `damage-75` | Свыше 50% до 75% включительно | Щепа у левой зарубки. |
| `damage-50` | Свыше 25% до 50% включительно | Скоба надорвана у болта. |
| `damage-25` | Свыше 0% до 25% включительно | Бок чурки выломан, ствол держится на одном болте. |
| `ruin` | 0% | Пень с зарубкой и упавший ствол. |

Повреждения накапливаются. До разрушения механизм работает. При срабатывании сохранить опору и точку `socket_muzzle`. В руинах свет гаснет, обломки остаются в нижней трети силуэта.

[Состояния](review/collection/states/256/) · [Пороги здоровья](../towers.md) · [Ветки улучшений](../roles.md)

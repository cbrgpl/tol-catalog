# Цепная дуга

[Боевые эффекты](../../effects/readme.md) · [Референсы](references/readme.md) · [Рецепт](sprites.json)

От выпуска до точки контакта. Каждый отрезок цепи или ветвь рисовать отдельно по событиям боя.

## Рисунок и движение

Бирюзовая молния из трёх колен с коротким боковым ответвлением. Вершины меняют высоту, концы неподвижны. Отрезок стыкуется сам с собой по горизонтали. Сохранять высоту оси.

**Попадание.** Малая развилка в месте контакта с проводником.

Палитра «Ток» от тени к блику — `#145063` · `#218F98` · `#54DFDB` · `#CBFFF1`. Контур и материалы по [общему стилю](../../style.json).

| Фаза | Кадры, мс | Всего, мс | Режим |
| --- | --- | --- | --- |
| `projectile` | 4 × 60 | 240 | цикл |
| `impact` | 40 + 50 + 70 + 100 | 260 | один раз |

| Облик | Действие | Кадр | Время, мс | Привязка |
| --- | --- | --- | --- | --- |
| [Катушка архимага](../../buildings/archmage-coil/description.md) | [`attack`](../../buildings/archmage-coil/review/collection/sprites/clips.json) | 4 | 200 | `socket_muzzle` |
| [Цепь эфира](../../buildings/ether-chain/description.md) | [`attack`](../../buildings/ether-chain/review/collection/sprites/clips.json) | 5 | 250 | `socket_muzzle` |
| [Штормовой узел](../../buildings/storm-node/description.md) | [`attack`](../../buildings/storm-node/review/collection/sprites/clips.json) | 6 | 300 | `socket_muzzle` |
| [Вечная гроза](../../buildings/eternal-storm/description.md) | [`attack`](../../buildings/eternal-storm/review/collection/sprites/clips.json) | 8 | 400 | `socket_muzzle` |
| [Резонансная дуга](../../buildings/resonant-arc/description.md) | [`attack`](../../buildings/resonant-arc/review/collection/sprites/clips.json) | 9 | 450 | `socket_muzzle` |

[Общие правила привязки, отмены и проверки](../../effects/readme.md#воспроизведение). Все индексы с нуля.

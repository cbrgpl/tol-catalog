# Латунная пуля

[Боевые эффекты](../../effects/readme.md) · [Референсы](references/readme.md) · [Рецепт](sprites.json)

Из рабочей точки в сторону цели. По одному экземпляру на фактический выстрел.

## Рисунок и движение

Короткий цилиндр с выпуклым носом, тёмная проточка перед медным пояском. Три зубца огня у среза. В полёте сохранять форму. Поворот и перенос задаёт игра.

**Попадание.** На цели разлетаются две косые искры и окалина.

Палитра «Сила» от тени к блику — `#843D2C` · `#D87638` · `#FFB85B` · `#FFE6AF`. Контур и материалы по [общему стилю](../../style.json).

| Фаза | Кадры, мс | Всего, мс | Режим |
| --- | --- | --- | --- |
| `projectile` | 1 × 100 | 100 | цикл |
| `impact` | 40 + 50 + 70 + 100 | 260 | один раз |

| Облик | Действие | Кадр | Время, мс | Привязка |
| --- | --- | --- | --- | --- |
| [Пулемётный тотем](../../buildings/gatling-totem/description.md) | [`attack`](../../buildings/gatling-totem/review/collection/sprites/clips.json) | 2 | 100 | `socket_muzzle` |
| [Шквал хрома](../../buildings/chrome-barrage/description.md) | [`attack`](../../buildings/chrome-barrage/review/collection/sprites/clips.json) | 3 | 150 | `socket_muzzle` |
| [Орудие улья](../../buildings/hive-cannon/description.md) | [`attack`](../../buildings/hive-cannon/review/collection/sprites/clips.json) | 2 | 100 | `socket_muzzle` |
| [Турель](../../buildings/outpost-turret/description.md) | [`attack`](../../buildings/outpost-turret/review/collection/sprites/clips.json) | 3 | 150 | `socket_muzzle` |

[Общие правила привязки, отмены и проверки](../../effects/readme.md#воспроизведение). Все индексы с нуля.

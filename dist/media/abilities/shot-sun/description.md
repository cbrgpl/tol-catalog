# Солнечная связка

[Боевые эффекты](../../effects/readme.md) · [Референсы](references/readme.md) · [Рецепт](sprites.json)

От выпуска до точки контакта. Каждый отрезок цепи или ветвь рисовать отдельно по событиям боя.

## Рисунок и движение

Золотая нить с широкой центральной ромбической линзой и двумя малыми. Блик движется вдоль граней. Отрезок стыкуется сам с собой по горизонтали. Сохранять высоту оси.

**Попадание.** Линза на цели раскрывает четыре коротких луча.

Палитра «Защита» от тени к блику — `#74502C` · `#BF873F` · `#F2C76A` · `#FFF0BA`. Контур и материалы по [общему стилю](../../style.json).

| Фаза | Кадры, мс | Всего, мс | Режим |
| --- | --- | --- | --- |
| `projectile` | 6 × 60 | 360 | цикл |
| `impact` | 40 + 50 + 70 + 100 | 260 | один раз |

| Облик | Действие | Кадр | Время, мс | Привязка |
| --- | --- | --- | --- | --- |
| [Солнечный шпиль](../../buildings/solar-spire/description.md) | [`attack`](../../buildings/solar-spire/review/collection/sprites/clips.json) | 4 | 200 | `socket_muzzle` |
| [Солнечная призма](../../buildings/solar-prism/description.md) | [`attack`](../../buildings/solar-prism/review/collection/sprites/clips.json) | 5 | 250 | `socket_muzzle` |
| [Коронный луч](../../buildings/corona-beam/description.md) | [`attack`](../../buildings/corona-beam/review/collection/sprites/clips.json) | 6 | 300 | `socket_muzzle` |
| [Трон света](../../buildings/throne-of-light/description.md) | [`attack`](../../buildings/throne-of-light/review/collection/sprites/clips.json) | 7 | 350 | `socket_muzzle` |
| [Апофеоз](../../buildings/apotheosis/description.md) | [`attack`](../../buildings/apotheosis/review/collection/sprites/clips.json) | 9 | 450 | `socket_muzzle` |

[Общие правила привязки, отмены и проверки](../../effects/readme.md#воспроизведение). Все индексы с нуля.

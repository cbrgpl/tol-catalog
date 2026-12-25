# Калёное ядро

[Боевые эффекты](../../effects/readme.md) · [Референсы](references/readme.md) · [Рецепт](sprites.json)

Из рабочей точки в сторону цели. По одному экземпляру на фактический выстрел.

## Рисунок и движение

Железный шар в широкой клёпаной полосе. Свет пробегает по трещине, фитиль оставляет искру. Центр и ведущий край остаются на месте в кадре.

**Попадание.** Низкая огненная корона разрывается на сектора с угольной крошкой.

Палитра «Жар» от тени к блику — `#812638` · `#D44832` · `#FF853E` · `#FFED97`. Контур и материалы по [общему стилю](../../style.json).

| Фаза | Кадры, мс | Всего, мс | Режим |
| --- | --- | --- | --- |
| `projectile` | 4 × 60 | 240 | цикл |
| `impact` | 40 + 50 + 70 + 100 | 260 | один раз |

| Облик | Действие | Кадр | Время, мс | Привязка |
| --- | --- | --- | --- | --- |
| [Плазменная мортира](../../buildings/plasma-mortar/description.md) | [`attack`](../../buildings/plasma-mortar/review/collection/sprites/clips.json) | 9 | 450 | `socket_muzzle` |
| [Плазменный бомбомёт](../../buildings/plasma-launcher/description.md) | [`attack`](../../buildings/plasma-launcher/review/collection/sprites/clips.json) | 9 | 450 | `socket_muzzle` |
| [Термобарический обелиск](../../buildings/thermobaric-obelisk/description.md) | [`attack`](../../buildings/thermobaric-obelisk/review/collection/sprites/clips.json) | 10 | 500 | `socket_muzzle` |
| [Пушка катаклизма](../../buildings/cataclysm-cannon/description.md) | [`attack`](../../buildings/cataclysm-cannon/review/collection/sprites/clips.json) | 11 | 550 | `socket_muzzle` |

[Общие правила привязки, отмены и проверки](../../effects/readme.md#воспроизведение). Все индексы с нуля.

# Летящая руна

[Боевые эффекты](../../effects/readme.md) · [Референсы](references/readme.md) · [Рецепт](sprites.json)

Из рабочей точки в сторону цели. По одному экземпляру на фактический выстрел.

## Рисунок и движение

Полый косой ромб, засечка у заднего угла. Подсветка переходит с грани на грань. Центр и ведущий край остаются на месте в кадре.

**Попадание.** Ромб ломается по вершинам и размыкается.

Палитра «Морок» от тени к блику — `#513568` · `#9261AC` · `#D197ED` · `#FBE1FF`. Контур и материалы по [общему стилю](../../style.json).

| Фаза | Кадры, мс | Всего, мс | Режим |
| --- | --- | --- | --- |
| `projectile` | 4 × 60 | 240 | цикл |
| `impact` | 40 + 50 + 70 + 100 | 260 | один раз |

| Облик | Действие | Кадр | Время, мс | Привязка |
| --- | --- | --- | --- | --- |
| [Рунный обелиск](../../buildings/rune-obelisk/description.md) | [`attack`](../../buildings/rune-obelisk/review/collection/sprites/clips.json) | 5 | 250 | `socket_muzzle` |
| [Обелиск печатей](../../buildings/seal-obelisk/description.md) | [`attack`](../../buildings/seal-obelisk/review/collection/sprites/clips.json) | 6 | 300 | `socket_muzzle` |
| [Рунный монолит](../../buildings/rune-monolith/description.md) | [`attack`](../../buildings/rune-monolith/review/collection/sprites/clips.json) | 7 | 350 | `socket_muzzle` |

[Общие правила привязки, отмены и проверки](../../effects/readme.md#воспроизведение). Все индексы с нуля.

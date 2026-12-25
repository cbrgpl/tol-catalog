# Импульс ускорителя

[Боевые эффекты](../../effects/readme.md) · [Референсы](references/readme.md) · [Рецепт](sprites.json)

Однократно под источником при активации. Дальше область показывает отдельная аура, пока действует статус.

## Рисунок и движение

Пары коротких золотых шевронов на двух сторонах эллипса. Развести шевроны по касательной, следом погасить медные дуги.

Палитра «Защита» от тени к блику — `#74502C` · `#BF873F` · `#F2C76A` · `#FFF0BA`. Контур и материалы по [общему стилю](../../style.json).

| Фаза | Кадры, мс | Всего, мс | Режим |
| --- | --- | --- | --- |
| `impact` | 60 + 80 + 90 + 100 + 130 | 460 | один раз |

| Облик | Действие | Кадр | Время, мс | Привязка |
| --- | --- | --- | --- | --- |
| [Ускоритель импульсов](../../buildings/pulse-booster/description.md) | [`activate`](../../buildings/pulse-booster/review/collection/sprites/clips.json) | 5 | 250 | `socket_core` |
| [Ретранслятор импульсов](../../buildings/pulse-relay/description.md) | [`activate`](../../buildings/pulse-relay/review/collection/sprites/clips.json) | 6 | 300 | `socket_core` |
| [Концентратор импульсов](../../buildings/pulse-focus/description.md) | [`activate`](../../buildings/pulse-focus/review/collection/sprites/clips.json) | 7 | 350 | `socket_core` |

[Общие правила привязки, отмены и проверки](../../effects/readme.md#воспроизведение). Все индексы с нуля.

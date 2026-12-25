# Возрождение из искры

[Все способности](../readme.md) · [Правила](../../readme.md) · [SVG](icon.svg)

![Возрождение из искры](icon.svg)

| Параметр | Значение |
| --- | --- |
| ID | `ember-return` |
| Носитель | [Жар-птица](../../../units/firebird/description.md) |
| Действие | Из тлеющей искры вновь поднимается Жар-птица. |
| [Связь с носителем](../../../../docs/graphics/states.md) | После `death` вспышка у `socket_spark`. Вернуть позу `idle` только при подтверждённом возрождении. |
| Жар | `#812638` · `#D44832` · `#FF853E` · `#FFED97` |

## Рисунок

Над угольком раскрыты два ступенчатых крыла. Посередине изгиб шеи и клюв, обращённый вправо. Искра отделена от груди.

**Проверка при 16 px.** В центре сохранять голову птицы. Нижняя искра не сливается с хвостом.

## Prompt

Draw a transparent 16 × 16 pixel-art skill icon showing a rising phoenix with stepped spread wings and a single separate ember below. Use the four listed signal tones, a stepped charcoal keyline and crisp square pixels. Keep a clear silhouette at native size.

**Negative prompt** — labels, numbers, tile background, frame, gradients, blur, drop shadow, photographic texture.

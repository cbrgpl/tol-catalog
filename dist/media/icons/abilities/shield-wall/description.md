# Стена щитов

[Все способности](../readme.md) · [Правила](../../readme.md) · [SVG](icon.svg)

![Стена щитов](icon.svg)

| Параметр | Значение |
| --- | --- |
| ID | `shield-wall` |
| Носитель | [Дружинник](../../../units/druzhinnik/description.md) |
| Действие | Дружинник выставляет щит и прикрывает соседей. |
| [Связь с носителем](../../../../docs/graphics/states.md) | `cast`, щит останавливается впереди, центр в `socket_shield`. |
| Защита | `#74502C` · `#BF873F` · `#F2C76A` · `#FFF0BA` |
| Материалы | `#5A302C` · `#AE613B` · `#EEAF65` |

## Рисунок

Высокий щит с ромбовидным умбоном. По сторонам видны края ещё двух щитов. Центральный щит опущен ниже боковых.

**Проверка при 16 px.** Между тремя верхними кромками видны тёмные просветы.

## Prompt

Draw a transparent 16 × 16 pixel-art skill icon showing three overlapping wooden shields with a bright diamond boss on the leading shield. Use the four listed signal tones, a stepped charcoal keyline and crisp square pixels. Keep a clear silhouette at native size.

**Negative prompt** — labels, numbers, tile background, frame, gradients, blur, drop shadow, photographic texture.

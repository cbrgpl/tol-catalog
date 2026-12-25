# Око охотника

[Все способности](../readme.md) · [Правила](../../readme.md) · [SVG](icon.svg)

![Око охотника](icon.svg)

| Параметр | Значение |
| --- | --- |
| ID | `hunters-eye` |
| Носитель | [Рысь в мороке](../../../units/veil-lynx/description.md) |
| Действие | Рысь отмечает добычу, следя за ней через линзу. |
| [Связь с носителем](../../../../docs/graphics/states.md) | Метка цели. Сигнал от `socket_lens`, знак над целью. |
| Морок | `#513568` · `#9261AC` · `#D197ED` · `#FBE1FF` |
| Материалы | `#5A302C` · `#AE613B` · `#EEAF65` |

## Рисунок

Горизонтальная линза с вертикальным кошачьим зрачком. Отдельные риски сверху и снизу указывают на центр.

**Проверка при 16 px.** Светлая склера не заполняет чёрную щель. Внешние концы глаза остаются острыми.

## Prompt

Draw a transparent 16 × 16 pixel-art skill icon showing a single almond-shaped sight with a slit pupil and two copper aiming ticks. Use the four listed signal tones, a stepped charcoal keyline and crisp square pixels. Keep a clear silhouette at native size.

**Negative prompt** — labels, numbers, tile background, frame, gradients, blur, drop shadow, photographic texture.

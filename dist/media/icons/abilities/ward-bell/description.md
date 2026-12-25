# Обережный звон

[Все способности](../readme.md) · [Правила](../../readme.md) · [SVG](icon.svg)

![Обережный звон](icon.svg)

| Параметр | Значение |
| --- | --- |
| ID | `ward-bell` |
| Носитель | [Обережная звонница](../../../buildings/ward-belfry/description.md) |
| Действие | Звонница создаёт вокруг союзников защитный купол. |
| [Связь с носителем](../../../../docs/graphics/states.md) | `activate`, удар языка и импульс из `socket_core`. |
| Защита | `#74502C` · `#BF873F` · `#F2C76A` · `#FFF0BA` |

## Рисунок

Колокол с дужкой и тяжёлым ободом. Две дуги по сторонам обозначают звон. Из-под обода виден отдельный язык.

**Проверка при 16 px.** Сохранять тёмный просвет в дужке и над языком.

## Prompt

Draw a transparent 16 × 16 pixel-art skill icon showing bronze bell with a loop, thick rim, free clapper and two ringing marks. Use the four listed signal tones, a stepped charcoal keyline and crisp square pixels. Keep a clear silhouette at native size.

**Negative prompt** — labels, numbers, tile background, frame, gradients, blur, drop shadow, photographic texture.

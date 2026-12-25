# Глубокая заморозка

[Все способности](../readme.md) · [Правила](../../readme.md) · [SVG](icon.svg)

![Глубокая заморозка](icon.svg)

| Параметр | Значение |
| --- | --- |
| ID | `deep-freeze` |
| Носитель | [Обелиск стужи](../../../buildings/frost-obelisk/description.md) |
| Действие | Обелиск выпускает кольцо инея и останавливает цель. |
| [Связь с носителем](../../../../docs/graphics/states.md) | `activate`, источник в `socket_core`, край волны идёт по поверхности. |
| Стужа | `#314E85` · `#548EC5` · `#89D5FF` · `#E1F8FF` |

## Рисунок

Шестилучевая снежинка с загнутыми зубцами. В середине светлая грань, у вертикальных лучей по два боковых зубца.

**Проверка при 16 px.** Горизонтальная ось свободна. Снежинка узнаётся даже при закрытом центре.

## Prompt

Draw a transparent 16 × 16 pixel-art skill icon showing a six-armed ice crystal with forked tips and a white diamond at its centre. Use the four listed signal tones, a stepped charcoal keyline and crisp square pixels. Keep a clear silhouette at native size.

**Negative prompt** — labels, numbers, tile background, frame, gradients, blur, drop shadow, photographic texture.

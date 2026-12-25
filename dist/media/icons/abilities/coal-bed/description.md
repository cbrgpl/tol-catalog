# Угольное поле

[Все способности](../readme.md) · [Правила](../../readme.md) · [SVG](icon.svg)

![Угольное поле](icon.svg)

| Параметр | Значение |
| --- | --- |
| ID | `coal-bed` |
| Носитель | [Огненное капище](../../../buildings/fire-shrine/description.md) |
| Действие | Капище оставляет на земле тлеющие угли. |
| [Связь с носителем](../../../../docs/graphics/states.md) | `activate`, выброс от `socket_core`, тление остаётся на земле. |
| Жар | `#812638` · `#D44832` · `#FF853E` · `#FFED97` |

## Рисунок

Внизу три угловатых куска угля с яркими трещинами. Выше отдельные искры и один извивающийся язык жара.

**Проверка при 16 px.** У нижней массы плоское основание. Искры не сливаются с пламенем.

## Prompt

Draw a transparent 16 × 16 pixel-art skill icon showing three cracked glowing coals in a low pile with one short flame and separate sparks. Use the four listed signal tones, a stepped charcoal keyline and crisp square pixels. Keep a clear silhouette at native size.

**Negative prompt** — labels, numbers, tile background, frame, gradients, blur, drop shadow, photographic texture.

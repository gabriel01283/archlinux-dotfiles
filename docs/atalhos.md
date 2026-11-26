# Atalhos e personalizações

Os atalhos do ambiente são definidos principalmente em:

```text
configs/hypr/hyprland.lua
```

## Atalhos conhecidos

| Atalho | Ação |
|---|---|
| `Ctrl + Escape` | Mostrar ou ocultar a Waybar |
| `Super + Shift + S` | Capturar uma região da tela |

Outros atalhos devem ser consultados diretamente no arquivo `hyprland.lua`, que é a referência versionada.

## Navegação entre workspaces

| Atalho | Ação |
|---|---|
| Super + ← | Workspace anterior |
| Super + → | Próximo workspace |
| Super + 1–9 | Selecionar workspace |
| Super + Shift + 1–9 | Mover janela |
| Super + Ctrl + ← | Focar janela à esquerda |
| Super + Ctrl + → | Focar janela à direita |
| Super + ↑ | Focar janela acima |
| Super + ↓ | Focar janela abaixo |
| Super + 0 | Acessar workspace 10 |

A navegação é circular e independente por monitor.

## Indicadores da Waybar

- Branco: workspace ativo.
- Laranja: workspace ocupado.
- Sem marca: workspace vazio.

## Terminal

O Kitty utiliza:

- `kitty.conf` — aparência e comportamento.
- `arch-startup.sh` — inicialização personalizada.
- `arch-dashboard.sh` — dashboard.
- `arch-dashboard.session` — layout de sessão.

## Waybar

Os scripts personalizados ficam em:

```text
configs/waybar/scripts/
```

Eles incluem controles de brilho, monitor, wallpaper e configurações.

## Prompt

O tema do Starship está em:

```text
configs/starship/starship.toml
```

## Listagem de arquivos

Script personalizado:

```text
configs/scripts/ls-home-colorido
```

O comportamento e os aliases associados devem ser consultados em `configs/bash/bashrc`.


## Quantum Ring

| Tecla | Acao |
|---|---|
| Aumentar volume | Aumenta 5% |
| Diminuir volume | Diminui 5% |
| Silenciar | Alterna o audio |

O indicador circular aparece no monitor ativo.

## Visual Studio Code

O alias `code` inicia o Visual Studio Code instalado
via Flatpak.

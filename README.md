<div align="center">

# 󰣇 ARCH LINUX // PURPLE NEON

### My Personal Hyprland Desktop

**Minimalista • Cyberpunk • Roxo Neon • Lilás • Transparência**

![Arch Linux](https://img.shields.io/badge/Arch_Linux-1793D1?style=for-the-badge&logo=archlinux&logoColor=white)
![Hyprland](https://img.shields.io/badge/Hyprland-8B5CF6?style=for-the-badge)
![Waybar](https://img.shields.io/badge/Waybar-A78BFA?style=for-the-badge)
![Kitty](https://img.shields.io/badge/Kitty-8B5CF6?style=for-the-badge)
![Starship](https://img.shields.io/badge/Starship-A78BFA?style=for-the-badge)

*Um ambiente Arch Linux personalizado, construído para produtividade, desenvolvimento e estética.*

</div>

---

## ✦ Sobre o projeto

Este repositório reúne as configurações do meu ambiente **Arch Linux + Hyprland**, com uma identidade visual inspirada em interfaces futuristas.

A proposta é combinar:

- Interface minimalista com detalhes neon.
- Paleta roxa e lilás, com detalhes neon.
- Janelas com transparência e efeitos de blur.
- Terminal personalizado com dashboard.
- Barra de tarefas com módulos e scripts próprios.
- Tela de bloqueio e login temáticas.
- Configurações versionadas para facilitar recuperação e migração.

## 🎨 Identidade visual

| Elemento | Estilo |
|---|---|
| Cor principal | Roxo neon |
| Cor secundária | Lilás e violeta |
| Ambiente | Dark / Cyberpunk |
| Janelas | Transparência e blur |
| Terminal | Dashboard Arch personalizado |
| Tela de login | Astronaut Lofi |
| Tela de bloqueio | Astronaut Neon |

## 🖥️ Componentes

| Componente | Tecnologia |
|---|---|
| Sistema operacional | Arch Linux |
| Compositor Wayland | Hyprland |
| Barra de status | Waybar |
| Terminal | Kitty |
| Prompt | Starship |
| Shell | Bash |
| Launcher | Rofi |
| Tela de bloqueio | Hyprlock |
| Gerenciador de login | SDDM |
| Wallpapers | Hyprpaper |
| Listagem de arquivos | eza + script personalizado |

## 📸 Wallpapers

<div align="center">

### Astronauta Neon

![Astronauta Neon](wallpapers/Astronauta%20Rumo%20ao%20V%C3%B3rtice%20Neon.png)

### Wallpaper principal

![Wallpaper principal](wallpapers/small.png)

</div>

## 📁 Estrutura

```text
archlinux-dotfiles/
├── README.md
├── .gitignore
├── install.sh
├── docs/
│   ├── instalacao.md
│   ├── atalhos.md
│   └── recuperacao.md
├── packages/
│   ├── pacman.txt
│   └── aur.txt
├── configs/
│   ├── bash/
│   ├── hypr/
│   │   └── astronaut-preview/
│   ├── kitty/
│   ├── quantum-ring/
│   ├── rofi/
│   ├── scripts/
│   ├── sddm/
│   │   └── astronaut-lofi/
│   ├── starship/
│   └── waybar/
│       └── scripts/
└── wallpapers/
```

## ✨ Destaques

### Hyprland
Configuração personalizada em Lua, gerenciamento de janelas, atalhos e efeitos visuais.

### Kitty
Terminal com tema escuro, transparência e scripts para dashboard de informações do sistema.

### Waybar
Barra personalizada com controles, informações do sistema, scripts de brilho, wallpaper e configurações. A visibilidade é persistente entre reinicializações.

### Starship
Prompt com identidade visual Arch Linux, informações de diretório e Git.

### SDDM + Hyprlock
Telas de login e bloqueio personalizadas com temática de astronauta.

### Scripts
Ferramentas auxiliares para interação com o desktop e listagem colorida de diretórios.

## 👁️ Visibilidade persistente da Waybar

A Waybar mantém o último estado de visibilidade após reiniciar o computador.

- `Ctrl + Esc` alterna entre visível e escondida.
- O estado é armazenado em `~/.local/state/waybar/visibility`.
- `visibilidade.sh` alterna a barra e registra a preferência.
- `iniciar.sh` consulta o estado salvo antes de iniciar a Waybar.
- Quando o estado é `hidden`, a opção nativa `start_hidden` inicia a barra escondida, sem piscar na tela.
- Quando o estado é `visible`, a Waybar inicia normalmente.

A inicialização é integrada ao Hyprland por meio do arquivo `configs/hypr/hyprland.lua`.

### Scripts

| Arquivo | Função |
|---|---|
| `configs/waybar/scripts/iniciar.sh` | Inicia a Waybar respeitando o último estado |
| `configs/waybar/scripts/visibilidade.sh` | Alterna a visibilidade e salva a preferência |

## 🖥️ Gerenciamento de workspaces

- Workspaces independentes para cada monitor.
- Notebook: workspaces 1–9.
- Monitor externo: workspaces 11–19.
- Navegação circular pelas setas, incluindo workspaces vazios.
- Seleção direta com Super + número.

### Indicadores da Waybar

| Estado | Indicador |
|---|---|
| Ativo | Linha branca |
| Ocupado | Linha laranja (#FF8C00) |
| Vazio | Sem indicador |

As cores individuais dos números são preservadas.
A sinalização é atualizada automaticamente.

A navegação utiliza o script
`configs/hypr/scripts/workspace-setas.py`.

## 🎬 Compatibilidade com tela cheia

O HDR automático do Hyprland foi desabilitado
(`render.cm_auto_hdr = 0`) para corrigir o aviso de
10 bits e o atraso ao entrar em tela cheia no YouTube.

A resolução e a frequência dos monitores são preservadas.

## 🔊 Quantum Ring

Controle visual de volume personalizado com GTK4,
Python e Layer Shell, integrado ao Hyprland.

- Indicador circular com tema roxo neon.
- Exibicao no monitor atualmente em foco.
- Atualizacao dinamica do volume.
- Incrementos e reducoes de 5%.
- Indicacao de audio silenciado.
- Desaparecimento automatico apos 1,5 segundo.
- Controle de instancia unica.

O script e restaurado pelo instalador em
`~/.local/share/quantum-ring/quantum_ring.py`.

As dependencias estao listadas em `packages/pacman.txt`.

## ⚙️ Configurações adicionais

O repositório também contém configurações de Neovim, Fastfetch, Kvantum, qt6ct, SwayOSD, keyd, portal de arquivos e serviços systemd, além das listas de pacotes em `packages/`.

## 🚀 Instalação e recuperação

Este repositório inclui um instalador de configurações com simulação, backup e rollback.

Consulte:

- [Instalação e dependências](docs/instalacao.md)
- [Atalhos e personalizações](docs/atalhos.md)
- [Recuperação do ambiente](docs/recuperacao.md)

> **Atenção:** alguns arquivos usam caminhos absolutos `/home/gabriel/`. Adapte-os ao seu usuário antes de aplicar as configurações em outro computador.

## 🧩 Objetivo

Manter uma referência versionada e organizada do meu ambiente para que eu possa reconstruí-lo após uma reinstalação, migração ou mudança de hardware.

---

<div align="center">

**Built with Arch Linux, Hyprland & a little neon.**

`ARCH // PURPLE NEON`

</div>

## Instalador de configurações

O `install.sh` permite restaurar as configurações pessoais do Arch Linux.

### Comandos

- `./install.sh --dry-run` — simula a instalação.
- `./install.sh --install` — instala as configurações e cria backups.
- `./install.sh --restore-backup CAMINHO` — restaura um backup anterior.

O instalador preserva arquivos extras existentes e não instala pacotes,
não configura SDDM/keyd e não reinicia serviços.

Execute sem `sudo`. Algumas configurações dependem do hardware e dos
programas instalados. O rollback básico foi testado em ambiente isolado.

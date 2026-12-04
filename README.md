# Flappy Plane ✈️

Jogo estilo Flappy Bird feito em Python com [pygame](https://www.pygame.org/): você pilota um aviãozinho entre montanhas e nuvens, com efeitos sonoros, música, placar de recordes e suporte a joystick.

## Requisitos

- **Python 3.9 ou mais novo** (o projeto foi desenvolvido com Python 3.14)
- **pip** (já vem junto com o Python)

Para conferir a versão instalada:

```bash
python --version
```

> No Linux e no macOS, o comando pode ser `python3` e `pip3` em vez de `python` e `pip`.

## Instalação

### 1. Baixe o projeto

Extraia o `flappyBird.zip` e abra um terminal dentro da pasta `flappyBird`:

```bash
cd flappyBird
```

### 2. (Recomendado) Crie um ambiente virtual

Assim as bibliotecas ficam isoladas e não bagunçam o resto do computador.

**Windows (PowerShell ou CMD):**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

Quando o ambiente estiver ativo, aparece `(venv)` no começo da linha do terminal.

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

## Como jogar

Rode **de dentro da pasta do projeto** (o jogo lê e grava o `pontuacoes.txt` na pasta atual):

```bash
python menu.py
```

### Controles

| Tecla / entrada | Ação |
| --- | --- |
| **S** | Sobe |
| **W** | Desce |
| **Analógico esquerdo** (joystick) | Sobe / desce |
| **W / S** ou **setas** | Navega nos menus |
| **Enter**, **Espaço** ou clique | Confirma |
| **R** | Reinicia depois de bater |
| **M** ou **Esc** | Volta ao menu durante o jogo |
| **N** | Liga / desliga o som |

O objetivo é passar pelo maior número possível de obstáculos sem encostar neles. Os três melhores resultados ficam salvos em `pontuacoes.txt`.

## Estrutura do projeto

```
flappyBird/
├── menu.py              # ponto de entrada: menu, recordes e controles
├── flappy.py            # loop principal do jogo e tela de fim
├── entities/            # Aviao, Cano, montanha e nuvem
├── util/
│   ├── constants.py     # cores e tamanho da tela
│   └── audio.py         # sons e músicas
├── imagens/             # sprites das montanhas e nuvens
├── sons/                # efeitos sonoros e músicas (.wav)
├── pontuacoes.txt       # top 3 recordes
├── gerar_sons.py        # gera os arquivos de som
├── gerar_montanha.py    # gera os sprites das montanhas
└── gerar_nuvem.py       # gera os sprites das nuvens
```

## Regenerar sons e imagens (opcional)

Os sons e as imagens já vêm prontos. Se quiser alterá-los e gerar de novo, instale as dependências extras:

```bash
pip install -r requirements-extras.txt
python gerar_sons.py
python gerar_montanha.py
python gerar_nuvem.py
```

Para trocar um som por outro, coloque na pasta `sons/` um arquivo `.wav`, `.ogg` ou `.mp3` com o mesmo nome (por exemplo `ponto.wav` ou `musica_jogo.ogg`).

## Problemas comuns

**`ModuleNotFoundError: No module named 'pygame'`**
O pygame não foi instalado, ou o ambiente virtual não está ativo. Ative o `venv` e rode `pip install -r requirements.txt` de novo.

**Erro ao instalar o pygame em uma versão muito nova do Python**
Pode ser que ainda não exista pacote pronto do pygame para a sua versão. Uma alternativa compatível é o `pygame-ce`: rode `pip install pygame-ce` no lugar de `pip install pygame`.

**Sem som**
O jogo roda normalmente sem áudio caso não encontre uma saída de som. Confira o volume do computador e se o som não está desligado no jogo (tecla **N**). Verifique também se a pasta `sons/` está junto do projeto.

**Recordes não salvam ou aparecem zerados**
Rode o jogo de dentro da pasta `flappyBird`, pois o `pontuacoes.txt` é lido a partir da pasta atual.

**Joystick não é reconhecido**
Conecte o controle **antes** de abrir o jogo. Ao iniciar, o terminal mostra `Joystick conectado: ...` ou `Nenhum joystick encontrado`.
# 🎵 TiraSom: Extrator de Áudio para Músicos

### 🎤 Transforme Vídeos de Performance em Faixas de Áudio Prontas

Este projeto é uma ferramenta simples e eficiente, desenvolvida em Python com Tkinter e MoviePy, para músicos e criadores de conteúdo com baixo investimento que precisam converter rapidamente vídeos de performance (gravados em celular, lives ou shows) em arquivos de áudio de alta qualidade (MP3).

---

## ✨ Recursos

*   **Interface Gráfica Simples (GUI):** Fácil de usar, sem necessidade de comandos no terminal.
*   **Ampla Compatibilidade:** Suporta os principais formatos de vídeo (MP4, MOV, AVI, MKV, WEBM, etc.) graças ao FFmpeg.
*   **Saída Padrão:** Converte o áudio extraído para o formato MP3 (universalmente compatível).
*   **Organização Inteligente:** Salva o arquivo de áudio resultante (`[nome_original]_audio.mp3`) no mesmo diretório do vídeo original.

---

## ⚙️ Como Instalar e Rodar

Para usar o Video2Audio, siga os passos abaixo.

### 1. Pré-requisitos

Você precisa ter o Python 3.x instalado em seu sistema.

### 2. Instalação das Dependências

Abra seu terminal ou prompt de comando e instale a biblioteca moviepy (ela instalará o FFmpeg automaticamente):

```bash
pip install moviepy
```

### 3. Execução

Salve o código-fonte do projeto (por exemplo, tirasom.py).

Execute o script no terminal:

```bash
python tirasom.py
```

A janela da interface gráfica será aberta.

---

## 🚀 Como Usar

1.  Clique no botão **"Converter Vídeo para MP3"**.
2.  Na janela de seleção de arquivos, navegue e escolha o arquivo de vídeo desejado (MP4, MOV, etc.).
3.  Aguarde. O status na parte inferior da janela mudará para "Convertendo...". A conversão pode levar alguns instantes, dependendo do tamanho do arquivo.
4.  Ao finalizar, uma mensagem de "Sucesso" será exibida, e o arquivo MP3 estará salvo no mesmo local do vídeo de origem.

---

## 📝 Contribuições

Este é um projeto pessoal, mas sugestões e melhorias são bem-vindas! Se você tiver ideias para novos recursos (como escolha de bitrate ou formato de saída), sinta-se à vontade para abrir uma Issue ou enviar um Pull Request.

## 📄 Licença

Este projeto está sob a Licença MIT. Veja o arquivo LICENSE para mais detalhes.

Desenvolvido por: Emanuel Figueiredo

> Apoie a música independente!
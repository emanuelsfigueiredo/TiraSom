# Requisitos:
# pip install moviepy
#
# Você também precisa ter o FFmpeg instalado no seu sistema e acessível
# através do PATH. O programa irá avisar se não o encontrar.

import sys
import tkinter as tk
from tkinter import filedialog, messagebox
import os

# --- Verificação de Dependências ---
try:
    from moviepy import VideoFileClip
except ImportError:
    print("ERRO: A biblioteca 'moviepy' não foi encontrada neste ambiente Python.")
    print(f"O script está sendo executado com o Python em: {sys.executable}")
    print("Por favor, instale a biblioteca executando: python -m pip install moviepy")
    sys.exit(1) # Encerra o script se a dependência principal estiver faltando

def extrair_audio(caminho_video):
    """Extrai o áudio de um arquivo de vídeo e salva como MP3."""
    try:
        # 1. Carrega o clipe de vídeo
        video_clip = VideoFileClip(caminho_video)

        # 2. Extrai o sub-clipe de áudio
        audio_clip = video_clip.audio

        # 3. Define o caminho de saída
        # Pega o diretório do arquivo de vídeo original
        diretorio_saida = os.path.dirname(caminho_video)
        
        # Pega o nome do arquivo original sem a extensão
        nome_arquivo = os.path.splitext(os.path.basename(caminho_video))[0]
        
        # Cria o novo caminho com a extensão .mp3
        caminho_saida = os.path.join(diretorio_saida, f"{nome_arquivo}_audio.mp3")

        # 4. Escreve o arquivo de áudio
        # 'codec="mp3"' garante a codificação em MP3
        # 'logger=None' suprime as mensagens de log no terminal para uma interface mais limpa
        audio_clip.write_audiofile(caminho_saida, codec='mp3', logger=None)

        # 5. Fecha os clipes
        audio_clip.close()
        video_clip.close()

        # 6. Retorna o caminho do novo arquivo
        return caminho_saida

    except OSError as e:
        # Erro comum: FFmpeg não encontrado.
        if "No such file or directory" in str(e) and "ffmpeg" in str(e).lower():
            raise Exception("Erro: FFmpeg não encontrado.\n\n"
                            "Por favor, instale o FFmpeg e certifique-se de que ele está no PATH do seu sistema "
                            "para que este programa possa funcionar.")
        raise Exception(f"Erro de sistema durante a extração: {e}")
    except Exception as e:
        # Se ocorrer algum erro (ex: arquivo corrompido, formato incomum)
        raise Exception(f"Erro durante a extração: {e}")

# --- Funções da Interface Gráfica ---

def selecionar_e_converter():
    """Abre a janela de seleção de arquivo e chama a função de conversão."""
    # Tipos de arquivos de vídeo comuns que o FFmpeg suporta
    tipos_arquivo = [
        ("Arquivos de Vídeo", "*.mp4 *.mov *.avi *.mkv *.webm"),
        ("Todos os Arquivos", "*.*")
    ]
    
    # Abre o diálogo para selecionar um arquivo
    caminho_video = filedialog.askopenfilename(
        title="Selecione o arquivo de vídeo",
        filetypes=tipos_arquivo
    )

    if not caminho_video:
        # O usuário cancelou
        return

    # Atualiza o rótulo para indicar que a conversão começou
    status_label.config(text=f"Convertendo: {os.path.basename(caminho_video)}...", fg="orange")
    root.update() # Força a atualização da interface

    try:
        # Chama a função principal de extração
        caminho_saida = extrair_audio(caminho_video)
        
        # Mensagem de sucesso
        messagebox.showinfo(
            "Sucesso", 
            f"Áudio extraído com sucesso!\nSalvo em:\n{caminho_saida}"
        )
        
        # Reseta o status
        status_label.config(text="Pronto. Clique em Converter para iniciar.", fg="green")

    except Exception as e:
        # Mensagem de erro
        messagebox.showerror("Erro na Conversão", str(e))
        # Reseta o status para erro
        status_label.config(text="Erro na Conversão. Tente novamente.", fg="red")

# --- Configuração da Interface (Tkinter) ---

# Cria a janela principal
root = tk.Tk()
root.title("TiraSom- Tire o som do seu video!")

# Rótulo de instrução
instrucao_label = tk.Label(
    root, 
    text="Selecione um arquivo de vídeo (MP4, MOV, etc.) para extrair o áudio.", 
    pady=10
)
instrucao_label.pack()

# Botão principal
converter_button = tk.Button(
    root, 
    text="Converter Vídeo para MP3", 
    command=selecionar_e_converter, 
    font=('Helvetica', 12, 'bold'),
    bg="#4CAF50", # Verde
    fg="white",
    padx=20,
    pady=10
)
converter_button.pack(pady=10)

# Rótulo de status (inicialmente pronto)
status_label = tk.Label(
    root, 
    text="Pronto. Clique em Converter para iniciar.", 
    fg="green", 
    pady=5
)
status_label.pack()

# Inicia o loop principal da interface
root.mainloop()
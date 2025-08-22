import cv2
import os
from tkinter import Tk, filedialog

def escolher_video():
    root = Tk()
    root.withdraw()
    video = filedialog.askopenfilename(
        title = "Selecione o vídeo/vod",
        filetypes=[("Arquivos de vídeo", "*.mp4 *.avi *.mov *.mkv")]
    )
    return video

def video_frames(fps_desejado = 1):
    entrada = escolher_video()
    if not entrada:
        print("Nenhum vídeo selecionado.")
        return
    
    print("Iniciando script...")

    base_dir = os.path.dirname(os.path.abspath(__file__))
    caminho_saida = os.path.join(base_dir, "frames_salvos")
    os.makedirs(caminho_saida, exist_ok=True)

    cap = cv2.VideoCapture(entrada)
    fps_original = cap.get(cv2.CAP_PROP_FPS)

    salto = int(fps_original // fps_desejado)
    cont = 0
    frame_id = 0

    while cap.isOpened():
        retorno, frame = cap.read()
        if not retorno:
            break
        if frame_id % salto == 0:
            arquivo_saida = os.path.join(caminho_saida, f"{cont}.jpg")
            cv2.imwrite(arquivo_saida, frame)
            cont += 1
        frame_id += 1
    print("Executando Script...")
    cap.release()
    cv2.destroyAllWindows()
    print("Script Finalizado.")

video_frames(fps_desejado=2)
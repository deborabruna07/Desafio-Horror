import tkinter as tk
from PIL import Image, ImageTk
import winsound  # Bypassa o Pygame e usa o sistema do Windows
import random
import os
import threading  # Necessário para o som rodar de fundo sem travar o Tkinter

class JumpscareApp:
    def __init__(self, root):
        self.root = root
        self.root.title("T E R M I N A L . E X E")
        
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg="black")
        self.root.bind("<Escape>", lambda e: self.root.destroy())
        self.root.config(cursor="none")

        self.senha_secreta = "SOCORRO"
        self.foto_jumpscare = None
        self.canvas = tk.Canvas(self.root, bg="black", bd=0, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.largura = self.root.winfo_screenwidth()
        self.altura = self.root.winfo_screenheight()

        # Inicia o áudio ambiente em uma Thread separada para não travar o visual
        self.tocar_audio_ambiente()
        self.iniciar_interface_enigma()

    def tocar_audio_ambiente(self):
        def loop_audio():
            try:
                pasta_do_script = os.path.dirname(os.path.abspath(__file__))
                caminho_audio = os.path.join(pasta_do_script, "analoghorror.wav")
                # SND_LOOP (toca infinito) + SND_ASYNC (não trava o código)
                winsound.PlaySound(caminho_audio, winsound.SND_FILENAME | winsound.SND_LOOP | winsound.SND_ASYNC)
            except Exception as e:
                print(f"Erro no áudio ambiente: {e}")
        
        threading.Thread(target=loop_audio, daemon=True).start()

    # --- FASE 1: O ENIGMA PSICOLÓGICO ---

    def iniciar_interface_enigma(self):
        self.root.config(cursor="xterm")
        self.texto_amaldiçoado = (
            "s i s t e m a  c o r r o m p i d o\n\n"
            "dica: junte as maiúsculas para destrancar a porta...\n\n"
            "Søfrendø_nø_e§curø...\n"
            "nãø_cøn§igø  dørmir_ø_vaziO\n"
            "męu_Cørpo_dói...\n"
            "ø_męu_røstø_dęrrętę... O\n"
            "Ręz€_pør_nó§\n"
            "Ręptilianø§_nø_cømandø...\n"
            "ø_fįm_e§tá_próximO."
        )
        
        self.label_enigma = tk.Label(self.root, text="", fg="#004400", bg="black", font=("Courier New", 18), justify="left")
        self.label_enigma.place(relx=0.5, rely=0.4, anchor="center")
        
        self.indice_texto = 0
        self.digitar_texto()

    def digitar_texto(self):
        if self.indice_texto < len(self.texto_amaldiçoado):
            texto_atual = self.label_enigma.cget("text")
            proxima_letra = self.texto_amaldiçoado[self.indice_texto]
            self.label_enigma.config(text=texto_atual + proxima_letra)
            
            cor = f"#00{min(255, 68 + self.indice_texto):02x}00"
            self.label_enigma.config(fg=cor)
            
            self.indice_texto += 1
            self.root.after(random.randint(60, 100), self.digitar_texto)
        else:
            self.criar_entrada_senha()

    def criar_entrada_senha(self):
        self.frame_input = tk.Frame(self.root, bg="black")
        self.frame_input.place(relx=0.5, rely=0.7, anchor="center")

        tk.Label(self.frame_input, text="C:\\SISTEMA> ", fg="#00ff00", bg="black", font=("Courier New", 18, "bold")).pack(side="left")
        
        self.entrada_senha = tk.Entry(self.frame_input, bg="black", fg="#00ff00", font=("Courier New", 18, "bold"), insertbackground="#00ff00", borderwidth=0, width=15)
        self.entrada_senha.pack(side="left")
        self.entrada_senha.focus()
        self.entrada_senha.bind("<Return>", self.checar_senha)

    def checar_senha(self, evento):
        palavra = self.entrada_senha.get().upper().strip()
        if palavra == self.senha_secreta:
            self.entrada_senha.unbind("<Return>")
            self.frame_input.destroy()
            self.label_enigma.destroy()
            self.falso_crash()
        else:
            self.entrada_senha.delete(0, tk.END)
            self.root.configure(bg="#330000")
            self.root.after(100, lambda: self.root.configure(bg="black"))

    # --- FASE 2: O FALSO CRASH ---

    def falso_crash(self, contagem=0):
        if contagem == 0:
            try:
                winsound.PlaySound(None, winsound.SND_PURGE) # Para o som ambiente imediatamente
            except:
                pass
            self.root.config(cursor="none")
            
        cores = ["black", "grey", "blue", "black", "white"]
        if contagem < 20:
            self.root.configure(bg=random.choice(cores))
            self.root.after(50, self.falso_crash, contagem + 1)
        else:
            self.root.configure(bg="black")
            self.botao_macabro = tk.Button(
                self.root, text="[ A C E S S A R   O   V A Z I O ]", fg="#BD0000", bg="black", 
                font=("Chiller", 40, "bold"), cursor="pirate", borderwidth=0, activebackground="black", activeforeground="red",
                command=self.gatilho_jumpscare
            )
            self.botao_macabro.place(relx=0.5, rely=0.5, anchor="center")

    # --- FASE 3: O JUMPSCARE ---

    def gatilho_jumpscare(self):
        self.botao_macabro.destroy()
        try:
            pasta_do_script = os.path.dirname(os.path.abspath(__file__))
            caminho_susto = os.path.join(pasta_do_script, "susto.wav")
            winsound.PlaySound(caminho_susto, winsound.SND_FILENAME | winsound.SND_ASYNC)
        except Exception as e:
            print(f"Erro no áudio do susto: {e}")

        self.root.after(2500, self.mostrar_jumpscare)

    def mostrar_jumpscare(self):
        try:
            pasta_do_script = os.path.dirname(os.path.abspath(__file__))
            caminho_img = os.path.join(pasta_do_script, "jumpscare.jpg")
            
            imagem = Image.open(caminho_img)
            imagem = imagem.resize((self.largura, self.altura))
            self.foto_jumpscare = ImageTk.PhotoImage(imagem)
            self.id_imagem = self.canvas.create_image(self.largura//2, self.altura//2, image=self.foto_jumpscare)
            
            self.efeito_distorcao(0)
        except Exception as e:
            print(f"Erro na imagem: {e}")
            self.iniciar_fase_final()

    def efeito_distorcao(self, frame):
        if frame < 80: 
            dx = random.randint(-60, 60)
            dy = random.randint(-60, 60)
            self.canvas.coords(self.id_imagem, (self.largura//2) + dx, (self.altura//2) + dy)
            
            cores_glitch = ["black", "#1a0000", "#ff0000", "white"]
            self.canvas.configure(bg=random.choice(cores_glitch))
            
            if random.random() > 0.7:
                self.canvas.itemconfig(self.id_imagem, state="hidden")
            else:
                self.canvas.itemconfig(self.id_imagem, state="normal")
                
            self.canvas.delete("glitch_box")
            for _ in range(5):
                gx, gy = random.randint(0, self.largura), random.randint(0, self.altura)
                self.canvas.create_rectangle(gx, gy, gx+200, gy+20, fill="black", tags="glitch_box", outline="")

            self.root.after(30, self.efeito_distorcao, frame + 1)
        else:
            self.canvas.delete("all")
            self.canvas.configure(bg="black")
            self.root.after(1000, self.iniciar_fase_final)

    # --- FASE 4: O FIM COM GLITCH E SANGUE ---

    def iniciar_fase_final(self):
        self.id_texto_final = self.canvas.create_text(
            self.largura//2, self.altura//2, 
            text="V O C Ê  O  L I B E R T O U", 
            fill="#8b0000", 
            font=("Chiller", 60, "bold"),
            justify="center"
        )
        
        self.trilhas_sangue = []
        for _ in range(120):
            x = random.randint(0, self.largura)
            y_limite = random.randint(self.altura // 3, self.altura)
            velocidade = random.uniform(1.5, 5.0)
            espessura = random.randint(3, 14)
            
            id_linha = self.canvas.create_line(x, 0, x, 0, fill="#5a0000", width=espessura, capstyle=tk.ROUND)
            
            self.trilhas_sangue.append({
                "id": id_linha,
                "x": x,
                "y_atual": 0,
                "y_limite": y_limite,
                "vel": velocidade
            })
            
        self.animar_sangue()
        self.efeito_glitch_final()

    def animar_sangue(self):
        alguem_escorrendo = False
        for t in self.trilhas_sangue:
            if t["y_atual"] < t["y_limite"]:
                t["y_atual"] += t["vel"]
                alguem_escorrendo = True
                self.canvas.coords(t["id"], t["x"], 0, t["x"], t["y_atual"])
                
        if alguem_escorrendo:
            self.root.after(20, self.animar_sangue)

    def efeito_glitch_final(self):
        dx = random.randint(-8, 8)
        dy = random.randint(-8, 8)
        self.canvas.coords(self.id_texto_final, (self.largura//2) + dx, (self.altura//2) + dy)
        
        cores_glitch_texto = ["#8b0000", "#ff0000", "#4a0000", "#1a0000", "#a8a2a2"]
        if random.random() > 0.8:
            self.canvas.itemconfig(self.id_texto_final, fill=random.choice(cores_glitch_texto))
        else:
            self.canvas.itemconfig(self.id_texto_final, fill="#8b0000")
            
        self.canvas.delete("barra_glitch_final")
        if random.random() > 0.6:
            for _ in range(random.randint(1, 4)):
                bx = random.randint(0, self.largura - 300)
                by = random.randint(self.altura//2 - 80, self.altura//2 + 80)
                b_largura = random.randint(100, 450)
                b_altura = random.randint(2, 12)
                cor_barra = random.choice(["black", "#210000", "#ff0000"])
                self.canvas.create_rectangle(
                    bx, by, bx + b_largura, by + b_altura, 
                    fill=cor_barra, tags="barra_glitch_final", outline=""
                )
        
        self.root.after(random.randint(30, 100), self.efeito_glitch_final)

if __name__ == "__main__":
    janela = tk.Tk()
    app = JumpscareApp(janela)
    janela.mainloop()
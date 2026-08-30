import customtkinter as ctk
from PIL import Image
import simplequestionchatbot as sqc
import io
import requests

db_rows = sqc.get_questions()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

root = ctk.CTk()
root.geometry("1080x720")

#mainframe
frame = ctk.CTkFrame(master=root)
frame.pack(padx=10, pady=10, fill="both", expand=True)
frame.grid_rowconfigure(0, weight=1)
frame.grid_columnconfigure(1, weight=1)

#sidebar
sidebar = ctk.CTkFrame(master=frame, border_width=10,border_color="#1F1E1E", fg_color="#333333")
sidebar.grid(row = 0, column = 0, rowspan= 1,sticky="nsew")
sidebar.grid_rowconfigure(4, weight=1)

logo = ctk.CTkLabel(master = sidebar, text="studybear", text_color="pink")
logo.configure(font=("Arial", 28))
logo.grid(row=0, column=0, padx=25, pady=(25, 20))

#sidebar buttons
QGTButton = ctk.CTkButton(master = sidebar, text = "ai question giver", height = 40, anchor="w", fg_color="transparent")
QGTButton.grid(row=1, column=0, padx=15, pady=8, sticky="ew")

credits = ctk.CTkButton(master = sidebar, height = 40, anchor="w", fg_color="transparent")
credits.grid(row=2, column=0, padx=15, pady=5, sticky="ew")

#MainTabFrame
mainpage = ctk.CTkFrame(master = frame, fg_color="#1F1E1E")
mainpage.grid(row = 0, column= 1, rowspan = 1, sticky="nsew")
mainpage.grid_rowconfigure(0, weight=1)
mainpage.grid_columnconfigure(0, weight=1)

#Ai question frame
AiQuestionFrame = ctk.CTkFrame(master=mainpage)
AiQuestionFrame.grid(row=0, column=0, padx=10, pady=10,sticky="nsew")

AiQuestionFrame.grid_rowconfigure(0, weight = 1)
AiQuestionFrame.grid_rowconfigure(1, weight = 0)

AiQuestionFrame.grid_columnconfigure(0, weight = 1)


#THE CHAT BOX
chatbox = ctk.CTkScrollableFrame(master= AiQuestionFrame)
chatbox.grid(row = 0, column = 0, columnspan = 2, sticky = "nsew")
chatbox.grid_columnconfigure(0, weight=1)

chat_row_counter = 0

def post_message(message_text, speaker, url_link):
    global chat_row_counter
    
    if speaker == "User":
        bubble_colour = "#1f538d"
        align_side = "e"
    else:
        bubble_colour = "#2b2b2b"
        align_side = "w"

    # Render Text Bubble
    if message_text:
        text_bubble = ctk.CTkLabel(
            master=chatbox,
            text=f"{message_text}",
            fg_color=bubble_colour,
            corner_radius=8,
            padx=12, pady=8,
            wraplength=650,  # Keeps text blocks from expanding off screen
            justify="left"
        )
        text_bubble.grid(row=chat_row_counter, column=0, sticky=align_side, pady=6, padx=10)
        chat_row_counter += 1
    
    if url_link:
            for image_url in url_link:
                try:
                    response = requests.get(image_url, timeout=10)
                    if response.status_code == 200:
                        img_data = io.BytesIO(response.content)
                        pil_img = Image.open(img_data)
                        
                        pil_img.thumbnail((350, 350))
                        ctk_img = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=pil_img.size)
                        
                        # Renders each image box right under the preceding message elements
                        image_bubble = ctk.CTkLabel(master=chatbox, image=ctk_img, text="")
                        image_bubble.grid(row=chat_row_counter, column=0, sticky=align_side, pady=6, padx=10)
                        chat_row_counter += 1
                except Exception as err:
                    print(f"Failed to stream online image ({image_url}): {err}")

user_input = ctk.CTkTextbox(master=AiQuestionFrame, height=40)
user_input.grid(row = 1, column = 0, padx = 20, pady= 20, sticky= "ew")

def submit_message():
    prompt = user_input.get("1.0", "end-1c")
    user_input.delete("1.0", "end")
    post_message(prompt, "User", None)

    response, image_url = sqc.ai_response(prompt, db_rows)
    post_message(response, "AI", image_url)

enter_button = ctk.CTkButton(master=AiQuestionFrame, height = 40, text="enter", command=submit_message)
enter_button.grid(row = 1, column = 1, padx = 20, pady= 20)

root.mainloop()
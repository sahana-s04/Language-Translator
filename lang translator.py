
from tkinter import *
from tkinter import ttk
import asyncio
from googletrans import Translator, LANGUAGES
root = Tk()
root.geometry('1080x400')

root.resizable(0,0)
root.config(bg = 'ghost white')
root.title("Project Maharani--Language Translator")

Label(root, text = "LANGUAGE TRANSLATOR", font = "arial 20 bold", bg='white smoke').pack()

Label(root,text ="", font = 'arial 15 bold', bg ='white smoke' , width = '20').pack(side = 'bottom')
Label(root,text ="Enter Text", font = 'arial 13 bold', bg ='white smoke').place(x=200,y=60)

Input_text = Text(root,font = 'arial 10', height = 11, wrap = WORD, padx=5, pady=5, width = 60)
Input_text.place(x=30,y = 100)

Label(root,text ="Output", font = 'arial 13 bold', bg ='white smoke').place(x=780,y=60)

Output_text = Text(root,font = 'arial 10', height = 11, wrap = WORD, padx=5, pady= 5, width =60)
Output_text.place(x = 600 , y = 100)
language = list(LANGUAGES.values())

src_lang = ttk.Combobox(root, values= language, width =22)
src_lang.place(x=20,y=60)
src_lang.set('choose input language')

dest_lang = ttk.Combobox(root, values= language, width =22)
dest_lang.place(x=890,y=60)
dest_lang.set('choose output language')



def Translate():
    try:
        # Get input text
        text = Input_text.get("1.0", END).strip()

        if not text:
            Output_text.delete("1.0", END)
            Output_text.insert(END, "Please enter some text!")
            return

        # Get selected languages
        source_language = src_lang.get()
        destination_language = dest_lang.get()

        # Convert language names into language codes
        src_code = next(
            (code for code, name in LANGUAGES.items()
             if name.lower() == source_language.lower()),
            None
        )

        dest_code = next(
            (code for code, name in LANGUAGES.items()
             if name.lower() == destination_language.lower()),
            None
        )

        if not src_code or not dest_code:
            Output_text.delete("1.0", END)
            Output_text.insert(END, "Please select both languages!")
            return

        translator = Translator()

        async def get_translation():
            translated = await translator.translate(
                text,
                src=src_code,
                dest=dest_code
            )
            return translated.text

        result = asyncio.run(get_translation())

        # Display translated text
        Output_text.delete("1.0", END)
        Output_text.insert(END, result)

    except Exception as e:
        Output_text.delete("1.0", END)
        Output_text.insert(END, f"Translation Error: {str(e)}")

trans_btn = Button(root, text = 'Translate',font = 'arial 12 bold',pady = 5,command = Translate , bg = 'royal blue1', activebackground = 'sky blue')

trans_btn.place(x = 490, y= 180 )

root.mainloop()

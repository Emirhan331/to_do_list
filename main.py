import os
import json
from datetime import datetime

class Not:
    def __init__(self,title,contents,tags = None):
        self.title = title
        self.contents = contents
        self.tags = tags if tags else []
        self.datetime =datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def format(self):
        return {
            "title":self.title,
            "contents":self.contents,
            "tags":self.tags,
            "datetime":self.datetime

        }


class NoteManagemet:
    def __init__(self,folder_name="My_notes"):
        self.folder_name = folder_name

        if not os.path.exists(self.folder_name):
            os.makedirs(self.folder_name)

    def write_note(self,note_object):
        folder_path = os.path.join(self.folder_name,f"{note_object.title}.json")
        with open(folder_path,"w",encoding = "utf-8") as f:
            json.dump(note_object.format(),f,ensure_ascii=False,indent = 4)
            print(f"{note_object.title} başarıyla kaydedildi.") 


    def note_list(self):
        files = os.listdir(self.folder_name)
        return [d.replace(".json", "") for d in files if d.endswith(".json")]




yonetici =NoteManagemet()
yeni_not =Not("Alışveriş", "Süt, Ekmek, Yumurta", ["market", "acil"])
yonetici.write_note(yeni_not)

print("Mevcut notlar:",yonetici.note_list())

import text
class notepad:

    def __init__(self, files):
        text_its = input("Введите текст: ")
        self.filename = input("Имя файла: ")

        def Proverka(self, files):
            if self.filename in files:
                return 1
            else:
                return 0

        proverka = Proverka(self, files)

        if proverka == 1:
            print(text.text_local)
            choice = input("Данный файл есть, перезаписать? Y/N: ").lower()
            if choice == "y":
                text.text_local = text_its
        else:
            files.append(self.filename)
            text.text_local = text_its


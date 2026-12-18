class notepad:

    def __init__(self, files):
        try:
            text.text_local = self.text
        except AttributeError:
            pass
        text = input("Введите текст: ")
        self.filename = input("Имя файла: ")

        def Proverka(self, files):
            if self.filename in files:
                text.text_local = text
                return 1
            else:
                return 0

        proverka = Proverka(self, files)

        if proverka == 1:
            print(text.text_local)
            choice = input("Данный файл есть, перезаписать? Y/N").lower()
            if choice == "y":
                self.text = text
            else:
                self.text = text_old
        else:
            files.append(self.filename)
            text.text_local = text


class notepad:

    def __init__(self, files):
        text = input("Введите текст: ")
        self.filename = input("Имя файла: ")

        def Proverka(self, files):
            if self.filename in files:
                self.text = text
                return 1
            else:
                return 0

        proverka = Proverka(self, files)

        if proverka == 1:
            print(self.text)
            choice = input("Данный файл есть, перезаписать? Y/N").lower()
            if choice == "y":
                self.text = text
        else:
            files.append(self.filename)
            self.text = text


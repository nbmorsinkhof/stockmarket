from LoadData import LoadData
from Graphics import Graphics   # if you put the Graphics class in gui.py


if __name__ == "__main__":
    loader = LoadData("data.xlsx")
    loader.load_data()

    app = Graphics(loader)
    app.mainloop()
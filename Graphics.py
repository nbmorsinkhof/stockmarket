import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from LoadData import LoadData   # assuming file is LoadData.py
import Indicators
import time

class Graphics(tk.Tk):
    def __init__(self, loader: LoadData):
        super().__init__()

        self.title("Candlestick Viewer")
        self.loader = loader
        self.indicators = []
        loader.set_indicators(self.indicators)
        self.is_running = False

        # 1. Create a Figure + Axes for the GUI
        self.fig = Figure(figsize=(10, 5), dpi=100)
        self.ax = self.fig.add_subplot(111)

        # 2. Embed the Figure in Tkinter via FigureCanvasTkAgg
        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        # 3. Button to (re)draw the candles
        button = tk.Button(self, text="Draw candlesticks", command=self.update_plot)
        button.pack(side=tk.BOTTOM, pady=10)

        # 4. move window
        button_update = tk.Button(self, text="Step", command=self.plot_step)
        button_update.pack(side=tk.BOTTOM, pady=10)

        # 5. add bollinger
        button_bollinger = tk.Button(self, text='Bollinger', command=self.add_bollinger)
        button_bollinger.pack(side=tk.BOTTOM, pady=10)

        # Run 
        button_run = tk.Button(self, text='Run', command=self.run)
        button_run.pack(side=tk.BOTTOM, pady=10)

        # Stop
        button_stop = tk.Button(self, text='Stop', command=self.stop_run)
        button_stop.pack(side=tk.BOTTOM, pady=10)

    def update_plot(self):
        # let LoadData draw on our Axes
        self.loader.plot_klines(self.ax)
        self.canvas.draw_idle()

    def plot_step(self):
        self.loader.plot_step()
        for indicator in self.indicators:
            indicator.update()
        self.update_plot()

    def stop_run(self):
        self.is_running = False

    def run(self):
        self.is_running = True
        self.schedule_next_step()

    def schedule_next_step(self):
        if not self.is_running:
            return
        self.plot_step()
        # call this function again after 50 ms
        self.after(50, self.schedule_next_step)

    def add_bollinger(self):
        self.indicators.append(Indicators.bollinger(LoadData=self.loader, N=20))
        print(len(self.indicators))

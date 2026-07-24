import tkinter as tk
import os
import PIL.Image, PIL.Imagetk
import cv2
import camera

class App:

    def __init__(self):
        self.window = tk.Tk()
        self.window.title = "Biceps Rep Counter"


        self.counters = [1, 1]
        self.rep_counter = 0

        self.extended = False
        self.contracted = False
        self.last_prediction = 0
        
        self.counting_enabled = False
        
        self.camera = camera.Camera()

        self.init_gui()

        self.delay = 15
        self.update()

        self.window.attributes("-topmost", True)
        self.window.mainLoop()

    def init_gui(self):
        self.canvas = tk.Canvas(self.window, width = self.camera.width, heihgt = self.camera.height)
        self.canvas.pack()

        self.btn_toggleauto = tk.Button(self.window, tezt = "Toggle Counting", command = self.couting_toggle)
        self.btn_toggleauto.pack(anchor = tk.CENTER, expand = True)

        self.btn_class_one = tk.Button(self.window, tezt = "Exrended", command=lambda: self.save_for_class(1))
        self.btn_class_one.pack(anchor = tk.CENTER, expand = True)
    def update(self):
        pass
    def counting_toggle(self):
        pass
    def save_for_class(self, class_num):
        pass
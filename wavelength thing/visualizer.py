from graphics import*
from Button import*
import threading
import queue
import math
import random
import reading_audio_data as Audio
import numpy as np
from playIt import audioOutput
import copy



class visualizer():

    def __init__(self, win, test, pr, path, barCount):
        self.win = win
        self.test = test
        self.path = path
        self.pr = pr
        self.rex = []
        self.barCount = barCount
        width = win.width/self.barCount
        size = 10
        scalar = 4
        #opts = [
        for i in range(self.barCount):
            self.rex.append((Rectangle(Point(i*width,600),Point((i+1)*width,560)), i))
            #p1 = Point(100*(pow(math.cos(i*((math.pi*scalar)/180)),2)*math.sin(i*((math.pi)/180)))+100, 100+pow(math.cos(i*((math.pi*scalar)/180)),2)*math.cos(i*((math.pi)/180))*100)
            #p2 = Point(100*(pow(math.cos((i+1)*((math.pi*scalar)/180)),2)*math.sin((i+1)*((math.pi)/180)))+100, 100+pow(math.cos((i+1)*((math.pi*scalar)/180)),2)*math.cos((i+1)*((math.pi)/180))*100)
            #points.append((Line(p1,p2), i))
            self.rex[i][0].setFill("#657890")
            self.rex[i][0].draw(self.win)
        
        self.isPaused = False
        self.goNow = queue.Queue()
        self.generateFreq(path)
        self.con = True
        
    def generateFreq(self, path):
        sound = Audio.AudioData(path, self.barCount)
        self.queue = []
        self.manyColors = []
        for i in range(int(32*(int(len(sound.data)/sound.samplerate)))):
            self.queue.append(list(map(lambda x: self.win.height-(x*self.win.height), sound.getAverages(i, i+1))))
            self.manyColors.append(list(map(lambda x: self.waveLengthToRGB(x+380), list(map(lambda x: 400-(x*400), sound.getAverages(i, i+1))))))


        '''
        count = 0
        
        for i in vals:
            if count == 50:
                break
            print(i)
            count += 1
        '''
        self.original = copy.deepcopy(self.queue)
        
    def changeY(self):
        if self.isPaused == False:
            self.thd = musicThread(self.goNow, self.path)
            self.thd.start()
            self.pr.changeText("Pause")
            self.count = 0
        else:
            
            self.pr.changeText("Pause")
            self.isPaused = False
            self.thd.resume.set()
            
        self.m = self.win.checkMouse()
        
        if self.goNow.get():
            
            while (self.m == None or self.test.isClicked(self.m) != True) and self.con:
                if self.m != None and self.pr.isClicked(self.m):
                    self.thd.pr.set()
                    self.isPaused = True
                    self.pr.changeText("Resume")
                    return 0
                    
                try:
                    if self.goNow.get():
                        a = self.queue[self.count]
                        color = self.manyColors[self.count]
                        self.rex = list(map(lambda x: self.theNewest(x,a,color), self.rex))
                        #print("here")
                        self.count += 1
                except Exception as error:
                    print(error)
                    break
                    
                self.m = self.win.checkMouse()
        self.thd.stop.set()
        self.thd.join()
        print(threading.current_thread())
        if self.con:
            self.rex = list(map(lambda x: self.theNewest(x,[560]*self.barCount, 560*["Green"]), self.rex))
        self.isPaused = False
        
        self.pr.changeText("Play")


    def theNewest(self, x, y, color):
        x[0].p2.y = y[x[1]] if y[x[1]]-10 < y[x[1]] < y[x[1]]+10 else x[0].p2.y
        options = x[0].config
        options["fill"] = color[x[1]]
        
        x[0].canvas.itemconfig(x[0].id, options)
        
        if not x[0].canvas.isClosed():
            x[0].canvas.delete(x[0].id)
            x[0].canvas.delItem(x[0])
        x[0].canvas = None
        x[0].id = None
        x[0].canvas = self.win
        x[0].id = x[0]._draw(self.win, x[0].config)
        self.win.addItem(x[0])
        return x

    def waveLengthToRGB(self, Wavelength):
        Gamma = 0.80
        IntensityMax = 255
        factor = 0
        Red = 0
        Green = 0
        Blue = 0

        if((Wavelength >= 380) and (Wavelength < 440)):
            Red = -(Wavelength - 440) / (440 - 380)
            Green = 0.0
            Blue = 1.0
        elif((Wavelength >= 440) and (Wavelength < 490)):
            Red = 0.0
            Green = (Wavelength - 440) / (490 - 440)
            Blue = 1.0
        elif((Wavelength >= 490) and (Wavelength < 510)):
            Red = 0.0
            Green = 1.0
            Blue = -(Wavelength - 510) / (510 - 490)
        elif((Wavelength >= 510) and (Wavelength < 580)):
            Red = (Wavelength - 510) / (580 - 510)
            Green = 1.0
            Blue = 0.0
        elif((Wavelength >= 580) and (Wavelength < 645)):
            Red = 1.0
            Green = -(Wavelength - 645) / (645 - 580)
            Blue = 0.0
        elif((Wavelength >= 645) and (Wavelength < 781)):
            Red = 1.0
            Green = 0.0
            Blue = 0.0
        else:
            Red = 0.0
            Green = 0.0
            Blue = 0.0


        if((Wavelength >= 380) and (Wavelength < 420)):
            factor = 0.3 + 0.7 * (Wavelength - 380) / (420 - 380)
        elif((Wavelength >= 420) and (Wavelength < 701)):
            factor = 1.0
        elif((Wavelength >= 701) and (Wavelength < 781)):
            factor = 0.3 + 0.7 * (780 - Wavelength) / (780 - 700)
        else:
            factor = 0.0



        rgb = [0.0, 0.0, 0.0]

        rgb[0] = Red == 0.0 if Red == 0.0 else math.ceil(IntensityMax * math.pow(Red * factor, Gamma))
        rgb[1] = Green == 0.0 if 0.0 else math.ceil(IntensityMax * math.pow(Green * factor, Gamma))
        rgb[2] = Blue == 0.0 if 0.0 else math.ceil(IntensityMax * math.pow(Blue * factor, Gamma))
        rgb = list(map(lambda x: format(x, 'x'), rgb))
        result = "#"
        for i in rgb:
            if (len(i) == 1):
                i = "0"+i
            result += i
        
            
        return result


        
        
class musicThread(threading.Thread):

    def __init__(self, queue, path):
        super().__init__()
        self.queue = queue
        self.sounds = audioOutput(path)
        self.pr = threading.Event()
        self.resume = threading.Event()
        self.stop = threading.Event()
        
        

    def run(self):
        c = 0
        self.sounds.playSound()
        while self.sounds.getPlayTime() <= self.sounds.getDuration():
             if(self.sounds.getPlayTime()) >= c*(1/32):
                self.queue.put(True)
                c += 1
             if self.stop.is_set():
                self.sounds.nssound.stop()
                self.stop.clear()
                break
             elif self.pr.is_set():
                self.sounds.nssound.pause()
                self.pr.clear()
                self.resume.wait()
                self.sounds.nssound.resume()
                self.resume.clear()
                     

    

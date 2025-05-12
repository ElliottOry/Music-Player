from graphics import*
from Button import*
from scrollBox import*
import visualizer as vis
from Dropmenu import*
import os
import sys
import tkinter as tk
import tkinter.messagebox
import traceback




class MusicPortfolio():

    def __init__(self, base):
        self.win = GraphWin("Music Portfolio", 800, 600)
        self.win.setBackground("White")
        self.play = Button(self.win, "white", "Play", Point(350,480),45)
        self.test = Button(self.win, "white", "Stop", Point(450,480),45)
        self.updateBio = Button(self.win, "white", "Update\nBio", Point(100,140),45)
        self.loading = Text(Point(400,440), "Loading Audio, Please Wait...")
        self.missingCover = Text(Point(400,250), "Missing album cover")
        #self.base_dir = os.path.dirname(__file__)
        #base_dir = os.path.join(self.base_dir, "AudioFiles")
        self.base_dir = base
        
                
            
        self.goop = os.path.join(self.base_dir, "AudioFiles/")
        #print(self.base_dir)
        a = [i[:len(i)-4] for i in os.listdir(path=self.goop) if i[len(i)-4:] == ".wav"]
        #print(a)
        temp = ""
        if not os.path.exists(self.base_dir+"/aboutMe.txt"):
            holdOn = open(self.base_dir+"/aboutMe.txt", "w")
            holdOn.write("Write Bio Here")
            holdOn.close()
        with open(self.base_dir+"/aboutMe.txt", "r") as j:
            temp = j.read()
            
        self.covers = {}
        for i in range(len(a)):
            self.covers[a[i].split("_")[1]] = a[i].split("_")[0]
            a[i] = a[i].split("_")[1]
            
        
        
        self.bio = scrollBox(self.win, Point(100,300), 20,20)
        self.bio.draw(self.win)
        self.bio.setText(temp)
        try:
            self.musicSelection = Dropmenu(self.win, Point(400,50), a[0], a, self.updateSong)
            self.musicSelection.draw(self.win)
            self.vis = None
            self.updateSong(a[0])
            
        except IndexError:
            self.win.close()
            print("No \".wav\" Files in \"AudioFiles\" Folder")
            
        

    def updateSong(self,path):
        
        if self.vis != None:
            self.vis.con = False
            for i in self.vis.rex:
                i[0].undraw()
            del self.vis
            try:
                self.albumPic.undraw()
            except:
                self.missingCover.undraw()

                
            
        try:
            base_dir = os.path.join(self.base_dir, "AlbumCovers/")
            self.albumPic = Image(Point(400,250), base_dir+self.covers[path]+".png")
            self.albumPic.draw(self.win)
        except:
            self.missingCover.draw(self.win)
        path = self.goop+self.covers[path]+"_"+path+".wav"
        self.loading.draw(self.win)
        self.vis = vis.visualizer(self.win, self.test, self.play, path, 100)
        self.loading.undraw()


        
def excepthook(*exc_info):
    tb = "".join(traceback.format_exception(*exc_info))
    root = tk.Tk()
    root.withdraw()  # Hides the root window.
    tkinter.messagebox.showinfo(title="Error", message=tb)

def get_dir():
    base_dir = None
    if getattr(sys, 'frozen', False):
        
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = str(os.path.dirname(__file__))
    if not os.path.exists(base_dir+"/AudioFiles"):
        temp = base_dir.split("/")
        temp2 = ""
        for i in range(len(temp)-3):
            temp2 += temp[i] + "/"
        base_dir = temp2
    return base_dir


def main():

    sys.excepthook = excepthook
    base_dir = get_dir()
    music = MusicPortfolio(base_dir)
    if music.win.closed:
        return 0
        
    m = music.win.getMouse()
    
    while True:
        if music.play.isClicked(m):
            music.vis.changeY()

        if music.test.isClicked(m):
            print("toodles")

        if music.updateBio.isClicked(m):
            with open("aboutMe.txt", "w") as j:
                j.write(music.bio.getText())

        

        
        m = music.win.getMouse()


if __name__ == "__main__":
    main()

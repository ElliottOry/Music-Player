from graphics import*
import time
import math



def visual(win):
    points = []
    size = 100
    #distance = math.sqrt(pow((size-(size*math.cos((math.pi)/180))),2)+pow((-(size*math.sin((math.pi)/180))),2))
    scalar = 4
    nums = []
    num2= []
    for i in range(360):
        num2.append(i)
        p1 = Point(100*(pow(math.cos(i*((math.pi*scalar)/180)),2)*math.sin(i*((math.pi)/180)))+100, 100+pow(math.cos(i*((math.pi*scalar)/180)),2)*math.cos(i*((math.pi)/180))*100)
        p2 = Point(100*(pow(math.cos((i+1)*((math.pi*scalar)/180)),2)*math.sin((i+1)*((math.pi)/180)))+100, 100+pow(math.cos((i+1)*((math.pi*scalar)/180)),2)*math.cos((i+1)*((math.pi)/180))*100)
        points.append((Line(p1,p2), i))
        points[i][0].draw(win)
    #points = list(map(lambda x: makePoints(x, win), nums))
    time.sleep(2)
    points = list(map(lambda x: makeNewPoints(num2, win, x), points))
    

def makePoints(num, win):
    i = num
    scalar = 100
    p1 = Point(100*(pow(math.cos(i*((math.pi*scalar)/180)),2)*math.sin(i*((math.pi)/180)))+100, 100+pow(math.cos(i*((math.pi*scalar)/180)),2)*math.cos(i*((math.pi)/180))*100)
    p2 = Point(100*(pow(math.cos((i+1)*((math.pi*scalar)/180)),2)*math.sin((i+1)*((math.pi)/180)))+100, 100+pow(math.cos((i+1)*((math.pi*scalar)/180)),2)*math.cos((i+1)*((math.pi)/180))*100)
    l = Line(p1,p2)
    l.draw(win)
    return l

def makeNewPoints(num, win, li):
    i = li[1]
    scalar = 10
    li[0].p1.x = 100*(pow(math.cos(i*((math.pi*scalar)/180)),2)*math.sin(i*((math.pi)/180)))+100
    li[0].p1.y = 100+pow(math.cos(i*((math.pi*scalar)/180)),2)*math.cos(i*((math.pi)/180))*100
    li[0].p2.x = 100*(pow(math.cos((i+1)*((math.pi*scalar)/180)),2)*math.sin((i+1)*((math.pi)/180)))+100
    li[0].p2.y = 100+pow(math.cos((i+1)*((math.pi*scalar)/180)),2)*math.cos((i+1)*((math.pi)/180))*100
    #x[0].p2.y = y[x[1]] if y[x[1]]-10 < y[x[1]] < y[x[1]]+10 else x[0].p2.y
    #options = x[0].config
    #options["fill"] = color[x[1]]
        
    #x[0].canvas.itemconfig(x[0].id, options)
        
    if not li[0].canvas.isClosed():
        li[0].canvas.delete(li[0].id)
        li[0].canvas.delItem(li[0])
    li[0].canvas = None
    li[0].id = None
    li[0].canvas = win
    li[0].id = li[0]._draw(win, li[0].config)
    win.addItem(li[0])
    return li
    


def main():
    win = GraphWin("polar graph", 800, 600)
    win.setBackground("White")
    visual(win)
    
    


if __name__ == "__main__":
    main()

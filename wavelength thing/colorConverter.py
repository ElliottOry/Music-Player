import math

def waveLengthToRGB(Wavelength):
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

def main():
    out = waveLengthToRGB(781)
    new = [out]
    print(new)

if __name__ == "__main__":
    main()

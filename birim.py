import tkinter as tk
def hesapla():
    derece=float(ekran1.get())
    f=((derece/100)*180)+32
    ekran2.insert(0,f)
def hesaplak():
    fahrenayt=float(ekran1.get())
    f=((fahrenayt-32)*5/9)
    ekran2.insert(0,f)
def hesaplakı():
    kelvin=float(ekran1.get())
    f=(kelvin+273.15)
    ekran2.insert(0,f)
pencere=tk.Tk()
pencere.title("birim dönüştürücü")
pencere.config(bg="red")
pencere.geometry("1200x1200")
label1=tk.Label(pencere,text="dönüştürelecek değer")
label1.pack()
ekran1=tk.Entry(pencere)
ekran1.pack()
ekran2=tk.Entry(pencere)
ekran2.pack()
buton1=tk.Button(pencere,text="dönüştür",command=lambda:hesapla())
buton1.pack()
buton2=tk.Button(pencere,text="dönüştürmek",command=lambda:hesaplak())
buton2.pack()
buton3=tk.Button(pencere,text="dönüştürmelik",command=lambda:hesaplakı())
buton3.pack()
pencere.mainloop()


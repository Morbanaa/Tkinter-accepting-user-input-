from tkinter import *

class MyGui():
    def __init__(self):
        self.window = Tk()
        
        self.entry = Entry(self.window,
                      font=("arial",50),
                      fg="green",
                      bg="black")
        
        self.entry.pack(side = LEFT)

        self.submit_button = Button(self.window,text="submit",command=self.submit)
        self.submit_button.pack(side=RIGHT)

        self.delete_button = Button(self.window,text="delete",command=self.delete)
        self.delete_button.pack(side=RIGHT)

        self.back_button = Button(self.window,text="back_space",command=self.back)
        self.back_button.pack(side=RIGHT)

        self.window.mainloop()

    def submit(self):
        username = self.entry.get()
        print(f"Hello {username}")
         
    def delete(self):
        self.entry.delete(0,END)

    def back(self):
        self.entry.delete(len(self.entry.get())-1,END)

def main():
    my_gui = MyGui()
    
if __name__ == "__main__":
    main()
     

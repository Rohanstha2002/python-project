from tkinter import *
from tkinter import ttk

class TODO:
    def __init__(self, root):
        self.root = root
        self.root.title('TO-DO-LIST')
        self.root.geometry('650x410+300+150')
        self.label = Label(self.root, text='TO-DO-LIST', 
                           font=('Arial', 25, 'bold'), width=10, bd=5, bg='orange', fg='black')
        self.label.pack(side='top', fill=BOTH)   

        self.label2 = Label(self.root, text='ADD TASK', 
                            font=('Arial', 15, 'bold'), width=10, bd=5, bg='grey', fg='black')
        self.label2.place(x=40, y=55)   

        self.label3 = Label(self.root, text='Task', 
                            font=('Arial', 15, 'bold'), width=10, bd=5, bg='grey', fg='black')
        self.label3.place(x=320, y=55)

        self.main_text = Listbox(self.root, height=15, bd=5, width=50,font=('Arial', 15, 'bold'))
        self.main_text.place(x=320, y=100)   

        self.text = Text(self.root, bd=5, height=2, width=30)
        self.text.place(x=40, y=100)

        # ADD TASK
        def add():
            content = self.text.get(1.0, END).strip()
            if content:
                self.main_text.insert(END, content)
                with open('data.txt', 'a') as file:
                    file.write(content + '\n')
                self.text.delete(1.0, END)

        def delete():
            selected = self.main_text.curselection()
            if selected:
                content = self.main_text.get(selected)
                self.main_text.delete(selected)
                with open('data.txt', 'r') as file:
                    lines = file.readlines()
                with open('data.txt', 'w') as file:
                    for line in lines:
                        if line.strip() != content:
                            file.write(line)

        with open('data.txt', 'r') as file:
            read = file.readlines()
            for i in read:
                ready = i.strip()
                self.main_text.insert(END, ready)

        self.button = Button(self.root, text="Add", width=20, bd=5, bg='grey', command=add)
        self.button.place(x=30, y=280)

        self.button2 = Button(self.root, text="Delete", width=20, bd=5, bg='grey', command=delete)
        self.button2.place(x=150, y=280)

def main():
    root = Tk()
    ui = TODO(root)
    root.mainloop()

if __name__ == "__main__":
    main()

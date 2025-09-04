import tkinter as tk
import pandas as pd
from tkinter import *
name_list=["Riya Sharma","Arjun Mehta","Kavya Singh","Rahul Verma","Priya Nair","Aniket Joshi","Sneha Kapoor","Devansh Gupta","Meera Iyer","Aman Tiwari"]
mob_list=["9876543210","8765432109","7654321098","6543210987","9123456780","9988776655","8899776655","9090909090","9191919191","9292929292"]
em_list=["riya.sharma@example.com","arjun.mehta@example.com","kavya.singh@example.com","rahul.verma@example.com","priya.nair@example.com","aniket.joshi@example.com","sneha.kapoor@example.com","devansh.gupta@example.com","meera.iyer@example.com","aman.tiwari@example.com"]
count=0
root=tk.Tk()
root.title("Mini Contact Book")
root.geometry("600x500")
label=tk.Label(root,text="")
label.pack()
def new_contact():
    new=tk.Toplevel(root)
    new.title("ADD CONTACT")
    new.geometry("600x500")
    def root_window():
        new.destroy()
    tk.Button(new,text="Go back",command=root_window).pack()
    tk.Label(new,text="Enter name:").pack()
    name_entry=tk.Entry(new)
    name_entry.pack()
    def name():
        name=name_entry.get()
        name_list.append(name)
        tk.Label(new,text="Enter mobile number:").pack()
        mob_entry=tk.Entry(new)
        mob_entry.pack()
        def mobile():
            mob=mob_entry.get()
            mob_list.append(mob)
            tk.Label(new,text="Enter Email ID:").pack()
            em_entry=tk.Entry(new)
            em_entry.pack()
            def email():
                em=em_entry.get()
                em_list.append(em)
                new.destroy()
            tk.Button(new, text="Enter",command=email).pack()
        tk.Button(new, text="Enter",command=mobile).pack()
    tk.Button(new, text="Enter",command=name).pack()
tk.Button(root, text="New Contact",command=new_contact,font=("Arial", 14, "bold"),bg="lightblue", fg="black").pack(pady=10)
def table():
    root.destroy()
    dict_contact={'Name':name_list,'Mobile Number':mob_list,'Emails':em_list}
    df=pd.DataFrame(dict_contact)
    df.index = range(1, len(df) + 1)
    print(df)
def search():
    search=tk.Toplevel(root)
    search.title("SEARCH")
    search.geometry("600x500")
    def root_window():
        search.destroy()
    tk.Button(search,text="Go back",command=root_window).pack()
    tk.Label(search,text="Enter the name:").pack()
    namesearch=tk.Entry(search)
    namesearch.pack()
    def se():
        name_search=namesearch.get()
        if name_search in name_list:
            tk.Label(search,text="The Name is present in the contact book").pack()
            ind=name_list.index(name_search)
            tk.Label(search,text="Number:").pack()
            tk.Label(search,text=mob_list[ind]).pack()
            tk.Label(search,text="Email:").pack()
            tk.Label(search,text=em_list[ind]).pack()
        else:
            tk.Label(search,text="The name is not present in the contact book").pack()
    tk.Button(search, text="Search",command=se).pack()
tk.Button(root, text="Search",command=search,font=("Arial", 14, "bold"),bg="lightblue", fg="black").pack(pady=10)
def console():
        root.destroy()
tk.Button(root,text="Table",command=table,font=("Arial", 14, "bold"),bg="lightblue", fg="black").pack(pady=10)
tk.Button(root,text="Go back",command=console,font=("Arial", 14, "bold"),bg="lightblue", fg="black").pack(pady=10)
root.mainloop()
dict_contact={'Name':name_list,'Mobile Number':mob_list,'Emails':em_list}
df=pd.DataFrame(dict_contact)
df.to_csv("Contact.csv", index=False)


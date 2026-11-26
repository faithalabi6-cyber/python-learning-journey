# def add_task(tasks,title):
#     clean_title = title.strip()
#     if not clean_title:
#         #title.append(tasks)
#        # tasks.append(title)
#         return title


# def mark_done(tasks, index):
#     pass


# def remove_task(tasks, index):
#     pass


# def count_remaining(tasks):
#     pass

import tkinter as tk

window = tk.Tk()
window.title("My To-Do-List")
window.geometry("500x300")
# window.columnconfigure(0, weight=1)
# window.columnconfigure(1, weight=1)


tasks = []
def add_task(tasks, title):
    clean_title = title.strip()
    if clean_title:
        tasks.append({"title":title.strip(),"done":False})

def mark_done(tasks, index):
    index = int(index)
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True


def print_task(tasks):
    if not tasks:
        print("No tasks in the list")
        return
    for index, task in enumerate(tasks):
        if task["done"]:
            print(f"{index}:{task['title']}[Done]")
        else:
            print(f"{index}:{task['title']}[Not done]")



def remove_task(tasks,index):
    index = int(index)
    if 0 <= index < len(tasks):
        tasks.pop(index)
       # del task([index])

def count_remaining(tasks):
    remaining = 0
    for task in  tasks:
        if not task["done"]:
            remaining += 1
    return remaining
# add_task(tasks, "study")
# add_task(tasks, "cook")
# print_task(tasks)

# mark_done(tasks,0)
# print_task(tasks)
# print(count_remaining(tasks))

# remove_task(tasks, 1)
# print_task(tasks)

label = tk.Label(window,text="My Daily Tasks" ,
                 font=("Arial", 24))



label.grid(row=0, column=0, columnspan=2, pady=10)
entry = tk.Entry(window)
entry.grid(row=1,column=0, padx=10, pady=10, sticky="w")






listbox = tk.Listbox(window)
listbox.grid(row=2, column=0, columnspan=2, ipady=2, padx=10, pady=10)

remaining_label = tk.Label(window, text="Remaining Tasks: 0")
remaining_label.grid(row=4,column=0, columnspan=2, ipady=2, pady=10)


def display_tasks():
    listbox.delete(0, tk.END)
    for index, task in enumerate(tasks):
        if task["done"]:
            checkbox = "☑"
        else:
            checkbox = "☐"
        listbox.insert(tk.END,f"{index + 1}. {task['title']}{checkbox}")    


def add_task_gui():
    title = entry.get()
    add_task(tasks,title)
    display_tasks()
    update_remaining()
    entry.delete(0, tk.END)




   
add_button = tk.Button(window, text="Add Task",
                    command=add_task_gui)


add_button.grid(row=1,column=1,padx=10, pady=10)


def mark_done_gui():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        mark_done(tasks, index)
        display_tasks()
        update_remaining()

mark_button = tk.Button(window, text="Mark Done",
                   command=mark_done_gui)

mark_button.grid(row=3,column=0, padx=10, pady=10)



def remove_task_gui():
    selected = listbox.curselection()
    if selected:
        index = selected[0]

        remove_task(tasks, index)
        display_tasks()
        update_remaining()


remove_button = tk.Button(window, text="Remove Task",
                  command=remove_task_gui)


remove_button.grid(row=3, column=1)


def update_remaining():
    remaining_label.config(text= f"Remaining Tasks: {count_remaining(tasks)}")

    remaining = count_remaining(tasks)
    #remaining_label.pack()


# def add_item():
#     global add
#     add += 1
#     label1.config(text=add)

# label1 = tk.Label(window, text="Welcome!",
#                  font=("Arial", 25),
#                  fg="purple",
#                 bg="#FFFFFF",
#                 padx=20, pady=10
#                 )
# label1.pack()


# button = tk.Button(window, text="Add 1",
#                 command="add_item")


# entry = tk.Entry(window)


# button.pack()

# def mark():
#     name = entry.get()
#     label2.config(text="Done" +  name)

# entry = tk.Entry(window)
# entry.pack()

# button = tk.Button(window, text="Mark",
#                    command=mark)

# button.pack()



# def double():
#     number = int(entry.get())
#     label1.config(text=number * 2)

# entry = tk.Entry(window)
# entry.pack()

# button = tk.Button(window, text="Double",
#                    command=double)

# button.pack()
# label1 = tk.Label(window)
# label1.pack()




# label2 = tk.Label(window, text="Add task",
#                    font=("Arial", 20),
#                     fg="green",
#                     bg="#FFFFFF",
#                     padx=20, pady=10
#                   )



# label2.pack()
# entry.pack()

window.mainloop()



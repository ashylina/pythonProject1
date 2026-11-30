import customtkinter as ctk
import json
import os

# 1. 主题和颜色
ctk.set_appearance_mode("Light")  # 模式跟随系统
ctk.set_default_color_theme("dark-blue")  # 主题色

# 2. 主窗口
app = ctk.CTk()
app.title("Ashylina's To-Do List")  # 窗口标题
app.geometry("400x600")  # 窗口大小

# 3. 添加一个简单的欢迎标签（Label）
welcome_label = ctk.CTkLabel(app, text="Welcome！", font=("Arial", 20))
welcome_label.pack(pady=20)  # pady上下留白

# 5. 顶部标 签
title_label = ctk.CTkLabel(app, text="MY TO-DO LIST",
                           font=("Arial", 20, "bold"),
                           text_color="#1E3A1E")
title_label.pack(pady=(20, 10))

# 输入框
task_entry = ctk.CTkEntry(app, width=300, height=40,
                          placeholder_text="Enter a Task",
                          corner_radius=40, )
task_entry.pack(pady=20)
# 创建栏目(背景板
task_list_frame = ctk.CTkScrollableFrame(app, width=10, height=10, fg_color="#E8F0DC", corner_radius=30)
task_list_frame.pack(pady=10, fill="both", expand=True)

# 数据读取与储存
DATA_FILE = "data.json"


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    return []


# 保存
def save_data():
    current_tasks = []
    for card in task_list_frame.winfo_children():
        label = card.winfo_children()[0]
        text = label.cget("text").replace("·", "")
        current_tasks.append(text)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(current_tasks, f, ensure_ascii=False, indent=4)

# 定义按钮后的执行函数


task_labels = []


# 标签
def newtask_labels(task_text):
    task_card = ctk.CTkFrame(task_list_frame, fg_color="#B8C9A0", corner_radius=10, width=330, height=40)
    task_card.pack_propagate(False)
    task_card.grid(row=len(task_labels), column=0, padx=10, pady=10, sticky="ew")
    # 标签显示
    label = ctk.CTkLabel(task_card, text="· " + task_text, font=("Arial", 20), anchor="w")
    label.pack(side=ctk.LEFT, pady=10)

    # ask_labels.append(label)
    def delete_task():
        task_card.destroy()
        save_data()
    del_btn = ctk.CTkButton(
      task_card, text="删除", width=50, height=25,
      fg_color="#FFFFFF",
      hover_color="#C0393B", command=delete_task
     )
    del_btn.pack(side="right", padx=10, pady=10,)


def add_task():
    task_text = task_entry.get()  # 输入内容后
    # 若不为空
    if task_text != "":
        newtask_labels(task_text)
        save_data()
        task_entry.delete(0, "end")


# 按钮设置
add_button = ctk.CTkButton(app,
                           text="Add Task",
                           width=150, height=40,
                           font=("Arial", 20, "bold"),
                           fg_color="#4A6B6A",
                           command=add_task)
# 添加按钮
add_button.pack(pady=20)

# loading
old_tasks = load_data()
for t in old_tasks:
    newtask_labels(t)

app.mainloop()  # 循环

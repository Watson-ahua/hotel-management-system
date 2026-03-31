# 这是一个简单的命令行记事本

print("欢迎使用我的记事本！")

# 获取用户输入
note = input("请输入你要记录的内容，按回车结束：")

# 将内容写入文件
with open("my_notes.txt", "a", encoding="utf-8") as file:
    file.write(note + "\n")  # \n 表示换行

print("记录已保存！")
print("-" * 20)  # 打印一条分割线

# 读取并显示所有记录
print("你的所有记录如下：")
with open("my_notes.txt", "r", encoding="utf-8") as file:
    all_notes = file.read()
    print(all_notes)

print("记事本运行结束。")

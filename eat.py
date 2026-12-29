import random

foods = ["黄焖鸡", "麻辣烫", "兰州拉面", "沙县小吃", "炸鸡汉堡", "炒饭", "饺子", "螺蛳粉"]

while True:
    result = random.choice(foods)
    print("🐉 今天吃：", result)
    answer = input("满意吗？满意输入 y，不满意直接按回车重抽：")
    if answer == "y":
        print("好，就吃", result, "！")
        break

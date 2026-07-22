'''
name=input("请输入你的姓名：")

print("你的姓名是："+name+"你好,欢迎学习python!")

age=int(input("请输入你的年龄："))
print("你明年的年龄是：",age+1,"岁")

job={"HW":"硬件工程师","ME":"机械工程师"}

print(job["HW"],job["ME"])



age=int(input("请输入你的工龄："))
print("你的工龄是",age,"岁")

name=input("请输入你的姓名：");
#age=int(input("请输入你的工龄："));
#city=input("请输入你居住的城市：")

print(f"你的姓名是：{name}")
#print(f"你明年的年龄是：{age+5}岁")
#print(f"你居住的城市是：{city}")


import random

secret=random.randint(1,8);

cishu=3;
while(cishu>0):
    cishu=cishu-1;
    temp = input("不妨猜一下我心目中想的数字：")
    guess= int(temp);
    if secret == guess:
        print("你猜对了，你是我心中的蛔虫吗？")
        print("猜中了，也没有奖励！")
        break;
    if guess > secret:
        print("大了！")
        if(cishu==2):
            print("还要2次机会!")
        if(cishu==1):
            print("还要1次机会!")
        if(cishu==0):
            print("没有机会了！")
    else:
        print("小了！")
        if(cishu==2):
            print("还要2次机会!")
        if(cishu==1):
            print("还要1次机会!")
        if(cishu==0):
            print("没有机会了！")
print("*"*30)
print("游戏结束！")


#############################################################

temp=input("请输入你的考试成绩：")
score=int(temp)
if(score>=0 and score<=100):
    if(score>=90 and score<=100):
        print("你的成绩等级为:A")
    if(score>=80 and score<90):
        print("你的成绩等级为:B")
    if(score>=60 and score<80):
        print("你的成绩等级为:C")
    if(score<60):
        print("你的成绩等级为:D")
else:
    print("请输入正确的成绩！")
    temp=input("请输入你的考试成绩：")
    score=int(temp)
    if(score>=90 and score<=100):
        print("你的成绩等级为:A")
    if(score>=80 and score<90):
        print("你的成绩等级为:B")
    if(score>=60 and score<80):
        print("你的成绩等级为:C")
    if(score<60):
        print("你的成绩等级为:D")


#############################################################

temp=input("请输入你的考试成绩：")
score=int(temp)
while(1):
    if(score>=90 and score<=100):
        print("你的成绩等级为:A")
        break;
    if(score>=80 and score<90):
        print("你的成绩等级为:B")
        break;
    if(score>=60 and score<80):
        print("你的成绩等级为:C")
        break;
    if(score<60):
        print("你的成绩等级为:D")
        break;
    temp=input("请重新输入你的考试成绩：")
    score=int(temp)

#############################################################

print("****简易计算器系统****")
operate=input("请输入你要计算的类型+、-、*、/\n")
number1=float(input("请输入计算的第一个数："))
number2=float(input("请输入计算的第二个数："))
#answer=0
if(operate =="+"):
    answer=number1+number2;
elif(operate =="-"):
    answer=number1-number2;
elif(operate =="*"):
    answer=number1*number2;
elif(operate =="/"):
    if(number2==0):
        print("除数不能为0,请重新输入除数！")
        number2=int(input("请输入计算的第二个数："))
        answer=float(number1/number2);
    else:
        answer=float(number1/number2);
print("计算结果是:",answer)



#############################################################

#for 变量 in 可迭代对象
#   循环体代码

#1、从可迭代对象中取第一个元素赋给变量
#2、执行循环体代码
#3、再取第二个元素

#遍历字符串
ch="hello"
for i in ch:
    print(i)

#遍历列表
fruit=["苹果","橘子","香蕉","梨子","菠萝"]
for i in fruit:
    print(f"我爱吃{i}")


#配合range来重复循环次数
for i in range(5):
    print("hello")


#计算n的累加算法
n=int(input("请输入你要累加的数字:\n"))
sum=0;
i=0;
for c in range(n):
    i=i+1;
    sum=sum+i;
print(f"{n}的累加和为:",sum);


#计算n的阶乘算法
n=int(input("请输入你要计算阶乘的数字:\n"))
sum=1;
i=1;
for c in range(n-1):
    i=i+1;
    sum=sum*i;
print(f"{n}的阶乘为:",sum);


#############################################################


student=["小明","小李","小红","小张","老王"]
socre=["50","60","70","80","90"]
for i in range(5):
    print(student[i]+"的成绩是"+socre[i])

    
number=int(input("请你输入打印的数字:\n"))

for i in range(number+1):
    print("*"*i)

number=int(input("请你输入打印的数字:\n"))

for i in range(number+1):
    print(number-i)


number=int(input("请你输入打印的数字:\n"))

for i in range(number+1):
    print("*"*(number-i))

'''
# number=input("请你输入打印的数字:\n")
# #i=1
# num= int(number)
# for i in range(num+1):
#     print(f"{num-i}*{num}={(num-i)*num}\t")

# from datetime import datetime
# now =datetime.now()
# print(now)




#############################################################

#格式化输出3种输出方式

##第一种：f表达格式输出（最推荐使用的格式）
# print(f"年龄是{age}，姓名是{name}");
# age1=int(input("请输入你的年龄："))
# name1=(input("请输入你的姓名："))
# print(f"年龄是{age1}，姓名是{name1}");


'''
#第二种：使用% 
name="Jay"
age=22
pro="teacher"

print("年龄是%d，姓名是%s"%(age,name));
print("年龄是%d，姓名是%s"%(age,name));
print("职业是%s"%pro);

'''

'''
#第三种：使用.format()格式化输出
name="Jay"
age=22
pro="teacher"
num=123

print("职业是{}".format(pro));
print("编号是{}".format(num));
print("年龄是{}，姓名是{}".format(19,"Tom"));
'''



# name=input("请输入你的姓名：");
# num=int(input("请输入你的学号："))
# store=int(input("请输入你的分数："))

#第一种 f格式输出
#print(f"你的姓名是{name}，你的学号是{num}，你的分数是{store}")

#第二种 %格式输出
#print("你的姓名是%s，你的学号是%d，你的分数是%d"%(name,num,store))

#第三种 .farmat()格式输出
# print("你的姓名是{}，你的学号是{}，你的分数是{}".format(name,num,store))

#############################################################

#生成一个100的列表
# a=list(range(1,100))

# b=[23,12,44,"434",134]
# print(a)

# import random

# score=[random.randint(50,100) for _ in range(30)]
# #score=[random.uniform(50,100) for _ in range(30)]
# print("50个随机成绩是:"+str(score))
# print("50个成绩最大是:"+str(max(score)))
# print("50个成绩最小是:"+str(min(score)))



#############################################################
#提示用户输入数字，判断奇偶数
#任务描述:
#编写一个程序，实现以下功能:
#1.提示用户输入一个整数#
#2.判断这个数字是正数、负数还是零
#3.判断这个数字是奇数还是偶数
#4.判断这个数字是否在0到100之间(包含0和100)
#5.根据以上判断，输出详细的分析结果

#要求:
#使用if-else或if-elif-else语句
#-使用比较运算符和逻辑运算符#
#输出格式要清晰美观
#添加适当的注释

# number=int(input("请输入一个数字："))
# if(number!=0):
#     if(number%2==0):
#         print("输入的数字是偶数")
#         if(number<0):
#             print("输入的数字是负数")
#         if(number>0):
#             print("输入的数字是正数")
#             if(0<=number<=100):
#                 print("输入的数字在1~100")
#             if(100<number):
#                 print("输入的数字在大于100")
#     elif(number%2==1):
#         print("输入的数字是奇数")
#         if(number<0):
#             print("输入的数字是负数")
#         if(number>0):
#             print("输入的数字是正数")
#             if(0<=number<=100):
#                 print("输入的数字在1~100")
#             if(100<number):
#                 print("输入的数字在大于100")
# else:
#     print("输入的数字是0")

#判断正负
# if(number==0):
#     print("输入的数字是0")
# elif(number>0):
#     print("输入的数字是正数")
# else:
#     print("输入的数字是负数")

# #判断奇偶
# if(number%2==0):
#     print("输入的数字是偶数")
# else:
#     print("输入的数字是奇数")

# if(0<=number<=100):
#     print("输入的数字在1~100")
# else:
#     print("输入的数字不在1~100")


#############################################################


# '''
# 一、猜年龄小游戏，有三点需求
# 1.允许用户最多尝试3次
# 2.每尝试3次后，如果还没猜对，就问用户是否还想继续玩，如果回答Y或y，就继续让其猜3次，以此往复，如果回答N或n，就退出程序
# 3.如何猜对了，就直接退出
# '''

# '''
# import random
# age=int(input("请输入你的年龄：\n"))
# num = random.randint(70, 73)
# i=2
# while(i>0):
#     if(age==72):
#         print(f"你的年龄是：{age}")
#         break;
#     else:
#         i=i-1;
#         age=int(input("请重新输入你的年龄：\n"))
#         if(age==72):
#             print(f"你的年龄是：{age}")
#             break;
#         if(i==0):
#             answer=input("请问是否还需要继续输入年龄：回答Y/N\n")
#             if(answer=="Y" or answer=="y"):
#                 i=3;
#                 continue;
#             if(answer=="N" or answer=="n"):
#                  print("游戏结束！")
# '''

#############################################################

# '''
# 二、小王身高1.75，体重80.5kg。请根据BMI公式(体重除以身高的平方)帮小王计算他的BMI指数，并根据BMI指数:
# 低于18.5    过轻
# 18.5-25:    正常
# 25-28:      过重
# 28-32:      肥胖
# 高于32:     严重肥胖
# 用if-elif判断并打印结果
# '''
# weight=float(input("请输入你的体重:单位Kg\n"))
# height=float(input("请输入你的身高:单位cm\n"))/100;
# bmi=weight/(height*height)

# if(bmi<18.5):
#     print(f"你的BMi为:{bmi}\t健康程度为:过轻")
# elif(bmi>=18.5 and bmi<25):
#     print(f"你的BMi为:{bmi}\t你的健康程度为:正常")
# elif(bmi>=25 and bmi<28):
#     print(f"你的BMi为:{bmi}\t你的健康程度为:过重")
# elif(bmi>=28 and bmi<32):
#     print(f"你的BMi为:{bmi}\t你的健康程度为:肥胖")
# else:
#     print(f"你的BMi为:{bmi}\t你的健康程度为:严重肥胖")



#############################################################
# 练习作业功能:
# #1.提示用户输入学生的姓名和三科成绩(数学、语文、英语)
# #2.计算总分和平均分
# #3.根据平均分判断等级:
# 90分及以上:优秀
# 80-89分:良好
# 70-79分:中等
# 60-69分:及格
# 60分以下:不及格
# #4.判断每科是否及格(大于等于60分)
# #5.输出格式化的成绩单，包括:
# 学生姓名
# 各科成绩
# 总分和平均分
# 等级评定
# 每科的及格情况
# 要求:
# 使用if-elif-else语句进行等级判断使用嵌套条件或逻辑运算符判断每科及格情况
# 平均分保留两位小数
#输出格式要清晰，可以使用分隔线#

# name=input("请输入学生姓名：")
# while(1):
#     if('\u4e00'<=name<='\u9fff'):
# #        print(f"数学成绩是:{math_score}")
#         break
#     print("你输入的名字不合法！")
#     name=(input("请重新输入你的名字："))


# math_score=int(input("请输入学生数学成绩："))
# while(1):
#     if(0<=math_score<=100):
# #        print(f"数学成绩是:{math_score}")
#         break
#     print("你输入的数学成绩不合法！")
#     math_score=int(input("请重新输入你的数学考试成绩："))


# chlish_score=int(input("请输入学生语文成绩："))
# while(1):
#     if(0<=chlish_score<=100):
# #        print(f"数学成绩是:{chlish_score}")
#         break
#     print("你输入的语文成绩不合法！")
#     chlish_score=int(input("请重新输入你的语文考试成绩："))


# english_score=int(input("请输入学生英语成绩："))
# while(1):
#     if(0<=english_score<=100):
# #        print(f"英语成绩是:{english_score}")
#         break
#     print("你输入的英语成绩不合法！")
#     english_score=int(input("请重新输入你的英语考试成绩："))


# eve_score=(math_score+chlish_score+english_score)/3
# sum_score=math_score+chlish_score+english_score

# #打印学生信息函数


# print(f"学生姓名是:{name}\t数学成绩是:{math_score}\t语文成绩是:{chlish_score}\t英语成绩是:{english_score}\t总分是:{sum_score}\t平均成绩是:{eve_score:.2f}")
# # print("平均成绩是:%.2f"%(eve_score))
    


# if(100>=eve_score>=90):
#     print("成绩等级为：优秀")
# elif(80<=eve_score<89):
#     print("成绩等级为：良好")
# elif(70<=eve_score<79):
#     print("成绩等级为：中等")
# elif(60<=eve_score<70):
#     print("成绩等级为：及格")
# else:
#     print("成绩等级为：不及格")


# if(100>=math_score>=60):
#     print("数学成绩：合格")
# else:
#     print("数学成绩：不合格")


# if(100>=chlish_score>=60):
#     print("语文成绩：合格")
# else:
#     print("语文成绩：不合格")    


# if(100>=english_score>=60):
#     print("英语成绩：合格")
# else:
#     print("英语成绩：不合格")    

#############################################################



# temp=input("请输入你的考试成绩：")
# score=int(temp)
# if(score>=0 and score<=100):
#     if(score>=90 and score<=100):
#         print("你的成绩等级为:A")
#     if(score>=80 and score<90):
#         print("你的成绩等级为:B")
#     if(score>=60 and score<80):
#         print("你的成绩等级为:C")
#     if(score<60):
#         print("你的成绩等级为:D")
# else:
#     print("请输入正确的成绩！")
#     temp=input("请输入你的考试成绩：")
#     score=int(temp)
#     if(score>=90 and score<=100):
#         print("你的成绩等级为:A")
#     if(score>=80 and score<90):
#         print("你的成绩等级为:B")
#     if(score>=60 and score<80):
#         print("你的成绩等级为:C")
#     if(score<60):
#         print("你的成绩等级为:D")



# temp=input("请输入你的考试成绩：")
# score=int(temp)
# while(1):
#     if(score>=90 and score<=100):
#         print("你的成绩等级为:A")
#         break;
#     if(score>=80 and score<90):
#         print("你的成绩等级为:B")
#         break;
#     if(score>=60 and score<80):
#         print("你的成绩等级为:C")
#         break;
#     if(score<60):
#         print("你的成绩等级为:D")
#         break;
#     temp=input("请重新输入你的考试成绩：")
#     score=int(temp)



#############################################################

# 任务描述:
# 编写一个程序，实现以下功能:
# 1.提示用户输入一个正整数n
# 2.使用while循环计算1到n的所有整数的和
# 3.使用while循环计算1到n的所有偶数的和
# 4.使用while循环计算1到n的所有奇数的和
# 5.输出三个计算结果
# 要求:
# 使用while循环
# 注意循环条件的设置，避免无限循环
# 使用取余运算符(%)判断奇偶数
# 添加适当的注释说明
# 示例:如果输入n=10，应该输出:
# 1到10的和:55
# 1到10的偶数和:30
# 1到10的奇数和:25

# number=(input("请输入一个正整数："))
# while(1):
#     if(number.isdigit() and int(number)>0):#输入的是数字，并且数字大于0
#         break
#     else:
#         print("你输入的数字不合法！")
#         number=input("请重新输入一个正整数：")

# n_number=eve_number=odd_number=int(number)


# #计算累加和
# sum=0;
# while(0<n_number):
#     sum=n_number+sum;
#     n_number=n_number-1;
# print(f"计算累加和为:{sum}")

# # 计算累偶数加和
# eve_sum=0;
# while(0<eve_number):
#     if(eve_number%2==0):
#         eve_num=eve_number;
#         eve_sum=eve_num+eve_sum;
#     eve_number=eve_number-1;

# print(f"计算累偶数加和为:{eve_sum}")


# #计算累奇数加和
# odd_sum=0;
# while(0<odd_number):
#     if(odd_number%2==1):
#         odd_num=odd_number;
#         odd_sum=odd_num+odd_sum;
#     odd_number=odd_number-1;

# print(f"计算累奇数加和为:{odd_sum}")

#############################################################


# 任务描述:
# 编写一个程序，实现以下功能:
# 1.使用for循环和range()函数打印1到20的所有数字
# 2.使用for循环和range()函数打印1到20的所有偶数
# 3.使用for循环和range()函数打印1到20的所有奇数
# 4.使用for循环和range()函数倒序打印20到1
# 5.使用for循环计算1到10的乘积(阶乘)
# 6.使用for循环遍历一个字符串，统计其中某个字符出现的次数
# (提示:可以让用户输入一个字符串和一个要查找的字符)
# 要求:
# 使用for循环和range()函数
# 使用字符串遍历
# 输出格式要清晰
# 添加适当的注释

# for i in range(1,21):
#     print(f"1到20的所有数字为:{i}")

# # for eve_num in range(1,21):
# #     if(eve_num%2==0):
# #         print(f"1到20的所有偶数为：{eve_num}")

# for eve_num in range(0,21,2):
#     print(f"1到20的所有偶数为：{eve_num}")

# # for odd_num in range(1,21):
# #     if(odd_num%2==1):
# #         print(f"1到20的所有奇数为：{odd_num}")

# for eve_num in range(1,21,2):
#     print(f"1到20的所有奇数为：{eve_num}")

# for di in range(20,0,-2):#倒叙排列偶数
#     print(f"1到20的所有数字倒序为:{di}")

# for di in range(19,0,-2):#倒叙排列奇数
#     print(f"1到20的所有数字倒序为:{di}")

# for di in range(20,0,-1):#倒叙排列所有数
#     print(f"1到20的所有数字倒序为:{di}")


# # 5.使用for循环计算1到10的乘积(阶乘)
# num=int(input("请输入一个数："))
# ji=1
# for i in range(1,num+1):
#     ji=ji*i
# print(f"输入数的阶乘为：{ji}")

# 6.使用for循环遍历一个字符串，统计其中某个字符出现的次数
# str="hello python world"
# cnt=0
# for i in str:
#     if(i=='a'):
#         cnt=cnt+1;
# print(cnt)


# str="hello python world"
# cnt=str.count("p")
# print(cnt)


#############################################################

# 任务描述:
# 编写一个带菜单的简单计算器程序，实现以下功能:
# 1.显示菜单选项
#     1.加法
#     2.减法
#     3.乘法
#     4.除法
#     5.退出
# 2.使用while循环让程序可以重复执行，直到用户选择退出
# 3.根据用户选择的菜单项，提示输入两个数字
# 4.执行相应的运算并输出结果
# 5.对于除法运算，需要判断除数是否为0，如果为则提示错误
# 6.每次运算后，重新显示菜单

# 要求:
# 使用while循环实现重复执行
# 使用if-elif-else判断菜单选项使用嵌套条件判断除数是否为0
# 输出格式要清晰美观
# 添加详细的注释说明
# 提示:
# 可以使用一个变量来控制循环(如choice="5"时退出)
# 菜单选项可以用字符串比较(如choice=="1")


# print("*"*10+"简易计算器"+"*"*10)
# print("*"*12+"1.加法"+"*"*12)
# print("*"*12+"2.减法"+"*"*12)
# print("*"*12+"3.乘法"+"*"*12)
# print("*"*12+"4.除法"+"*"*12)
# print("*"*12+"5.退出"+"*"*12)



# result=0
# while(1):
#     choice=int(input("请输入你要计算的法则："))
#     if(choice==1):
#         print("你选择的是甲方")
#         first_num=int(input("请输入你要计算的第一个数："))
#         second_num=int(input("请输入你要计算的第二个数："))
#         result=first_num+second_num
#         print(f"计算的结果为：{result}")
#     elif(choice==2):
#         first_num=int(input("请输入你要计算的第一个数："))
#         second_num=int(input("请输入你要计算的第二个数："))
#         result=first_num-second_num
#         print(f"计算的结果为：{result}")
#     elif(choice==3):
#         first_num=int(input("请输入你要计算的第一个数："))
#         second_num=int(input("请输入你要计算的第二个数："))
#         result=first_num*second_num
#         print(f"计算的结果为：{result}")
#     elif(choice==4):
#         first_num=int(input("请输入你要计算的第一个数："))
#         second_num=int(input("请输入你要计算的第二个数："))
#         result=first_num/second_num
#         print(f"计算的结果为：{result}")
#     elif(choice==5):
#         break;


#############################################################        

# 任务描述:
# 编写一个带菜单的简单计算器程序，实现以下功能:
# 1.显示菜单选项:
#     1.加法
#     2.减法
#     3.乘法
#     4.除法
#     5.退出
# 2.使用while循环让程序可以重复执行，直到用户选择退出
# 3.根据用户选择的菜单项，提示输入两个数字
# 4.执行相应的运算并输出结果
# 5.对于除法运算，需要判断除数是否为0，如果为o则提示错误
# 6.每次运算后，重新显示菜单

# 要求:
# 使用while循环实现重复执行
# 使用if-elif-else判断菜单选项
# 使用嵌套条件判断除数是否为0
# 输出格式要清晰美观
# 添加详细的注释说明
# 提示:
# 可以使用一个变量来控制循环(如choice="5"时退出)
# 菜单选项可以用字符串比较(如 choice=="1")


# def dismun():
#     print("\n")
#     print("*"*18+"简单计算器程序"+"*"*18)
#     print("*"*22+"1.加法"+"*"*22)
#     print("*"*22+"2.减法"+"*"*22)
#     print("*"*22+"3.乘法"+"*"*22)
#     print("*"*22+"4.除法"+"*"*22)
#     print("*"*22+"5.退出"+"*"*22)

# result=0;

# dismun();
# while(1):
#     choice=int(input("请输入你要选择的运输方式："))
#     if(choice==1):
#         print("你选择的运算方式是加法")
#         first_num=input("请输入要计算的第一个数：")
#         second_num=input("请输入要计算的第二个数：")

#         if(first_num.isdigit() and second_num.isdigit()):
#             f_num=int(first_num);
#             s_num=int(second_num);
#             result=f_num+s_num
#             print(f"运算结果为：{f_num}+{s_num}={result}")
#             dismun();
#         else:
#             print("你输入的数不合法")

#     elif(choice==2):
#         print("你选择的运算方式是减法")
#         first_num=int(input("请输入要计算的第一个数："))
#         second_num=int(input("请输入要计算的第二个数："))
#         result=first_num-second_num
#         print(f"运算结果为：{first_num}-{second_num}={result}")
#         dismun();
    
#     elif(choice==3):
#         print("你选择的运算方式是乘法")
#         first_num=int(input("请输入要计算的第一个数："))
#         second_num=int(input("请输入要计算的第二个数："))
#         result=first_num*second_num
#         print(f"运算结果为：{first_num}*{second_num}={result}")
#         dismun();
#     elif(choice==4):
#         print("你选择的运算方式是除法")
#         first_num=int(input("请输入要计算的第一个数："))
#         second_num=int(input("请输入要计算的第二个数："))
#         if(second_num!=0):
#             result=first_num/second_num
#             print(f"运算结果为：{first_num}/{second_num}={result:.2f}")
#             dismun();
#         else:
#             print(f"除数数据错误")      
#             dismun();
#     elif(choice==5):
#         print(f"你选择的是退出简单计算器程序")       
#         # dismun();
#         break;
#         # continue
#     else:
#         print("*"*22+"你选择的运算法则错误请重新选择"+"*"*22)





#字符串：

# i=100
# while(i>0):
#     i=i-1
#     print(i)

# for i in ("hello"):
#      print(i)
#     # print(100)

# sum=0
# for i in range (1,101):
#     sum=sum+i;

# print(sum)

# for i in range (1,101):
#     if(i%2==1):
#         print(i)

# test = "Hello Python    "
# # print(test.rstrip())
# print(test.lower())


#序列：序列是一组安装顺序排列的值【数据集合】
# 在python中存在三种数据类型:字符串、列表、元组
# 优点：支持索引和切片操作
# 特点：第一个索引为0，指向最左端，第一个索引为负数时，指向最右端

# list:是一种有序的数据集合
# 特点：
# 1、支持增删改查
# 2、列表中的数据是可以变化的，数据项可以变化，内存地址不变

#############列表扩展追加
# listA=[123,3.14,"hello",True,"我爱python"]
# listB=list(range(10))
# listA.append("123")#在列表后追加操作，只能追加一个
# # print("listA",listA)
# # print("listB",listB)
# # listA.append(listB)
# # print("listAB",listA)
# # listA.insert(1,"我插入的数")#在列表指定位置插入
# # print("listA",listA)
# listA.extend(listB)#批量扩展列表数据，不带[],把每个元素都分开扩展进去
# print("listA",listA)


#############列表修改

# listA=[123,3.14,"hello",True,"我爱python"]
# print("修改之前listA",listA)
# listA[1]="abc"
# print("修改之后listA",listA)


#############删除列表中元素
# listA=[123,3.14,"hello",True,"我爱python"]
# # listA=list(range(1,20))
# print("删除之前listA",listA)
# # del listA[10:]#del删除的是具体的列表中的索引项
# # listA.remove(123)#remove移除的是具体的列表中的数据值
# listA.pop(1)#移除的是具体的列表中的索引项
# print("删除之后listA",listA)

#list 主要学习的是修改，增加，扩展，删除，查询(用切片的方法来做)



##############列表复习
# listA=[123,"abc",3.14,[11,22,33,3.14,'aa']]
# print(listA)
# listB=range(5,10)
# listA.append([123])
# listA.extend(listB)
# listA.append(listB)
# del listA[2]
# listA.insert(1,"我插入的元素")
# print(listA)



###########元组
#元组：是一种不可变的序列，在创建后不能做任何修改
#特点：
#1、不能被修改
#2、用()创建元组类型，数据项用逗号来分割
#3、可以是任何的类型
#4、只有一个元素时，要加逗号，不然会以整型来存储数据
#5、可以用切片查询,可以用下标来索引
# tupleA=(123,"abc",3.14,[11,22,33,"hello"],"我爱中国",range(2,4))
# # tupleB=("123",)
# print(tupleA)
# print(tupleA[::-2])

###########字典
#字典是由键值对组成的集合，通常使用健来访问数据，和list一样能修改，查询，删除，扩展
#特点:
#1、不是序列数据类型，没有下标概念，不能索引，是一个无须的键值集合，集合的元素没有顺序，
#2、用{}来表示字典对象，每个键值用逗号分隔开
#3、健必须是不可变的数据类型【元组、字符串】，其值可以是任意类型
#4、每个键值必须是唯一的，如果存在重复的健，后者会覆盖前者
# dictA={"name":"xiaoming","pore":"student","age":"22","score":"98.5"}
# dictA["weight"]="77"  #增加字典内容
# dictA.update({"height":"180"})
# print(dictA)
# print(dictA["pore"])    #通过键来取键的值
# del dictA["pore"]   #删除键值
# dictA["pore"]="teacher" #修改键值
# dictA["age"]=123        #修改键值
# print(dictA.keys())#获取所有的键
# print(dictA.values())#获取所有的键值
# print(dictA.items())#获取所有的键和键的值
# print(dictA)

# for key in dictA.keys():
#     print(key)

# for value in dictA.values():
#     print(value)

# for key,value in dictA.items():
#     print("%s=%s"%(key,value))

# dictB=sorted(dictA.items(),key=lambda d:d[0])#按照键来进行排序
# dictC=sorted(dictA.items(),key=lambda d:d[1])#按照值来进行排序
# print(dictA)
# print(dictB)
# print(dictC)


#公用方法+ * in
# + 用于两个合并,*用于几倍,in用于判断是否在内

# listA=[11,22,33]
# listB=["aa","bb",3.14]

# # listA=list(range(10))
# # listB=list(range(10,20))
# print(listA+listB)

# print(11 in listA+listB)

# tupleA=("aa","bb",11,22,)
# tupleB=(3.14,"我爱python")
# print(tupleA+tupleB)
# print("aa" in tupleB+tupleA)



# dictA={"name":"xiaoming","pore":"student","age":"22","score":"98.5"}
# print("name" in dictA)

#总结:
# 一.字符串:下标与切片,常用方法
# 二.列表:下标和切片,循环遍历,常用方法
# 三.元组:元组的创建,元组的方法
# 四.字典:字典的格式,字典的常用方法,字典的遍历

#函数的调用

# def sum(a,b):
#     '''
#     这个函数是求a+b 的和
#     '''
#     c=a+b;
#     return c;

# print(sum(1,2))


# def cumpresult(*args):
#     result=0
#     for item in args:
#         result= result+item;
#     print("计算结果为%d"%result)

# cumpresult(1,10,20,20)


# def clacumpter(num):
#     li=[0]
#     result=0
#     for i in range(num+1):
#         result=i+result
#     li[0]=result
#     return li

# print(clacumpter(100))

# def sum(a,b):
#     c=a+b
#     return c

# print(sum(1,2))

# def calcumpter(*args):
#     result=0
#     for i in args:
#         result=i+result
#     return result;

# print(calcumpter(1,2,4,5,6))

# def calodd(listA):
#     listB=[];
#     for i in listA:
#         if (i%2==1):
#             listB.append(i)
#     return listB

# print(calodd([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]))



# def dict_cumpter(dictobj):
#     dictB={}
#     for keys,values in dictobj.items():
#         if len(values)>2:
#             dictB[keys]=values[:2]
#         else:
#              dictB[keys]=values
#     return dictB

# result={"name":"jade","age":"200","height":"78kg","ah":"20"}
# print(dict_cumpter(result))

# def dict_cumpter(kwargs):
#      dictB={}
#      for keys,values in kwargs.items():
#          if len(values)>2:
#              dictB[keys]=values[:2]
#          else:
#               dictB[keys]=values
#      return dictB

# result={"name":"jade","age":"200","height":"78kg","ah":"20"}
# print(dict_cumpter(result))

# def sortFuct(*args):
#     return max(args)

# print(sortFuct(1,4,6,7,9,55,45,999,512,56,10))


#############################################################

# 任务描述
# 编写一个程序，实现以下功能:
# 1.创建一个空列表，用于存储学生姓名
# 2.使用循环提示用户输入5个学生的姓名，并添加到列表中
# 3.使用for循环遍历列表，打印所有学生姓名
# 4.计算并打印列表的长度
# 5.提示用户输入一个要查找的姓名，判断该姓名是否在列表中
# 6.如果存在，打印该姓名在列表中的位置(索引)
# 要求:
# 使用列表的append()方法添加元素
# 使用1en()函数获取列表长度
# 使用in关键字判断元素是否存在
# 使用index()方法查找索引(如果存在)
# 添加适当的注释



# i=0;
# k=0;
# student=[];

# while(i<5):
#     name=input(f"请输入第{i}个学生的姓名：")
#     student.append(name)
#     i=i+1;

# # while(k<5):
# #     print(f"第{k}名学生的姓名为：{student[k]}")
# #     k=k+1;

# # print(f"学生列表的长度为：{len(student)}")

# for s in student:
#     k=k+1
#     print(f"第{k}名学生的姓名为：{s}")

# if("aa" in student):
#     print(f"学生的姓名为aa的学生在列表{student.index("aa")}中")   
#     print(student.index("aa")) 

#############################################################


# 编写一个成绩管理系统，实现以下功能:
# 1.创建一个列表存储5个学生的成绩(可以预设或用户输入)
# 2.计算并输出:总分、平均分、最高分、最低分
# 3.统计及格人数(成绩>=60)和不及格人数
# 4.找出所有大于等于90分的成绩，并输出
# 5.使用循环遍历列表，为每个成绩评定等级:
#     90分及以上:优秀
#     80-89分:良好
#     70-79分:中等
#     60-69分:及格
#     60分以下:不及格
# 6.输出格式化的成绩单
# 要求:
# 使用列表的索引访问元素
# 使用for循环遍历列表
# 使用条件语句进行判断
# 使用列表的append()方法(如果需要)
# 输出格式要清晰美观


# student_score=[]
# # findscore=[]
# i=0;
# k=0;
# stuten_num=0;
# sum_score=0;
# mun=0;

# #输入5个学生成绩
# while(i<5):
#     score=int(input(f"请输入第{i+1}个学生的成绩："))
#     student_score.append(score);
#     i=i+1;

# # for s in student_score:
# #     print(s)

# #对5个学生成绩求和
# for s in student_score:
#     sum_score=s+sum_score;

# # print(f"学生的总分为：{sum_score:.8f}")
# # print("学生的总分为：{}".format(sum_score))
# # print(f"学生的平均分为：{sum_score/5:.4f}")
# # print("学生的平均分为：{:.5f}".format(sum_score/5))


# print(f"学生的总分为：{sum_score:.2f}分\t学生的平均分为：{sum_score/5:.2f}分")
# print(f"学生最高分为：{max(student_score):.2f}分\t学生最低分为：{min(student_score):.2f}分")

# #学生成绩从高到低排序
# # student_score.sort(reverse=True)
# # print(f"成绩从高到低排序为：{student_score}")

# #打印输出大于90的成绩
# for findscore in student_score:
#     if(findscore>=60):
#         stuten_num+=1;
#     if(findscore>=90):
#         k+=1;
#         print(f"第{k}个大于90分的成绩为{findscore}")

# print(f"及格同学的个数为{stuten_num}个，不及格同学个数为{len(student_score)-stuten_num}")

# grades=[]
# for score in student_score:
#     if(score>=90):
#         grade="优秀"
#     elif(90>score>=80):
#         grade="良好"
#     elif(80>score>=70):
#         grade="中等"
#     elif(70>score>=60):
#         grade="及格"
#     else:
#         grade="不及格"
#     grades.append(grade);

# for num in range(len(student_score)):
#     print(f"第{num+1}个学生的成绩为{student_score[num]},成绩等级为{grades[num]}")

# for grade in student_score:
#     if(grade>=90):
#         print(f"成绩为：{grade}，成绩等级为：优秀")
#     elif(90>grade>=80):
#         print(f"成绩为：{grade}，成绩等级为：良好")
#     elif(80>grade>=70):
#         print(f"成绩为：{grade}，成绩等级为：中等")
#     elif(70>grade>=60):
#         print(f"成绩为：{grade}，成绩等级为：及格")
#     else:
#         print(f"成绩为：{grade}，成绩等级为：不及格")


#############################################################


# 遍历列表
# student=["aa","bb","cc","dd","ee"]
# for s in student:
#     print(s)


###########字典
#字典是由键值对组成的集合，通常使用健来访问数据，和list一样能修改，查询，删除，扩展
#特点:
#1、不是序列数据类型，没有下标概念，不能索引，是一个无须的键值集合，集合的元素没有顺序，
#2、用{}来表示字典对象，每个键值用逗号分隔开
#3、健必须是不可变的数据类型【元组、字符串】，其值可以是任意类型
#4、每个键值必须是唯一的，如果存在重复的健，后者会覆盖前者
# dictA={"name":"xiaoming","pore":"student","age":"22","score":"98.5"}
# dictA["weight"]="77"  #增加字典内容
# dictA.update({"height":"180"})
# print(dictA)
# print(dictA["pore"])    #通过键来取键的值
# del dictA["pore"]   #删除键值
# dictA["pore"]="teacher" #修改键值
# dictA["age"]=123        #修改键值
# print(dictA.keys())#获取所有的键
# print(dictA.values())#获取所有的键值
# print(dictA.items())#获取所有的键和键的值
# print(dictA)

# for key in dictA.keys():
#     print(key)

# for value in dictA.values():
#     print(value)

# for key,value in dictA.items():
#     print("%s=%s"%(key,value))

# dictB=sorted(dictA.items(),key=lambda d:d[0])#按照键来进行排序
# dictC=sorted(dictA.items(),key=lambda d:d[1])#按照值来进行排序
# print(dictA)
# print(dictB)
# print(dictC)



# 任务描述：
# 编写一个学生信息管理程序，实现以下功能:
# 1.创建一个字典，存储一个学生的信息:
#     姓名、年龄、学号、数学成绩、语文成绩、英语成绩
# 2.计算该学生的总分和平均分，最高分、最低分，并添加到字典中
# 3.根据平均分判断等级，并添加到字典中(等级判断规则同作业二)
# 4.找出所有大于等于90分的成绩，并输出
# 5.根据为每个成绩评定等级:
#     90分及以上:优秀
#     80-89分:良好
#     70-79分:中等
#     60-69分:及格
#     60分以下:不及格
# 6.使用for循环遍历字典，打印所有信息
# 7.提示用户输入要修改的科目和新的成绩，更新字典
# 8.重新计算总分、平均分和等级
# 9.输出更新后的学生信息
# 要求:
# 使用字典存储学生信息
# 使用字典的键访问和修改值
# 使用字典的items()方法遍历
# 使用条件语句进行等级判断
# 添加适当的注释


###################################################################
#####方法1：把字典当作列表一样处理
# student={"name":"xiaoming",
#          "age":31,
#          "number":201501301,
#          "math score":83,
#          "Chinese score":97,
#          "English score":79,
#          "Electical score":100,
#          "geography score":87
#         }
# # print(student.values())
# # print(student.keys())

# #计算成绩总分
# sum_score=student["math score"]+student["Chinese score"]+student["English score"]+student["Electical score"]+student["geography score"]
# student.update({"sum score":sum_score})

# #计算成绩平均分
# # round(avg_score,3) #平均成绩保留3位小数
# avg_score=round((sum_score/5),2)
# # avg_score=sum_score/5
# student.update({"avg score":avg_score})






###################################################################
#####方法2：在字典当中嵌套成绩字典
# student={"name":"xiaoming",
#          "age":31,
#          "number":201501301,
#          "score":
#          {
#          "math score":80,
#          "Chinese score":60,
#          "English score":80,
#          "Electical score":100,
#          "geography score":80
#          },
#          "grade":{}
         
#         }

# #"grade":{
# #          "math score":"80",
# #          "Chinese score":"81",
# #          "English score":"83",
# #          "Electical score":"100",
# #          "geography score":"85"
# # }





# # 建立中文名称与字典key的映射
# subject_map = {
#     "数学": "math score",
#     "语文": "Chinese score",
#     "英语": "English score",
#     "电路": "Electrical score",
#     "地理": "geography score"
# }

# input_subject = input("请输入要修改的科目：语文|数学|英语|电路|地理\n")
# if input_subject not in subject_map:
#     print("输入科目不存在！")
# else:
#     real_key = subject_map[input_subject]
#     new_score = int(input("请输入要修改的分数:"))
# # 更新分数
# student["score"][real_key] = new_score

# #打印每个成绩
# # for eve_subject,eve_score in student["score"].items():
# #     print(f"{eve_subject}科目的成绩为：{eve_score}")

# #输出大于90分的成绩
# for eve_subject,eve_score in student["score"].items():
#     if(eve_score>=90):
#         print(f"大于90分的科目{eve_subject}成绩为：{eve_score}")

# # #计算成绩总分
# sum_score=student["score"]["math score"]+student["score"]["Chinese score"]+student["score"]["English score"]+student["score"]["Electical score"]+student["score"]["geography score"]
# student.update({"sum score":round((sum_score),2)})
# print(f"成绩总分:{student["sum score"]}")

# # len(student["score"])计算成绩的value的长度
# # print(len(student["score"]))

# # #计算成绩平均分
# # round(avg_score,3) #平均成绩保留3位小数
# avg_score=round((sum_score/len(student["score"])),2)
# # avg_score=sum_score/5
# student.update({"avg score":avg_score})
# print(f"平均分:{student["avg score"]}")

# # #找最高成绩
# # for max_score in student["score"].values():#遍历成绩的value
# max_score=max(student["score"].values())
# # print(max_score)
# student.update({"max score":max_score})
# print(f"最高成绩:{student["max score"]}")

# # #找最低成绩
# min_score=min(student["score"].values())
# # print(min_score)
# student.update({"min score":min_score})
# print(f"最低成绩:{student["min score"]}")

# #综合成绩等级判定
# if(avg_score>=90):
#     student.update({"avg grade":"综合成绩等级为：优秀"})
# elif(90>avg_score>=80):
#     student.update({"avg grade":"综合成绩等级为：良好"})
# elif(80>avg_score>=70):
#     student.update({"avg grade":"综合成绩等级为：中等"})
# elif(70>avg_score>=60):
#     student.update({"avg grade":"综合成绩等级为：及格"})
# else:
#     student.update({"avg grade":"综合成绩等级为：不及格"})

# print(f"{student["avg grade"]}")


# #单科成绩等级判定
# for subject,score in student["score"].items():
#     if(score>=90):
#         grade="优秀"
#     elif(90>score>=80):
#         grade="良好"
#     elif(80>score>=70):
#         grade="中等"
#     elif(70>score>=60):
#         grade="及格"
#     else:
#         grade="不及格"
#     student["grade"][subject]=grade

#     print(f"{subject}单科成绩等级:{student["grade"][subject]}")
#     # print(f"{subject}单科成绩等级:{student["grade"]}")
#     # print(f"科目：{subject}，分数：{score}，等级：{student['grade'][subject]}")



# # print(student.values())
# print(student.items())#获取所有的键和键的值




# ###################################################################
# ###################################################################

# 任务描述:编写一个多学生管理系统，实现以下功能:
# 1.创建一个列表，列表中每个元素是一个字典，存储一个学生的信息(至少包含3个学生的信息)
# 2.使用for循环遍历列表，打印所有学生的基本信息(姓名、年龄、成绩等)
# 3.计算所有学生的平均分，并找出平均分最高的学生
# 4.统计每个等级的人数(优秀、良好、中等、及格、不及格
# 5.提示用户输入一个学生姓名，查找并显示该学生的详细信息
# 6.如果找到，允许用户修改该学生的某科成绩

# 要求:
# 使用列表存储多个字典
# 使用条件语句进行判断和查找输出格式要清晰美观
# 使用嵌套循环(外层遍历列表，内层遍历字典)
# 添加详细的注释

# student=[
#     {"姓名":"小明","年龄":20,"体重":71,"身高":155,"语文":96,"数学":58,"英语":99},
#     {"姓名":"小李","年龄":21,"体重":72,"身高":160,"语文":78,"数学":98,"英语":68},
#     {"姓名":"小红","年龄":22,"体重":73,"身高":168,"语文":88,"数学":77,"英语":68},
#     {"姓名":"小王","年龄":23,"体重":74,"身高":173,"语文":97,"数学":65,"英语":88},
#     {"姓名":"小亮","年龄":24,"体重":75,"身高":183,"语文":68,"数学":84,"英语":58},
# ]
# avg_score=[]
# name_list=[]

# # for name,age,weight,height,chinese,math,english in student[i].items():
# # # for name,age in student[i].items():

# #打印所有学生全部信息
# print("#"*135)
# for eve_stu in student:
#     print(f"学生姓名：{eve_stu["姓名"]}\t\t 学生年龄：{eve_stu["年龄"]} \t\t 学生身高：{eve_stu["身高"]} \t\t 语文成绩：{eve_stu["语文"]} \t\t 数学成绩：{eve_stu["数学"]}\t\t 英语成绩：{eve_stu["英语"]}")
#     singel_avg=(eve_stu["语文"]+eve_stu["数学"]+eve_stu["英语"])/3
#     avg_score.append(singel_avg)
#     name_list.append(eve_stu["姓名"])
#     print(f"{eve_stu["姓名"]}平均成绩为:{singel_avg:.3f}")

# #获取最高平均分
# max_avg_score=max(avg_score)

# #获取最高平均分的索引值
# max_idenx=avg_score.index(max_avg_score)

# #打印最高学生平均成绩的信息
# print(f"{name_list[max_idenx]}的最高平均成绩最高，最高为{max_avg_score:.3f}")

# # print(f"{eve_stu["姓名"]}平均成绩为:{avg_score}")
# print("#"*135)


# #输入姓名，打印学生成绩信息
# find_name=input("请输入查找学生的姓名：")
# for stu in student:
#     if(find_name==stu["姓名"]):
#         print(f"学生姓名：{stu["姓名"]}\t\t 学生年龄：{stu["年龄"]} \t\t 学生身高：{stu["身高"]} \t\t {stu["姓名"]}平均成绩为:{avg_score}")
#         break;
#     else:
#         print("查找的学生不存在！")

# ###################################################################
# ###################################################################

# def add(x,y):

#     return x+y

# sum=add(2,3)

# print(sum)

# su=lambda x,y,z:x+y+z

# m=su(1,3,4)
# print(m)


# print(abs(-56))
# print(round(3.6554,2))

# print(3**3)
# print(pow(2,4))

# print(max([4,6,12,155,25]))

#.sort()函数是用来排列列表元素的
# li=[1,45,-15,656,-5,0]
# # li.sort()
# # print(li)

# #sorted()函数可以排列列表和元组
# res=sorted(li,reverse=0)
# print(res)

# tup=(1,45,-15,656,-5,0)
# res=sorted(tup,reverse=0)
# print(res)

# print(tuple(res))

#zip函数是用来打包的
# def printbookinf():
#     book=[]
#     id=input("请输入编号，以空格分隔\t")
#     name=input("请输入书名，以空格分隔\t")
#     pos=input("请输入位置，以空格分隔\t")

#     idlist=id.split(" ")
#     namelist=name.split(" ")
#     poslist=pos.split(" ")

#     bookifo=zip(idlist,namelist,poslist)

#     for bookitem in bookifo:
#         dic_inf={"编号":bookitem[0],
#                  "书名":bookitem[1],
#                  "位置":bookitem[2],
#                  }
#         book.append(dic_inf)   
#     print(type(idlist))

#     for item in book:
#         print(item) 

# printbookinf()

# enumerate 用于将一个可遍历的数据对象(列表、元组、字符串)组合成一个索引序列，同时列出数据索引值，一般使用在for循环中
# lis_obj=["hello",11,3.24,True]
# for index,item in enumerate(lis_obj):
#     print(index,item)


# ###################################################################

# enumerate 用于字典遍历，打印索引和key和value
# sut_s=[]
# stu_n=[]
# student={"姓名":"小明","年龄":20,"体重":71,"身高":155,"语文":96,"数学":98,"英语":99}
# for index,(stu_name,stu_score) in enumerate(student.items()):
#     print(index,stu_name,stu_score)
#     sut_s.append(stu_score)
#     stu_n.append(stu_name)
# print(sut_s,stu_n)

# ###################################################################


# 任务描述:
# 编写一个购物车系统，实现以下功能:
# 1.创建一个商品列表，每个商品是一个字典，包含:
#     商品名称、价格、库存数量
#     至少包含5个商品
# 2.创建一个购物车(空列表)，用于存储用户选择的商品
# 3.显示菜单:
#     1.查看所有商品
#     2.添加商品到购物车
#     3.查看购物车
#     4.计算购物车总价
#     5.清空购物车
#     6.退出
# 4.使用while循环让程序可以重复执行，直到用户选择退出
# 5.实现各个菜单功能:
#     查看商品:遍历商品列表，显示所有商品信息
#     添加商品:提示用户输入商品名称和数量，检查库存，添加到购物车
#     查看购物车:显示购物车中的所有商品和数量
#     计算总价:遍历购物车，计算所有商品的总价
#     清空购物车:清空购物车列表

# goods_list=[
#     {"name":"西瓜","price":23,"stock":100},
#     {"name":"苹果","price":20,"stock":50},
#     {"name":"香蕉","price":28,"stock":200},
#     {"name":"葡萄","price":24,"stock":10},
#     {"name":"桃子","price":12,"stock":150},
#     {"name":"胡桃","price":15,"stock":111},
#     {"name":"凤梨","price":8,"stock":150},  
#     {"name":"山楂","price":12,"stock":220}, 
#             ]

# goods_car=[]

# while True:
#     print("1.查看商品 2.添加商品到购物车 3.查看购物车 4.计算购物车总价 5.清空购物车 6.退出")
#     choose=int(input("请输入你的选择\t"))

#     if choose==1:
#         print("商品列表如下：")
#         for index,item in enumerate(goods_list):
#             print(f"第{index+1}件水果:{item['name']} 价格:{item['price']} 库存:{item['stock']}")

#     elif choose==2:
#         name=input("请输入商品名称\t")
#         num=int(input("请输入商品数量\t"))
#         for item in goods_list:
#             if item["name"]==name:
#                 if item["stock"]>=num:
#                     item["stock"]-=num
#                     goods_car.append({"name":name,"num":num,"price":item["price"]})
#                     print(f"添加成功，当前购物车商品为:【{goods_car[-1]['name']}】数量为：【{goods_car[-1]['num']}】")
#                 else:
#                     print("库存不足")
#                 break
#         else:
#             print("商品不存在")
#     elif choose==3:
#         for item in goods_car:
#             print(f"商品是:{item['name']} 数量:{item['num']} 价格:{item['price']} 总价:{item['price']*item['num']}")

#     elif choose==4:
#         for item in goods_car:
#             print(f"商品是:{item['name']} 数量:{item['num']} 价格:{item['price']} 总价:{item['price']*item['num']}")
#         print(f"商品类型共：{len(goods_car)}种，数量总共：{sum([item['num'] for item in goods_car])}件")
#         print(f"当前购物车总价为:{sum([item['price']*item['num'] for item in goods_car])}")
    

#     elif choose==5:
#         goods_car=[]
#         print("购物车已清空")
        
#     elif choose==6:
#         break


##AI优化后从程序
# goods_list = [
#     {"name": "西瓜", "price": 23, "stock": 100},
#     {"name": "苹果", "price": 20, "stock": 50},
#     {"name": "香蕉", "price": 28, "stock": 200},
#     {"name": "葡萄", "price": 24, "stock": 10},
#     {"name": "桃子", "price": 12, "stock": 150},
#     {"name": "胡桃", "price": 15, "stock": 111},
#     {"name": "凤梨", "price": 8, "stock": 150},
#     {"name": "山楂", "price": 12, "stock": 220},
# ]

# goods_car = []

# while True:
#     print("\n=====水果超市购物系统=====")
#     print("1.查看商品  2.加入购物车  3.查看购物车  4.计算总价  5.清空购物车  6.退出")
#     choose_input = input("请输入功能序号：")
#     # 防止输入非数字崩溃
#     if not choose_input.isdigit():
#         print("输入错误！请输入数字1-6")
#         continue
#     choose = int(choose_input)

#     if choose == 1:
#         print("\n全部商品列表：")
#         for idx, item in enumerate(goods_list):
#             print(f"编号{idx+1} | 名称：{item['name']} | 单价：{item['price']}元 | 剩余库存：{item['stock']}")

#     elif choose == 2:
#         name = input("请输入要购买的水果名称：")
#         num_input = input("请输入购买数量：")
#         if not num_input.isdigit():
#             print("数量必须是正整数！")
#             continue
#         num = int(num_input)
#         if num <= 0:
#             print("购买数量不能小于等于0！")
#             continue

#         # 查找商品
#         target_goods = None
#         for item in goods_list:
#             if item["name"] == name:
#                 target_goods = item
#                 break
#         if target_goods is None:
#             print("该商品不存在！")
#             continue

#         # 判断库存
#         if target_goods["stock"] < num:
#             print(f"库存不足！当前剩余库存：{target_goods['stock']}")
#             continue

#         # 库存扣减
#         target_goods["stock"] -= num

#         # 购物车合并同类商品，不重复新增
#         has_goods = False
#         for cart_item in goods_car:
#             if cart_item["name"] == name:
#                 cart_item["num"] += num
#                 has_goods = True
#                 break
#         if not has_goods:
#             goods_car.append({"name": name, "num": num, "price": target_goods["price"]})
#         print(f"成功加入购物车！{name} 本次购买 {num} 件")

#     elif choose == 3:
#         if len(goods_car) == 0:
#             print("购物车空空如也，快去选购商品吧！")
#             continue
#         print("\n=====购物车明细=====")
#         for item in goods_car:
#             single_total = item["price"] * item["num"]
#             print(f"水果：{item['name']} | 单价：{item['price']} | 数量：{item['num']} | 小计：{single_total}元")

#     elif choose == 4:
#         if len(goods_car) == 0:
#             print("购物车为空，无法计算总价！")
#             continue
#         total_num = sum(i["num"] for i in goods_car)
#         total_money = sum(i["price"] * i["num"] for i in goods_car)
#         print("\n=====结算汇总=====")
#         print(f"商品种类：{len(goods_car)} 种")
#         print(f"商品总件数：{total_num} 件")
#         print(f"购物车全部总价：{total_money} 元")

#     elif choose == 5:
#         goods_car.clear()
#         print("已清空全部购物车商品！")

#     elif choose == 6:
#         print("感谢光临，欢迎下次再来！程序退出")
#         break

#     else:
#         print("序号超出范围，请输入1~6之间的数字！")



# ###################################################################
# ###################################################################


#定义类和对象
#类结构 类名 属性 方法
#class 类名：
    # 属性
    # 方法

#创建一个人的类并调用

# class Person:
#     age=20;
#     name="小明"

#     def eat(self):
#         print("大口的吃饭")

#     def run(self):
#         print("飞快的跑")

# xm=Person()

# xm.eat()
# xm.run()


# class Car:
#     yanse="red"
#     year=20
#     leibei="凯美瑞"
#     lunzi=4

#     def run(self):
#         print("可以开到240码")

#     def zairen(self):
#         print("可以载1到4个人")

# CMR=Car()

# CMR.run()
# print(CMR.year)



# class Animal:
#     def __init__(self):
#         self.name = "旺财"
#         self.age = 2
#         self.clor="black"#添加实例属性
#         self.sex="母猫"#添加实例属性

#     def eat(self):
#         print("猫爱吃鱼")

#     def run(self):
#         self.jump="有四条腿"
#         print("会爬树，捉老鼠")


# cat=Animal()#创建对象
# cat.clor="red"
# print(cat.age,cat.clor,cat.sex)

# dog=Animal()
# print(dog.name,dog.clor)


# #init 改进方法，传递参数
# class Animal:
#     def __init__(self,name,age,clor,sex):
#         self.name = name
#         self.age = age
#         self.clor=clor      #添加实例属性
#         self.sex=sex        #添加实例属性

#     def eat(self):
#         print("猫爱吃鱼")

#     def run(self):
#         self.jump="有四条腿"
#         print("会爬树，捉老鼠")


# cat=Animal("旺财",2,"yellow","公猫")#创建对象
# cat.clor="red"
# print(cat.age,cat.clor,cat.sex)

# dog=Animal("小狗",5,"green","母狗")
# print(dog.name,dog.clor)



#init 改进方法，传递参数
#1、init python内置函数，特点是用__两边包起来
#2、初始化的方法，用来定义实例属性和初始化数据的，在创建对象的时候自动调用，不用手动调用
#3、利用传递参数机制让我们定义功能更加强大并且方便的类

# class Animal:
#     def __init__(self,name,age,clor,sex):
#         self.name = name
#         self.age = age
#         self.clor=clor      #添加实例属性
#         self.sex=sex        #添加实例属性

#     def eat(self,name,food): #提前定义好参数
#         print(name+"爱吃"+food)

#     def run(self,anm):#提前定义好参数
#         self.jump="有四条腿"
#         print("会爬树，捉"+anm)


# cat=Animal("旺财",2,"yellow","公猫")#创建对象
# # cat.clor="red"
# cat.eat("小黄","鲤鱼")
# # cat.run("老鼠")
# cat.run("麻雀")
# print(cat.age,cat.clor,cat.sex)

# dog=Animal("小狗",5,"green","母狗")
# dog.eat("萨摩耶","骨头")
# print(dog.name,dog.clor)



#self 含义：
#self和对象指向同一内存地址，可以认为self就是对象的引用
#self 只有在定义类中的实例方法才会有意义，必须有的，在调用的时候不必传入相应参数，而是由解释器自动指向
#self的名字是可以更改的，可以定义成其他的名字，只是约定俗成的定义为self
#self指的是实例对象本身


#__new__和__init__函数的区别
#__new__类的实例化方法，必须要返回该实例，否则对象就创建不成功
#__init__用来做数据属性的初始化工作，也可以认为是实例的构造方法，接受类的实例 self 并对其构造
#__new__ 至少有一个参数是 cla 代表要实例化的类，次参数在实例化时由python 解释器自动提供
#__new__函数执行要早于__init__

#__str__将对象转化成字符串对象，在测试的时候打印字符串信息
# class Person:
#     def __init__(self, name, age,pro):
#       self.name = name
#       self.age = age
#       self.pro=pro

#     def eat(self,name,pro):
#         # print(f"{name}大口的吃饭,职业是：{pro}")          # 用的是调用时传入的参数
#         print(f"{self.name}大口的吃饭,职业是：{self.pro}")  # 用的是对象自己保存的属性

#     def run(self,mame,age):
#         print(f"{self.name}飞快的跑，年龄是{self.age}")

#     def __str__(self):
        
#         return( f"我的名字是{self.name},年龄是{self.age}")

  

# xm=Person("小明",20,"学生")
# xm.eat("小红","老师")
# print(xm)



# ###################################################################
# ###################################################################

#案例-双人对战

# 问题分析
# ·决战紫禁之巅有两个人物，西门吹雪以及叶孤城
# ·属性:
# ·name玩家的名字
# ·blood玩家血量
# ·方法:
# ·tong0捅对方一刀,对方掉血10滴
# ·kanren()砍对方一刀，对方掉血15滴
# ·chiyao0吃一颗药，补血10滴
# str_打印玩家状态。

# import time

# class role:
#     def __init__(self, name, hp):
#         self.name = name
#         self.hp = hp

#     def tong(self,arrmay):
#         print(f"【{self.name}】捅了【{arrmay.name}】一刀!")
#         arrmay.hp-=10

#         # if arrmay.hp<0:
#         #     arrmay.hp=0

#         print(f"【{arrmay.name}】还剩【{arrmay.hp}】滴血!")
#         print(f"【{self.name} 】还剩【{self.hp}】滴血!")

#         print("*"*30)

#     def kan(self,arrmay):
#         print(f"【{self.name}】砍了【{arrmay.name}】一刀!")
#         arrmay.hp-=15

#         # if arrmay.hp<0:
#         #     arrmay.hp=0

#         print(f"【{arrmay.name}】还剩【{arrmay.hp}】滴血!")
#         print(f"【{self.name }】还剩【{self.hp}】滴血!")
#         print("*"*30)

#     def chiyao(self):
#         self.hp+=15
#         print(f"【{self.name}】吃了一颗药!")
#         print(f"【{self.name}】还剩【{self.hp}】滴血!")
#         print("*"*30)


# xmfx=role("西门吹雪",100)
# ygc=role("叶孤城",100)

# while True:

#     ygc.tong(xmfx)
#     # if ygc.hp <= 0:
#     #     print(f"战斗结束！{ygc.name} 血量归零，{xmfx.name} 胜利！")
#     #     break
#     # time.sleep(0.1)

#     xmfx.kan(ygc)
#     if ygc.hp <= 0:
#         print(f"战斗结束！{ygc.name} 血量归零，{xmfx.name} 胜利！")
#         break
#     # time.sleep(0.1)

#     ygc.chiyao()
#     # time.sleep(0.1)

#     if  ygc.hp <=0 or xmfx.hp<=0:
#         break


# ###################################################################
# ###################################################################


# 任务描述：# 定义一个Student类，包含以下内容：# 
# 1. __init__方法：初始化学生的姓名、年龄、学号
# # 2. display_info方法：显示学生的基本信息
# # 3. set_score方法：设置学生的数学、语文、英语成绩
# # 4. calculate_average方法：计算学生的平均分
# # 5. get_grade方法：根据平均分返回等级

# # 在主程序中：
# # - 调用各个方法测试功能
# # - 显示所有学生的信息

# class Student:
#     def __init__(self, name, age,num):
#         self.name = name
#         self.age = age
#         self.num = num
#         # self.chinese_score=0
#         # self.math_score=0
#         # self.english_score=0
    
#     def display_info(self):
#         print(f"学生的姓名是：{self.name}，年龄是{self.age},学号是：{self.num}")

#     def set_score(self):
#         self.chines_score=int(input("请输入语文成绩："))
#         self.math_score=int(input("请输入语文成绩："))
#         self.english_score=int(input("请输入语文成绩："))

#         print(f"语文成绩是{self.chines_score}，数学成绩是{self.math_score}，英语成绩是{self.english_score}")

#     def calculate_average(self):
#         ave_score= (self.chines_score+ self.math_score+ self.english_score)/3
#         print(f"平均成绩是{ave_score}")

#     def __str__(self):
#         return (f"学生的姓名是：{self.name}，年龄是{self.age},学号是：{self.num}")


# xm=Student("小明",20,201501301)
# xm.display_info()
# xm.set_score()
# xm.calculate_average()

# xh=Student("小红",28,301505023)
# xh.display_info()
# print(xm)



# 课后实操题
# 1、python中如何通过类创建对象，请用代码举例说明。
# 2、如何在类中定义一个方法，请用代码举例说明。
# 属性
# 3、定义一个水果类，然后通过水果类，创建苹果对象、橘子对象、西瓜对象并分别添加上颜色属性。
# 4、请编写代码，验证self就是实例本身。
# 5、定义一个Animal类
#     (1)、使用_init_初始化方法为对象添加初始属性。如颜色，名字，年龄。
#     (2)、定义动物方法，如run，eat等方法。如调用eat方法时打印xx在吃东西就可以。
#     (3)、定义一个_str二方法，输出对象的所有属性。
# 6、请将课件上决战紫荆之巅重写一遍，并理解每一个方法的使用。


# 在python中展现面向对象的三大特征：
# 封装、继承、多态
# 封装：就是把内容封装到某个地方，便于后面的使用
# 他需要：
# 把内容封装到某个地方
# 从另外一个地方去调用被封装的内容
# 对于封装来说，其实就是使用初始化的构造方法将内容封装到对象中，然后通过对象直接或者self来获取封装的内容

# 继承：和现实生活当中的继承是一样的，也就是子可以继承父的内容【属性和行为】（爸爸有的儿子都有，相反，儿子有的爸爸不一定有）
# 继承的好处：将多个类共有的方法提取到父类中，子类仅需继承父类而不必一一实现每个方法，这样就可以极大的提高效率，减少代码的重复



###############################################################################
###############################################################################


# 函数和类基础作业（1）
# 任务描述：
# # 编写一个程序，定义以下函数：
# # 1. add(a, b)：计算两个数的和
# # 2. subtract(a, b)：计算两个数的差
# # 3. multiply(a, b)：计算两个数的积
# # 4. divide(a, b)：计算两个数的商（注意处理除数为0的情况）
# # 5. calculate_bmi(weight, height)：计算BMI指数（体重除以身高的平方）
# ## 在主程序中：
# # - 测试每个函数，调用并输出结果
# # - 提示用户输入两个数字，调用add函数计算和
# # - 提示用户输入体重和身高，调用calculate_bmi函数计算BMI

# ## 要求：
# # - 每个函数都要有清晰的注释说明
# # - 使用return语句返回结果
# # - 处理除数为0的情况
# # - 添加适当的注释



#用函数实现
# def add(a,b):
#     return a+b

# def subtract(a, b):
#     return a-b

# def multiply(a, b):
#     return a*b

# def divide(a, b):
#     if b==0:
#         print("除数不能为0！")
#     else:
#         return a/b
    
# def calculate_bmi(weight, height):
#     return weight/((height/100)*(height/100))


# def input_function():
#     first_num= int(input("请输入第一个数："))
#     second_num= int(input("请输入第二个数："))
#     return first_num,second_num
    

# while True:
#     print("\n=====简易计算器=====")
#     print("1.两个数相加  2.两个数相减  3.两个数相乘  4.两个数相除  5.计算BMI  6.退出")
#     choose_input = input("请输入功能序号：")
#     # 防止输入非数字崩溃
#     if not choose_input.isdigit():
#         print("输入错误！请输入数字1-6")
#         continue
#     choose = int(choose_input)

#     if choose==1:
#         print("选择的运算是：加法")
#         a,b=input_function()
#         print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}+{b}={add(a,b)}")
#     elif choose==2:
#         print("选择的运算是：减法")
#         a,b=input_function()
#         print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}-{b}={subtract(a,b)}")
#     elif choose==3:
#         print("选择的运算是：乘法")
#         a,b=input_function()
#         print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}*{b}={multiply(a,b)}")
#     elif choose==4:
#         print("选择的运算是：除法")
#         a,b=input_function()
#         print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}/{b}={divide(a,b)}")
#     elif choose==5:
#         print("选择的运算是：计算BMI")
#         a,b=input_function()
#         print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}/{b}**={calculate_bmi(a,b):.4f}")
#     elif choose==6:
#         print("感谢使用简单计算器，欢迎下次再来！程序退出")
#         break
#     else:
#         print("序号超出范围，请输入1~6之间的数字！")



###############################################################################
###############################################################################

# 用类实现
# class Calculate:
#     def __init__(self):
#         print("\n=====简易计算器=====")
#         print("1.两个数相加  2.两个数相减  3.两个数相乘  4.两个数相除  5.计算BMI  6.退出")


#     def add(self,a,b):
#         return a+b

#     def subtract(self,a,b):
#         return a-b

#     def multiply(self,a,b):
#         return a*b

#     def divide(self,a,b):
#         if b==0:
#             # return "除数不能为0！计算失败"
#             print("除数不能为0！计算失败")
#         return a/b
        
#     def calculate_bmi(self,weight, height):
#         return weight/((height/100)*(height/100))

#     def input_function(self):
#         first_num= int(input("请输入第一个数："))
#         second_num= int(input("请输入第二个数："))
#         return first_num,second_num
    

# cla=Calculate()   

# while True:
#     # print("\n=====简易计算器=====")
#     # print("1.两个数相加  2.两个数相减  3.两个数相乘  4.两个数相除  5.计算BMI  6.退出")
#     choose_input = input("请输入功能序号：")
#     # 防止输入非数字崩溃
#     if not choose_input.isdigit():
#         print("输入错误！请输入数字1-6")
#         continue
#     choose = int(choose_input)

#     if choose==1:
#         print("选择的运算是：加法")
#         a,b=cla.input_function()
#         print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}+{b}={cla.add(a,b)}")
#     elif choose==2:
#         print("选择的运算是：减法")
#         a,b=cla.input_function()
#         print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}-{b}={cla.subtract(a,b)}")
#     elif choose==3:
#         print("选择的运算是：乘法")
#         a,b=cla.input_function()
#         print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}*{b}={cla.multiply(a,b)}")


#     #自己写的
#     elif choose==4:
#         print("选择的运算是：除法")
#         while True:
#             a,b=cla.input_function()
#             if b==0:
#                 print("除数不能为0！请重新输入")
#                 continue
#             else:
#                 print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}÷{b}={cla.divide(a,b):.4f}")
#                 break


#     #AI生成判断输入是非数字情况
#     # elif choose==4:
#     #     while True:
#     #         try:
#     #             a,b=cla.input_function()
#     #         except ValueError:
#     #             print("输入不是有效数字，请重新输入！")
#     #             continue
#     #         res = cla.divide(a,b)
#     #         if isinstance(res, str):
#     #             print(res)   # 打印报错，继续循环重新输入
#     #         else:
#     #             print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}÷{b}={res:.4f}")



#     #AI生成判断输入是非数字情况
#     # elif choose==4:
#     #     while True:  # 除法专用循环，输错0就重来
#     #         try:
#     #             # a= int(input("请输入第一个数："))
#     #             # b= int(input("请输入第二个数："))
#     #             a,b=cla.input_function()
#     #         except ValueError:
#     #             print("输入不是有效数字，请重新输入！")
#     #             continue
#     #         res = cla.divide(a,b)
#     #         # 判断返回的是报错文字 还是正常数字
#     #         print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}÷{b}={res:.4f}")
#     #         if isinstance(res, str):
#     #             print(res)   # 打印报错，继续循环重新输入
#     #         else:
#     #             print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}÷{b}={res:.4f}")
#     #             break 


#     elif choose==5:
#         print("选择的运算是：计算BMI")
#         a,b=cla.input_function()
#         print(f"你输入的第一个数是:{a},第二个数是:{b},运算结果是{a}/{b}**={cla.calculate_bmi(a,b):.4f}")
#     elif choose==6:
#         print("感谢使用简单计算器，欢迎下次再来！程序退出")
#         break
#     else:
#         print("序号超出范围，请输入1~6之间的数字！")






###############################################################################
###############################################################################

##函数和类基础作业（2）：
# 任务描述：
# # 编写一个程序，定义以下函数：
# # 1. calculate_average(scores)：接收一个成绩列表，计算并返回平均分
# # 2. find_max_min(scores)：接收一个成绩列表，返回最高分和最低分（返回两个值）
# # 3. count_pass_fail(scores, pass_score=60)：接收成绩列表和及格分数线（默认60），返回及格人数和不及格人数
# # 4. get_grade(score)：接收一个分数，返回等级（优秀/良好/中等/及格/不及格）
# # 5. process_scores(scores)：接收成绩列表，调用以上函数，返回处理结果（字典形式）
# # 在主程序中：
# # - 创建一个成绩列表
# # - 调用process_scores函数处理成绩
# # - 输出格式化的成绩报告
# # - 要求：
# # - 使用默认参数（pass_score=60）
# # - 函数返回多个值（使用元组）
# # - 函数返回字典
# # - 添加详细的注释

#函数实现

# # score_list=[100,98,89,82,72,75,67,62,59]
# score_list=[]


# #成绩输入函数
# def input_fction():
#     # score_list=[]
#     score_num=int(input("请输入成绩的个数："))
#     i=0
#     while i<score_num:
#         score_list.append(int(input(f"请输入第{i+1}个成绩：")))
#         i+=1
#     return score_list


# #计算平均成绩
# def calculate_average(scores):
#     sum=0
#     for i in scores:
#         sum+=i
#     average_score=sum/len(scores)
#     return average_score
    
# # avg_score=calculate_average(score_list)
# # print(avg_score)

# #查找最高成绩和最低成绩
# def find_max_min(scores):
#     return max(scores),min(scores)
    
# # max_score,min_score=find_max_min(score_list)
# # print(max_score,min_score)

# #统计及格和不及格的人数
# def count_pass_fail(scores, pass_score=60):
#     pass_num=0
#     fail_num=0
#     for i in scores:
#         if i>=pass_score:
#             pass_num+=1
#         else:
#             fail_num+=1
#     return pass_num,fail_num

# # print(count_pass_fail(score_list))

# #根据成绩判断等级
# def get_grade(scores):
#     grade_list=[]
#     for i in scores:
#         if 0<=i<60:
#             grade_list.append("不及格") 
#         elif 60<=i<70:
#             grade_list.append("及格")  
#         elif 70<=i<80:
#             grade_list.append("中等") 
#         elif 80<=i<90:
#             grade_list.append("良好") 
#         elif 90<=i<=100:
#             grade_list.append("优秀") 
#         else:
#             grade_list.append("成绩错误！")
    
#     return grade_list

# # print(get_grade(score_list))


# #显示输入的成绩
# def disp_score(scores):
#     k=0
#     for i in scores:
#         k+=1
#         print(f"你输入的第{k}成绩为:{i}\t")


# def process_scores(scores):

#     stu={
#             "avg_score":0,
#             "max_score":0,
#             "min_score":0,
#             "pass_num":0,
#             "fail_num":0,
#             "grade":[]
#     }

#     input_fction()
#     disp_score(score_list)

#     stu["avg_score"]=calculate_average(scores);
#     stu["max_score"],stu["min_score"]=find_max_min(scores);
#     stu["pass_num"],stu["fail_num"]=count_pass_fail(scores, pass_score=60);
#     stu["grade"]=get_grade(scores);

#     return {
#             "平均成绩为":stu["avg_score"],
#             "最高成绩为":stu["max_score"],
#             "最低成绩为":stu["min_score"],
#             "及格人数为":stu["pass_num"],
#             "不及格人数为":stu["fail_num"],
#             "成绩等级为":stu["grade"],
#             }


# # process_scores(score_list);

# print(process_scores(score_list))



###############################################################################
###############################################################################

##函数和类基础作业（2）：
# 任务描述：
# # 编写一个程序，定义以下函数：
# # 1. calculate_average(scores)：接收一个成绩列表，计算并返回平均分
# # 2. find_max_min(scores)：接收一个成绩列表，返回最高分和最低分（返回两个值）
# # 3. count_pass_fail(scores, pass_score=60)：接收成绩列表和及格分数线（默认60），返回及格人数和不及格人数
# # 4. get_grade(score)：接收一个分数，返回等级（优秀/良好/中等/及格/不及格）
# # 5. process_scores(scores)：接收成绩列表，调用以上函数，返回处理结果（字典形式）
# # 在主程序中：
# # - 创建一个成绩列表
# # - 调用process_scores函数处理成绩
# # - 输出格式化的成绩报告
# # - 要求：
# # - 使用默认参数（pass_score=60）
# # - 函数返回多个值（使用元组）
# # - 函数返回字典
# # - 添加详细的注释

#类数实现

class Stu:
    def __init__(self,score_list=None):
      self.score_list=[]
     

     # #成绩输入函数
    def input_fction(self):
        self.score_list.clear()
        score_num=int(input("请输入成绩的个数："))
        i=0
        while i<score_num:
            self.score_list.append(int(input(f"请输入第{i+1}个成绩：")))
            i+=1
        return self.score_list


    # #计算平均成绩
    def calculate_average(self,scores):
        sum=0
        for i in scores:
            sum+=i
        average_score=sum/len(scores)
        return average_score
    
    
    # #查找最高成绩和最低成绩
    def find_max_min(self,scores):
        return max(scores),min(scores)

    # #统计及格和不及格的人数
    def count_pass_fail(self,scores, pass_score=60):
        pass_num=0
        fail_num=0
        for i in scores:
            if i>=pass_score:
                pass_num+=1
            else:
                fail_num+=1
        return pass_num,fail_num

    # print(count_pass_fail(score_list))

# #根据成绩判断等级
    def get_grade(self,scores):
        grade_list=[]
        for i in scores:
            if 0<=i<60:
                grade_list.append("不及格") 
            elif 60<=i<70:
                grade_list.append("及格")  
            elif 70<=i<80:
                grade_list.append("中等") 
            elif 80<=i<90:
                grade_list.append("良好") 
            elif 90<=i<=100:
                grade_list.append("优秀") 
            else:
                grade_list.append("成绩错误！")
        
        return grade_list

    # #显示输入的成绩
    def disp_score(self,scores):
        print("\n===== 录入的所有成绩 =====")
        k=0
        for i in scores:
            k+=1
            print(f"你输入的第{k}成绩为:{i}\t")



    def process_scores(self):

        stu={
                "avg_score":0,
                "max_score":0,
                "min_score":0,
                "pass_num":0,
                "fail_num":0,
                "grade":[]
            }
       
        self.input_fction()
        self.disp_score(self.score_list)

        stu["avg_score"]=self.calculate_average(self.score_list);
        stu["max_score"],stu["min_score"]=self.find_max_min(self.score_list);
        stu["pass_num"],stu["fail_num"]=self.count_pass_fail(self.score_list, pass_score=60);
        stu["grade"]=self.get_grade(self.score_list);

        return {
                "平均成绩为":stu["avg_score"],
                "最高成绩为":stu["max_score"],
                "最低成绩为":stu["min_score"],
                "及格人数为":stu["pass_num"],
                "不及格人数为":stu["fail_num"],
                "成绩等级为":stu["grade"],
                }


    # def process_scores(self):

    #     self.stu={
    #             "avg_score":0,
    #             "max_score":0,
    #             "min_score":0,
    #             "pass_num":0,
    #             "fail_num":0,
    #             "grade":[]
    #     }

    #     self.input_fction()
    #     self.disp_score(self.score_list)

    #     self.stu["avg_score"]=self.calculate_average(self.score_list);
    #     self.stu["max_score"],self.stu["min_score"]=self.find_max_min(self.score_list);
    #     self.stu["pass_num"],self.stu["fail_num"]=self.count_pass_fail(self.score_list, pass_score=60);
    #     self.stu["grade"]=self.get_grade(self.score_list);

    #     return {
    #             "平均成绩为":self.stu["avg_score"],
    #             "最高成绩为":self.stu["max_score"],
    #             "最低成绩为":self.stu["min_score"],
    #             "及格人数为":self.stu["pass_num"],
    #             "不及格人数为":self.stu["fail_num"],
    #             "成绩等级为":self.stu["grade"],
    #             }


#上述def process_scores(self)局部 stu和self.stu区别：
# 局部 stu
# 仅在 process_scores 运行期间存在，函数执行完毕，stu 直接销毁，内存释放。
# 下次再次调用 process_scores，会重新创建全新空字典。
# self.stu（实例属性）
# 绑定 student 对象，函数执行完不会消失。
# 调用完 process_scores 后，外部代码依然可以访问：
# 只要对象不销毁，self.stu 会一直保存上次统计结果。


# 2. 作用域（哪里能访问）
# 局部 stu：仅 process_scores 内部可用，其他方法、外部代码无法读取。
# self.stu：整个类全部方法 + 外部主程序都能读写。

# 3. 数据污染问题（关键）
# self.stu 存在副作用
# 多次调用 process_scores() 会反复覆盖 self.stu 旧数据；
# 如果代码多线程、多次统计成绩，旧统计数据会残留在实例里，容易出错。
# 局部 stu 无副作用
# 每次运行独立新建字典，互不干扰，不会污染对象状态。

# 4. 设计思想（面向对象规范）
# self.xxx 适合存储对象长期状态
# 比如你的 self.score_list 存储学生成绩，多次操作都需要复用，适合做成实例属性。
# 临时计算中间数据 不该占用实例属性
# 平均分、最高分、及格人数只是单次统计的临时结果，用完就丢，不需要长期保存，应该用局部变量 stu。
# 把临时计算数据挂载到 self 上，属于滥用实例属性，代码可读性变差。

# 5. 内存占用
# self.stu 长期占用内存；局部 stu 函数结束自动回收，更节省资源。
# 什么时候该用哪种？
# 场景 1：只需要返回结果，不需要外部保留统计数据（你的需求）
# 用局部变量 stu，标准写法，干净无隐患。
# 场景 2：调用完函数后，后续代码还要随时查看上次统计结果
# 用self.stu，把统计结果永久保存在实例中。


student = Stu()
# student.process_scores();

print(student.process_scores())
#三角形的不同样子
#右对齐
for i in range(1,6):
    for j in range(i):
        print('*',end='')
    print()

#上下颠倒
for i in range(5,0,-1):
    for j in range(i):
        print('*',end='')
    print()

#正三角形

for i in range(1,6):
    str = ''
    for j in range(i):
        str += '*'
    print(' '.join(str).center(9))

#菱形
for i in range(1,6):
    str = ''
    if i <= 3:
        for j in range(i):
            str += '*'
        print(' '.join(str).center(5))
    else:
        for j in range(6-i):
            str += '*'
        print(' '.join(str).center(5))

#100以内能被3整除的数列表
list1 = [i for i in range(100) if i%3 == 0]
print(list1)

#列表去重
list2 = [1,2,3,4,3,4,2,5,5,8,9,7]
list3 = list(set(list2))
print(list3)


list4 = []
for i in list2:
    if i not in list4:
        list4.append(i)
print(list4)

#求斐波那契数列 1 1 2 3 5 8 13 ……
def fib(n):
    if n ==1 or n==2:
        return 1
    else:
        return fib(n-1)+fib(n-2)

print(fib(7))

#求100以内的质数（只能被1和它本身整除）
list5 = []
for i in range(100):
    for j in range(2,i):
        if i%j ==0:
            break
    else:
        list5.append(i)
print(list5)

#有一堆字符串“aabbbcddef”打印出不重复的字符串结果：cef
str1 = 'aabbbcddef'
for i in str1:
    if str1.count(i) <= 1:
        print(i,end='')
print()

#有一堆字符串，“welocme to super&Test”，打印出superTest，不能查字符的索引
str2 = 'welocme to super&Test'
print(''.join(str2.split(' ')[2].split('&')))

#有一堆字符串，“welocme to super&Test”，打印出tseT&repus ot ……全部单词原位置反转
str3 = 'welocme to super&Test'
print(str3[::-1])

#有一堆字符串，“abcdef”，将收尾反转，结果：fedcba，不能使用现有的函数或方法，自己写算法实现
str4 = 'abcdef'
def rstr(str):
    str1=''
    for i in str[::-1]:
        str1 += i
    return str1

print(rstr(str4))

#有一堆字符串，“aabbbcddef”，输出abcdef
str5 = 'aabbbcddef'
str6 = ''
for s in str5:
    if s not in str6:
        str6 += s
print(str6)

#1.使用列表推导式生成能被5整除的数（100以内）
list6 = [i for i in range(100) if i%5 ==0]
print(list6)
#2.有两个列表，一个是学生姓名，一个是学生的年龄，生成一个字典，key为姓名，value为年龄
name_list = ['张三','李四','王五']
age_list = [18,20,15]
stu_dic = {name_list[i]:age_list[i] for i in range(len(name_list))}
print(stu_dic)
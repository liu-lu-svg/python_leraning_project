def function():
    #def是定义函数，function是函数名，()表示函数的参数，:表示函数体开始
    #四个空格缩进表示函数体，处于四个空格之外的代码不属于函数体
    print("this is a function")
    a=1+2
    print(a)
    #到这一步没有return语句，函数执行完后不会返回任何值，默认返回None，因为函数没有调用
function()#调用函数，执行函数体内的代码,必须是函数名加上括号
def sale_car(price,colour,brand,is_second_hand,):
    #定义一个函数，表示卖车的功能
    print("price is "+str(price),
          'colour',colour,
            'brand',brand,
            'second_hand',is_second_hand)
    #写成一行会不方便阅读，加上逗号换行

sale_car(10000,'red','BMW',False)
#如果很多车的颜色都是红色，可以给colour参数设置默认值
#def sale_car_with_default(price,brand,is_second_hand,colour='red'):
#已经定义好的值不能放在没被定义好的值的前面，否则会报错，例如
# def sale_car_with_default(price,colour='red',brand,is_second_hand):
#     print("price is "+str(price),
#           'colour',colour,
#             'brand',brand,
#             'second_hand',is_second_hand)
    
# sale_car(10000,colour='blue','BMW',False)
#                                                      ^
# SyntaxError: non-default argument follows default argument
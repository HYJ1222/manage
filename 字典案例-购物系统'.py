shooping_cart = {"mate80":{"price": 8000, "num": 10}, "鼠标": {"price": 58, "num": 5 }}
print('欢迎来到购物系统')
men = '''
########购物系统########
#     1.添加购物车     #
#     2.修改购物车     #
#     3.删除购物车     #
#     4.查询购物车     #
#     5.退出购物车     #
#######################
'''
print(men)

#执行操作
while True:#在循环里即可执行5，跳出循环
    chioce = input("请输入执行操作1-5: ")
    match chioce:
          case "1":
              goods_name = input("请输入商品名称: ")
              goods_price = input("请输入商品价格: ")
              goods_num = input("请输入商品数量: ")
              if goods_name in shooping_cart:
                  print("该商品已存在请重新选择")
              else:
                  shooping_cart[goods_name] = {"price":goods_price, "num":goods_num}
                  print("商品录入完成")
          case "2":
              goods_name = input("请输入要修改的商品名称: ")
              if goods_name not in shooping_cart:
                 print("该商品不存在请重新选择")
                 continue

              
              goods_price = input("请输入商品最新价格: ")
              goods_num = input("请输入商品最新的数量: ")
              shooping_cart[goods_name] = {"price":goods_price, "num":goods_num}
              print("商品修改完成")
          case "3":
              goods_name = input("请输入要删除的商品名称: ")
              if goods_name not in shooping_cart:
                  print("该商品不存在请重新选择")
              else:
                  del shooping_cart[goods_name]
                  print("商品删除完成")  
          case "4":
              for goods_name in shooping_cart.keys():
                  goods_2 = shooping_cart[goods_name]
                  print(f"商品名称: {goods_name}, 商品价格: {goods_2['price']}, 商品数量：{goods_2['num']}")
        
          case "5":
              print("bye~")
              break
          case _:
            print("操作失误, 请重新操作")

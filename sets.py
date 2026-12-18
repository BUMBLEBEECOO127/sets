basket1 = {"apples","banana","pinaple","orange","kiwi"}
basket2 = {"banana","kiwi","grapes","mango"}
print("basket1:", basket1)
print("basket2:", basket2)
basket1.add("watermelon")
print("basket1 after adding watermelon:", basket1)
common_fruits = basket1.intersection(basket2)
print("Common fruits in both baskets:", common_fruits)
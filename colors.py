colors1=list(input("enter the colors:").split())
print("first color",colors1[0])
print("second color",colors1[-1])
colors2=list(input("enter the colors:").split())

# Display colors from list1 not in list2
diff_colors = [color for color in colors1 if color not in colors2]

print("Colors in list1 but not in list2:", diff_colors)

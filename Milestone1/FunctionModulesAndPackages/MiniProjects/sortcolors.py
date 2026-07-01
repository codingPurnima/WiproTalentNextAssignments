def sort_colors(colors):
    color_list = colors.split("-")
    color_list.sort()
    return "-".join(color_list)

# Example
colors = input("Enter hyphen-separated colors: ")
print("Sorted Colors:", sort_colors(colors))